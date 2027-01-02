#!/bin/bash
set -eu
umask 077
export LC_ALL=C
root="${1:-$HOME/Library/Application Support/vcmi}"
dest="$HOME/Downloads"
[ -d "$root" ] || { echo "Brak katalogu VCMI w Library/Application Support."; exit 1; }
work=$(mktemp -d "${TMPDIR:-/tmp}/ke07.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
cd "$root"
out="$dest/VCMI07_Mac_$(date +%Y%m%d_%H%M%S)_$$.zip"
for file in config/modSettings.json Config/modSettings.json; do
 if [ -f "$file" ]; then cp "$file" "$work/modSettings.json"; break; fi
done
[ -f "$work/modSettings.json" ] || echo 'Brak modSettings.json' > "$work/braki.txt"
collect(){
 local dir="$1" label="$2" f
 [ -d "$dir" ] || return 0
 (cd "$dir"
 find . -type f -iname mod.json -print0 | while IFS= read -r -d '' f; do
  mkdir -p "$work/$label/${f%/*}"
  cp "$f" "$work/$label/$f"
 done)
}
collect Mods user
if [ ! -d Mods ]; then collect mods user; fi
i=0
for app in /Applications/*[Vv][Cc][Mm][Ii]*.app "$HOME"/Applications/*[Vv][Cc][Mm][Ii]*.app; do
 [ -d "$app" ] || continue
 i=$((i+1))
 collect "$app/Contents/Resources/Mods" "app$i"
 /usr/libexec/PlistBuddy -c 'Print :CFBundleShortVersionString' "$app/Contents/Info.plist" > "$work/app$i.txt" || true
done
cd "$work"
find . -type f -iname mod.json | wc -l > liczba_modow.txt
/usr/bin/zip -qr "$out" .
/usr/bin/unzip -tqq "$out"
echo "Gotowe: $out"
