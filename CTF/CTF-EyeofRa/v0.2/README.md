# CTF-EyeofRa — v0.2 (community fix)

**Author of this fix:** draankyman / KROGTOMARKA
**Base:** UT4 `CTF-EyeofRa`, ported to UE5.8
**Package name (unchanged):** `CTF-EyeofRa58`

## What changed in v0.2
- Added **lineup zones** (the pre-match / intermission camera framing that the WIP
  UE5.8 port was missing). See ut4-install issue #34.
- Includes `eyeofra_shot.uasset` — the map's menu/loading preview thumbnail.

## Notes
- Files kept **byte-identical** to the author's originals (`CTF-EyeofRa58.umap` +
  `CTF-EyeofRa58_BuiltData.uasset`). Do **not** rename the files on disk — see the
  FR-Fort note; rename in the editor if a distinct ship name is wanted.
- Author's own note: *"on eyeofra i added lineupzones ... blueprint error does show
  now, on ut4 4.15 its not crashing ... need more testing ctf-eyeofra. ready to
  convert."* → **still flagged for a verify-load pass** before cooking (a blueprint
  error is present; confirm it doesn't crash the 5.8 editor/runtime).

## ⚠️ Built-data lives at `/Game/58` (cook gotcha)
Same as FR-Fort v0.2: the map references `/Game/58/CTF-EyeofRa58_BuiltData` (and the
preview `/Game/58/eyeofra_shot`) internally. Place `CTF-EyeofRa58_BuiltData.uasset` +
`eyeofra_shot.uasset` at `Content/58/` when cooking, or the map ships unlit / previewless.

## Ship status
Preserved as source here + cooked into a Mac test pak (`CTF-EyeofRa58-MacNoEditor.pak`).
**Verify-load still required** (author flagged a blueprint error + "needs more testing")
before folding into the official shipped cook.
