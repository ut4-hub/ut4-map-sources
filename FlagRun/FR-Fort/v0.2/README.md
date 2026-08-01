# FR-Fort — v0.2 (community fix)

**Author of this fix:** draankyman / KROGTOMARKA
**Base:** UT4 `FR-Fort` (FlagRun), ported to UE5.8
**Package name (unchanged):** `FR-Fort5`

## What changed in v0.2
- Added the missing **stone/coal blocks** near the Fort door/bridge — the editor
  source map didn't have them (they were part of a community edit people had been
  running for a while, not in the original cook). See ut4-install issue #34.

## Notes
- Files kept **byte-identical** to the author's originals (`FR-Fort5.umap` +
  `FR-Fort5_BuiltData.uasset`) — the package is still named `FR-Fort5`. Do **not**
  rename the files on disk: the `.umap` references its `_BuiltData` by name, so a
  disk rename breaks baked lighting. Any rename to a distinct ship name (e.g.
  `FR-Fort-v0.2`) must be done **in the editor** (right-click → Rename) so the
  BuiltData reference and display title are fixed up together.
- Author's own note: *"i added some stones on fort because editor map didnt have
  it ... i played both maps. everything seems to be okay."*

## ⚠️ Built-data lives at `/Game/58` (cook gotcha)
This map's internal MapBuildData reference is hardcoded to `/Game/58/FR-Fort5_BuiltData`
(the author saved it from a `58/` content folder). When cooking you MUST place
`FR-Fort5_BuiltData.uasset` at `Content/58/`, NOT beside the umap — otherwise the cooker
reports *"dependency on /Game/58/FR-Fort5_BuiltData which does not exist"* and ships the
map **with no baked lighting**. The umap itself can sit in a scanned map path
(`RestrictedAssets/Maps/Community/`) so it appears in the menu. A future in-editor resave
would relocate the built data to a normal sibling and remove this gotcha.

## Ship status
Preserved as source here + cooked into a Mac test pak (`FR-Fort5-MacNoEditor.pak`,
umap from Community/ + built data from /Game/58). Not yet in the official shipped cook —
pending an editor verify-load + optional rename pass.
