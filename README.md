# ut4-map-sources

Preserved **source** for UT4 community maps, recovered from cooked `.pak` files whose original
uncooked assets were lost (UT4 was delisted; Epic's CDN pulled the content; most community sources
were never published). This archive is the **canonical, engine-independent source of truth** — the
input for re-cooking these maps to UE 5.8 and any future engine.

## Why this exists

UT4's uncooked `.uasset`/`.umap` sources are gone; only cooked `-WindowsNoEditor.pak` files survive
(e.g. on UTCC / utcustomcontent.com). Cooked content can't be fed back to a cooker and its 4.15
shaders aren't SM5-valid for UE5.8 (broken materials). LiandriMapForge (a UE4.15 editor bridge)
recovers editable source from the cooked pak — geometry (BSP→T3D), meshes (→OBJ), materials, textures
— which we then re-cook natively for 5.8. Recovering it once and **storing it here** means it is
never lost again.

## Layout

One folder per map, grouped by gametype:

```
FlagRun/<MapName>/          Deathmatch/<MapName>/          CTF/<MapName>/          Duel/<MapName>/
  Content/…                 recovered editable source (.umap + meshes/materials/textures)
  provenance.json           LiandriMapForge manifest: source pak + MD5, reconstructed-vs-found
                            assets, material substitutions, actor/mesh counts
  original.pak.sha256       ties the recovered source back to the exact UTCC cooked pak
```

Binary assets (`.umap`, `.uasset`, meshes, textures) are tracked with **Git LFS** (see `.gitattributes`).

## Rules

- **Only maps that recover *and* re-cook correctly get committed** — the archive stays clean/verified.
- Every map carries `provenance.json` + `original.pak.sha256` so its lineage is auditable.
- `_tools/` holds the batch recovery driver + re-cook scripts.
