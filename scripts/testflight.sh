#!/bin/sh
# Archive Hadron 64 and upload it to App Store Connect for TestFlight.
#
#   scripts/testflight.sh              archive, upload, tag build-N, then publish it (notes + groups)
#   scripts/testflight.sh --no-upload  archive and export locally only (build/testflight/)
#
# Signs automatically. Authenticates with the App Store Connect API key in ~/.appstoreconnect (see
# scripts/appstore/asc.py) when there is one, otherwise with the Apple account in Xcode > Settings > Accounts.
# The build number is the commit count on this branch, so a newer commit always uploads higher,
# as App Store Connect requires: commit before uploading again. The working tree must be clean,
# so the build is exactly the tagged commit.
set -e
cd "$(dirname "$0")/.."
UPLOAD=1
case "$1" in
  --no-upload) UPLOAD= ;;
  "") ;;
  *) echo "usage: scripts/testflight.sh [--no-upload]" >&2; exit 2 ;;
esac
if [ -n "$UPLOAD" ] && [ -n "$(git status --porcelain)" ]; then
  echo "commit first: the working tree has changes" >&2; exit 1
fi
BUILD=$(git rev-list --count HEAD)
if [ -n "$UPLOAD" ] && git rev-parse -q --verify "refs/tags/build-$BUILD" >/dev/null; then
  echo "build $BUILD is already uploaded (tag build-$BUILD): commit something new first" >&2; exit 1
fi
VERSION=$(sed -n 's/.*MARKETING_VERSION: "\(.*\)"/\1/p' project.yml)
OPTS=scripts/ExportOptions.plist
mkdir -p build/testflight
if [ -z "$UPLOAD" ]; then
  OPTS=build/testflight/ExportOptions-local.plist
  sed 's/<string>upload<\/string>/<string>export<\/string>/' scripts/ExportOptions.plist > "$OPTS"
fi
ARCHIVE=build/testflight/Hadron64.xcarchive
AUTH=
if [ -f "$HOME/.appstoreconnect/hive.env" ]; then
  KEY_ID=$(sed -n 's/^ASC_KEY_ID=//p' "$HOME/.appstoreconnect/hive.env" | tr -d '"')
  ISSUER=$(sed -n 's/^ASC_ISSUER_ID=//p' "$HOME/.appstoreconnect/hive.env" | tr -d '"')
  KEY="$HOME/.appstoreconnect/private_keys/AuthKey_$KEY_ID.p8"
  [ -f "$KEY" ] && AUTH="-authenticationKeyPath $KEY -authenticationKeyID $KEY_ID -authenticationKeyIssuerID $ISSUER"
fi

xcodegen generate --quiet
echo "== archiving Hadron 64 $VERSION (build $BUILD)"
rm -rf "$ARCHIVE"
xcodebuild -project Hadron64.xcodeproj -scheme Hadron64 -configuration Release \
  -destination 'generic/platform=iOS' -archivePath "$ARCHIVE" -derivedDataPath build/testflight/derived \
  -allowProvisioningUpdates $AUTH CURRENT_PROJECT_VERSION="$BUILD" archive -quiet
xcodebuild -exportArchive -archivePath "$ARCHIVE" -exportOptionsPlist "$OPTS" \
  -exportPath build/testflight/export -allowProvisioningUpdates $AUTH -quiet

if [ -z "$UPLOAD" ]; then
  echo "== exported to build/testflight/export"; exit 0
fi
git tag "build-$BUILD"
echo "== uploaded build $BUILD (tagged build-$BUILD). Processing takes 5-30 min."
# "What to Test": the commits since the previous upload.
PREV=$(git tag -l 'build-*' | sed 's/build-//' | sort -n | awk -v b="$BUILD" '$1 < b' | tail -1)
NOTES=build/testflight/notes-$BUILD.txt
if [ -n "$PREV" ]; then RANGE="build-$PREV..build-$BUILD"; else RANGE="-15 build-$BUILD"; fi
{ echo "Build $BUILD"; echo; git log --no-merges --format='- %s' $RANGE; } > "$NOTES"
/usr/bin/python3 -I scripts/appstore/testflight_publish.py "$BUILD" "$NOTES" ||
  echo "publish failed; retry with: python3 scripts/appstore/testflight_publish.py $BUILD $NOTES"
