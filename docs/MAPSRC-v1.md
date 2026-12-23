# mapsrc v1 — engine-independent map source

Status: **v1** (format version `mapsrc_version: 1`). Tooling:
[`ut4-hub/ut4-map-converter`](https://github.com/ut4-hub/ut4-map-converter) `mapsrc.py`
(export / restore / verify) and `build_from_mapsrc.sh`.

## Why

A UE `.umap`/`.uasset` is tied to one engine version and cannot be diffed, reviewed or
re-targeted. The only surviving copy of most UT4 community maps is a cooked UE4.15 pak.
`mapsrc` is the **canonical source** recovered from that pak: plain JSON + neutral asset
files that describe *what the map is*, independent of any engine. The UE 5.8 `.umap` is a
**build product** regenerated from it (`build_from_mapsrc`), and so will be the 5.9 / 6.0
ones.

Design rules:

1. **Lossless for level data.** Everything the cooked map package holds about the level
   (every export, every tagged property) is representable; `mapsrc.py verify` proves the
   round trip `dump → mapsrc → dump` is object-for-object identical (with `order.json.gz` the
   regenerated list equals the dump except for the dropped cooked collision). Nothing is
   interpreted or "fixed" at export time — fixes belong to the build, which can improve
   without re-exporting.
2. **No engine identifiers that change between versions.** Objects are addressed by a
   stable id (their name path), never by export index, GUID or memory layout.
3. **Small text in git, heavy bytes in a content-addressed bundle.**
4. **Derived data is labelled as derived.** Built BSP, the original nav graph and the
   `index.json` views are conveniences/oracles, not inputs that must be trusted.

## Layout

```
<Gametype>/<MapName>/
  mapsrc/                         ← git (text)
    map.json                      header + level actors + level objects
    index.json                    derived views (lights, volumes, pickups, Blitz links, counts)
    materials/<Name>.json         material / material-instance parameters + texture refs
    landscape.json                landscape components → heightmap files
    assets.json                   every asset file: kind, original /Game path, sha256, size, where
    external.json                 base-game packages the map references but does not ship
    provenance.json               source pak, hashes, tool commits, audit verdicts
    original.pak.sha256           sha256 + file name of the cooked pak this came from
    bundle.json                   bundle file name, sha256, size, OCI reference + digest
```

The **bundle** is a deterministic `tar.gz` (sorted entries, zero mtime/uid) published as
a public OCI artifact. All bundles are **tags of one package**,
`ghcr.io/ut4-hub/mapsrc:<tag>`, where `<tag>` = the map name lower-cased with every run
of characters outside `[a-z0-9._-]` replaced by `-`, plus `-v<mapsrc_version>`
(e.g. `ghcr.io/ut4-hub/mapsrc:fr-8-ball-v02-v1`; media type
`application/vnd.ut4.mapsrc.bundle.v1.tar+gzip`). One package rather than one per map
because a new organisation package is private until flipped by hand. `bundle.json`
records the bundle's sha256 and, once published, `oci.ref`, `oci.digest` and
`oci.published: true` (`mapsrc.py record published.tsv <repo>` fills these and refuses a
bundle whose sha256 differs from the exported one):

```
level/bsp.json.gz       built BSP model + model components (source brushes do not survive a cook)
level/nav.json.gz       the original path-node / reach-spec graph (QA oracle only)
level/order.json.gz     object ids in their original order (reproducibility hint: lets a build from
                        mapsrc feed the import legs the exact list a build from the pak would)
meshes/<Name>.json      geometry v2 (below)
textures/<Name>.png     + <Name>.png.meta.json (sRGB flag, compression class, size)
heightmaps/*.png        16-bit grayscale landscape heights
other/<pkg>.json        full property dump of every other package (Blueprint classes,
                        particle systems, sound cues, curves …) — raw material, not yet built
```

## `map.json`

```jsonc
{
  "mapsrc_version": 1,
  "name": "FR-Example", "gametype": "FlagRun",
  "title": "…", "author": "…", "source_url": "https://utcc…",   // credit: the map is its author's work
  "origin": "cooked-pak" | "uncooked-source",
  "engine_origin": "UE4.15 (Unreal Tournament 2017)",
  "units": "cm, left-handed Z-up, degrees",
  "package": "UnrealTournament/Content/Maps/FR-Example",          // original package path
  "actors":        [ <object>, … ],   // children of the persistent level, one per line
  "level_objects": [ <object>, … ]    // package-level objects: World/Level, level summary, level script class …
}
```

### Object

```jsonc
{
  "id":    "BP_TeamDoor_2.DoorMesh",      // stable id: names from the level down ("~Name" = package-level; "#n" disambiguates)
  "name":  "DoorMesh",
  "class": "/Game/RestrictedAssets/Blueprints/Doors/BP_TeamDoor.BP_TeamDoor_C",   // TRUE class path from the export table
  "type":  "…",          // only when the dumper's type name differs from the class leaf
  "flags": 8,            // EObjectFlags, omitted when 0
  "props": { … },        // the object's tagged properties = its delta against the class default
  "data":  { … },        // natively-serialised payload (e.g. a brush Model's Points/Nodes, BodySetup guid)
  "sub":   [ <object>, … ]   // owned sub-objects: components, brush model, body setup, …
}
```

An **actor's transform** is its root component's `RelativeLocation` / `RelativeRotation`
(Pitch/Yaw/Roll, degrees) / `RelativeScale3D`; the root is `props.RootComponent`. A root
whose `AttachParent` points into another actor is parent-relative.

**Brush volumes** (BlockingVolume, UTGameVolume, water/pain/kill, post-process,
lightmass-importance …) carry their shape as convex hulls:
`sub[BrushComponent].sub[BodySetup].props.AggGeom.ConvexElems[].VertexData` (brush-local
points). These are authoritative; the brush `Model` in `data` is kept but has no polygons.

### Values

| JSON | meaning |
|---|---|
| number / bool / string | scalar. Enums are `"EEnum::Value"`; user enums `"E_Foo::NewEnumerator1"` |
| `{"X","Y","Z"}`, `{"Pitch","Yaw","Roll"}`, `{"R","G","B","A"}` … | structs, member names as in UE |
| `{"Namespace","Key","SourceString",…}` | localised text |
| `{"$ref": "<id>"}` | reference to another object of this map |
| `{"$asset": "/Game/Path/Pkg.Object", "$class": "StaticMesh"}` | reference to an asset (shipped in the bundle if listed in `assets.json`, otherwise base-game — see `external.json`) |
| array | array property |

`$`-prefixed helper keys (`$name`, `$path`, `$class`, `$outer`, `$root`) exist only so the
original dump can be regenerated byte-for-byte equal; a consumer may ignore them.

Dropped at export (cook-platform byproducts, never source): `CookedFormatData` (PhysX
cooked collision). Everything else is kept, including properties that a given build may
choose to ignore (light GUIDs, streaming data).

## Meshes — geometry v2 (`meshes/<Name>.json`)

glTF was considered and rejected for v1: UT maps rely on a second UV channel for
lightmaps, vertex colours for material blending and UE convex collision, and a plain JSON
that names those explicitly is more faithful and trivially convertible to glTF later.

```jsonc
{ "format": 2, "name": "SM_Foo", "target": "/Game/…/SM_Foo",
  "positions": [[x,y,z],…], "indices": [i,…],            // LOD0 triangle list
  "normals": [[x,y,z],…], "tangents": [[x,y,z],…],
  "uvs": [[u,v],…],                                      // channel 0 (kept for v1 readers)
  "uvChannels": [ [[u,v],…], [[u,v],…] ],                // ALL channels
  "colors": [[r,g,b,a],…] | null,
  "sections": [{"materialIndex","firstIndex","numTriangles"}], "materials": ["/Game/…"],
  "lightMapCoordinateIndex": 1, "lightMapResolution": 64,
  "collision": { "AggGeom": {"ConvexElems":[…],"BoxElems":[…],…}, "CollisionTraceFlag": … } | null,
  "numLods": 3 }
```

## What is and is not in mapsrc

| in the cooked pak → in mapsrc | not in a cooked pak → rebuilt by the build |
|---|---|
| every actor, class, transform, property, reference | BSP **source brushes** (only the built surfaces: `level/bsp.json.gz`) |
| volume shapes (convex hulls), mesh collision | **lightmaps** (rebaked with Lightmass from the restored lights) |
| mesh geometry, all UV sets, colours | **navmesh** (rebuilt; original node graph kept as an oracle) |
| textures (decoded), landscape heights | material **graphs** (only parameters + compiled shaders exist) |
| material / instance parameters | Blueprint **graphs** (component trees + defaults are in `other/`) |

## Repository size

Text stays in plain git (no LFS). The 124 FlagRun maps are ~700 MB of JSON in the
work tree and **50 MiB packed**. `map.json` is deterministic (sorted keys, one object
per line) so a re-export produces a small diff. A single level object over 400 kB
(landscape proxies, foliage) already goes to the bundle (`level/bsp.json.gz`); if
checkout size becomes a problem at the scale of the full catalog, per-actor bulk can
move to the bundle the same way without changing the object model.

## Versioning

`mapsrc_version` is an integer in every file. A re-export at higher fidelity replaces the
map's `mapsrc/` and bundle under the same version if the schema is unchanged; a schema
change bumps the version and the tag suffix (`-v2`). `provenance.json` records the tool
commits, so two exports are always distinguishable. Consumers must reject a
`mapsrc_version` they do not know.

## Provenance

`provenance.json`: `map`, `title`, `author`, `source_url`, `origin`,
`source_pak{name,sha256,md5}`, `tools{converter,converter_commit,dumper}`, `counts`,
`audit{self_audit, oracle_score, roundtrip_lossless}`, `exported_utc`.
`origin: "uncooked-source"` marks a map exported from real source rather than
reconstructed; `audit.oracle_score` is filled only where a ground-truth source exists.

## Tools

```
# pak → raw extraction (no editor)                      → extract/<Map>/
extract_batch.sh [-j N] [paks…]
# extraction → mapsrc + bundle                           → <out>/<Map>/{mapsrc,bundle,*.tar.gz}
mapsrc.py export extract/<Map> <out> --gametype FlagRun --author A --utcc URL
mapsrc.py verify extract/<Map>/actors.json <out>/<Map> <out>/<Map>/<Map>.mapsrc-bundle.tar.gz --record
# mapsrc → cooked, lit, per-platform pak for one engine tree
build_from_mapsrc.sh <out>/<Map> --engine /path/to/UE --platform Linux
```

JSON Schemas: [`schema/mapsrc-map.schema.json`](schema/mapsrc-map.schema.json),
[`schema/mapsrc-provenance.schema.json`](schema/mapsrc-provenance.schema.json).
