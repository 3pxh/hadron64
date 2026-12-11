#!/usr/bin/env python3
"""Write Hadron 64's App Store and TestFlight setup through the App Store Connect API, from metadata.py.

  python3 scripts/appstore/listing.py           # dry run: what's live and what would change
  python3 scripts/appstore/listing.py --apply   # write it (idempotent; nothing is submitted for review)

What it sets:
  App info       categories (Games: Puzzle, Card), age rating answers left blank, name + subtitle +
                 privacy URL per language
  Version        copyright; description, keywords, promotional text, support and marketing URLs per language;
                 App Review contact (copied from another app in the account) and notes
  Pricing        free, in every territory
  Tips           three consumables ($1, $3, $5): names per language, price, territories, review screenshot
  TestFlight     beta app description, feedback email, beta review contact; groups "Internal" (every
                 build, testers copied from another app's internal group) and "Friends" (external, public link)
Screenshots and the app preview: upload_media.py. Not in the API (do these on the website): App Privacy
("Data Not Collected"), and attaching the purchase to the version on first submission.
Credentials: asc.py.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asc
import metadata as m

APPLY = "--apply" in sys.argv
APP = asc.APP_ID


def say(what, changed):
    print(f"  {'set' if APPLY else 'would set'}: {what}" if changed else f"  ok: {what}")


def upsert_loc(kind, parent_rel, parent_type, parent_id, existing, locale, attrs, ok=()):
    """Create or patch one localization. `existing`: {locale: resource}. False if refused with a code in `ok`."""
    cur = existing.get(locale)
    if cur:
        diff = {k: v for k, v in attrs.items() if cur["attributes"].get(k) != v}
        say(f"{kind} {locale} {sorted(diff) or ''}", bool(diff))
        if diff and APPLY:
            return asc.call("PATCH", f"/v1/{kind}/{cur['id']}",
                            {"data": {"type": kind, "id": cur["id"], "attributes": diff}}, ok=ok) is not None
    else:
        say(f"{kind} {locale} (new)", True)
        if APPLY:
            return asc.call("POST", f"/v1/{kind}", {"data": {"type": kind, "attributes": {"locale": locale, **attrs},
                            "relationships": {parent_rel: {"data": {"type": parent_type, "id": parent_id}}}}},
                            ok=ok) is not None
    return True


def check_lengths():
    bad = [f"{lang}.{k}: {len(t[k])}/{n}" for lang, t in m.TEXT.items() for k, n in m.LIMITS.items() if len(t[k]) > n]
    bad += [f"{lang} tip {x!r}" for lang, (names, descs) in m.TIPS.items()
            for x, n in [*((a, m.TIP_LIMITS["name"]) for a in names), *((d, m.TIP_LIMITS["description"]) for d in descs)]
            if len(x) > n]
    if bad:
        sys.exit("Too long:\n  " + "\n  ".join(bad))


def locales():
    for lang, locs in m.LOCALES.items():
        for loc in locs:
            yield lang, loc, m.TEXT[lang]


def app_info():
    print("App info")
    info = next(i for i in asc.get_all(f"/v1/apps/{APP}/appInfos")
                if i["attributes"]["state"] not in ("READY_FOR_DISTRIBUTION", "REPLACED_WITH_NEW_INFO"))
    cats = asc.call("GET", f"/v1/appInfos/{info['id']}?include=primaryCategory,primarySubcategoryOne,primarySubcategoryTwo")
    rel = cats["data"]["relationships"]
    have = {k: (rel[k].get("data") or {}).get("id") for k in ("primaryCategory", "primarySubcategoryOne", "primarySubcategoryTwo")}
    want = {"primaryCategory": "GAMES", "primarySubcategoryOne": "GAMES_PUZZLE", "primarySubcategoryTwo": "GAMES_CARD"}
    say(f"categories {want}", have != want)
    if have != want and APPLY:
        asc.call("PATCH", f"/v1/appInfos/{info['id']}", {"data": {"type": "appInfos", "id": info["id"], "relationships": {
            k: {"data": {"type": "appCategories", "id": v}} for k, v in want.items()}}})

    # The questionnaire's newer questions, still blank; everything else is already answered "none".
    age = asc.call("GET", f"/v1/appInfos/{info['id']}/ageRatingDeclaration")["data"]
    blanks = {k: v for k, v in {"datingAndRelationships": False, "sharedLocation": False}.items()
              if age["attributes"].get(k) is None}
    say(f"age rating answers {sorted(blanks) or ''}", bool(blanks))
    if blanks and APPLY:
        asc.call("PATCH", f"/v1/ageRatingDeclarations/{age['id']}",
                 {"data": {"type": "ageRatingDeclarations", "id": age["id"], "attributes": blanks}})

    existing = {l["attributes"]["locale"]: l for l in asc.get_all(f"/v1/appInfos/{info['id']}/appInfoLocalizations?limit=50")}
    for _, loc, t in locales():
        upsert_loc("appInfoLocalizations", "appInfo", "appInfos", info["id"], existing, loc,
                   {"name": "Hadron 64", "subtitle": t["subtitle"], "privacyPolicyUrl": m.PRIVACY_URL})


def review_contact():
    """App Review contact details, taken from another app in this account so they aren't kept in the repo."""
    for app in asc.get_all("/v1/apps?limit=50"):
        if app["id"] == APP:
            continue
        d = asc.get(f"/v1/apps/{app['id']}/betaAppReviewDetail").get("data", {}).get("attributes", {})
        if d.get("contactEmail") and d.get("contactPhone"):
            return {k: d[k] for k in ("contactFirstName", "contactLastName", "contactPhone", "contactEmail")}
    sys.exit("No other app has review contact details to copy; fill in App Review Information once by hand.")


def version(contact):
    v = asc.editable_version()
    print(f"Version {v['attributes']['versionString']} ({v['attributes']['appStoreState']})")
    say(f"copyright {m.COPYRIGHT!r}", v["attributes"].get("copyright") != m.COPYRIGHT)
    if v["attributes"].get("copyright") != m.COPYRIGHT and APPLY:
        asc.call("PATCH", f"/v1/appStoreVersions/{v['id']}",
                 {"data": {"type": "appStoreVersions", "id": v["id"], "attributes": {"copyright": m.COPYRIGHT}}})

    existing = {l["attributes"]["locale"]: l for l in
                asc.get_all(f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations?limit=50")}
    for _, loc, t in locales():
        upsert_loc("appStoreVersionLocalizations", "appStoreVersion", "appStoreVersions", v["id"], existing, loc, {
            "description": t["description"], "keywords": t["keywords"], "promotionalText": t["promo"],
            "supportUrl": m.SUPPORT_URL, "marketingUrl": m.MARKETING_URL})

    attrs = {**contact, "demoAccountRequired": False, "notes": m.REVIEW_NOTES}
    cur = asc.get(f"/v1/appStoreVersions/{v['id']}/appStoreReviewDetail").get("data")
    if cur:
        diff = {k: x for k, x in attrs.items() if cur["attributes"].get(k) != x}
        say(f"App Review information {sorted(diff) or ''}", bool(diff))
        if diff and APPLY:
            asc.call("PATCH", f"/v1/appStoreReviewDetails/{cur['id']}",
                     {"data": {"type": "appStoreReviewDetails", "id": cur["id"], "attributes": diff}})
    else:
        say("App Review information (new)", True)
        if APPLY:
            asc.call("POST", "/v1/appStoreReviewDetails", {"data": {"type": "appStoreReviewDetails", "attributes": attrs,
                     "relationships": {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": v["id"]}}}}})


def pricing():
    print("Pricing")
    sched = asc.call("GET", f"/v1/apps/{APP}/appPriceSchedule", ok=(404,))
    prices = sched and sched.get("data") and asc.call(
        "GET", f"/v1/appPriceSchedules/{sched['data']['id']}/manualPrices", ok=(404,))
    has_price = bool(prices and prices.get("data"))
    say("price: free", not has_price)
    if not has_price and APPLY:
        free = next(p for p in asc.get_all(f"/v1/apps/{APP}/appPricePoints?filter[territory]=USA&limit=200")
                    if float(p["attributes"]["customerPrice"]) == 0)
        asc.call("POST", "/v1/appPriceSchedules", {
            "data": {"type": "appPriceSchedules", "relationships": {
                "app": {"data": {"type": "apps", "id": APP}},
                "baseTerritory": {"data": {"type": "territories", "id": "USA"}},
                "manualPrices": {"data": [{"type": "appPrices", "id": "${free}"}]}}},
            "included": [{"type": "appPrices", "id": "${free}", "attributes": {"startDate": None},
                          "relationships": {"appPricePoint": {"data": {"type": "appPricePoints", "id": free["id"]}}}}]})

    avail = asc.call("GET", f"/v1/apps/{APP}/appAvailabilityV2", ok=(404,))
    has_avail = bool(avail and avail.get("data"))
    say("available in every territory, and new ones", not has_avail)
    if not has_avail and APPLY:
        terr = [t["id"] for t in asc.get_all("/v1/territories?limit=200")]
        asc.call("POST", "/v2/appAvailabilities", {
            "data": {"type": "appAvailabilities", "attributes": {"availableInNewTerritories": True}, "relationships": {
                "app": {"data": {"type": "apps", "id": APP}},
                "territoryAvailabilities": {"data": [{"type": "territoryAvailabilities", "id": f"${{{t}}}"} for t in terr]}}},
            "included": [{"type": "territoryAvailabilities", "id": f"${{{t}}}", "attributes": {"available": True},
                          "relationships": {"territory": {"data": {"type": "territories", "id": t}}}} for t in terr]})


def tips():
    """The three consumable tips: created if missing, each with names per language, a US price
    (other territories follow Apple's equalization), every territory, and the review screenshot."""
    print("Tips")
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    shot = os.path.join(root, "build", "appstore", "tip-review-screenshot.png")
    existing = {i["attributes"]["productId"]: i for i in asc.get_all(f"/v1/apps/{APP}/inAppPurchasesV2?limit=200")}
    territories = None
    for n, (suffix, usd, ref) in enumerate(m.TIP_PRODUCTS):
        pid = f"com.hoqqanen.hadron64.{suffix}"
        iap = existing.get(pid)
        say(f"{pid} ({'exists, ' + iap['attributes']['state'] if iap else 'new'})", not iap)
        if not APPLY:
            continue
        if not iap:
            iap = asc.call("POST", "/v2/inAppPurchases", {"data": {"type": "inAppPurchases", "attributes": {
                "name": ref, "productId": pid, "inAppPurchaseType": "CONSUMABLE", "reviewNote": m.REVIEW_NOTES},
                "relationships": {"app": {"data": {"type": "apps", "id": APP}}}}})["data"]
        iid = iap["id"]
        locs = {l["attributes"]["locale"]: l for l in
                asc.get_all(f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations?limit=50")}
        for lang, loc, _ in locales():
            names, descs = m.TIPS[lang]
            if not upsert_loc("inAppPurchaseLocalizations", "inAppPurchaseV2", "inAppPurchases", iid, locs, loc,
                              {"name": names[n], "description": descs[n]}, ok=(409,)):
                print("    refused by App Store Connect: edit this tip's names on the website (metadata.py TIPS)")
                break

        sched = asc.call("GET", f"/v2/inAppPurchases/{iid}/iapPriceSchedule", ok=(404,))
        if not (sched and sched.get("data") and asc.call(
                "GET", f"/v1/inAppPurchasePriceSchedules/{sched['data']['id']}/manualPrices", ok=(404,)) or {}).get("data"):
            pts = asc.get_all(f"/v2/inAppPurchases/{iid}/pricePoints?filter[territory]=USA&limit=200")
            pp = min(pts, key=lambda p: abs(float(p["attributes"]["customerPrice"]) - float(usd)))
            asc.call("POST", "/v1/inAppPurchasePriceSchedules", {
                "data": {"type": "inAppPurchasePriceSchedules", "relationships": {
                    "inAppPurchase": {"data": {"type": "inAppPurchases", "id": iid}},
                    "baseTerritory": {"data": {"type": "territories", "id": "USA"}},
                    "manualPrices": {"data": [{"type": "inAppPurchasePrices", "id": "${price}"}]}}},
                "included": [{"type": "inAppPurchasePrices", "id": "${price}", "attributes": {"startDate": None},
                              "relationships": {"inAppPurchasePricePoint": {"data": {
                                  "type": "inAppPurchasePricePoints", "id": pp["id"]}}}}]})
            print(f"    price: ${pp['attributes']['customerPrice']} (US base)")

        avail = asc.call("GET", f"/v2/inAppPurchases/{iid}/inAppPurchaseAvailability", ok=(404,))
        if not (avail and avail.get("data")):
            territories = territories or [{"type": "territories", "id": t["id"]} for t in asc.get_all("/v1/territories?limit=200")]
            asc.call("POST", "/v1/inAppPurchaseAvailabilities", {"data": {
                "type": "inAppPurchaseAvailabilities", "attributes": {"availableInNewTerritories": True},
                "relationships": {"inAppPurchase": {"data": {"type": "inAppPurchases", "id": iid}},
                                  "availableTerritories": {"data": territories}}}})
            print(f"    available in {len(territories)} territories")

        cur = asc.call("GET", f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot", ok=(404,))
        if not (cur and cur.get("data")):
            if not os.path.exists(shot):
                print(f"    no review screenshot yet: take {shot} (docs/APPSTORE.md) and run again")
                continue
            data = open(shot, "rb").read()
            r = asc.call("POST", "/v1/inAppPurchaseAppStoreReviewScreenshots", {"data": {
                "type": "inAppPurchaseAppStoreReviewScreenshots",
                "attributes": {"fileName": os.path.basename(shot), "fileSize": len(data)},
                "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}})["data"]
            md5 = asc.upload_asset(data, r["attributes"]["uploadOperations"])
            asc.call("PATCH", f"/v1/inAppPurchaseAppStoreReviewScreenshots/{r['id']}", {"data": {
                "type": "inAppPurchaseAppStoreReviewScreenshots", "id": r["id"],
                "attributes": {"uploaded": True, "sourceFileChecksum": md5}}})
            print("    review screenshot uploaded")
    old = existing.get("com.hoqqanen.hadron64.supporter")
    if old:
        print(f"  note: the old Supporter unlock still exists ({old['attributes']['state']}); don't attach it to a "
              "submission (delete it on the website if you like)")


def testflight(contact):
    print("TestFlight")
    existing = {l["attributes"]["locale"]: l for l in asc.get_all(f"/v1/apps/{APP}/betaAppLocalizations")}
    upsert_loc("betaAppLocalizations", "app", "apps", APP, existing, "en-US", {
        "description": m.BETA_DESCRIPTION, "feedbackEmail": m.FEEDBACK_EMAIL,
        "marketingUrl": m.MARKETING_URL, "privacyPolicyUrl": m.PRIVACY_URL})

    cur = asc.call("GET", f"/v1/apps/{APP}/betaAppReviewDetail")["data"]
    attrs = {**contact, "demoAccountRequired": False, "notes": m.REVIEW_NOTES}
    diff = {k: v for k, v in attrs.items() if cur["attributes"].get(k) != v}
    say(f"beta review contact {sorted(diff) or ''}", bool(diff))
    if diff and APPLY:
        asc.call("PATCH", f"/v1/betaAppReviewDetails/{cur['id']}",
                 {"data": {"type": "betaAppReviewDetails", "id": cur["id"], "attributes": diff}})

    groups = {g["attributes"]["name"]: g for g in asc.get_all(f"/v1/apps/{APP}/betaGroups")}
    if "Internal" not in groups:
        say("group Internal (every build)", True)
        if APPLY:
            g = asc.call("POST", "/v1/betaGroups", {"data": {"type": "betaGroups",
                         "attributes": {"name": "Internal", "isInternalGroup": True, "hasAccessToAllBuilds": True},
                         "relationships": {"app": {"data": {"type": "apps", "id": APP}}}}})["data"]
            # The same people as another app's internal group (internal testers are App Store Connect users).
            testers = []
            for app in asc.get_all("/v1/apps?limit=50"):
                for og in asc.get_all(f"/v1/apps/{app['id']}/betaGroups"):
                    if app["id"] != APP and og["attributes"]["isInternalGroup"]:
                        testers += [t["id"] for t in asc.get_all(f"/v1/betaGroups/{og['id']}/betaTesters")]
            testers = sorted(set(testers))
            added = testers and asc.call("POST", f"/v1/betaGroups/{g['id']}/relationships/betaTesters",
                                         {"data": [{"type": "betaTesters", "id": t} for t in testers]}, ok=(409,))
            print(f"    {len(testers)} internal tester(s) added" if added else
                  "    add yourself to Internal on the website (TestFlight > Internal > Testers)")
    else:
        say("group Internal", False)
    if "Friends" not in groups:
        say("group Friends (external, public link)", True)
        if APPLY:
            asc.call("POST", "/v1/betaGroups", {"data": {"type": "betaGroups", "attributes": {
                "name": "Friends", "publicLinkEnabled": True, "publicLinkLimitEnabled": False, "feedbackEnabled": True},
                "relationships": {"app": {"data": {"type": "apps", "id": APP}}}}})
    else:
        say(f"group Friends; public link: {groups['Friends']['attributes'].get('publicLink')}", False)


def main():
    check_lengths()
    contact = review_contact()
    app_info()
    version(contact)
    pricing()
    tips()
    testflight(contact)
    if not APPLY:
        print("(dry run: --apply writes the above)")


if __name__ == "__main__":
    main()
