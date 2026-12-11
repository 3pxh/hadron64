#!/usr/bin/env python3
"""Upload the product page creative assets (scripts/appstore/make_teasers.swift → build/appstore/teasers/<lang>/)
through the App Store Connect asset library and place them on every localization of the version in Prepare
for Submission: header-3840x1646.png → PRODUCT_PAGE_HEADER_ASSET, search-3840x2560.png →
APP_STORE_SEARCH_RESULTS_ASSET. Adapted from ../phonelicker/tools/upload_teasers.py.

  swift scripts/appstore/make_teasers.swift build/appstore/teasers
  python3 scripts/appstore/upload_teasers.py               # dry run: what's placed now
  python3 scripts/appstore/upload_teasers.py --apply       # replace them, every language
  python3 scripts/appstore/upload_teasers.py --apply de ja # only some languages
Credentials: asc.py.
"""
import json, os, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asc
import metadata as m

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
ASSETS = [("header-3840x1646.png", "PRODUCT_PAGE_HEADER_ASSET"),
          ("search-3840x2560.png", "APP_STORE_SEARCH_RESULTS_ASSET")]


def library_images():
    return {i["attributes"]["fileName"]: i for i in asc.get_all(f"/v1/appAssetLibraries/{asc.APP_ID}/images?limit=200")}


def upload_image(path, name):
    data = open(path, "rb").read()
    img = asc.call("POST", "/v1/appAssetLibraryImages", {"data": {
        "type": "appAssetLibraryImages",
        "attributes": {"fileName": name, "fileSize": len(data), "category": "CREATIVE_ASSETS"},
        "relationships": {"assetLibrary": {"data": {"type": "appAssetLibraries", "id": asc.APP_ID}}}}})["data"]
    asc.upload_asset(data, img["attributes"].get("uploadOperations") or [])
    asc.call("PATCH", f"/v1/appAssetLibraryImages/{img['id']}", {"data": {
        "type": "appAssetLibraryImages", "id": img["id"], "attributes": {"uploaded": True}}})
    for _ in range(60):
        a = asc.call("GET", f"/v1/appAssetLibraryImages/{img['id']}")["data"]["attributes"]
        if a["state"] not in ("AWAITING_UPLOAD", "UPLOAD_COMPLETE", "PROCESSING"):
            break
        time.sleep(4)
    return img["id"], a["state"], a.get("stateDetails")


def main():
    apply = "--apply" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    version = asc.editable_version()
    vlocs = {l["attributes"]["locale"]: l for l in
             asc.get_all(f"/v1/appStoreVersions/{version['id']}/appStoreVersionLocalizations?limit=50")}
    images = library_images() if apply else {}
    for lang, locales in m.LOCALES.items():
        if only and lang not in only:
            continue
        for loc in locales:
            vloc = vlocs.get(loc)
            if not vloc:
                print(f"{loc}: no localization yet (run listing.py --apply first)")
                continue
            placed = asc.get_all(f"/v1/appStoreVersionLocalizations/{vloc['id']}/placements?limit=200")
            have = {p["attributes"]["placementType"]: p for p in placed}
            for fname, ptype in ASSETS:
                path = os.path.join(ROOT, "build", "appstore", "teasers", lang, fname)
                if not os.path.exists(path):
                    print(f"{loc} {ptype}: {path} missing (make_teasers.swift)")
                    continue
                if not apply:
                    print(f"{loc} {ptype}: {'placed (' + have[ptype]['attributes']['state'] + ')' if ptype in have else 'none'}")
                    continue
                name = f"hadron64-{loc}-{fname}"
                for old in [p for p in placed if p["attributes"]["placementType"] == ptype]:
                    asc.call("DELETE", f"/v1/appAssetLibraryPlacements/{old['id']}")
                if name in images:
                    asc.call("DELETE", f"/v1/appAssetLibraryImages/{images[name]['id']}", ok=(404, 409))
                img_id, state, details = upload_image(path, name)
                asc.call("POST", "/v1/appAssetLibraryPlacements", {"data": {
                    "type": "appAssetLibraryPlacements", "attributes": {"placementType": ptype},
                    "relationships": {
                        "appStoreVersionLocalization": {"data": {"type": "appStoreVersionLocalizations", "id": vloc["id"]}},
                        "image": {"data": {"type": "appAssetLibraryImages", "id": img_id}}}}})
                print(f"{loc} {ptype}: placed ({state}{' ' + json.dumps(details) if details else ''})")
    if not apply:
        print("(dry run: --apply uploads and places them)")


if __name__ == "__main__":
    main()
