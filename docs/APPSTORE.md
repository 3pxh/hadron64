# App Store and TestFlight

App Store Connect app: **Hadron 64**, id `6825687801`, bundle `com.hoqqanen.hadron64`, team `4H25332LKW`.
The scripts use the App Store Connect API key shared with ../hive and ../phonelicker
(`~/.appstoreconnect/hive.env` + `private_keys/AuthKey_<id>.p8`; see `scripts/appstore/asc.py`).

## TestFlight

```sh
scripts/testflight.sh              # archive, upload, tag build-N, set "What to Test", add to the tester groups
scripts/testflight.sh --no-upload  # archive and export only (build/testflight/export)
```

Commit first: the build number is the commit count (`git rev-list --count HEAD`), and the script refuses a
dirty tree or a build number that's already tagged. The Release build is signed automatically with the
Apple account in Xcode. After the upload, `scripts/appstore/testflight_publish.py` waits for processing
(5–30 min), sets the notes (commits since the previous `build-*` tag) and adds the build to the groups:

- **Internal**: App Store Connect users, every build automatically, no review.
- **Friends**: external, public link. External builds need beta review: run
  `python3 scripts/appstore/testflight_publish.py N build/testflight/notes-N.txt --review` for the first
  build of each version (later builds of the same version usually go straight out).

`ITSAppUsesNonExemptEncryption` is `false` in `project.yml`, so no export-compliance question.

If the export fails with `errSecInternalComponent`, codesign couldn't use the distribution key without a
keychain prompt: run the script from Terminal and choose Always Allow. If the upload worked but adding the
build to groups failed, rerun `python3 scripts/appstore/testflight_publish.py N build/testflight/notes-N.txt`.

## Listing

All copy lives in `scripts/appstore/metadata.py`, in the 20 app languages (es is used for Spain and
Mexico): subtitle, promotional text, keywords, description, tip names, review notes, URLs, copyright.

```sh
python3 scripts/appstore/listing.py           # dry run: shows what differs from App Store Connect
python3 scripts/appstore/listing.py --apply   # writes it (idempotent; submits nothing)
```

It also sets categories (Games › Puzzle, Card), price (free, every territory), age-rating answers,
App Review contact (copied from another app in the account) and notes, beta app info, the tester groups,
and the tips (below).

URLs (served from `site/`, deployed by Netlify on push): https://hadron64.com/ (marketing),
https://hadron64.com/support/ (support), https://hadron64.com/privacy/ (privacy policy).

## Tips

Every mode is free with no limits. The only purchases are three consumable tips on the Support sheet
(Home → Support the Game), like Phone Licker's: `com.hoqqanen.hadron64.tip1|tip3|tip5`, $1 / $3 / $5,
"A Small Set", "A Big Set", "A Full Deck". `listing.py --apply` creates them with names in every language,
the US price, every territory, and the review screenshot `build/appstore/tip-review-screenshot.png`. To retake
it (simulator runs don't load the StoreKit file, so `-debugPrice` fills in the buttons):

```sh
xcrun simctl launch <simulator> com.hoqqanen.hadron64 -hasSeenTutorial YES -debugScreen support -debugPrice 1
xcrun simctl io <simulator> screenshot build/appstore/tip-review-screenshot.png
```

`StoreKit/Hadron64.storekit` mirrors the tips for local testing (wired into the scheme's Run action).
The old non-consumable `com.hoqqanen.hadron64.supporter` still exists in App Store Connect but was never
submitted: leave it off every submission (or delete it on the website).

## Screenshots

```sh
scripts/screenshots/capture.sh "iPhone 17 Pro Max" iphone        # 1320×2868 (6.9")
scripts/screenshots/capture.sh "iPad Pro 13-inch (M5)" ipad      # 2064×2752 (13")
scripts/screenshots/capture.sh <simulator UDID> iphone de ja     # a UDID when several runtimes share a name
python3 scripts/appstore/upload_media.py --apply                 # every language, both devices
```

Output: `build/screenshots/<iphone|ipad>/<language>/1-play.png … 9-home.png`, captioned in that language
(`scripts/screenshots/captions.json`). The first three appear in search results: gameplay, multiplayer,
Time Trial. The uploader replaces a set only when its files changed.

## Header and search results images

Product page creative assets (https://developer.apple.com/app-store/asset-best-practices/): the Header
(21:9, 3840×1646, key art inside 1646×661 at x 1097, y 493) and Search Results (3:2, 3840×2560, key art inside
2168×1030 at x 836, y 765), PNG without alpha. Ours: the home screen's three fanned cards (a set) beside the
first screenshot's caption ("One rule." and its line), localized, mirrored for Arabic.

```sh
swift scripts/appstore/make_teasers.swift build/appstore/teasers     # every language (or list some)
python3 scripts/appstore/upload_teasers.py --apply                    # asset library → each localization
```

## App preview (optional, not uploaded)

`scripts/screenshots/record_preview.sh` → `build/appstore/app-preview-iphone-6.9.mp4` (886×1920, 30fps).
The current recording predates the table redesign and uses the retired `simple3` mode: re-record it
(e.g. with `simple4`) before uploading it on the website.

## Only on the website

- **App Privacy**: Data Not Collected.

- On first submission, attach the three tips to version 1.0.
