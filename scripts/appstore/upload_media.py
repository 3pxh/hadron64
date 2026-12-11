#!/usr/bin/env python3
"""Upload the App Store screenshots from build/screenshots/<iphone|ipad>/<language>/ (scripts/screenshots/capture.sh)
to the version in Prepare for Submission: every language in metadata.LOCALES, iPhone 6.9" and iPad 13", in
captions.json order. A set is replaced only when its files differ from what's there.

  python3 scripts/appstore/upload_media.py               # dry run: what would be replaced
  python3 scripts/appstore/upload_media.py --apply       # upload
  python3 scripts/appstore/upload_media.py --apply de ja # only some languages
Credentials: asc.py.
"""
import hashlib, json, os, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asc
import metadata as m

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
ORDER = json.load(open(os.path.join(ROOT, "scripts", "screenshots", "captions.json")))["_order"]
DEVICES = {"iphone": "APP_IPHONE_67", "ipad": "APP_IPAD_PRO_3GEN_129"}


def upload_set(vloc_id, sets, display, files):
    target = sets.get(display)
    if target is None:
        target = asc.call("POST", "/v1/appScreenshotSets", {"data": {
            "type": "appScreenshotSets", "attributes": {"screenshotDisplayType": display},
            "relationships": {"appStoreVersionLocalization": {"data": {"type": "appStoreVersionLocalizations", "id": vloc_id}}}}})["data"]
    for old in asc.get_all(f"/v1/appScreenshotSets/{target['id']}/appScreenshots"):
        asc.call("DELETE", f"/v1/appScreenshots/{old['id']}")
    ids = []
    for path in files:
        data = open(path, "rb").read()
        shot = asc.call("POST", "/v1/appScreenshots", {"data": {
            "type": "appScreenshots", "attributes": {"fileName": os.path.basename(path), "fileSize": len(data)},
            "relationships": {"appScreenshotSet": {"data": {"type": "appScreenshotSets", "id": target["id"]}}}}})["data"]
        md5 = asc.upload_asset(data, shot["attributes"]["uploadOperations"])
        asc.call("PATCH", f"/v1/appScreenshots/{shot['id']}", {"data": {
            "type": "appScreenshots", "id": shot["id"], "attributes": {"uploaded": True, "sourceFileChecksum": md5}}})
        ids.append(shot["id"])
    asc.call("PATCH", f"/v1/appScreenshotSets/{target['id']}/relationships/appScreenshots",
             {"data": [{"type": "appScreenshots", "id": i} for i in ids]})
    return ids


def main():
    apply = "--apply" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    version = asc.editable_version()
    vlocs = {l["attributes"]["locale"]: l for l in
             asc.get_all(f"/v1/appStoreVersions/{version['id']}/appStoreVersionLocalizations?limit=50")}
    pending = []
    for lang, locales in m.LOCALES.items():
        if only and lang not in only:
            continue
        for loc in locales:
            vloc = vlocs.get(loc)
            if not vloc:
                print(f"{loc}: no localization yet (run listing.py --apply first)")
                continue
            sets = {s["attributes"]["screenshotDisplayType"]: s
                    for s in asc.get_all(f"/v1/appStoreVersionLocalizations/{vloc['id']}/appScreenshotSets")}
            for kind, display in DEVICES.items():
                files = [os.path.join(ROOT, "build", "screenshots", kind, lang, f"{n}.png") for n in ORDER]
                if not all(os.path.exists(f) for f in files):
                    print(f"{loc} {kind}: screenshots missing (scripts/screenshots/capture.sh)")
                    continue
                want = [hashlib.md5(open(f, "rb").read()).hexdigest() for f in files]
                have = [s["attributes"].get("sourceFileChecksum") for s in
                        asc.get_all(f"/v1/appScreenshotSets/{sets[display]['id']}/appScreenshots")] if display in sets else []
                if have == want:
                    print(f"{loc} {kind}: up to date")
                    continue
                print(f"{loc} {kind}: {'uploading' if apply else 'would upload'} {len(files)}")
                if apply:
                    pending += upload_set(vloc["id"], sets, display, files)
    if not apply:
        print("(dry run: --apply uploads)")
        return
    # Wait for Apple to process them, and report any that failed.
    for _ in range(60):
        states = {i: asc.call("GET", f"/v1/appScreenshots/{i}")["data"]["attributes"]["assetDeliveryState"]["state"]
                  for i in pending}
        if all(s in ("COMPLETE", "FAILED") for s in states.values()):
            break
        time.sleep(5)
    failed = [i for i, s in states.items() if s != "COMPLETE"] if pending else []
    print(f"{len(pending)} uploaded, {len(failed)} not processed: {failed}" if pending else "nothing to upload")


if __name__ == "__main__":
    main()
