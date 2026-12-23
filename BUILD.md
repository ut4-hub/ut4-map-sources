# Building the map sources into cooked paks

`build-maps.sh` turns the `.umap` sources in this repo into per-map cooked paks
(`<Package>-<Plat>NoEditor.pak`) that the client mounts from its `Content/Paks` dir
and lists under **Custom** (the client's `ScanMountedMapPaths`, ut4-install #32/#35,
scans `/Game/RestrictedAssets/Maps/`).

## Quick start (Mac)

```bash
./build-maps.sh mac                 # every map in the repo
./build-maps.sh mac FR-Fort5        # a single package
```

Output paks land in `~/mac-mappaks/`. Drop them into a client's
`UnrealTournament.app/Contents/UE/UnrealTournament/Content/Paks/` and re-sign the app.

Requires a local UE5.8 UT editor tree (`UE=/path` to override the default
`/Volumes/UE58/UnrealEngine`) and its `UnrealTournamentEditor-Cmd` + `UnrealPak`.

## Package naming = "add alongside"

Community ports keep their as-authored package names (`FR-Fort5`, `CTF-EyeofRa58`),
so they cook to distinctly-named paks that sit **alongside** the stock maps
(`FR-Fort`, `CTF-EyeofRa`) with no collision. The version lives in the repo folder
(`v0.2`), not the package name — because renaming a `.umap` on disk breaks its
built-data link (a proper rename is an in-editor operation).

## BUILT-DATA MOUNT — the one real gotcha

A `.umap` stores an **absolute** package path to its `_BuiltData`. Community ports
saved from a `58/` folder reference `/Game/58/<Pkg>_BuiltData`, **not** a sibling. If
the built data isn't at that exact path the cooker drops it and the map ships with **no
baked lighting** (`dependency on /Game/58/..._BuiltData which does not exist`).

To tell the builder where a map's built data must mount, drop a one-line file
`builtdata.mount` next to the umap in its version folder containing the `/Game`
subpath. Both current maps ship one:

```
FlagRun/FR-Fort/v0.2/builtdata.mount     -> 58
CTF/CTF-EyeofRa/v0.2/builtdata.mount     -> 58
```

`build-maps.sh` reads it, stages the umap into the scanned map path but the built data
(and preview `.uasset`s) under `/Game/<mount>`, and paks both. Maps with no
`builtdata.mount` (i.e. resaved so built data is a normal sibling) need no hint.

## Linux / Windows

`build-maps.sh linux|win` stages + paks locally but does not run the cook — cook on the
platform's editor host (**picknode-02** with the `ue58-cook` / `ut4-mapport-editor` images
for Linux; the `ue5-win-build` VM on **old-router** for Windows; see [docker/README.md](docker/README.md)) with the same `-Map=` list and `/Game/<mount>` layout, then re-run the script
there to pak the cooked output.
