#!/usr/bin/env python3
"""Finish a TestFlight upload: wait for App Store Connect to process the build, set its "What to Test"
notes and add it to every tester group. External groups also need beta review: pass --review to submit
the build for it (the first build of a version always needs review; later ones usually go straight out).

  scripts/appstore/testflight_publish.py BUILD NOTES_FILE            (scripts/testflight.sh runs this)
  scripts/appstore/testflight_publish.py BUILD NOTES_FILE --review   also submit for beta review
  scripts/appstore/testflight_publish.py BUILD NOTES_FILE --no-wait  fail at once if not processed

Tester groups and the beta app info are made by scripts/appstore/listing.py --apply. Credentials: asc.py.
"""
import os, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asc

WAIT_SECS = 90 * 60


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    build, notes = args[0], open(args[1]).read().strip()[:4000]
    wait = "--no-wait" not in sys.argv
    app = asc.APP_ID

    deadline = time.time() + (WAIT_SECS if wait else 0)
    while True:
        found = asc.call("GET", f"/v1/builds?filter[app]={app}&filter[version]={build}"
                                f"&filter[preReleaseVersion.platform]=IOS")["data"]
        state = found[0]["attributes"]["processingState"] if found else "NOT FOUND"
        if state == "VALID":
            break
        if state in ("FAILED", "INVALID") or time.time() > deadline:
            sys.exit(f"build {build}: {state}")
        print(f"build {build}: {state}, waiting")
        time.sleep(60)
    bid = found[0]["id"]

    locs = asc.call("GET", f"/v1/builds/{bid}/betaBuildLocalizations")["data"]
    if locs:
        asc.call("PATCH", f"/v1/betaBuildLocalizations/{locs[0]['id']}",
                 {"data": {"type": "betaBuildLocalizations", "id": locs[0]["id"], "attributes": {"whatsNew": notes}}})
    else:
        asc.call("POST", "/v1/betaBuildLocalizations",
                 {"data": {"type": "betaBuildLocalizations", "attributes": {"locale": "en-US", "whatsNew": notes},
                           "relationships": {"build": {"data": {"type": "builds", "id": bid}}}}})

    groups = asc.get_all(f"/v1/apps/{app}/betaGroups?limit=200")
    for g in groups:
        a = g["attributes"]
        # Internal groups with "all builds" get every build on their own.
        if a["isInternalGroup"] and a.get("hasAccessToAllBuilds"):
            continue
        # From the build's side: the group's /relationships/builds answers 404 for a fresh build.
        asc.call("POST", f"/v1/builds/{bid}/relationships/betaGroups", {"data": [{"type": "betaGroups", "id": g["id"]}]})
    print(f"build {build}: notes set; groups: {', '.join(g['attributes']['name'] for g in groups) or 'none'}")

    if "--review" in sys.argv:
        # 409: already submitted, or this build doesn't need it.
        r = asc.call("POST", "/v1/betaAppReviewSubmissions",
                     {"data": {"type": "betaAppReviewSubmissions",
                               "relationships": {"build": {"data": {"type": "builds", "id": bid}}}}}, ok=(409,))
        print(f"build {build}: {'submitted for beta review' if r else 'not submitted (already submitted or not needed)'}")


if __name__ == "__main__":
    main()
