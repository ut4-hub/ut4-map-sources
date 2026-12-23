#!/usr/bin/env bash
#
# build-maps.sh — cook + pak the map sources in this repo for a target platform.
#
# Repo layout:  <Mode>/<MapName>/<version>/<Package>.umap (+ _BuiltData, extras)
#   e.g.  FlagRun/FR-Fort/v0.2/FR-Fort5.umap
#         CTF/CTF-EyeofRa/v0.2/CTF-EyeofRa58.umap
#
# For each selected map (highest version folder) this script:
#   1) stages the umap into the editor content tree under a SCANNED map path
#      (/Game/RestrictedAssets/Maps/Community/) so the client lists it,
#   2) stages the _BuiltData (+ extras) at the /Game path the umap actually
#      references — see BUILT-DATA MOUNT below,
#   3) cooks the package for the target platform,
#   4) paks the cooked output into <Package>-<Plat>NoEditor.pak.
#
# BUILT-DATA MOUNT
#   A .umap references its MapBuildData by an ABSOLUTE package path baked in at save
#   time. Community ports (e.g. KROGTOMARKA's) were saved from a `58/` folder, so their
#   umap references /Game/58/<Pkg>_BuiltData — NOT a sibling. If the built data isn't at
#   that exact path the cooker drops it and the map ships UNLIT.
#   To handle this per-map, drop a one-line file named `builtdata.mount` next to the umap
#   in its version folder containing the /Game subpath (e.g. `58`). Default (no file) =
#   built data staged beside the umap. A future in-editor resave removes the need for it.
#
# Usage:
#   ./build-maps.sh mac                 # cook+pak every map for Mac
#   ./build-maps.sh mac FR-Fort5        # just one package
#   ./build-maps.sh linux               # (cook runs on picknode-02 — see BUILD.md / docker/README.md)
#
set -euo pipefail

PLAT="${1:-mac}"; ONLY="${2:-}"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
UE="${UE:-/Volumes/UE58/UnrealEngine}"; PROJ="$UE/UnrealTournament"
CONTENT="$PROJ/Content"
SCAN_DIR="RestrictedAssets/Maps/Community"          # scanned by the client (#32/#35)
OUT="${OUT:-$HOME/mac-mappaks}"; VER="${VER:-55116800}"

case "$PLAT" in
  mac)   CP=Mac;     SUF=MacNoEditor;   UPAK="$UE/Engine/Binaries/Mac/UnrealPak";   EDCMD="$PROJ/Binaries/Mac/UnrealTournamentEditor-Cmd" ;;
  linux) CP=Linux;   SUF=LinuxNoEditor; UPAK="$UE/Engine/Binaries/Linux/UnrealPak"; EDCMD="" ;;
  win|win64) CP=Windows; SUF=WindowsNoEditor; UPAK="$UE/Engine/Binaries/Win64/UnrealPak.exe"; EDCMD="" ;;
  *) echo "unknown platform '$PLAT'"; exit 2 ;;
esac
COOKROOT="$PROJ/Saved/Cooked/$CP/UnrealTournament"; COOK="$COOKROOT/Content"
log(){ echo "[build-maps] $*"; }

# materialise LFS content
git -C "$REPO_ROOT" lfs pull >/dev/null 2>&1 || log "WARN: lfs pull failed"

# discover: highest version folder per <Mode>/<MapName>; emit "<Package>\t<versionDir>"
discover(){
  find "$REPO_ROOT" -type f -name '*.umap' ! -name '*_BuiltData*' 2>/dev/null | while read -r umap; do
    pkg="$(basename "$umap" .umap)"; mapdir="$(dirname "$(dirname "$umap")")"
    best="$(find "$mapdir" -maxdepth 2 -name "$pkg.umap" 2>/dev/null | sed 's#/[^/]*$##' | sort -V | tail -1)"
    printf '%s\t%s\n' "$pkg" "$best"
  done | sort -u
}
mapfile -t ENTRIES < <(discover)
[ "${#ENTRIES[@]}" -gt 0 ] || { log "no .umap sources found"; exit 1; }

# stage
PKGS=(); declare -A MOUNT
for e in "${ENTRIES[@]}"; do
  pkg="${e%%$'\t'*}"; vdir="${e##*$'\t'}"
  [ -n "$ONLY" ] && [ "$pkg" != "$ONLY" ] && continue
  mount="$SCAN_DIR"                                    # default: built data beside umap
  [ -f "$vdir/builtdata.mount" ] && mount="$(tr -d ' \n\r' < "$vdir/builtdata.mount")"
  MOUNT[$pkg]="$mount"
  mkdir -p "$CONTENT/$SCAN_DIR" "$CONTENT/$mount"
  cp -f "$vdir/$pkg.umap" "$CONTENT/$SCAN_DIR/"                                   # umap -> scanned path
  [ -f "$vdir/${pkg}_BuiltData.uasset" ] && cp -f "$vdir/${pkg}_BuiltData.uasset" "$CONTENT/$mount/"
  # extras (preview shots etc.) -> built-data mount
  find "$vdir" -maxdepth 1 -type f -name '*.uasset' ! -name "${pkg}_BuiltData.uasset" \
       -exec cp -f {} "$CONTENT/$mount/" \; 2>/dev/null || true
  PKGS+=("$pkg"); log "staged $pkg  (umap->/Game/$SCAN_DIR  builtdata->/Game/$mount)"
done
[ "${#PKGS[@]}" -gt 0 ] || { log "filter '$ONLY' matched nothing"; exit 1; }

# cook (mac local; linux/win run the same -Map list on their cook host)
if [ "$PLAT" = "mac" ]; then
  [ -x "$EDCMD" ] || { log "missing editor cmd $EDCMD"; exit 1; }
  ML="$(IFS=+; echo "${PKGS[*]}")"; log "cooking [$ML] for $CP ..."
  ( cd "$HOME"; "$EDCMD" "$PROJ/UnrealTournament.uproject" -run=Cook -Map="$ML" \
      -TargetPlatform="$CP" -unversioned -IgnoreCookErrors -unattended -stdout -NoLogTimes ) \
    > "$HOME/build-maps-cook.log" 2>&1 || log "cook rc=$? (non-fatal; see build-maps-cook.log)"
else
  log "Cook '$PLAT' on its host, then re-run this script there to pak:"
  log "  -Map=$(IFS=+; echo "${PKGS[*]}") -TargetPlatform=$CP  (stage the same /Game/<mount> layout first)"
  [ -d "$COOK" ] || exit 0
fi

# pak: umap from /Game/SCAN_DIR + built data & extras from /Game/<mount>
mkdir -p "$OUT"; built=0; fail=0
add(){ [ -f "$1" ] && printf '"%s" "%s"\n' "$1" "../../../UnrealTournament/${1#$COOKROOT/}" >> "$RSP"; }
for pkg in "${PKGS[@]}"; do
  mount="${MOUNT[$pkg]:-$SCAN_DIR}"; RSP="$OUT/$pkg-$PLAT.rsp"; : > "$RSP"
  echo "$VER" > "$OUT/$pkg-version.txt"
  add "$COOK/$SCAN_DIR/$pkg.umap"; add "$COOK/$SCAN_DIR/$pkg.uexp"
  for x in _BuiltData.uasset _BuiltData.ubulk _BuiltData.uexp; do add "$COOK/$mount/$pkg$x"; done
  # cooked extras living in the mount dir (preview shots) — grab any non-map assets for this map's mount
  while IFS= read -r extra; do add "$extra"; done < <(find "$COOK/$mount" -maxdepth 1 -type f \
       ! -name "${pkg}_BuiltData.*" ! -name '*.umap' 2>/dev/null | grep -vE "$SCAN_DIR" || true)
  printf '"%s" "%s"\n' "$OUT/$pkg-version.txt" "../../../UnrealTournament/$pkg-version.txt" >> "$RSP"
  rm -f "$OUT/$pkg-$SUF.pak"
  "$UPAK" "$OUT/$pkg-$SUF.pak" -Create="$RSP" -compress > "$OUT/$pkg-$PLAT-pak.log" 2>&1 || true
  if [ -f "$OUT/$pkg-$SUF.pak" ]; then
    sz=$(( $(stat -f %z "$OUT/$pkg-$SUF.pak" 2>/dev/null || stat -c %s "$OUT/$pkg-$SUF.pak")/1048576 ))
    log "OK   $pkg-$SUF.pak (${sz}MB)"; built=$((built+1))
  else log "FAIL $pkg (see $pkg-$PLAT-pak.log)"; fail=$((fail+1)); fi
done
log "done: built=$built fail=$fail -> $OUT"
