# ut4-map-sources

> **Browse the catalog, previews and request conversions: https://ut4-hub.github.io/ut4-map-sources/**

Preserved **source** for UT4 community maps, recovered from cooked `.pak` files whose original
uncooked assets were lost (UT4 was delisted; Epic's CDN pulled the content; most community sources
were never published). This archive is the **canonical, engine-independent source of truth** — the
input for re-cooking these maps to Unreal Engine 5.9 (the port in progress; the currently released clients are still UE 5.8) and any future engine.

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

---

# Map catalog & port backlog (UE 5.9 port; current clients UE 5.8)

_Authoritative tracker of **every known UT4 map** and its port status ("ported" = in the currently released UE 5.8 clients; maps will be re-cooked for UE 5.9). Last updated **2026-08-05**._

Legend: ✅ ported to UE 5.8 (cooked into the shipped clients or a released map pak) · 📦 source secured in this repo, awaiting the batch 5.8 bake · ⬜ to-do

| Bucket | ✅ Done | 📦 In repo | ⬜ To-do | Total |
|---|---:|---:|---:|---:|
| Epic (retail + editor tree) | 46 | 4 | 7 | 57 |
| Community — this repo | 2 | 0 | 0 | 2 |
| Community — stevelois.com (not also on UTCC) | 0 | 0 | 27 | 27 |
| Community — UTCC (utcustomcontent.com) | 0 | 0 | 1290 | 1290 |
| **Total** | **48** | **4** | **1324** | **1376** |

Source-availability classes (drives how a port is done):

- **uncooked-source** — editable `.umap` exists in our UT editor content tree → open in the 5.8 editor, fix up, cook. Cheap.
- **cooked-4.15-only** — only a cooked 4.15 pak survives → recover source via the LiandriMapForge 4.15-editor bridge (see top of this README), commit the recovered source here, then re-cook for 5.8. Expensive; this is what this repo exists for.

## Epic maps

Enumerated from the retail `UnrealTournament-MacNoEditor.pak` (4.15) plus the UT editor content tree. All maps below except the *EpicInternal* group have **uncooked source** in the editor tree.

### Shipped in the current UE 5.8 clients — done

| Map | Gametype | Group | Status |
|---|---|---|---|
| CTF-Face | CTF | Release | ✅ |
| CTF-TitanPass | CTF | Release | ✅ |
| DM-BioTower | DM | Release | ✅ |
| DM-Chill | DM | Release | ✅ |
| DM-Outpost23 | DM | Release | ✅ |
| DM-Underland | DM | Release | ✅ |
| CTF-Bigrock | CTF | WIP | ✅ |
| CTF-Dam | CTF | WIP | ✅ |
| CTF-Plaza | CTF | WIP | ✅ |
| CTF-Quick | CTF | WIP | ✅ |
| CTF-Volcano | CTF | WIP | ✅ |
| DM-Cannon | DM | WIP | ✅ |
| DM-Deadfall | DM | WIP | ✅ |
| DM-DeckTest | DM | WIP | ✅ |
| DM-Focus | DM | WIP | ✅ |
| DM-Sand | DM | WIP | ✅ |
| DM-Solo | DM | WIP | ✅ |
| DM-Spacer | DM | WIP | ✅ |
| DM-Temple | DM | WIP | ✅ |
| FR-Blackstone | FR | WIP | ✅ |
| FR-Fort | FR | WIP | ✅ |
| FR-Heist | FR | WIP | ✅ |
| FR-HighRoad | FR | WIP | ✅ |
| FR-Loh | FR | WIP | ✅ |
| FR-MeltDown | FR | WIP | ✅ |
| CTF-Artifact | CTF | OnHold | ✅ |
| CTF-CrashSite | CTF | OnHold | ✅ |
| CTF-EyeofRa | CTF | OnHold | ✅ |
| CTF-Lance | CTF | OnHold | ✅ |
| CTF-LostTomb | CTF | OnHold | ✅ |
| CTF-Mine | CTF | OnHold | ✅ |
| DM-Column | DM | OnHold | ✅ |
| DM-Disco | DM | OnHold | ✅ |
| DM-DiscoTeam | DM | OnHold | ✅ |
| DM-Kapow | DM | OnHold | ✅ |
| DM-Overlord | DM | OnHold | ✅ |
| DM-Pyre | DM | OnHold | ✅ |
| DM-RGB | DM | OnHold | ✅ |
| DM-SidCastle | DM | OnHold | ✅ |
| DM-Vortex | DM | OnHold | ✅ |
| DM-Zebulon | DM | OnHold | ✅ |
| TUT-BasicTraining | TUT | Tutorial | ✅ |
| TUT-Menu | TUT | Tutorial | ✅ |
| TUT-MovementTraining | TUT | Tutorial | ✅ |
| TUT-PickupTraining | TUT | Tutorial | ✅ |
| TUT-WeaponTraining | TUT | Tutorial | ✅ |

### Uncooked source in the editor tree — source archived here, awaiting batch 5.8 bake

Source (`.umap` + `_BuiltData` + level shot, with `provenance.json`) is committed in this repo under
`Deathmatch/<Map>/epic-editor-4.15/` and `CTF/<Map>/epic-editor-4.15/`. They flip to ✅ when the
batch UE 5.8 bake cooks them into a shipped client.

| Map | Gametype | Group | Source | Status |
|---|---|---|---|---|
| CTF-Wang_2 | CTF | OnHold | uncooked-source | 📦 — no `_BuiltData` (lighting never baked) + one dangling `EpicInternal/Lea` texture ref; see its `provenance.json` |
| DM-ASDF | DM | WIP | uncooked-source | 📦 |
| DM-MorbiasTest | DM | OnHold | uncooked-source | 📦 |
| DM-NickTest1 | DM | WIP | uncooked-source | 📦 |

### Retail-only EpicInternal maps — cooked-4.15-only, need the bridge

These shipped in the retail pak under `EpicInternal/` but have **no uncooked source** in the editor tree (and Epic's CDN content is gone). Same recovery path as community maps.

| Map | Gametype | Source | Status |
|---|---|---|---|
| CTF-Pistola | CTF | cooked-4.15-only (retail pak) | ⬜ |
| CTF-Polaris | CTF | cooked-4.15-only (retail pak) | ⬜ |
| DM-Backspace | DM | cooked-4.15-only (retail pak) | ⬜ |
| DM-Batrankus | DM | cooked-4.15-only (retail pak) | ⬜ |
| DM-Lea | DM | cooked-4.15-only (retail pak) | ⬜ |
| DM-Salt | DM | cooked-4.15-only (retail pak) | ⬜ |
| DM-Unsaved | DM | cooked-4.15-only (retail pak) | ⬜ |

### Excluded (templates / test / entry maps)

`Example_Map`, `CTF-Blank`, `UT-Entry`, `Dm-Mantle (Test/)`, `Entry (Engine)` — plus the `Test/`, asset-zoo, cine and shell maps in the editor tree. Not gameplay maps; not tracked.

## Community maps — ported (in this repo)

| Map | Gametype | Provenance | Status |
|---|---|---|---|
| FR-Fort5 | FR | community remaster of FR-Fort by draankyman/KROGTOMARKA — `FlagRun/FR-Fort/v0.2` | ✅ |
| CTF-EyeofRa58 | CTF | community fix of CTF-EyeofRa by KROGTOMARKA — `CTF/CTF-EyeofRa/v0.2` | ✅ |

## Community maps — original source found (in this repo)

Original **uncooked** UT4 editor source found publicly (2026-12-23 search) and preserved here for rebuilding on newer
engines. Each folder has `provenance.json` (source URL, author, upstream commit, package versions, sha256 per file) and
the author's notes. No licence was stated by any author; credit belongs to them and a folder is removed on request.
If a later version of a map's source turns up, it is added as a new sibling folder. CTF-Castle (UTCC #1046) also has
found source: `CTF/CTF-Castle/found-feikovandijk-github` (12 map versions, 4.15-era editor).

| Map | Gametype | Provenance | Status |
|---|---|---|---|
| DM-GD57_Korbin | DM | original uncooked source (umap + BuiltData) by Korbin — `Deathmatch/DM-GD57_Korbin/found-adhdmi-github` | 📦 |
| DM-OrbitalDebris | DM | original uncooked alpha source (early-2015 editor) by Lord_Porksword — `Deathmatch/DM-OrbitalDebris/found-lordporksword-mediafire` | 📦 |
| DM-Mik14b | DM | original uncooked layout prototype (early-2015 editor) by Lord_Porksword — `Deathmatch/DM-Mik14b/found-lordporksword-mediafire` | 📦 |
| DM-EKPlayground | DM | original uncooked test map (early-2015 editor), author unclear (repo evan-kawa) by evan-kawa — `Deathmatch/DM-EKPlayground/found-evan-kawa-github` | 📦 |

## Community maps — stevelois.com

53 maps by Steve Lois, from his [complete UT4 levels index](https://stevelois.com/ut/ut4/my-levels/). Downloads are cooked paks only → **cooked-4.15-only** (bridge required). Maps marked *also on UTCC* are cross-listed there; port each once.

| Map | Gametype | Source page | Cross-listed | Status |
|---|---|---|---|---|
| DM-Oblivion | DM | [page](https://stevelois.com/ut/ut4/my-levels/journey-to-oblevia/p1/) | — | ⬜ |
| DM-Stalwart XL (Space) | DM | [page](https://stevelois.com/ut/ut4/my-levels/journey-to-oblevia/p2/) | — | ⬜ |
| DM-Stalwart XL (Terra) | DM | [page](https://stevelois.com/ut/ut4/my-levels/journey-to-oblevia/part-2-terra/) | — | ⬜ |
| DM-Morpheus | DM | [page](https://stevelois.com/ut/ut4/my-levels/journey-to-oblevia/part-3/) | — | ⬜ |
| DM-Fractal | DM | [page](https://stevelois.com/ut/ut4/my-levels/journey-to-oblevia/p4/) | — | ⬜ |
| DM-Grinder | DM | [page](https://stevelois.com/ut/ut4/my-levels/journey-to-oblevia/p5/) | UTCC [#553](https://utcustomcontent.com/map/553) | ⬜ |
| DM-LPA | DM | [page](https://stevelois.com/ut/ut4/my-levels/low-poly-sci-fi-levels/) | — | ⬜ |
| DM-LPB | DM | [page](https://stevelois.com/ut/ut4/my-levels/low-poly-sci-fi-levels/) | — | ⬜ |
| DM-LPC | DM | [page](https://stevelois.com/ut/ut4/my-levels/low-poly-sci-fi-levels/) | — | ⬜ |
| DM-LPD | DM | [page](https://stevelois.com/ut/ut4/my-levels/low-poly-sci-fi-levels/) | — | ⬜ |
| DM-LPE | DM | [page](https://stevelois.com/ut/ut4/my-levels/low-poly-sci-fi-levels/) | — | ⬜ |
| DM-Alpu 2050 | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-alpu-2050/) | UTCC [#1784](https://utcustomcontent.com/map/1784) | ⬜ |
| DM-Aly | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-aly/) | UTCC [#795](https://utcustomcontent.com/map/795) | ⬜ |
| DM-Akar | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-akar/) | UTCC [#793](https://utcustomcontent.com/map/793) | ⬜ |
| DM-Akar-CE | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-akar-ce/) | UTCC [#1644](https://utcustomcontent.com/map/1644) | ⬜ |
| DM-Aryth | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-aryth/) | UTCC [#697](https://utcustomcontent.com/map/697) | ⬜ |
| DM-A v A (BSP) | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-a-v-a-bsp/) | — | ⬜ |
| DM-Anukh | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-anukh/) | — | ⬜ |
| DM-Chroma | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-chroma/) | UTCC [#1116](https://utcustomcontent.com/map/1116) | ⬜ |
| DM-Chroma FPS | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-chroma-fps/) | UTCC [#1233](https://utcustomcontent.com/map/1233) | ⬜ |
| DM-Coda | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-coda/) | UTCC [#1249](https://utcustomcontent.com/map/1249) | ⬜ |
| DM-Contact | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-contact/) | — | ⬜ |
| DM-Cruel | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-cruel/) | UTCC [#1441](https://utcustomcontent.com/map/1441) | ⬜ |
| DM-CyberPunk | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-cyberpunk/) | UTCC [#1764](https://utcustomcontent.com/map/1764) | ⬜ |
| DM-Dakylian | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-dakylian/) | UTCC [#948](https://utcustomcontent.com/map/948) | ⬜ |
| DM-Delta | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-delta/) | UTCC [#694](https://utcustomcontent.com/map/694) | ⬜ |
| DM-Dystopia | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-dystopia/) | UTCC [#1632](https://utcustomcontent.com/map/1632) | ⬜ |
| DM-Eden | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-eden/) | — | ⬜ |
| DM-Elik | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-elik/) | UTCC [#876](https://utcustomcontent.com/map/876) | ⬜ |
| DM-Engine Room | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-engine-room/) | — | ⬜ |
| DM-Engine Room Sec. B | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-engine-room-sec-b/) | — | ⬜ |
| DM-Fondation | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-fondation/) | UTCC [#1669](https://utcustomcontent.com/map/1669) | ⬜ |
| DM-FonDuality | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-fonduality/) | UTCC [#1681](https://utcustomcontent.com/map/1681) | ⬜ |
| DM-Future Mine | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-futuremine/) | UTCC [#1699](https://utcustomcontent.com/map/1699) | ⬜ |
| DM-Kyron GrP. | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-kyron-grp/) | — | ⬜ |
| DM-L.E.0. (BSP) | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-l-e-0/) | — | ⬜ |
| DM-Lost In Time | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-lostintime/) | — | ⬜ |
| DM-Picard | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-picard/) | — | ⬜ |
| DM-Qu0 | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-qu0/) | UTCC [#1444](https://utcustomcontent.com/map/1444) | ⬜ |
| DM-S.M.C. 65 | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-s-m-c-65/) | — | ⬜ |
| DM-S.M.C. A4 | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-s-m-c-a4/) | — | ⬜ |
| DM-S.M.C. A7 | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-s-m-c-a7/) | — | ⬜ |
| DM-Sarr | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-sarr/) | UTCC [#1475](https://utcustomcontent.com/map/1475) | ⬜ |
| DM-Smart Shop | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-smart-shop/) | — | ⬜ |
| DM-Thaq | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-thaq/) | UTCC [#1365](https://utcustomcontent.com/map/1365) | ⬜ |
| DM-The Rhia Valley | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-the-rhia-valley/) | — | ⬜ |
| DM-The Sands of Selene | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-the-sands-of-selene/) | — | ⬜ |
| DM-Triad | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-triad/) | — | ⬜ |
| DM-Trivial | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-trivial/) | UTCC [#1773](https://utcustomcontent.com/map/1773) | ⬜ |
| DM-Valas | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-valas/) | UTCC [#1403](https://utcustomcontent.com/map/1403) | ⬜ |
| DM-Y z e n | DM | [page](https://stevelois.com/ut/ut4/my-levels/dm-y-z-e-n/) | UTCC [#1766](https://utcustomcontent.com/map/1766) | ⬜ |
| CTF-Ahead | CTF | [page](https://stevelois.com/ut/ut4/my-levels/ctf-ahead/) | UTCC [#1745](https://utcustomcontent.com/map/1745) | ⬜ |
| CTF-Infiltrate | CTF | [page](https://stevelois.com/ut/ut4/my-levels/ctf-infiltrate/) | UTCC [#695](https://utcustomcontent.com/map/695) | ⬜ |

## Community maps — UTCC (utcustomcontent.com)

Full dump of the UTCC map database via `https://utcustomcontent.com/content/all?type=MAP` (1358 entries → 1290 unique community maps after dropping 37 stock/Epic entries and folding 31 duplicate names). All downloads are cooked 4.15 paks → **cooked-4.15-only** (bridge required). Per-map page: `https://utcustomcontent.com/map/<id>` (download + metadata). Grouped by primary gametype; a map tagged with several gametypes appears once, all tags shown.

<details>
<summary><b>Deathmatch (DM)</b> — 372 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| 99 | DM | Rich0398 | [#2047](https://utcustomcontent.com/map/2047) | ⬜ |
| aaa | DM | niver | [#1445](https://utcustomcontent.com/map/1445) | ⬜ |
| aaaa | DM | niver | [#1453](https://utcustomcontent.com/map/1453) | ⬜ |
| Above | DM | dc | [#1677](https://utcustomcontent.com/map/1677) | ⬜ |
| CastleStrike | DM | Lou88 | [#1412](https://utcustomcontent.com/map/1412) | ⬜ |
| Confinement | DM/DUEL | Shaddycat | [#1232](https://utcustomcontent.com/map/1232) | ⬜ |
| DDM-First | DM | Chatouille | [#1194](https://utcustomcontent.com/map/1194) | ⬜ |
| Deck16 | DM | Rich0398 | [#2048](https://utcustomcontent.com/map/2048) | ⬜ |
| DeepEnd | DM | MrTapa | [#955](https://utcustomcontent.com/map/955) | ⬜ |
| DM HighRise | DM/TDM | Captain_Wetshat | [#1917](https://utcustomcontent.com/map/1917) | ⬜ |
| DM Oroboro Towers | DM/TDM | Jupiter | [#982](https://utcustomcontent.com/map/982) | ⬜ |
| DM Skytop Flat | DM/TDM | Jupiter | [#984](https://utcustomcontent.com/map/984) | ⬜ |
| DM-142481-BulwarkCity | DM | BUAS Y2 D&P | [#714](https://utcustomcontent.com/map/714) | ⬜ |
| DM-143263-WoodlandTemple | DM | BUAS Y2 D&P | [#728](https://utcustomcontent.com/map/728) | ⬜ |
| DM-151459-Launch | DM | BUAS Y2 D&P | [#681](https://utcustomcontent.com/map/681) | ⬜ |
| DM-151460-Contained | DM | BUAS Y2 D&P | [#791](https://utcustomcontent.com/map/791) | ⬜ |
| DM-164683-Tenoch | DM | BUAS Y2 D&P | [#737](https://utcustomcontent.com/map/737) | ⬜ |
| DM-170007-Kewo | DM | BUAS Y2 D&P | [#687](https://utcustomcontent.com/map/687) | ⬜ |
| DM-1701190-Cargo | DM | BUAS Y2 D&P | [#727](https://utcustomcontent.com/map/727) | ⬜ |
| DM-170487-V5-Smeltery | DM | BUAS Y2 D&P | [#684](https://utcustomcontent.com/map/684) | ⬜ |
| DM-170567-Cult College | DM | BUAS Y2 D&P | [#702](https://utcustomcontent.com/map/702) | ⬜ |
| DM-170637-Skyline | DM | BUAS Y2 D&P | [#712](https://utcustomcontent.com/map/712) | ⬜ |
| DM-170839-Reactor | DM | BUAS Y2 D&P | [#724](https://utcustomcontent.com/map/724) | ⬜ |
| DM-171097-Excavation | DM | BUAS Y2 D&P | [#686](https://utcustomcontent.com/map/686) | ⬜ |
| DM-171221v4 | DM | BUAS Y2 D&P | [#732](https://utcustomcontent.com/map/732) | ⬜ |
| DM-171296 | DM | BUAS Y2 D&P | [#736](https://utcustomcontent.com/map/736) | ⬜ |
| DM-184033-AvantGarden | DM | BUAS Y2 D&P | [#729](https://utcustomcontent.com/map/729) | ⬜ |
| DM-1on1-Roughinery | DM | [PHX]Big_Deal | [#97](https://utcustomcontent.com/map/97) | ⬜ |
| dm-27 | DM | joellll | [#884](https://utcustomcontent.com/map/884) | ⬜ |
| DM-5CUBE2-3 | DM | Genesislozenge | [#637](https://utcustomcontent.com/map/637) | ⬜ |
| DM-65Fort | DM/TDM/ELI | Hwy645Hitman | [#1239](https://utcustomcontent.com/map/1239) | ⬜ |
| DM-AaronTestMap | DM/TDM | aaronsolon | [#1486](https://utcustomcontent.com/map/1486) | ⬜ |
| DM-Aftermath | DM | BUAS Y2 D&P | [#1635](https://utcustomcontent.com/map/1635) | ⬜ |
| DM-Agony Remastered | DM/DOM/ELI/DUEL | TomcaT | [#1648](https://utcustomcontent.com/map/1648) | ⬜ |
| DM-Agony-UT99 | DM/TDM | Metalfist | [#562](https://utcustomcontent.com/map/562) | ⬜ |
| DM-AkBal-IV | DM | KozAnd | [#1865](https://utcustomcontent.com/map/1865) | ⬜ |
| DM-AlecTryanNight | DM/TDM | aaronsolon | [#1488](https://utcustomcontent.com/map/1488) | ⬜ |
| DM-AliceAlvarado | DM/TDM | aaronsolon | [#1503](https://utcustomcontent.com/map/1503) | ⬜ |
| DM-AlleyWay | DM/DUEL | Genesislozenge | [#378](https://utcustomcontent.com/map/378) | ⬜ |
| DM-AmandaHackbardt | DM/TDM | aaronsolon | [#1502](https://utcustomcontent.com/map/1502) | ⬜ |
| DM-Antalus | DM/TDM/ELI/DUEL | MoxNix | [#171](https://utcustomcontent.com/map/171) | ⬜ |
| DM-Apartment (giant map) | DM/TDM | EisWiesel | [#1575](https://utcustomcontent.com/map/1575) | ⬜ |
| DM-Apex | DM/ELI/TDM | Gh0stLicH | [#1440](https://utcustomcontent.com/map/1440) | ⬜ |
| DM-Arabor | DM | BUAS Y2 D&P | [#689](https://utcustomcontent.com/map/689) | ⬜ |
| DM-Ariza-U1 | DM/TDM | Metalfist | [#564](https://utcustomcontent.com/map/564) | ⬜ |
| DM-Arrows | DM | BUAS Y2 D&P | [#1610](https://utcustomcontent.com/map/1610) | ⬜ |
| DM-Ascension | DM | BUAS Y2 D&P | [#698](https://utcustomcontent.com/map/698) | ⬜ |
| DM-ASDFpd | DM/DUEL/TDM | Ue4adept | [#527](https://utcustomcontent.com/map/527) | ⬜ |
| DM-Asylum | DM | BUAS Y2 D&P | [#682](https://utcustomcontent.com/map/682) | ⬜ |
| DM-AYYRENA | DM | BUAS Y2 D&P | [#1603](https://utcustomcontent.com/map/1603) | ⬜ |
| DM-Azo | DM/ELI/DUEL/TDM | barsam2 | [#1649](https://utcustomcontent.com/map/1649) | ⬜ |
| DM-Aztec | DM | BUAS Y2 D&P | [#704](https://utcustomcontent.com/map/704) | ⬜ |
| DM-AztecSiege | DM | BUAS Y2 D&P | [#705](https://utcustomcontent.com/map/705) | ⬜ |
| DM-Backspace-2004-v-1 | DM/DUEL/TDM/ELI | niver | [#1337](https://utcustomcontent.com/map/1337) | ⬜ |
| DM-Bairro | DM | RicSim | [#103](https://utcustomcontent.com/map/103) | ⬜ |
| DM-BaneCanyon | DM | Genesislozenge | [#377](https://utcustomcontent.com/map/377) | ⬜ |
| DM-Barricade-UT99 | DM/TDM | Metalfist | [#565](https://utcustomcontent.com/map/565) | ⬜ |
| DM-Benevolence | DM | the_hack | [#961](https://utcustomcontent.com/map/961) | ⬜ |
| DM-Biohazard | DM | barsam2 | [#106](https://utcustomcontent.com/map/106) | ⬜ |
| DM-Bishop | DM/TDM/DUEL/ELI | MoxNix | [#170](https://utcustomcontent.com/map/170) | ⬜ |
| DM-Bishop-UT99 | DM/TDM | Metalfist | [#566](https://utcustomcontent.com/map/566) | ⬜ |
| DM-Blimp | DM | BUAS Y2 D&P | [#722](https://utcustomcontent.com/map/722) | ⬜ |
| DM-Bloodcovenant | DM/ELI/DUEL | informationoz | [#487](https://utcustomcontent.com/map/487) | ⬜ |
| DM-BootCampV2 | DM | Danos | [#1408](https://utcustomcontent.com/map/1408) | ⬜ |
| DM-Bowser | DM/TDM/DUEL/ELI | acme | [#1925](https://utcustomcontent.com/map/1925) | ⬜ |
| DM-BrianBaxter | DM/TDM | aaronsolon | [#1489](https://utcustomcontent.com/map/1489) | ⬜ |
| DM-BrickChamber | DM | Genesislozenge | [#376](https://utcustomcontent.com/map/376) | ⬜ |
| DM-BULKHEAD | DM | Genesislozenge | [#636](https://utcustomcontent.com/map/636) | ⬜ |
| DM-Campgrounds (Absolute) | DM/ELI/TDM | irridium77 | [#250](https://utcustomcontent.com/map/250) | ⬜ |
| DM-Campgrounds-IV | DM | KozAnd | [#1989](https://utcustomcontent.com/map/1989) | ⬜ |
| DM-Caracara | DM | BUAS Y2 D&P | [#1627](https://utcustomcontent.com/map/1627) | ⬜ |
| DM-CaseyHansley | DM/TDM | aaronsolon | [#1490](https://utcustomcontent.com/map/1490) | ⬜ |
| DM-Cave | DM/TDM | Wackemall | [#1954](https://utcustomcontent.com/map/1954) | ⬜ |
| DM-Chamber | DM | StormProphet | [#348](https://utcustomcontent.com/map/348) | ⬜ |
| DM-Cheops-IV | DM/ELI | KozAnd | [#1824](https://utcustomcontent.com/map/1824) | ⬜ |
| DM-Chill_Shell | DM | [PHX]Big_Deal | [#70](https://utcustomcontent.com/map/70) | ⬜ |
| DM-ChillShell-Abs | DM/TDM/ELI | ransom | [#653](https://utcustomcontent.com/map/653) | ⬜ |
| DM-ChocoFactoryV5 | DM | BUAS Y2 D&P | [#731](https://utcustomcontent.com/map/731) | ⬜ |
| DM-ChristopherRobb | DM/TDM | aaronsolon | [#1509](https://utcustomcontent.com/map/1509) | ⬜ |
| DM-Cloisonné | DM | BUAS Y2 D&P | [#688](https://utcustomcontent.com/map/688) | ⬜ |
| DM-CloneFacility | DM | BUAS Y2 D&P | [#734](https://utcustomcontent.com/map/734) | ⬜ |
| DM-Closer | DM/ELI/DUEL/TDM | MoxNix | [#657](https://utcustomcontent.com/map/657) | ⬜ |
| DM-Closer-UT99 | DM/TDM | Metalfist | [#567](https://utcustomcontent.com/map/567) | ⬜ |
| DM-Coagulation | DM | Genesislozenge | [#375](https://utcustomcontent.com/map/375) | ⬜ |
| DM-Codex | DM/TDM/ELI/DUEL | MoxNix | [#172](https://utcustomcontent.com/map/172) | ⬜ |
| DM-ColdCavern | DM | Genesislozenge | [#374](https://utcustomcontent.com/map/374) | ⬜ |
| DM-ColdPassage | DM/TDM | Genesislozenge | [#1186](https://utcustomcontent.com/map/1186) | ⬜ |
| DM-ConcreteCanyon | DM | Genesislozenge | [#939](https://utcustomcontent.com/map/939) | ⬜ |
| DM-Conveyor_UT4 | DM/TDM | Fury44de | [#1235](https://utcustomcontent.com/map/1235) | ⬜ |
| DM-Core | DM | MoxNix | [#926](https://utcustomcontent.com/map/926) | ⬜ |
| DM-Corrugation | DM/TDM/ELI | MoxNix | [#343](https://utcustomcontent.com/map/343) | ⬜ |
| DM-Corrugation-RS5-UT2004 | DM/TDM/ELI | Ouch | [#2057](https://utcustomcontent.com/map/2057) | ⬜ |
| DM-CortexOne | DM | BUAS Y2 D&P | [#1616](https://utcustomcontent.com/map/1616) | ⬜ |
| DM-Crane | DM/ELI/TDM/DUEL | MoxNix | [#440](https://utcustomcontent.com/map/440) | ⬜ |
| DM-Crater | DM | BUAS Y2 D&P | [#1641](https://utcustomcontent.com/map/1641) | ⬜ |
| DM-Croft | DM/DUEL/TSD | Scinbed | [#339](https://utcustomcontent.com/map/339) | ⬜ |
| DM-Curse | DM/DUEL/ELI/TDM | MoxNix | [#275](https://utcustomcontent.com/map/275) | ⬜ |
| DM-Curse][-UT99 | DM/TDM | Metalfist | [#570](https://utcustomcontent.com/map/570) | ⬜ |
| DM-CyberPunk | DM | Stevelois | [#1764](https://utcustomcontent.com/map/1764) | ⬜ |
| DM-Cybrosis_UT4 | DM | Fury44de | [#1261](https://utcustomcontent.com/map/1261) | ⬜ |
| DM-CylinderDeck | DM/TDM | m-mouse | [#1744](https://utcustomcontent.com/map/1744) | ⬜ |
| DM-Deadfall-Elite | DM/TDM/ELI/DUEL | MasterPlayerLoRD. | [#1286](https://utcustomcontent.com/map/1286) | ⬜ |
| DM-DeadFallCabal | DM/ELI/TDM/DUEL | ToughestType1 | [#1597](https://utcustomcontent.com/map/1597) | ⬜ |
| DM-Deck | DM/DUEL | Manta | [#1844](https://utcustomcontent.com/map/1844) | ⬜ |
| DM-Deck-Elite | DM/ELI/DUEL/TDM | MasterPlayerLoRD. | [#1283](https://utcustomcontent.com/map/1283) | ⬜ |
| DM-Deck-Halloween | DM/DUEL/ELI/TDM | niver | [#1639](https://utcustomcontent.com/map/1639) | ⬜ |
| DM-Deck-SE | DM/DUEL/ELI/TDM | niver | [#1351](https://utcustomcontent.com/map/1351) | ⬜ |
| DM-Deck-UT3 | DM/DUEL/ELI/TDM/SD | unrealxtx | [#1190](https://utcustomcontent.com/map/1190) | ⬜ |
| DM-Deck23 | DM | Ue4adept | [#886](https://utcustomcontent.com/map/886) | ⬜ |
| DM-Deck8 | DM/SD/TDM/TSD/DUEL | chonglee | [#311](https://utcustomcontent.com/map/311) | ⬜ |
| DM-DeckDeckGo | DM | m-mouse | [#1983](https://utcustomcontent.com/map/1983) | ⬜ |
| DM-Deep-Update | DM | KozAnd | [#1964](https://utcustomcontent.com/map/1964) | ⬜ |
| DM-DeepInside | DM/ELI/TDM | BloodK1nG | [#1655](https://utcustomcontent.com/map/1655) | ⬜ |
| DM-Deeps | DM | BUAS Y2 D&P | [#1619](https://utcustomcontent.com/map/1619) | ⬜ |
| DM-DefconOne | DM/DUEL | DarkHell | [#411](https://utcustomcontent.com/map/411) | ⬜ |
| DM-Delvolve | DM | NPABeatdowns | [#1971](https://utcustomcontent.com/map/1971) | ⬜ |
| DM-DeparturesV1 | DM | Genesislozenge | [#529](https://utcustomcontent.com/map/529) | ⬜ |
| DM-Dequilibrium | DM/TDM | Bah_Mee | [#1567](https://utcustomcontent.com/map/1567) | ⬜ |
| DM-DeteriorateBeta1 | DM | Bah_Mee | [#887](https://utcustomcontent.com/map/887) | ⬜ |
| DM-Diesel | DM/TDM | BloodK1nG | [#1979](https://utcustomcontent.com/map/1979) | ⬜ |
| DM-DormantNightV1 | DM | Genesislozenge | [#547](https://utcustomcontent.com/map/547) | ⬜ |
| DM-DreadFort | DM | Genesislozenge | [#373](https://utcustomcontent.com/map/373) | ⬜ |
| DM-Dreamer | DM | BUAS Y2 D&P | [#685](https://utcustomcontent.com/map/685) | ⬜ |
| DM-DruryLane | DM | DavidVeld | [#865](https://utcustomcontent.com/map/865) | ⬜ |
| DM-DryCanyon | DM | Genesislozenge | [#936](https://utcustomcontent.com/map/936) | ⬜ |
| DM-Dust2 | DM/TDM/ELI | Xaero | [#1236](https://utcustomcontent.com/map/1236) | ⬜ |
| DM-EagleTemple | DM | BUAS Y2 D&P | [#709](https://utcustomcontent.com/map/709) | ⬜ |
| DM-Electric | DM | Genesislozenge | [#638](https://utcustomcontent.com/map/638) | ⬜ |
| DM-Elucidation-IV | DM | KozAnd | [#1978](https://utcustomcontent.com/map/1978) | ⬜ |
| DM-Elucidation-TE | DM/ELI | KozAnd | [#1867](https://utcustomcontent.com/map/1867) | ⬜ |
| DM-EmberCastle | DM | Genesislozenge | [#372](https://utcustomcontent.com/map/372) | ⬜ |
| DM-EnigmaStation | DM | BUAS Y2 D&P | [#1625](https://utcustomcontent.com/map/1625) | ⬜ |
| DM-Entropic | DM | KozAnd | [#1859](https://utcustomcontent.com/map/1859) | ⬜ |
| DM-Epitaph | DM | BUAS Y2 D&P | [#1617](https://utcustomcontent.com/map/1617) | ⬜ |
| DM-Escaped | DM | BUAS Y2 D&P | [#1613](https://utcustomcontent.com/map/1613) | ⬜ |
| DM-EscapePod | DM | Genesislozenge | [#937](https://utcustomcontent.com/map/937) | ⬜ |
| DM-Evillab | DM | BUAS Y2 D&P | [#713](https://utcustomcontent.com/map/713) | ⬜ |
| DM-ExampleMap | DM | BUAS Y2 D&P | [#1595](https://utcustomcontent.com/map/1595) | ⬜ |
| DM-Extracted | DM | Genesislozenge | [#938](https://utcustomcontent.com/map/938) | ⬜ |
| DM-Favela | DM | BUAS Y2 D&P | [#700](https://utcustomcontent.com/map/700) | ⬜ |
| DM-Faze-CE | DM | KozAnd | [#1877](https://utcustomcontent.com/map/1877) | ⬜ |
| DM-Fetid | DM | MoxNix | [#583](https://utcustomcontent.com/map/583) | ⬜ |
| DM-FOB | DM/TDM | Genesislozenge | [#1184](https://utcustomcontent.com/map/1184) | ⬜ |
| DM-Focus-LE | DM/ELI/TDM | unrealxtx | [#548](https://utcustomcontent.com/map/548) | ⬜ |
| DM-FortNox | DM/DUEL | DarkHell | [#409](https://utcustomcontent.com/map/409) | ⬜ |
| DM-FortressMap2 | DM | Danos | [#1409](https://utcustomcontent.com/map/1409) | ⬜ |
| DM-Fragment | DM/TDM/ELI | supsun | [#340](https://utcustomcontent.com/map/340) | ⬜ |
| DM-FredTanner | DM/TDM | aaronsolon | [#1517](https://utcustomcontent.com/map/1517) | ⬜ |
| DM-FreyedDen | DM | Genesislozenge | [#371](https://utcustomcontent.com/map/371) | ⬜ |
| DM-FUUnreal | DM | Wulf | [#1477](https://utcustomcontent.com/map/1477) | ⬜ |
| DM-Gallery | DM | BUAS Y2 D&P | [#726](https://utcustomcontent.com/map/726) | ⬜ |
| DM-GetYourDeck | DM | m-mouse | [#1984](https://utcustomcontent.com/map/1984) | ⬜ |
| DM-Ghoul | DM/DUEL | Gh0stLicH | [#1330](https://utcustomcontent.com/map/1330) | ⬜ |
| DM-GlacialCaverns | DM | Genesislozenge | [#507](https://utcustomcontent.com/map/507) | ⬜ |
| DM-Goose | DM/ELI | — | [#451](https://utcustomcontent.com/map/451) | ⬜ |
| DM-Gothic II | DM/TDM | MoxNix | [#1797](https://utcustomcontent.com/map/1797) | ⬜ |
| DM-Granite | DM | glitchblack | [#1560](https://utcustomcontent.com/map/1560) | ⬜ |
| DM-Grinder-UT99 | DM/TDM | Metalfist | [#576](https://utcustomcontent.com/map/576) | ⬜ |
| DM-GTA2 "Mall" | DM | ArtVandelay | [#1256](https://utcustomcontent.com/map/1256) | ⬜ |
| DM-GymTest | DM/DUEL | Wulf | [#1443](https://utcustomcontent.com/map/1443) | ⬜ |
| DM-Hack01 | DM/TDM/DUEL | the_hack | [#525](https://utcustomcontent.com/map/525) | ⬜ |
| DM-HamsterCageV2 | DM | Danos | [#1410](https://utcustomcontent.com/map/1410) | ⬜ |
| DM-Hankin | DM/ELI/TDM | the_hack | [#882](https://utcustomcontent.com/map/882) | ⬜ |
| DM-HARAST | DM | BUAS Y2 D&P | [#1600](https://utcustomcontent.com/map/1600) | ⬜ |
| DM-Harpin | DM | BUAS Y2 D&P | [#706](https://utcustomcontent.com/map/706) | ⬜ |
| DM-Healpod-UT99 | DM/TDM | Metalfist | [#577](https://utcustomcontent.com/map/577) | ⬜ |
| DM-HeatRay | DM/TDM | MoxNix | [#1491](https://utcustomcontent.com/map/1491) | ⬜ |
| DM-Herald | DM | Genesislozenge | [#890](https://utcustomcontent.com/map/890) | ⬜ |
| DM-Hidden | DM | BUAS Y2 D&P | [#679](https://utcustomcontent.com/map/679) | ⬜ |
| DM-Highrise | DM | barsam2 | [#1980](https://utcustomcontent.com/map/1980) | ⬜ |
| DM-HomeStead | DM/TDM | Genesislozenge | [#1187](https://utcustomcontent.com/map/1187) | ⬜ |
| DM-Honk | DM/TDM | KozAnd | [#1312](https://utcustomcontent.com/map/1312) | ⬜ |
| DM-HoonLee | DM/TDM | aaronsolon | [#1504](https://utcustomcontent.com/map/1504) | ⬜ |
| DM-Idoma | DM/ELI | — | [#803](https://utcustomcontent.com/map/803) | ⬜ |
| DM-Intercept-Elite | DM | MasterPlayerLoRD. | [#1279](https://utcustomcontent.com/map/1279) | ⬜ |
| DM-Invictus | DM | KozAnd | [#1858](https://utcustomcontent.com/map/1858) | ⬜ |
| DM-IronSight | DM/TDM/ELI | BloodK1nG | [#1653](https://utcustomcontent.com/map/1653) | ⬜ |
| DM-IslandHop | DM | Genesislozenge | [#483](https://utcustomcontent.com/map/483) | ⬜ |
| DM-JaguarAcademy | DM | BUAS Y2 D&P | [#711](https://utcustomcontent.com/map/711) | ⬜ |
| DM-JonathanAllen | DM/TDM | aaronsolon | [#1487](https://utcustomcontent.com/map/1487) | ⬜ |
| DM-Kapow | DM/TDM | Narayana | [#1205](https://utcustomcontent.com/map/1205) | ⬜ |
| DM-KenShin | DM/DUEL/TDM | DarkHell | [#1908](https://utcustomcontent.com/map/1908) | ⬜ |
| DM-KGalleon-UT99 | DM/TDM | Metalfist | [#578](https://utcustomcontent.com/map/578) | ⬜ |
| DM-Khonox | DM | BUAS Y2 D&P | [#1607](https://utcustomcontent.com/map/1607) | ⬜ |
| DM-KoosBarge | DM/TDM/ELI | barsam2 | [#1775](https://utcustomcontent.com/map/1775) | ⬜ |
| DM-Kowloon | DM | BUAS Y2 D&P | [#753](https://utcustomcontent.com/map/753) | ⬜ |
| DM-LathiBasin3 | DM | Genesislozenge | [#370](https://utcustomcontent.com/map/370) | ⬜ |
| DM-LavaTown | DM/TDM | Genesislozenge | [#1185](https://utcustomcontent.com/map/1185) | ⬜ |
| DM-LengMonastery | DM | BUAS Y2 D&P | [#699](https://utcustomcontent.com/map/699) | ⬜ |
| DM-LightningRod | DM | BUAS Y2 D&P | [#1618](https://utcustomcontent.com/map/1618) | ⬜ |
| DM-LostMemories | DM/TDM | m-mouse | [#1580](https://utcustomcontent.com/map/1580) | ⬜ |
| DM-MagmaStation | DM | Genesislozenge | [#369](https://utcustomcontent.com/map/369) | ⬜ |
| DM-Mall | DM | m-mouse | [#1965](https://utcustomcontent.com/map/1965) | ⬜ |
| DM-ManorHall | DM | Danos | [#1416](https://utcustomcontent.com/map/1416) | ⬜ |
| DM-Martian | DM | BUAS Y2 D&P | [#1612](https://utcustomcontent.com/map/1612) | ⬜ |
| DM-MetroStation | DM | BUAS Y2 D&P | [#1700](https://utcustomcontent.com/map/1700) | ⬜ |
| Dm-MetroStation | DM/TDM | runefish | [#1701](https://utcustomcontent.com/map/1701) | ⬜ |
| DM-MichaelJeffries | DM/TDM | aaronsolon | [#1505](https://utcustomcontent.com/map/1505) | ⬜ |
| DM-Mojo-UT99 | DM/TDM | Metalfist | [#581](https://utcustomcontent.com/map/581) | ⬜ |
| DM-Molten | DM/DUEL | Thoughcrayfish | [#416](https://utcustomcontent.com/map/416) | ⬜ |
| DM-Monk | DM | BUAS Y2 D&P | [#735](https://utcustomcontent.com/map/735) | ⬜ |
| DM-MoonBase | DM | BUAS Y2 D&P | [#733](https://utcustomcontent.com/map/733) | ⬜ |
| DM-Mooncake | DM | BUAS Y2 D&P | [#1606](https://utcustomcontent.com/map/1606) | ⬜ |
| DM-Morbias-UT99 | DM/TDM | Metalfist | [#582](https://utcustomcontent.com/map/582) | ⬜ |
| DM-Morbias_Gothic_UT4 | DM/DUEL/ELI/TDM | madandy | [#2019](https://utcustomcontent.com/map/2019) | ⬜ |
| DM-Morpheus-UT99 | DM/TDM | Metalfist | [#584](https://utcustomcontent.com/map/584) | ⬜ |
| DM-Morpheus_UT4 | DM | Fury44de | [#1250](https://utcustomcontent.com/map/1250) | ⬜ |
| DM-Moss | DM | Genesislozenge | [#368](https://utcustomcontent.com/map/368) | ⬜ |
| DM-Mothership | DM | BUAS Y2 D&P | [#1598](https://utcustomcontent.com/map/1598) | ⬜ |
| DM-MoxCanyon | DM/TDM/ELI | MoxNix | [#820](https://utcustomcontent.com/map/820) | ⬜ |
| DM-NeonTower | DM | BUAS Y2 D&P | [#1601](https://utcustomcontent.com/map/1601) | ⬜ |
| DM-NestelRoom-V1 | DM | DaveNestla | [#520](https://utcustomcontent.com/map/520) | ⬜ |
| DM-NewEarth | DM | BUAS Y2 D&P | [#1623](https://utcustomcontent.com/map/1623) | ⬜ |
| DM-NewTanis | DM | Genesislozenge | [#367](https://utcustomcontent.com/map/367) | ⬜ |
| DM-NickTest1-Z | DM | Genesislozenge | [#524](https://utcustomcontent.com/map/524) | ⬜ |
| DM-NitroBlaster | DM/TDM | Fury44de | [#1470](https://utcustomcontent.com/map/1470) | ⬜ |
| DM-NoahStiefelmayer | DM/TDM | aaronsolon | [#1492](https://utcustomcontent.com/map/1492) | ⬜ |
| DM-NoName-Elite | DM/ELI/DUEL/TDM | MasterPlayerLoRD. | [#1808](https://utcustomcontent.com/map/1808) | ⬜ |
| DM-Observatory | DM | BUAS Y2 D&P | [#1608](https://utcustomcontent.com/map/1608) | ⬜ |
| Dm-Obsidian | DM | — | [#807](https://utcustomcontent.com/map/807) | ⬜ |
| DM-Oilrig | DM/TDM | BloodK1nG | [#2043](https://utcustomcontent.com/map/2043) | ⬜ |
| DM-OneTomb | DM | Genesislozenge | [#798](https://utcustomcontent.com/map/798) | ⬜ |
| DM-Ore | DM | Genesislozenge | [#366](https://utcustomcontent.com/map/366) | ⬜ |
| DM-Osiris2 | DM/TDM | KozAnd | [#1172](https://utcustomcontent.com/map/1172) | ⬜ |
| DM-Outpost23-Abs | DM/ELI/TDM | ransom | [#654](https://utcustomcontent.com/map/654) | ⬜ |
| DM-Outpost25 | DM/TDM/DUEL/ELI | MoxNix | [#1189](https://utcustomcontent.com/map/1189) | ⬜ |
| DM-Outsider | DM/TDM | LIANDRI CORP. | [#2033](https://utcustomcontent.com/map/2033) | ⬜ |
| DM-Overgrown | DM | BUAS Y2 D&P | [#701](https://utcustomcontent.com/map/701) | ⬜ |
| DM-Pantheon | DM | BUAS Y2 D&P | [#708](https://utcustomcontent.com/map/708) | ⬜ |
| DM-Pending | DM | KozAnd | [#1817](https://utcustomcontent.com/map/1817) | ⬜ |
| DM-PeterMcAuliffe | DM/TDM | aaronsolon | [#1497](https://utcustomcontent.com/map/1497) | ⬜ |
| DM-PhobosMoon44 | DM | Fury44de | [#1251](https://utcustomcontent.com/map/1251) | ⬜ |
| DM-PipeWorks | DM/ELI | KozAnd | [#1165](https://utcustomcontent.com/map/1165) | ⬜ |
| DM-PityFloyd | DM/DUEL/TDM | Xaero | [#1237](https://utcustomcontent.com/map/1237) | ⬜ |
| DM-PrimeMesa | DM | Genesislozenge | [#365](https://utcustomcontent.com/map/365) | ⬜ |
| DM-Prism | DM | BUAS Y2 D&P | [#766](https://utcustomcontent.com/map/766) | ⬜ |
| DM-Prison-2 | DM | Danos | [#1427](https://utcustomcontent.com/map/1427) | ⬜ |
| DM-Protracted | DM/DUEL | NATO | [#100](https://utcustomcontent.com/map/100) | ⬜ |
| DM-Psychic | DM/TDM/ELI | BloodK1nG | [#1868](https://utcustomcontent.com/map/1868) | ⬜ |
| DM-Pyramid-UT99 | DM/TDM | Metalfist | [#589](https://utcustomcontent.com/map/589) | ⬜ |
| DM-PYRITE | DM | BUAS Y2 D&P | [#1609](https://utcustomcontent.com/map/1609) | ⬜ |
| DM-Quarry | DM | Genesislozenge | [#364](https://utcustomcontent.com/map/364) | ⬜ |
| DM-QuickPort | DM | DarkHell | [#397](https://utcustomcontent.com/map/397) | ⬜ |
| DM-Rad | DM | Genesislozenge | [#363](https://utcustomcontent.com/map/363) | ⬜ |
| DM-Rankin | DM/DUEL | Manta | [#1839](https://utcustomcontent.com/map/1839) | ⬜ |
| DM-Rankin-BC | DM/TDM | KozAnd | [#1299](https://utcustomcontent.com/map/1299) | ⬜ |
| DM-Remedy | DM | KozAnd | [#1827](https://utcustomcontent.com/map/1827) | ⬜ |
| DM-Repudiation | DM | BUAS Y2 D&P | [#725](https://utcustomcontent.com/map/725) | ⬜ |
| DM-Revolution | DM/TDM/ELI | BUAS Y2 D&P | [#717](https://utcustomcontent.com/map/717) | ⬜ |
| DM-RGB | DM | cafe | [#991](https://utcustomcontent.com/map/991) | ⬜ |
| DM-Rocinante | DM | BUAS Y2 D&P | [#1628](https://utcustomcontent.com/map/1628) | ⬜ |
| DM-Rocketland | DM | dc | [#1038](https://utcustomcontent.com/map/1038) | ⬜ |
| DM-RoleCall | DM | Danos | [#1428](https://utcustomcontent.com/map/1428) | ⬜ |
| DM-Rough | DM | Genesislozenge | [#356](https://utcustomcontent.com/map/356) | ⬜ |
| DM-Roughinery | DM/TDM/DUEL | DarkHell | [#1903](https://utcustomcontent.com/map/1903) | ⬜ |
| DM-Ruin of Sarnath (shell | DM/TDM/DUEL | Xaero | [#1247](https://utcustomcontent.com/map/1247) | ⬜ |
| DM-S1906205-2 | DM | Danos | [#1429](https://utcustomcontent.com/map/1429) | ⬜ |
| DM-S22-AdrianaSanders-Cor | DM/TDM | aaronsolon | [#1731](https://utcustomcontent.com/map/1731) | ⬜ |
| DM-s22-AllenKonrad_Island | DM/TDM | aaronsolon | [#1714](https://utcustomcontent.com/map/1714) | ⬜ |
| DM-S22-AndyMacy-SightLine | DM/TDM | aaronsolon | [#1721](https://utcustomcontent.com/map/1721) | ⬜ |
| DM-S22-AntonioVasquez-Rom | DM/TDM | aaronsolon | [#1723](https://utcustomcontent.com/map/1723) | ⬜ |
| DM-S22-BrendanPrzywara-Se | DM/TDM | aaronsolon | [#1732](https://utcustomcontent.com/map/1732) | ⬜ |
| DM-S22-ConnorBird-ClockTo | DM/TDM | aaronsolon | [#1722](https://utcustomcontent.com/map/1722) | ⬜ |
| DM-S22-HenryNotarianni | DM/TDM | aaronsolon | [#1709](https://utcustomcontent.com/map/1709) | ⬜ |
| DM-S22-JohnReichenbach-Ab | DM/TDM | aaronsolon | [#1726](https://utcustomcontent.com/map/1726) | ⬜ |
| DM-S22-LouisArtale-Zoo | DM/TDM | aaronsolon | [#1719](https://utcustomcontent.com/map/1719) | ⬜ |
| DM-S22-LucasRaines-OilRig | DM/TDM | aaronsolon | [#1727](https://utcustomcontent.com/map/1727) | ⬜ |
| DM-S22-RaymondFoster-Unre | DM/TDM | aaronsolon | [#1710](https://utcustomcontent.com/map/1710) | ⬜ |
| DM-S22-RickyPastore-Cross | DM/TDM | aaronsolon | [#1717](https://utcustomcontent.com/map/1717) | ⬜ |
| DM-S22-RowanKaszubski | DM/TDM | aaronsolon | [#1715](https://utcustomcontent.com/map/1715) | ⬜ |
| DM-S22-WesleyChun-Ruins-W | DM/TDM | aaronsolon | [#1716](https://utcustomcontent.com/map/1716) | ⬜ |
| DM-Sand | DM | cafe | [#992](https://utcustomcontent.com/map/992) | ⬜ |
| DM-Sanitarium | DM | BUAS Y2 D&P | [#720](https://utcustomcontent.com/map/720) | ⬜ |
| DM-Sarr | DM | Stevelois | [#1475](https://utcustomcontent.com/map/1475) | ⬜ |
| DM-Sawmill | DM | BUAS Y2 D&P | [#683](https://utcustomcontent.com/map/683) | ⬜ |
| DM-Scorched | DM/ELI/TDM | FX | [#1457](https://utcustomcontent.com/map/1457) | ⬜ |
| DM-Seraphim | DM/TDM/DOM | cafe | [#779](https://utcustomcontent.com/map/779) | ⬜ |
| DM-ShadowCastle | DM | Flexy | [#279](https://utcustomcontent.com/map/279) | ⬜ |
| DM-ShadowsFire | DM | Genesislozenge | [#361](https://utcustomcontent.com/map/361) | ⬜ |
| DM-Shaft3 | DM/DUEL | Ue4adept | [#354](https://utcustomcontent.com/map/354) | ⬜ |
| DM-ShaftArenaKurrg | DM | Kurrgan | [#1327](https://utcustomcontent.com/map/1327) | ⬜ |
| DM-ShaftPit | DM | KozAnd | [#1326](https://utcustomcontent.com/map/1326) | ⬜ |
| DM-SidCastle-IV | DM/TDM | KozAnd | [#1168](https://utcustomcontent.com/map/1168) | ⬜ |
| DM-Signify | DM/TDM/ELI | cafe | [#82](https://utcustomcontent.com/map/82) | ⬜ |
| DM-Skull | DM/TDM | Wackemall | [#1878](https://utcustomcontent.com/map/1878) | ⬜ |
| DM-SlimeTime | DM/DOM | cafe | [#472](https://utcustomcontent.com/map/472) | ⬜ |
| DM-SpaceArena | DM | UnrealPUGs | [#1484](https://utcustomcontent.com/map/1484) | ⬜ |
| DM-SpaceMall | DM | BUAS Y2 D&P | [#1621](https://utcustomcontent.com/map/1621) | ⬜ |
| DM-SpaceNoxx | DM | MauL | [#738](https://utcustomcontent.com/map/738) | ⬜ |
| DM-Spacer-IV | DM/TDM | KozAnd | [#1246](https://utcustomcontent.com/map/1246) | ⬜ |
| DM-SpaceStation2 | DM | Danos | [#1430](https://utcustomcontent.com/map/1430) | ⬜ |
| DM-SpaceStationLogos | DM | Danos | [#1431](https://utcustomcontent.com/map/1431) | ⬜ |
| DM-StalwartXL-UT99 | DM/TDM | Metalfist | [#592](https://utcustomcontent.com/map/592) | ⬜ |
| DM-SterlingMeyer-Chozotec | DM/TDM | aaronsolon | [#1713](https://utcustomcontent.com/map/1713) | ⬜ |
| DM-StoreUnit | DM | Genesislozenge | [#360](https://utcustomcontent.com/map/360) | ⬜ |
| DM-Structured-Hz48 | DM/ELI/TDM | Hanzo48 | [#916](https://utcustomcontent.com/map/916) | ⬜ |
| DM-Structured_UT4 | DM/TDM/ELI | northern | [#960](https://utcustomcontent.com/map/960) | ⬜ |
| DM-Sub_Zero_Sovereign2 | DM | Danos | [#1432](https://utcustomcontent.com/map/1432) | ⬜ |
| DM-Subsemi | DM/ELI/DUEL/TDM | informationoz | [#925](https://utcustomcontent.com/map/925) | ⬜ |
| DM-SubZeroSovereign | DM | Danos | [#1411](https://utcustomcontent.com/map/1411) | ⬜ |
| DM-SunTower | DM | BUAS Y2 D&P | [#1604](https://utcustomcontent.com/map/1604) | ⬜ |
| DM-Swirl | DM/TDM | TAP-CHAN | [#1163](https://utcustomcontent.com/map/1163) | ⬜ |
| DM-Synthwave | DM | Tehspycer | [#1386](https://utcustomcontent.com/map/1386) | ⬜ |
| DM-TallHall | DM | Genesislozenge | [#358](https://utcustomcontent.com/map/358) | ⬜ |
| DM-Temple-Z | DM/TDM | Genesislozenge | [#1156](https://utcustomcontent.com/map/1156) | ⬜ |
| DM-TempleTomb | DM | Genesislozenge | [#799](https://utcustomcontent.com/map/799) | ⬜ |
| DM-TheEdge(Q2DM1) | DM | Narayana | [#1224](https://utcustomcontent.com/map/1224) | ⬜ |
| DM-Trade | DM | BUAS Y2 D&P | [#721](https://utcustomcontent.com/map/721) | ⬜ |
| DM-Training-Elite | DM | MasterPlayerLoRD. | [#1302](https://utcustomcontent.com/map/1302) | ⬜ |
| DM-Training-UNG | DM | MasterPlayerLoRD. | [#293](https://utcustomcontent.com/map/293) | ⬜ |
| DM-TravisMayfield | DM/TDM | aaronsolon | [#1508](https://utcustomcontent.com/map/1508) | ⬜ |
| DM-Triple | DM | Scrumpey | [#1294](https://utcustomcontent.com/map/1294) | ⬜ |
| DM-Turbine-UT3 | DM/TDM | KozAnd | [#1661](https://utcustomcontent.com/map/1661) | ⬜ |
| DM-Turbine-ut99 | DM/TDM | Metalfist | [#346](https://utcustomcontent.com/map/346) | ⬜ |
| DM-Turbine_UT4 | DM/TDM | Fury44de | [#1419](https://utcustomcontent.com/map/1419) | ⬜ |
| DM-TurboPit | DM/TDM | Fury44de | [#1471](https://utcustomcontent.com/map/1471) | ⬜ |
| DM-Under-LE | DM | cafe | [#87](https://utcustomcontent.com/map/87) | ⬜ |
| DM-Underland-Elite | DM/ELI/TDM | MasterPlayerLoRD. | [#1309](https://utcustomcontent.com/map/1309) | ⬜ |
| DM-Underwater | DM | Danos | [#1433](https://utcustomcontent.com/map/1433) | ⬜ |
| DM-UnderwaterTemple | DM | BUAS Y2 D&P | [#1599](https://utcustomcontent.com/map/1599) | ⬜ |
| DM-UnNamed | DM/ELI/TDM/DUEL | MoxNix | [#1836](https://utcustomcontent.com/map/1836) | ⬜ |
| DM-UTWP&TF | DM | BUAS Y2 D&P | [#716](https://utcustomcontent.com/map/716) | ⬜ |
| DM-Vacant | DM/TDM/SD | NATO | [#101](https://utcustomcontent.com/map/101) | ⬜ |
| DM-Vedre | DM/DUEL | sotger | [#1689](https://utcustomcontent.com/map/1689) | ⬜ |
| DM-Verical | DM | Genesislozenge | [#556](https://utcustomcontent.com/map/556) | ⬜ |
| DM-Viridian-ut99 | DM/TDM | Metalfist | [#345](https://utcustomcontent.com/map/345) | ⬜ |
| DM-Waisten-III | DM | KozAnd | [#1874](https://utcustomcontent.com/map/1874) | ⬜ |
| DM-Waterworks | DM/TDM | Wulf | [#1804](https://utcustomcontent.com/map/1804) | ⬜ |
| DM-WeaponsLab | DM | BUAS Y2 D&P | [#730](https://utcustomcontent.com/map/730) | ⬜ |
| DM-Whatever | DM/DUEL/TDM | RicSim | [#191](https://utcustomcontent.com/map/191) | ⬜ |
| DM-Whirlpool | DM | K.r.y.p.T | [#1331](https://utcustomcontent.com/map/1331) | ⬜ |
| DM-Wu_Jin | DM/TDM | aaronsolon | [#1521](https://utcustomcontent.com/map/1521) | ⬜ |
| DM-Xayd | DM | supsun | [#1020](https://utcustomcontent.com/map/1020) | ⬜ |
| DM-xpgrind | DM | Jwells | [#1321](https://utcustomcontent.com/map/1321) | ⬜ |
| DM-YellowArena3 | DM | Genesislozenge | [#357](https://utcustomcontent.com/map/357) | ⬜ |
| DM-YihaoHe | DM/TDM | aaronsolon | [#1514](https://utcustomcontent.com/map/1514) | ⬜ |
| DM-Zebulon-Abs | DM/TDM/ELI | ransom | [#493](https://utcustomcontent.com/map/493) | ⬜ |
| DM_Brandon_test | DM/SD/CTF/iCTF/TDM | Bcreekmore11@gmail.com | [#1272](https://utcustomcontent.com/map/1272) | ⬜ |
| DM_Reactor | DM | jesperom | [#723](https://utcustomcontent.com/map/723) | ⬜ |
| dyd | DM | Zaphod54 | [#1899](https://utcustomcontent.com/map/1899) | ⬜ |
| Facemash | DM | — | [#1029](https://utcustomcontent.com/map/1029) | ⬜ |
| fsffas | DM | Zaphod54 | [#1910](https://utcustomcontent.com/map/1910) | ⬜ |
| Heatmap test build | DM | BUAS Y2 D&P | [#1626](https://utcustomcontent.com/map/1626) | ⬜ |
| Hitscan Simulator | DM | irridium77 | [#94](https://utcustomcontent.com/map/94) | ⬜ |
| Jewel | DM/TDM/DUEL | MikaelMagick | [#321](https://utcustomcontent.com/map/321) | ⬜ |
| Kendra | DM/DUEL/TDM | MikaelMagick | [#304](https://utcustomcontent.com/map/304) | ⬜ |
| KO-AW-BigTop-v8 | DM | Cube3830 | [#643](https://utcustomcontent.com/map/643) | ⬜ |
| KO-AW-Blow-v8 | DM | Cube3830 | [#644](https://utcustomcontent.com/map/644) | ⬜ |
| KO-AW-ElectroFried-v8 | DM | Cube3830 | [#645](https://utcustomcontent.com/map/645) | ⬜ |
| KO-AW-FANtastic-v8 | DM | Cube3830 | [#646](https://utcustomcontent.com/map/646) | ⬜ |
| KO-AW-Hell-v8 | DM | Cube3830 | [#647](https://utcustomcontent.com/map/647) | ⬜ |
| KO-AW-SkyArenaTest-v8 | DM | Cube3830 | [#648](https://utcustomcontent.com/map/648) | ⬜ |
| Moscow: Suicide Slide | DM | LastPhotograph | [#504](https://utcustomcontent.com/map/504) | ⬜ |
| NeoDM17 | DM | miloolim | [#1266](https://utcustomcontent.com/map/1266) | ⬜ |
| OutBlack | DM/DUEL/TDM | denver | [#1805](https://utcustomcontent.com/map/1805) | ⬜ |
| OutBlackout | DM/TDM | denver | [#1846](https://utcustomcontent.com/map/1846) | ⬜ |
| Rankin-SDOM | DM | cafe | [#469](https://utcustomcontent.com/map/469) | ⬜ |
| Rankin-Test | DM/TDM | KozAnd | [#1276](https://utcustomcontent.com/map/1276) | ⬜ |
| Rocketfall | DM | dc | [#1039](https://utcustomcontent.com/map/1039) | ⬜ |
| Runic | DM/TDM | NATO | [#359](https://utcustomcontent.com/map/359) | ⬜ |
| Serkay | DM | I3uZzeR | [#1007](https://utcustomcontent.com/map/1007) | ⬜ |
| Shaft2 | DM/DUEL | Ue4adept | [#353](https://utcustomcontent.com/map/353) | ⬜ |
| Shrouded | DM/ELI/DUEL/TDM/SD | EnticingBanana | [#1581](https://utcustomcontent.com/map/1581) | ⬜ |
| Sunny Desert | DM/AS/SD/DUEL | Konradkh | [#739](https://utcustomcontent.com/map/739) | ⬜ |
| Tech Marauders | DM | Tigrah2k | [#516](https://utcustomcontent.com/map/516) | ⬜ |
| Temple SDOM | DM/DOM | cafe | [#470](https://utcustomcontent.com/map/470) | ⬜ |
| test | DM | JAKMC | [#1870](https://utcustomcontent.com/map/1870) | ⬜ |
| TestMap | DM | Danos | [#1389](https://utcustomcontent.com/map/1389) | ⬜ |
| Throne Room | DM | Formosan.Lost | [#1317](https://utcustomcontent.com/map/1317) | ⬜ |
| TrainingDay | DM | MoxNix | [#620](https://utcustomcontent.com/map/620) | ⬜ |
| UTBR-TestMap | DM | Jwells | [#1355](https://utcustomcontent.com/map/1355) | ⬜ |
| xsd | DM/DUEL | 87swr87 | [#308](https://utcustomcontent.com/map/308) | ⬜ |

</details>

<details>
<summary><b>Team Deathmatch (TDM)</b> — 157 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| Architect Arena: Canyon | TDM | Loeizd | [#787](https://utcustomcontent.com/map/787) | ⬜ |
| DM - The Flame Station | TDM/DM | DeliciousAgony | [#1557](https://utcustomcontent.com/map/1557) | ⬜ |
| DM AW NukeTower | TDM/DM | Captain_Wetshat | [#1918](https://utcustomcontent.com/map/1918) | ⬜ |
| DM Starcade | TDM/DM | Seamen_Vacuum | [#1916](https://utcustomcontent.com/map/1916) | ⬜ |
| DM-Akbal | TDM/ELI/DM | garuDa | [#110](https://utcustomcontent.com/map/110) | ⬜ |
| DM-AlecTryan | TDM/DM | aaronsolon | [#1493](https://utcustomcontent.com/map/1493) | ⬜ |
| DM-AlexHoffmeyer | TDM/DM | aaronsolon | [#1501](https://utcustomcontent.com/map/1501) | ⬜ |
| DM-Alienation | TDM/DM | LIANDRI CORP. | [#1998](https://utcustomcontent.com/map/1998) | ⬜ |
| DM-Amped | TDM/ELI/DM | the_hack | [#274](https://utcustomcontent.com/map/274) | ⬜ |
| DM-AndrePopovitch | TDM/DM | aaronsolon | [#1495](https://utcustomcontent.com/map/1495) | ⬜ |
| DM-ArcaneTemple-UT99 | TDM/DM | Metalfist | [#563](https://utcustomcontent.com/map/563) | ⬜ |
| DM-AW-KillingGrounds-V4 | TDM/DM | Captain_Wetshat | [#1923](https://utcustomcontent.com/map/1923) | ⬜ |
| DM-Badia | TDM/DM | leox94 | [#1446](https://utcustomcontent.com/map/1446) | ⬜ |
| DM-BioLabs | TDM/DM | BUAS Y2 D&P | [#1615](https://utcustomcontent.com/map/1615) | ⬜ |
| DM-Blaster | TDM/DM/ELI | BloodK1nG | [#271](https://utcustomcontent.com/map/271) | ⬜ |
| DM-BloodCovenant | TDM/ELI/DM/DUEL | supsun | [#386](https://utcustomcontent.com/map/386) | ⬜ |
| DM-Brutal | TDM/DM | LIANDRI CORP. | [#2051](https://utcustomcontent.com/map/2051) | ⬜ |
| DM-Campgrounds-G1E | TDM/DUEL/DM | Guyver1 | [#195](https://utcustomcontent.com/map/195) | ⬜ |
| DM-Ceres3 | TDM/DM | Genesislozenge | [#1199](https://utcustomcontent.com/map/1199) | ⬜ |
| DM-Cheops Remastered | TDM/DUEL/ELI/DM | Mogno | [#973](https://utcustomcontent.com/map/973) | ⬜ |
| DM-Chill-Elite | TDM/ELI/DM/DUEL | MasterPlayerLoRD. | [#1277](https://utcustomcontent.com/map/1277) | ⬜ |
| DM-Chill_ORB | TDM | supsun | [#765](https://utcustomcontent.com/map/765) | ⬜ |
| DM-Chiller | TDM/DM | KozAnd | [#1248](https://utcustomcontent.com/map/1248) | ⬜ |
| DM-Cipe | TDM/DM/ELI | BloodK1nG | [#1660](https://utcustomcontent.com/map/1660) | ⬜ |
| DM-Codex-UT99 | TDM/DM | Metalfist | [#568](https://utcustomcontent.com/map/568) | ⬜ |
| DM-Conveyor-UT99 | TDM/DM | Metalfist | [#569](https://utcustomcontent.com/map/569) | ⬜ |
| DM-CTE-Lanscapst | TDM/DUEL/DM | sereau | [#511](https://utcustomcontent.com/map/511) | ⬜ |
| DM-DanielSkolnick | TDM/DM | aaronsolon | [#1494](https://utcustomcontent.com/map/1494) | ⬜ |
| DM-DeathFan-U1 | TDM/DM | Metalfist | [#571](https://utcustomcontent.com/map/571) | ⬜ |
| DM-Deck11 | TDM/DM/SD | m-mouse | [#1023](https://utcustomcontent.com/map/1023) | ⬜ |
| DM-Deck16-UT99 | TDM/DM | Metalfist | [#573](https://utcustomcontent.com/map/573) | ⬜ |
| DM-Deckdeck | TDM/DM/DUEL | MrBig | [#1468](https://utcustomcontent.com/map/1468) | ⬜ |
| DM-DeckStyleTraining | TDM/SD/DM/DUEL | m-mouse | [#1025](https://utcustomcontent.com/map/1025) | ⬜ |
| DM-Detox | TDM/DUEL/DM | BloodK1nG | [#1909](https://utcustomcontent.com/map/1909) | ⬜ |
| DM-Devolve | TDM/DUEL/ELI/DM | MasterPlayerLoRD. | [#1854](https://utcustomcontent.com/map/1854) | ⬜ |
| DM-Elucidation | TDM/DUEL/ELI/DM | niver | [#1650](https://utcustomcontent.com/map/1650) | ⬜ |
| DM-EternalTemple | TDM/DM/ELI | supsun | [#325](https://utcustomcontent.com/map/325) | ⬜ |
| DM-EthanMoll | TDM/DM | aaronsolon | [#1519](https://utcustomcontent.com/map/1519) | ⬜ |
| DM-Ethos | TDM/ELI/DM/DUEL | FXTR4 | [#1310](https://utcustomcontent.com/map/1310) | ⬜ |
| DM-Exo | TDM/TSD/DM | tidu | [#299](https://utcustomcontent.com/map/299) | ⬜ |
| DM-Exploration | TDM/SD/DUEL/DM | SymphonyheLL | [#383](https://utcustomcontent.com/map/383) | ⬜ |
| DM-Faze | TDM/DM/ELI | barsam2 | [#1516](https://utcustomcontent.com/map/1516) | ⬜ |
| DM-Fear-and-Loathing | TDM/DM | LIANDRI CORP. | [#1955](https://utcustomcontent.com/map/1955) | ⬜ |
| DM-Fearless | TDM/DUEL/DM/ELI | barsam2 | [#107](https://utcustomcontent.com/map/107) | ⬜ |
| DM-Flustered-LE | TDM/DM | KozAnd | [#1629](https://utcustomcontent.com/map/1629) | ⬜ |
| DM-ForWhomTheBellTolls | TDM/ELI/DM | MoxNix | [#1963](https://utcustomcontent.com/map/1963) | ⬜ |
| DM-Fractal-UT99 | TDM/DM | Metalfist | [#574](https://utcustomcontent.com/map/574) | ⬜ |
| DM-Fuel | TDM/DM/DUEL/ELI | Hwy645Hitman | [#1100](https://utcustomcontent.com/map/1100) | ⬜ |
| DM-G1_NP | TDM/DM | zzzpg | [#1238](https://utcustomcontent.com/map/1238) | ⬜ |
| DM-Galaxy1 | TDM/DM | BUAS Y2 D&P | [#718](https://utcustomcontent.com/map/718) | ⬜ |
| DM-Garrison | TDM/DM | Flikswich | [#1969](https://utcustomcontent.com/map/1969) | ⬜ |
| DM-GhostTown | TDM/ELI/DM | Gh0stLicH | [#1036](https://utcustomcontent.com/map/1036) | ⬜ |
| DM-Gigaplex | TDM/DM | LIANDRI CORP. | [#1906](https://utcustomcontent.com/map/1906) | ⬜ |
| DM-Gothic-UT99 | TDM/DM | Metalfist | [#575](https://utcustomcontent.com/map/575) | ⬜ |
| DM-Grotto | TDM/DUEL/DM | the_hack | [#555](https://utcustomcontent.com/map/555) | ⬜ |
| DM-Hackillies | TDM/ELI/DM | the_hack | [#518](https://utcustomcontent.com/map/518) | ⬜ |
| DM-Hazard | TDM/DUEL | Flikswich | [#1197](https://utcustomcontent.com/map/1197) | ⬜ |
| DM-HyperBlast-UT99 | TDM/DM | Metalfist | [#344](https://utcustomcontent.com/map/344) | ⬜ |
| DM-Ian | TDM/DM | raster | [#1296](https://utcustomcontent.com/map/1296) | ⬜ |
| DM-Ironic | TDM/DM/DUEL | Manta | [#1841](https://utcustomcontent.com/map/1841) | ⬜ |
| DM-IsaacHouston | TDM/DM | aaronsolon | [#1500](https://utcustomcontent.com/map/1500) | ⬜ |
| DM-JacksonJohnson-TempleO | TDM/DM | aaronsolon | [#1725](https://utcustomcontent.com/map/1725) | ⬜ |
| DM-JakeJordan | TDM/DM | aaronsolon | [#1507](https://utcustomcontent.com/map/1507) | ⬜ |
| DM-Jazz | TDM/DM | raster | [#1314](https://utcustomcontent.com/map/1314) | ⬜ |
| DM-Jumper | TDM/DM | sotger | [#1574](https://utcustomcontent.com/map/1574) | ⬜ |
| DM-Lathe | TDM/DM/DUEL | the_hack | [#387](https://utcustomcontent.com/map/387) | ⬜ |
| DM-LeoKim | TDM/DM | aaronsolon | [#1499](https://utcustomcontent.com/map/1499) | ⬜ |
| DM-Liandri-UT99 | TDM/DM | Metalfist | [#579](https://utcustomcontent.com/map/579) | ⬜ |
| DM-LiftTraining | TDM/DM | m-mouse | [#1180](https://utcustomcontent.com/map/1180) | ⬜ |
| DM-Malevolence | TDM/DM/DUEL/ELI | MoxNix | [#165](https://utcustomcontent.com/map/165) | ⬜ |
| DM-Malevolence-UT99 | TDM/DM | Metalfist | [#580](https://utcustomcontent.com/map/580) | ⬜ |
| DM-MarkLunetta | TDM/DM | aaronsolon | [#1518](https://utcustomcontent.com/map/1518) | ⬜ |
| DM-Meridian | TDM/ELI/DM | jrrtokin | [#1213](https://utcustomcontent.com/map/1213) | ⬜ |
| DM-MinshenLi | TDM/DM | aaronsolon | [#1498](https://utcustomcontent.com/map/1498) | ⬜ |
| DM-Moon_Patrol | TDM/DOM/DM | GSC | [#967](https://utcustomcontent.com/map/967) | ⬜ |
| DM-Morpheus-ChongV27 | TDM/DM | Narayana | [#1228](https://utcustomcontent.com/map/1228) | ⬜ |
| DM-MorpheusPhönix_UT4 | TDM/DM | Fury44de | [#1349](https://utcustomcontent.com/map/1349) | ⬜ |
| DM-Neo | TDM/DM | Flikswich | [#1871](https://utcustomcontent.com/map/1871) | ⬜ |
| DM-Nitro | TDM/DM/ELI/DUEL | MoxNix | [#168](https://utcustomcontent.com/map/168) | ⬜ |
| DM-Oblivion-UT99 | TDM/DM | Metalfist | [#585](https://utcustomcontent.com/map/585) | ⬜ |
| DM-Outpost TDM | TDM | Flikswich | [#1028](https://utcustomcontent.com/map/1028) | ⬜ |
| DM-Overlord-Abs | TDM/DM/ELI | ransom | [#492](https://utcustomcontent.com/map/492) | ⬜ |
| DM-OverlordTDM | TDM | Flikswich | [#1167](https://utcustomcontent.com/map/1167) | ⬜ |
| DM-Pandemonium | TDM/ELI | Heresiarch | [#214](https://utcustomcontent.com/map/214) | ⬜ |
| DM-Peak | TDM/DUEL/DM/SD/TSD | chonglee | [#309](https://utcustomcontent.com/map/309) | ⬜ |
| DM-Peak-UT99 | TDM/DM | Metalfist | [#586](https://utcustomcontent.com/map/586) | ⬜ |
| DM-Phobos | TDM/DUEL/DM/ELI | MoxNix | [#173](https://utcustomcontent.com/map/173) | ⬜ |
| DM-Phobos-UT99 | TDM/DM | Metalfist | [#587](https://utcustomcontent.com/map/587) | ⬜ |
| DM-PhobosGhost vI | TDM/DM | Fury44de | [#1363](https://utcustomcontent.com/map/1363) | ⬜ |
| DM-Pilgrim | TDM/DM | tidu | [#210](https://utcustomcontent.com/map/210) | ⬜ |
| DM-Platforms | TDM/DM/DOM | twigs | [#943](https://utcustomcontent.com/map/943) | ⬜ |
| DM-PModern | TDM/DM | raster | [#1297](https://utcustomcontent.com/map/1297) | ⬜ |
| DM-Polar War | TDM/DM | Wackemall | [#1825](https://utcustomcontent.com/map/1825) | ⬜ |
| DM-PowerPlant | TDM/SD/DM/DUEL | SymphonyheLL | [#382](https://utcustomcontent.com/map/382) | ⬜ |
| DM-Pressure-UT99 | TDM/DM | Metalfist | [#588](https://utcustomcontent.com/map/588) | ⬜ |
| DM-Pure (Reupload) (Fix) | TDM/ELI/DUEL/DM | MasterPlayerLoRD. | [#1837](https://utcustomcontent.com/map/1837) | ⬜ |
| DM-Quest | TDM/DUEL/DM/ELI | ransom | [#488](https://utcustomcontent.com/map/488) | ⬜ |
| DM-Resident | TDM/DM | LIANDRI CORP. | [#1814](https://utcustomcontent.com/map/1814) | ⬜ |
| DM-Retro2 | TDM/DM | Onikage. | [#921](https://utcustomcontent.com/map/921) | ⬜ |
| DM-S22-AidanNannini | TDM/DM | aaronsolon | [#1705](https://utcustomcontent.com/map/1705) | ⬜ |
| DM-S22-ChrisAntrim-Mid-ie | TDM/DM | aaronsolon | [#1712](https://utcustomcontent.com/map/1712) | ⬜ |
| DM-S22-ConnorMiller-Bazaa | TDM/DM | aaronsolon | [#1739](https://utcustomcontent.com/map/1739) | ⬜ |
| DM-S22-DrewGuardado | TDM/DM | aaronsolon | [#1711](https://utcustomcontent.com/map/1711) | ⬜ |
| DM-S22-DustinOdeh-BoxFren | TDM/DM | aaronsolon | [#1708](https://utcustomcontent.com/map/1708) | ⬜ |
| DM-S22-JackBruce-Stadium | TDM/DM | aaronsolon | [#1706](https://utcustomcontent.com/map/1706) | ⬜ |
| DM-S22-JamiPiper-Ruins-Wi | TDM/DM | aaronsolon | [#1730](https://utcustomcontent.com/map/1730) | ⬜ |
| DM-S22-JimmyChen-Caste | TDM/DM | aaronsolon | [#1736](https://utcustomcontent.com/map/1736) | ⬜ |
| DM-S22-JustinDenard-Islan | TDM/DM | aaronsolon | [#1718](https://utcustomcontent.com/map/1718) | ⬜ |
| DM-S22-LyndsayMohr-Stakes | TDM/DM | aaronsolon | [#1707](https://utcustomcontent.com/map/1707) | ⬜ |
| DM-S22-MarshallGaines | TDM/DM | aaronsolon | [#1720](https://utcustomcontent.com/map/1720) | ⬜ |
| DM-S22-MathiasStoecker-Cr | TDM/DM | aaronsolon | [#1729](https://utcustomcontent.com/map/1729) | ⬜ |
| DM-S22-MikeDarnell-PitFig | TDM/DM | aaronsolon | [#1724](https://utcustomcontent.com/map/1724) | ⬜ |
| DM-S22-MilesGonzales-Junc | TDM/DM | aaronsolon | [#1737](https://utcustomcontent.com/map/1737) | ⬜ |
| DM-S22-RemyStreichenberge | TDM/DM | aaronsolon | [#1740](https://utcustomcontent.com/map/1740) | ⬜ |
| DM-S22-ShiminSun-Plaza | TDM/DM | aaronsolon | [#1741](https://utcustomcontent.com/map/1741) | ⬜ |
| DM-S22-SpencerSurbrook-Qu | TDM/DM | aaronsolon | [#1728](https://utcustomcontent.com/map/1728) | ⬜ |
| DM-Sanctuary_UT3 | TDM/DM/ELI | madandy | [#2025](https://utcustomcontent.com/map/2025) | ⬜ |
| DM-Sentinel_UT3 | TDM/DM/ELI | madandy | [#2014](https://utcustomcontent.com/map/2014) | ⬜ |
| DM-Shrapnel-UT99 | TDM/DM | Metalfist | [#590](https://utcustomcontent.com/map/590) | ⬜ |
| DM-Sidcastle | TDM/DM | phantaci | [#1159](https://utcustomcontent.com/map/1159) | ⬜ |
| DM-Sniper | TDM/DM/DUEL | bohnonloso321 | [#809](https://utcustomcontent.com/map/809) | ⬜ |
| DM-Solo-NoDoors | TDM | dc | [#1005](https://utcustomcontent.com/map/1005) | ⬜ |
| DM-SpaceNoxx-UT99 | TDM/DM | Metalfist | [#591](https://utcustomcontent.com/map/591) | ⬜ |
| DM-SSDD | TDM/DM | LIANDRI CORP. | [#1985](https://utcustomcontent.com/map/1985) | ⬜ |
| DM-Steward | TDM/DM/ELI | tidu | [#208](https://utcustomcontent.com/map/208) | ⬜ |
| DM-Structured | TDM/DM/ELI | garuDa | [#989](https://utcustomcontent.com/map/989) | ⬜ |
| DM-Sunken_CityV1 | TDM/DM | Bah_Mee | [#1030](https://utcustomcontent.com/map/1030) | ⬜ |
| DM-Swirl_Alpha | TDM/DM | TAP-CHAN | [#990](https://utcustomcontent.com/map/990) | ⬜ |
| DM-Technomancy | TDM/DM | Bah_Mee | [#1809](https://utcustomcontent.com/map/1809) | ⬜ |
| DM-Tefnut | TDM | basaltimagery | [#1686](https://utcustomcontent.com/map/1686) | ⬜ |
| DM-Tempest | TDM | Flikswich | [#1666](https://utcustomcontent.com/map/1666) | ⬜ |
| DM-Tempest-UT99 | TDM/DM | Metalfist | [#593](https://utcustomcontent.com/map/593) | ⬜ |
| DM-Temple | TDM/DM | Wackemall | [#1853](https://utcustomcontent.com/map/1853) | ⬜ |
| DM-Temple-IV | TDM/DM | KozAnd | [#1160](https://utcustomcontent.com/map/1160) | ⬜ |
| DM-TokaraForest-UT2004 | TDM/DM/ELI/DUEL | MoxNix | [#790](https://utcustomcontent.com/map/790) | ⬜ |
| DM-Tundra-U1 | TDM/DM | Metalfist | [#572](https://utcustomcontent.com/map/572) | ⬜ |
| DM-TylerMerlino | TDM/DM | aaronsolon | [#1496](https://utcustomcontent.com/map/1496) | ⬜ |
| DM-TylerWilcoxson | TDM/DM | aaronsolon | [#1520](https://utcustomcontent.com/map/1520) | ⬜ |
| DM-UTrek | TDM/DM | Genesislozenge | [#1188](https://utcustomcontent.com/map/1188) | ⬜ |
| DM-Vaevictis Asmadi | TDM/DM/ELI | AOClan | [#1260](https://utcustomcontent.com/map/1260) | ⬜ |
| DM-Vaevictis_Asmadi | TDM/ELI/DM | Mondogrunday | [#1259](https://utcustomcontent.com/map/1259) | ⬜ |
| DM-Vats | TDM/DM/ELI/DUEL | N1kl8t | [#1042](https://utcustomcontent.com/map/1042) | ⬜ |
| DM-VoltHammer | TDM/DM | Fury44de | [#1324](https://utcustomcontent.com/map/1324) | ⬜ |
| DM-Wasteworks_01 | TDM/DM | Wulf | [#1622](https://utcustomcontent.com/map/1622) | ⬜ |
| DM-Zeto-UT99 | TDM/DM | Metalfist | [#594](https://utcustomcontent.com/map/594) | ⬜ |
| Facility17 | TDM/DUEL/DM | jdbener | [#196](https://utcustomcontent.com/map/196) | ⬜ |
| ff | TDM | UnrealPUGs | [#249](https://utcustomcontent.com/map/249) | ⬜ |
| HelmesField Palace | TDM/DM | Red3emerdude | [#2009](https://utcustomcontent.com/map/2009) | ⬜ |
| Hitscan simulator | TDM | — | [#1757](https://utcustomcontent.com/map/1757) | ⬜ |
| Inpost23 | TDM/DM/DUEL | KozAnd | [#1218](https://utcustomcontent.com/map/1218) | ⬜ |
| Mythic | TDM/DM/DUEL | Heresiarch | [#1579](https://utcustomcontent.com/map/1579) | ⬜ |
| ORB-RisingSun-Prototype | TDM | supsun | [#862](https://utcustomcontent.com/map/862) | ⬜ |
| Over | TDM/ELI/DM | dc | [#802](https://utcustomcontent.com/map/802) | ⬜ |
| SpaceWarshipNo.7 | TDM/DM | Jrprank | [#892](https://utcustomcontent.com/map/892) | ⬜ |
| StalwartXL | TDM/DM/ELI | dc | [#1146](https://utcustomcontent.com/map/1146) | ⬜ |
| TDM-Khonox | TDM | BUAS Y2 D&P | [#1611](https://utcustomcontent.com/map/1611) | ⬜ |
| Test_map | TDM/DUEL/DM | UnrealPUGs | [#58](https://utcustomcontent.com/map/58) | ⬜ |

</details>

<details>
<summary><b>Duel (DUEL)</b> — 85 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| Abandoned Shelter (b1) | DUEL | fht | [#632](https://utcustomcontent.com/map/632) | ⬜ |
| Alanis | DUEL | dc | [#945](https://utcustomcontent.com/map/945) | ⬜ |
| CTF-Revenge-LE102 | DUEL/CTF | firebird | [#306](https://utcustomcontent.com/map/306) | ⬜ |
| DM-101 | DUEL/SD/TDM/DM/ELI | MoxNix | [#1394](https://utcustomcontent.com/map/1394) | ⬜ |
| DM-1on1-Flux_UT4 | DUEL/DM | madandy | [#2011](https://utcustomcontent.com/map/2011) | ⬜ |
| DM-1on1-Oceanic_UT4 | DUEL/DM | madandy | [#1693](https://utcustomcontent.com/map/1693) | ⬜ |
| DM-Aerowalk | DUEL | MrBig | [#1733](https://utcustomcontent.com/map/1733) | ⬜ |
| DM-Agony | DUEL/TDM/ELI/DM | MoxNix | [#413](https://utcustomcontent.com/map/413) | ⬜ |
| DM-Agony-Elite | DUEL/DM/ELI/TDM | MasterPlayerLoRD. | [#1287](https://utcustomcontent.com/map/1287) | ⬜ |
| DM-Albatross | DUEL/TDM/DM | Manta | [#1887](https://utcustomcontent.com/map/1887) | ⬜ |
| DM-Archilles | DUEL/DM/TDM | Manta | [#1888](https://utcustomcontent.com/map/1888) | ⬜ |
| DM-ASDF-IV | DUEL | KozAnd | [#1263](https://utcustomcontent.com/map/1263) | ⬜ |
| DM-Backspace-SE | DUEL/DM/ELI/TDM | niver | [#1340](https://utcustomcontent.com/map/1340) | ⬜ |
| DM-BlackRock | DUEL/TDM/DM/SD | SymphonyheLL | [#355](https://utcustomcontent.com/map/355) | ⬜ |
| DM-BoneBone | DUEL | Chatouille | [#1315](https://utcustomcontent.com/map/1315) | ⬜ |
| DM-Campgrounds | DUEL | Manta | [#1842](https://utcustomcontent.com/map/1842) | ⬜ |
| DM-Campgrounds-Elite | DUEL/TDM/DM/ELI | MasterPlayerLoRD. | [#1284](https://utcustomcontent.com/map/1284) | ⬜ |
| DM-ChatoPractice1 | DUEL/TDM/DM | Chatouille | [#759](https://utcustomcontent.com/map/759) | ⬜ |
| DM-Cheops | DUEL/DM/ELI/TDM | MoxNix | [#415](https://utcustomcontent.com/map/415) | ⬜ |
| DM-Cheops-UT4 | DUEL/ELI/DM/TDM | [PHX]Big_Deal | [#98](https://utcustomcontent.com/map/98) | ⬜ |
| DM-Coma | DUEL | insomnaut  | [#177](https://utcustomcontent.com/map/177) | ⬜ |
| DM-Compressed_CE | DUEL/ELI/TDM/DM | madandy | [#2012](https://utcustomcontent.com/map/2012) | ⬜ |
| DM-Conflux | DUEL/DM | Scinbed | [#326](https://utcustomcontent.com/map/326) | ⬜ |
| DM-Corrupted | DUEL | Flikswich | [#1962](https://utcustomcontent.com/map/1962) | ⬜ |
| DM-Deck16-3 | DUEL/TDM/ELI/DM | MoxNix | [#788](https://utcustomcontent.com/map/788) | ⬜ |
| DM-Deep | DUEL/ELI/DM | — | [#805](https://utcustomcontent.com/map/805) | ⬜ |
| DM-Deserted | DUEL/ELI/DM/TDM | MoxNix | [#1810](https://utcustomcontent.com/map/1810) | ⬜ |
| dm-distance | DUEL/DM | joellll | [#919](https://utcustomcontent.com/map/919) | ⬜ |
| DM-Doolz | DUEL/TDM/DM/ELI | irridium77 | [#1561](https://utcustomcontent.com/map/1561) | ⬜ |
| DM-DyingSun | DUEL | the_hack | [#186](https://utcustomcontent.com/map/186) | ⬜ |
| DM-Edge | DUEL | — | [#327](https://utcustomcontent.com/map/327) | ⬜ |
| DM-Erase_V2 | DUEL/ELI | Flikswich | [#902](https://utcustomcontent.com/map/902) | ⬜ |
| DM-Fervor | DUEL | Flikswich | [#229](https://utcustomcontent.com/map/229) | ⬜ |
| DM-Gestalt | DUEL/ELI/TDM/DM | madandy | [#2017](https://utcustomcontent.com/map/2017) | ⬜ |
| DM-Goop! | DUEL/DM/TDM | Wackemall | [#1796](https://utcustomcontent.com/map/1796) | ⬜ |
| DM-Grendel | DUEL/DM/TDM/ELI | niver | [#1633](https://utcustomcontent.com/map/1633) | ⬜ |
| DM-Grendelkeep | DUEL/DM | Manta | [#1856](https://utcustomcontent.com/map/1856) | ⬜ |
| DM-Hackfire | DUEL | the_hack | [#449](https://utcustomcontent.com/map/449) | ⬜ |
| DM-HacksDeck | DUEL/TDM | the_hack | [#284](https://utcustomcontent.com/map/284) | ⬜ |
| DM-Haruspex | DUEL | Heresiarch#2595 | [#41](https://utcustomcontent.com/map/41) | ⬜ |
| DM-Hotswap | DUEL | Flikswich | [#1117](https://utcustomcontent.com/map/1117) | ⬜ |
| DM-iDoma | DUEL/TDM/DM | DarkHell | [#1905](https://utcustomcontent.com/map/1905) | ⬜ |
| DM-Intercept-UNG | DUEL/TDM/DM | MasterPlayerLoRD. | [#287](https://utcustomcontent.com/map/287) | ⬜ |
| DM-Intercept-UTA | DUEL/TDM/ELI/DM | UTCC Content Admin | [#228](https://utcustomcontent.com/map/228) | ⬜ |
| DM-LDK | DUEL/DM/TDM | crocopede | [#111](https://utcustomcontent.com/map/111) | ⬜ |
| DM-Lopo | DUEL | TreJAM | [#188](https://utcustomcontent.com/map/188) | ⬜ |
| DM-Mojo | DUEL/TDM/ELI/DM | MoxNix | [#446](https://utcustomcontent.com/map/446) | ⬜ |
| DM-Mountain Outpost | DUEL/TDM/DM | Wackemall | [#1794](https://utcustomcontent.com/map/1794) | ⬜ |
| DM-Mythic | DUEL | phantaci | [#1578](https://utcustomcontent.com/map/1578) | ⬜ |
| DM-NaliCave_Shellv3 | DUEL/DOM/ELI/DM/TDM | N1kl8t | [#949](https://utcustomcontent.com/map/949) | ⬜ |
| DM-Nine | DUEL/DM | tidu | [#211](https://utcustomcontent.com/map/211) | ⬜ |
| DM-Node | DUEL/ELI/TDM/DM | N1kl8t | [#1009](https://utcustomcontent.com/map/1009) | ⬜ |
| DM-Ochre | DUEL/TDM/DM | Genesislozenge | [#1179](https://utcustomcontent.com/map/1179) | ⬜ |
| DM-Optimal | DUEL/TDM/DM | wertandrew | [#197](https://utcustomcontent.com/map/197) | ⬜ |
| DM-Outlands | DUEL/DM/TDM | TAP-CHAN | [#1174](https://utcustomcontent.com/map/1174) | ⬜ |
| DM-QDM16 | DUEL/TDM/DM | DarkHell | [#408](https://utcustomcontent.com/map/408) | ⬜ |
| dm-qwaerowalk | DUEL/DM | joellll | [#207](https://utcustomcontent.com/map/207) | ⬜ |
| DM-Qwerty | DUEL/DM/TDM | sotger | [#1463](https://utcustomcontent.com/map/1463) | ⬜ |
| DM-Relic | DUEL/TDM/DM | BloodK1nG | [#1869](https://utcustomcontent.com/map/1869) | ⬜ |
| DM-Richocet | DUEL/DM/TDM | barsam2 | [#1634](https://utcustomcontent.com/map/1634) | ⬜ |
| DM-RisingSun | DUEL/ELI/TDM/DM | barsam2 | [#108](https://utcustomcontent.com/map/108) | ⬜ |
| DM-RisingSun-Elite | DUEL/ELI/DM/TDM | MasterPlayerLoRD. | [#1285](https://utcustomcontent.com/map/1285) | ⬜ |
| DM-River | DUEL/TDM/DM | barsam2 | [#1651](https://utcustomcontent.com/map/1651) | ⬜ |
| DM-Sateca | DUEL/DM | Flikswich | [#1960](https://utcustomcontent.com/map/1960) | ⬜ |
| DM-Sentinel-UNG | DUEL/DM/TDM/ELI | MasterPlayerLoRD. | [#292](https://utcustomcontent.com/map/292) | ⬜ |
| DM-Shaft | DUEL | the_hack | [#300](https://utcustomcontent.com/map/300) | ⬜ |
| DM-ShaftArena1 | DUEL | Flikswich | [#1325](https://utcustomcontent.com/map/1325) | ⬜ |
| DM-SpaceGallery | DUEL/DM/TDM/ELI | BUAS Y2 D&P | [#677](https://utcustomcontent.com/map/677) | ⬜ |
| DM-SpaceNoxx_UT4 | DUEL/DM/ELI/TDM | madandy | [#2015](https://utcustomcontent.com/map/2015) | ⬜ |
| DM-Stalwart-XL | DUEL/DM/ELI/DOM/TDM | MoxNix | [#994](https://utcustomcontent.com/map/994) | ⬜ |
| DM-SubterraneanComplex | DUEL/DM/TDM | BUAS Y2 D&P | [#1614](https://utcustomcontent.com/map/1614) | ⬜ |
| DM-SuperFantasmic | DUEL | — | [#302](https://utcustomcontent.com/map/302) | ⬜ |
| DM-TestMap_01 | DUEL/DM | Wulf | [#1448](https://utcustomcontent.com/map/1448) | ⬜ |
| DM-TheCampGroundsQ3DM6 | DUEL/DM/TDM | Copperman | [#1549](https://utcustomcontent.com/map/1549) | ⬜ |
| DM-TinyDeck | DUEL | the_hack | [#338](https://utcustomcontent.com/map/338) | ⬜ |
| DM-Trash | DUEL/DM/TDM | KozAnd | [#1043](https://utcustomcontent.com/map/1043) | ⬜ |
| DM-TreJAM | DUEL/DM | MaCSyS | [#2002](https://utcustomcontent.com/map/2002) | ⬜ |
| DM-UnrealArena | DUEL/DM/TDM | DarkHell | [#410](https://utcustomcontent.com/map/410) | ⬜ |
| DM-UnrealMap_01 | DUEL/DM | Wulf | [#1476](https://utcustomcontent.com/map/1476) | ⬜ |
| DM_NaliCave_Shell_V2 | DUEL/DM/TDM/ELI | N1kl8t | [#930](https://utcustomcontent.com/map/930) | ⬜ |
| Eni | DUEL/TDM | rePete | [#187](https://utcustomcontent.com/map/187) | ⬜ |
| Erase | DUEL | rePete | [#115](https://utcustomcontent.com/map/115) | ⬜ |
| Eternal | DUEL | Heresiarch | [#1768](https://utcustomcontent.com/map/1768) | ⬜ |
| Refresh | DUEL | — | [#301](https://utcustomcontent.com/map/301) | ⬜ |
| Shaft2second | DUEL/DM | Ue4adept | [#513](https://utcustomcontent.com/map/513) | ⬜ |

</details>

<details>
<summary><b>Elimination (ELI)</b> — 84 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| Agents of Oblivion | ELI/DM | AOClan | [#1339](https://utcustomcontent.com/map/1339) | ⬜ |
| Alpha | ELI/DUEL/TDM/DM | niver | [#1316](https://utcustomcontent.com/map/1316) | ⬜ |
| DM-Achillies-UT2004 | ELI/DM | — | [#503](https://utcustomcontent.com/map/503) | ⬜ |
| DM-Ages | ELI | KozAnd | [#2008](https://utcustomcontent.com/map/2008) | ⬜ |
| DM-Ancientlost | ELI/TDM/DUEL/DM | irridium77 | [#215](https://utcustomcontent.com/map/215) | ⬜ |
| DM-Andok_UT4_Shell | ELI/TDM/DM | northern | [#1171](https://utcustomcontent.com/map/1171) | ⬜ |
| DM-Angela77 | ELI | AOClan | [#1126](https://utcustomcontent.com/map/1126) | ⬜ |
| DM-Arsenal_UT3 | ELI/TDM/DM | madandy | [#2023](https://utcustomcontent.com/map/2023) | ⬜ |
| DM-ASDF-Elite | ELI/DM/DUEL | MasterPlayerLoRD. | [#1282](https://utcustomcontent.com/map/1282) | ⬜ |
| DM-ASDF-Revamp | ELI/DUEL/TDM/DM/DOM | informationoz | [#853](https://utcustomcontent.com/map/853) | ⬜ |
| DM-Bitcoin | ELI | AOClan | [#1461](https://utcustomcontent.com/map/1461) | ⬜ |
| DM-Bleak | ELI | AOClan | [#1306](https://utcustomcontent.com/map/1306) | ⬜ |
| DM-Bones | ELI/DM/DUEL/TDM | MasterPlayerLoRD. | [#1834](https://utcustomcontent.com/map/1834) | ⬜ |
| DM-Campgrounds-LE | ELI/DM | cafe | [#83](https://utcustomcontent.com/map/83) | ⬜ |
| DM-Campgrounds-PRO-ESL | ELI/DUEL/DM/TDM | MasterPlayerLoRD. | [#1011](https://utcustomcontent.com/map/1011) | ⬜ |
| DM-Cheops-2025 | ELI/DUEL/TDM | MoxNix | [#1958](https://utcustomcontent.com/map/1958) | ⬜ |
| DM-Cheops-Elite | ELI | MasterPlayerLoRD. | [#1803](https://utcustomcontent.com/map/1803) | ⬜ |
| DM-Chirakpo | ELI | AOClan | [#1454](https://utcustomcontent.com/map/1454) | ⬜ |
| DM-Cipe-Elim | ELI | BloodK1nG | [#1961](https://utcustomcontent.com/map/1961) | ⬜ |
| DM-Column-Abs | ELI/TDM/DM | ransom | [#655](https://utcustomcontent.com/map/655) | ⬜ |
| DM-Compressed-PRO | ELI/DM/TDM/DUEL | niver | [#1332](https://utcustomcontent.com/map/1332) | ⬜ |
| DM-Dance-Elite | ELI | MasterPlayerLoRD. | [#1802](https://utcustomcontent.com/map/1802) | ⬜ |
| DM-DeckTest-Abs | ELI/TDM/DM | ransom | [#491](https://utcustomcontent.com/map/491) | ⬜ |
| DM-Defiance | ELI/TDM/DM | barsam2 | [#270](https://utcustomcontent.com/map/270) | ⬜ |
| DM-Devolve-Elite | ELI/TDM/DUEL/DM | MasterPlayerLoRD. | [#1855](https://utcustomcontent.com/map/1855) | ⬜ |
| DM-Echo | ELI/DUEL/DM | fjaru | [#194](https://utcustomcontent.com/map/194) | ⬜ |
| DM-Eliminator | ELI/DUEL/DM/TDM | MoxNix | [#163](https://utcustomcontent.com/map/163) | ⬜ |
| DM-EloAddiction | ELI | AOClan | [#1169](https://utcustomcontent.com/map/1169) | ⬜ |
| DM-FaRmErX | ELI | AOClan | [#1385](https://utcustomcontent.com/map/1385) | ⬜ |
| DM-Fearless_UT3 | ELI/TDM/DUEL/DM | madandy | [#2013](https://utcustomcontent.com/map/2013) | ⬜ |
| DM-Grendelkeep-Elite | ELI/DM/TDM/DUEL | MasterPlayerLoRD. | [#1785](https://utcustomcontent.com/map/1785) | ⬜ |
| DM-Grendelkeep_Shell | ELI/DM/TDM | cafe | [#85](https://utcustomcontent.com/map/85) | ⬜ |
| DM-Grinder | ELI/DM/TDM/DUEL | MoxNix | [#553](https://utcustomcontent.com/map/553) | ⬜ |
| DM-Horrible | ELI/DM | AOClan | [#988](https://utcustomcontent.com/map/988) | ⬜ |
| DM-Huge | ELI | AOClan | [#1113](https://utcustomcontent.com/map/1113) | ⬜ |
| DM-Laputa | ELI/DM/TDM/DOM/DUEL | MoxNix | [#947](https://utcustomcontent.com/map/947) | ⬜ |
| DM-Lea-UT4 | ELI/DM/TDM/DUEL | niver | [#1555](https://utcustomcontent.com/map/1555) | ⬜ |
| DM-Luna_Marsh | ELI/TDM/DM | Bah_Mee | [#1252](https://utcustomcontent.com/map/1252) | ⬜ |
| DM-Maelstrom | ELI/TDM/SD/DM | MauL | [#333](https://utcustomcontent.com/map/333) | ⬜ |
| DM-Milk | ELI | AOClan | [#1041](https://utcustomcontent.com/map/1041) | ⬜ |
| DM-Mindhunter | ELI | AOClan | [#1022](https://utcustomcontent.com/map/1022) | ⬜ |
| DM-Morbias-Elite | ELI | MasterPlayerLoRD. | [#1807](https://utcustomcontent.com/map/1807) | ⬜ |
| DM-Mosnar | ELI/TDM/DM | ransom | [#490](https://utcustomcontent.com/map/490) | ⬜ |
| DM-Nagruk | ELI/TDM/DM | Kurrgan | [#1155](https://utcustomcontent.com/map/1155) | ⬜ |
| DM-NaliCave_Shell | ELI/DUEL/DM/TDM | N1kl8t | [#907](https://utcustomcontent.com/map/907) | ⬜ |
| DM-NeckNipple | ELI | AOClan | [#1300](https://utcustomcontent.com/map/1300) | ⬜ |
| DM-NeckTest1v1 | ELI | AOClan | [#1037](https://utcustomcontent.com/map/1037) | ⬜ |
| DM-NewDawn | ELI | KozAnd | [#1992](https://utcustomcontent.com/map/1992) | ⬜ |
| DM-Nick-Elite | ELI/DM/DUEL | MasterPlayerLoRD. | [#1278](https://utcustomcontent.com/map/1278) | ⬜ |
| DM-NickMesh | ELI/DM | KozAnd | [#1462](https://utcustomcontent.com/map/1462) | ⬜ |
| DM-Ordium | ELI/SD/DM/DUEL | Scinbed | [#352](https://utcustomcontent.com/map/352) | ⬜ |
| DM-P4CE | ELI/DUEL/DM | KozAnd | [#1047](https://utcustomcontent.com/map/1047) | ⬜ |
| DM-Palladia | ELI | Mondogrunday1 | [#897](https://utcustomcontent.com/map/897) | ⬜ |
| DM-Palladia13o | ELI | Mondogrunday | [#899](https://utcustomcontent.com/map/899) | ⬜ |
| DM-Penetrated-Elite | ELI/DUEL/DM | MasterPlayerLoRD. | [#1301](https://utcustomcontent.com/map/1301) | ⬜ |
| DM-Playskool | ELI | AOClan | [#999](https://utcustomcontent.com/map/999) | ⬜ |
| DM-PumpkinSpice | ELI | tidu | [#281](https://utcustomcontent.com/map/281) | ⬜ |
| DM-Pure | ELI/DM/TDM/DUEL | irridium77 | [#44](https://utcustomcontent.com/map/44) | ⬜ |
| DM-Pure_UT4 | ELI/DM/TDM/DUEL | madandy | [#2024](https://utcustomcontent.com/map/2024) | ⬜ |
| DM-Q3DM17-Elite | ELI/DM | MasterPlayerLoRD. | [#1281](https://utcustomcontent.com/map/1281) | ⬜ |
| DM-Ra | ELI/TDM/DM | barsam2 | [#1350](https://utcustomcontent.com/map/1350) | ⬜ |
| DM-Rankin-LE | ELI/TDM/DM | cafe | [#86](https://utcustomcontent.com/map/86) | ⬜ |
| DM-Sentinel-Elite | ELI/DUEL/DM | MasterPlayerLoRD. | [#1280](https://utcustomcontent.com/map/1280) | ⬜ |
| DM-Signify-UFC | ELI | KozAnd | [#1997](https://utcustomcontent.com/map/1997) | ⬜ |
| DM-Speed | ELI/DM/TDM | ransom | [#489](https://utcustomcontent.com/map/489) | ⬜ |
| DM-Spiritmonger | ELI | Mondogrunday | [#997](https://utcustomcontent.com/map/997) | ⬜ |
| DM-Spiritmonger7 | ELI | Mondogrunday | [#998](https://utcustomcontent.com/map/998) | ⬜ |
| DM-Spooky | ELI | AOClan | [#1034](https://utcustomcontent.com/map/1034) | ⬜ |
| DM-Structured-IV | ELI/DM | KozAnd | [#1823](https://utcustomcontent.com/map/1823) | ⬜ |
| Dm-SubSemi | ELI | ToughestType1 | [#1588](https://utcustomcontent.com/map/1588) | ⬜ |
| DM-T o m Bennett | ELI | AOClan | [#1367](https://utcustomcontent.com/map/1367) | ⬜ |
| DM-ThePit | ELI | nitenite | [#1933](https://utcustomcontent.com/map/1933) | ⬜ |
| DM-Trump2020 | ELI | AOClan | [#1307](https://utcustomcontent.com/map/1307) | ⬜ |
| DM-Turbine | ELI/DUEL/DM/TDM | MoxNix | [#341](https://utcustomcontent.com/map/341) | ⬜ |
| DM-ULQ8554 | ELI | AOClan | [#1652](https://utcustomcontent.com/map/1652) | ⬜ |
| DM-Under-Elite | ELI/TDM/DM/DUEL | MasterPlayerLoRD. | [#1826](https://utcustomcontent.com/map/1826) | ⬜ |
| DM-Under-LE-HZ48 | ELI/DM/TDM/DUEL | Hanzo48 | [#784](https://utcustomcontent.com/map/784) | ⬜ |
| DM-Valerie23 | ELI/DM | AOClan | [#1003](https://utcustomcontent.com/map/1003) | ⬜ |
| DM-Viridian | ELI/DUEL/DM/TDM | barsam2 | [#109](https://utcustomcontent.com/map/109) | ⬜ |
| DM-WidowMaker | ELI/DM | AOClan | [#1348](https://utcustomcontent.com/map/1348) | ⬜ |
| DM-XrEmRaF | ELI | AOClan | [#1746](https://utcustomcontent.com/map/1746) | ⬜ |
| GreenThrillZone | ELI/DM/TDM | Red3emerdude | [#1981](https://utcustomcontent.com/map/1981) | ⬜ |
| Grendelkeep | ELI/DM | dc | [#1465](https://utcustomcontent.com/map/1465) | ⬜ |
| Haunted | ELI/DUEL/DM | Gh0stLicH | [#1576](https://utcustomcontent.com/map/1576) | ⬜ |

</details>

<details>
<summary><b>Showdown (SD)</b> — 4 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| Deep Blue Astral | SD/DUEL/DM/ELI/DOM | chonglee | [#315](https://utcustomcontent.com/map/315) | ⬜ |
| DM-Archer | SD/DM/DUEL | TomcaT | [#1594](https://utcustomcontent.com/map/1594) | ⬜ |
| DM-MovementTraining | SD/TDM/DM | m-mouse | [#1024](https://utcustomcontent.com/map/1024) | ⬜ |
| Pavilion - UnrealPUGs | SD/TDM/TSD/ELI/DUEL | {SoW}DeathMask | [#500](https://utcustomcontent.com/map/500) | ⬜ |

</details>

<details>
<summary><b>Team Showdown (TSD)</b> — 1 map, ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| DM-Desert | TSD/DM/DUEL/TDM/SD | bohnonloso321 | [#758](https://utcustomcontent.com/map/758) | ⬜ |

</details>

<details>
<summary><b>Capture the Flag (CTF)</b> — 226 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| Alienist | CTF | devrimon | [#1060](https://utcustomcontent.com/map/1060) | ⬜ |
| CardCastle | CTF | Narayana | [#839](https://utcustomcontent.com/map/839) | ⬜ |
| Colossus | CTF/BR | Narayana | [#995](https://utcustomcontent.com/map/995) | ⬜ |
| CTF-Abydoz-V2 | CTF | Danos | [#1413](https://utcustomcontent.com/map/1413) | ⬜ |
| ctf-aerowalkqw | CTF | joellll | [#918](https://utcustomcontent.com/map/918) | ⬜ |
| CTF-Ahunuii | CTF | KozAnd | [#1668](https://utcustomcontent.com/map/1668) | ⬜ |
| CTF-Alienist | CTF | BUAS Y2 D&P | [#1061](https://utcustomcontent.com/map/1061) | ⬜ |
| CTF-Anfractuous-IV | CTF | KozAnd | [#1691](https://utcustomcontent.com/map/1691) | ⬜ |
| CTF-Anfractuous2 | CTF | cafe | [#73](https://utcustomcontent.com/map/73) | ⬜ |
| CTF-Aqua | CTF | KozAnd | [#1150](https://utcustomcontent.com/map/1150) | ⬜ |
| CTF-Archanastre | CTF | — | [#417](https://utcustomcontent.com/map/417) | ⬜ |
| CTF-Archanastre-IV | CTF | KozAnd | [#1659](https://utcustomcontent.com/map/1659) | ⬜ |
| CTF-AreaN23 | CTF | cafe | [#80](https://utcustomcontent.com/map/80) | ⬜ |
| CTF-Aries | CTF | BUAS Y2 D&P | [#1131](https://utcustomcontent.com/map/1131) | ⬜ |
| CTF-AsteroidDrill | CTF | Metalfist | [#95](https://utcustomcontent.com/map/95) | ⬜ |
| CTF-ATH | CTF/iCTF | supsun | [#931](https://utcustomcontent.com/map/931) | ⬜ |
| CTF-ATH-BR | CTF | UnrealPUGs | [#1510](https://utcustomcontent.com/map/1510) | ⬜ |
| CTF-AW-CastleCourtYard-v7 | CTF | — | [#1751](https://utcustomcontent.com/map/1751) | ⬜ |
| CTF-AW-SkatePark_XL | CTF | — | [#1748](https://utcustomcontent.com/map/1748) | ⬜ |
| CTF-Azcanice | CTF | KozAnd | [#1596](https://utcustomcontent.com/map/1596) | ⬜ |
| CTF-Azcanize | CTF | cafe | [#72](https://utcustomcontent.com/map/72) | ⬜ |
| CTF-Babel | CTF | BUAS Y2 D&P | [#1101](https://utcustomcontent.com/map/1101) | ⬜ |
| CTF-Bathrooms | CTF/iCTF/SB | Metalfist | [#1220](https://utcustomcontent.com/map/1220) | ⬜ |
| CTF-BBurner | CTF | — | [#1750](https://utcustomcontent.com/map/1750) | ⬜ |
| CTF-Beatitude-UT99 | CTF | Metalfist | [#595](https://utcustomcontent.com/map/595) | ⬜ |
| CTF-Bedrooms2 | CTF/iCTF | Metalfist | [#1027](https://utcustomcontent.com/map/1027) | ⬜ |
| CTF-Bedrooms2-SB | CTF/iCTF/SB | Metalfist | [#1223](https://utcustomcontent.com/map/1223) | ⬜ |
| CTF-BioGlass | CTF | Genesislozenge | [#381](https://utcustomcontent.com/map/381) | ⬜ |
| CTF-BioLab | CTF | DarkHell | [#407](https://utcustomcontent.com/map/407) | ⬜ |
| CTF-Blazar | CTF | BUAS Y2 D&P | [#1062](https://utcustomcontent.com/map/1062) | ⬜ |
| CTF-Bleak-IV | CTF | KozAnd | [#1104](https://utcustomcontent.com/map/1104) | ⬜ |
| CTF-Bleak-V | CTF | KozAnd | [#1550](https://utcustomcontent.com/map/1550) | ⬜ |
| CTF-Bleak-v4 | CTF | cafe | [#74](https://utcustomcontent.com/map/74) | ⬜ |
| CTF-Bleakish | CTF | the_hack | [#532](https://utcustomcontent.com/map/532) | ⬜ |
| CTF-Bloxeh-Pro | CTF | DarkHell | [#439](https://utcustomcontent.com/map/439) | ⬜ |
| CTF-Bollwerk | CTF | — | [#257](https://utcustomcontent.com/map/257) | ⬜ |
| CTF-BullringV2 | CTF | Danos | [#1420](https://utcustomcontent.com/map/1420) | ⬜ |
| CTF-BurgerWars-J33 | CTF | Jayyeeet | [#1672](https://utcustomcontent.com/map/1672) | ⬜ |
| CTF-Camelot | CTF | BUAS Y2 D&P | [#1323](https://utcustomcontent.com/map/1323) | ⬜ |
| CTF-Canyon | CTF | BUAS Y2 D&P | [#1088](https://utcustomcontent.com/map/1088) | ⬜ |
| CTF-Castle | CTF/iCTF | FeikovanDijk | [#1046](https://utcustomcontent.com/map/1046) | 📦 |
| CTF-CastleClash | CTF | BUAS Y2 D&P | [#1050](https://utcustomcontent.com/map/1050) | ⬜ |
| CTF-Centias | CTF | BUAS Y2 D&P | [#1054](https://utcustomcontent.com/map/1054) | ⬜ |
| CTF-Central-Point | CTF | Danos | [#1421](https://utcustomcontent.com/map/1421) | ⬜ |
| CTF-Charon | CTF | Genesislozenge | [#380](https://utcustomcontent.com/map/380) | ⬜ |
| CTF-CheckMate | CTF | DarkHell | [#406](https://utcustomcontent.com/map/406) | ⬜ |
| CTF-Cheops | CTF | KozAnd | [#1134](https://utcustomcontent.com/map/1134) | ⬜ |
| CTF-Church | CTF | BUAS Y2 D&P | [#1095](https://utcustomcontent.com/map/1095) | ⬜ |
| CTF-Citadel | CTF/iCTF | Narayana | [#940](https://utcustomcontent.com/map/940) | ⬜ |
| CTF-Clash | CTF | BUAS Y2 D&P | [#1063](https://utcustomcontent.com/map/1063) | ⬜ |
| CTF-Cliff | CTF | NATO | [#324](https://utcustomcontent.com/map/324) | ⬜ |
| CTF-Clockwork | CTF | BUAS Y2 D&P | [#1083](https://utcustomcontent.com/map/1083) | ⬜ |
| CTF-Collateral | CTF | supsun | [#929](https://utcustomcontent.com/map/929) | ⬜ |
| CTF-Colosseum | CTF | BUAS Y2 D&P | [#1103](https://utcustomcontent.com/map/1103) | ⬜ |
| CTF-Command-UT99 | CTF | Metalfist | [#596](https://utcustomcontent.com/map/596) | ⬜ |
| CTF-ConcreteCanyon | CTF | Genesislozenge | [#379](https://utcustomcontent.com/map/379) | ⬜ |
| CTF-Construction | CTF | Danos | [#1434](https://utcustomcontent.com/map/1434) | ⬜ |
| CTF-Containment | CTF | K.r.y.p.T | [#1318](https://utcustomcontent.com/map/1318) | ⬜ |
| CTF-Contest | CTF | KuribohDueling | [#1055](https://utcustomcontent.com/map/1055) | ⬜ |
| CTF-Coret-UT99 | CTF | Metalfist | [#597](https://utcustomcontent.com/map/597) | ⬜ |
| CTF-Corporation | CTF | BUAS Y2 D&P | [#1045](https://utcustomcontent.com/map/1045) | ⬜ |
| CTF-Corrosion | CTF | BUAS Y2 D&P | [#1056](https://utcustomcontent.com/map/1056) | ⬜ |
| ctf-courtyardRGtest | CTF | — | [#1762](https://utcustomcontent.com/map/1762) | ⬜ |
| CTF-Crab | CTF | BUAS Y2 D&P | [#1052](https://utcustomcontent.com/map/1052) | ⬜ |
| CTF-Cronomize | CTF | KozAnd | [#1435](https://utcustomcontent.com/map/1435) | ⬜ |
| CTF-CWL | CTF | Greynick | [#92](https://utcustomcontent.com/map/92) | ⬜ |
| CTF-CWL-Symm | CTF | Greynick | [#190](https://utcustomcontent.com/map/190) | ⬜ |
| CTF-Cybrosis2-UT99 | CTF | Metalfist | [#598](https://utcustomcontent.com/map/598) | ⬜ |
| CTF-Cynosure2 | CTF | cafe | [#75](https://utcustomcontent.com/map/75) | ⬜ |
| CTF-Darji16-UT99 | CTF | Metalfist | [#600](https://utcustomcontent.com/map/600) | ⬜ |
| CTF-DarkCastle | CTF | Fury44de | [#1437](https://utcustomcontent.com/map/1437) | ⬜ |
| CTF-DeepForestOutpost2 | CTF | Danos | [#1405](https://utcustomcontent.com/map/1405) | ⬜ |
| CTF-Deonize | CTF | KozAnd | [#1563](https://utcustomcontent.com/map/1563) | ⬜ |
| CTF-Diamond | CTF | BUAS Y2 D&P | [#1074](https://utcustomcontent.com/map/1074) | ⬜ |
| CTF-Dreary-UT99 | CTF | Metalfist | [#599](https://utcustomcontent.com/map/599) | ⬜ |
| CTF-DuelingKeeps | CTF | cafe | [#81](https://utcustomcontent.com/map/81) | ⬜ |
| CTF-Empire | CTF | BUAS Y2 D&P | [#1093](https://utcustomcontent.com/map/1093) | ⬜ |
| CTF-EpicBoy-UT99 | CTF | Metalfist | [#601](https://utcustomcontent.com/map/601) | ⬜ |
| CTF-EternalCave-UT99 | CTF | Metalfist | [#603](https://utcustomcontent.com/map/603) | ⬜ |
| CTF-Face-Halloween | CTF | niver | [#1401](https://utcustomcontent.com/map/1401) | ⬜ |
| CTF-Face-SE-UT99 | CTF | Metalfist | [#604](https://utcustomcontent.com/map/604) | ⬜ |
| CTF-Face][-UT99 | CTF | Metalfist | [#602](https://utcustomcontent.com/map/602) | ⬜ |
| CTF-FacePrime | CTF/iCTF | BloodK1nG | [#1864](https://utcustomcontent.com/map/1864) | ⬜ |
| CTF-FestivalOfFrag | CTF | BUAS Y2 D&P | [#1075](https://utcustomcontent.com/map/1075) | ⬜ |
| CTF-FestiveWorlds | CTF | Narayana | [#1173](https://utcustomcontent.com/map/1173) | ⬜ |
| CTF-FlyingFortress | CTF | BUAS Y2 D&P | [#1091](https://utcustomcontent.com/map/1091) | ⬜ |
| CTF-Frosty | CTF | KozAnd | [#1702](https://utcustomcontent.com/map/1702) | ⬜ |
| CTF-Gataka-IV | CTF | KozAnd | [#1695](https://utcustomcontent.com/map/1695) | ⬜ |
| CTF-Gataka-UT99 | CTF | firebird | [#314](https://utcustomcontent.com/map/314) | ⬜ |
| CTF-GATE | CTF | BUAS Y2 D&P | [#1081](https://utcustomcontent.com/map/1081) | ⬜ |
| CTF-Gauntlet-UT99 | CTF | Metalfist | [#605](https://utcustomcontent.com/map/605) | ⬜ |
| CTF-Glacier | CTF | cafe | [#773](https://utcustomcontent.com/map/773) | ⬜ |
| CTF-GreenBridge | CTF | Genesislozenge | [#635](https://utcustomcontent.com/map/635) | ⬜ |
| CTF-GreenCause | CTF/iCTF | BloodK1nG | [#1929](https://utcustomcontent.com/map/1929) | ⬜ |
| CTF-GreenCause_SHELL | CTF/iCTF | BloodK1nG | [#1930](https://utcustomcontent.com/map/1930) | ⬜ |
| CTF-Grendel | CTF | niver | [#1631](https://utcustomcontent.com/map/1631) | ⬜ |
| CTF-GrendelKeep_shell | CTF | cafe | [#77](https://utcustomcontent.com/map/77) | ⬜ |
| CTF-Hackscanize | CTF | the_hack | [#528](https://utcustomcontent.com/map/528) | ⬜ |
| CTF-HallOfGiants-UT99 | CTF | Metalfist | [#606](https://utcustomcontent.com/map/606) | ⬜ |
| CTF-Hex | CTF | BUAS Y2 D&P | [#1078](https://utcustomcontent.com/map/1078) | ⬜ |
| CTF-High-UT99 | CTF | Metalfist | [#607](https://utcustomcontent.com/map/607) | ⬜ |
| CTF-HighScraper | CTF | FX | [#1458](https://utcustomcontent.com/map/1458) | ⬜ |
| CTF-Hillville | CTF | MaksimY | [#1067](https://utcustomcontent.com/map/1067) | ⬜ |
| CTF-Hillvillle | CTF | BUAS Y2 D&P | [#1076](https://utcustomcontent.com/map/1076) | ⬜ |
| CTF-HoleArena | CTF | — | [#1758](https://utcustomcontent.com/map/1758) | ⬜ |
| CTF-HolyOak | CTF | tidu | [#282](https://utcustomcontent.com/map/282) | ⬜ |
| CTF-HousingSolution | CTF | BUAS Y2 D&P | [#1094](https://utcustomcontent.com/map/1094) | ⬜ |
| CTF-Hydro16-UT99 | CTF | Metalfist | [#608](https://utcustomcontent.com/map/608) | ⬜ |
| CTF-Hypothermia | CTF | BUAS Y2 D&P | [#1058](https://utcustomcontent.com/map/1058) | ⬜ |
| CTF-Incinerator | CTF | — | [#761](https://utcustomcontent.com/map/761) | ⬜ |
| CTF-InterArma | CTF | BUAS Y2 D&P | [#1089](https://utcustomcontent.com/map/1089) | ⬜ |
| CTF-KeplerHold | CTF | BUAS Y2 D&P | [#1079](https://utcustomcontent.com/map/1079) | ⬜ |
| CTF-Keystone | CTF | BUAS Y2 D&P | [#1066](https://utcustomcontent.com/map/1066) | ⬜ |
| CTF-KingdomClash | CTF | BUAS Y2 D&P | [#1064](https://utcustomcontent.com/map/1064) | ⬜ |
| CTF-Kosov-UT99 | CTF | Metalfist | [#609](https://utcustomcontent.com/map/609) | ⬜ |
| CTF-KyotoTower | CTF | Danos | [#1406](https://utcustomcontent.com/map/1406) | ⬜ |
| CTF-LaGrange | CTF | SwayzeXpre55 | [#1667](https://utcustomcontent.com/map/1667) | ⬜ |
| CTF-LaunchSiteVersion4 | CTF | Danos | [#1414](https://utcustomcontent.com/map/1414) | ⬜ |
| CTF-LavaGiant-UT99 | CTF | Metalfist | [#610](https://utcustomcontent.com/map/610) | ⬜ |
| CTF-LiandriDocks-UnrealPUGs | CTF | {SoW}DeathMask | [#90](https://utcustomcontent.com/map/90) | ⬜ |
| CTF-LostCaves | CTF | UnrealPUGs | [#1357](https://utcustomcontent.com/map/1357) | ⬜ |
| CTF-LostTomb-RG | CTF | — | [#1449](https://utcustomcontent.com/map/1449) | ⬜ |
| CTF-Lucius | CTF | Hanzo48 | [#1506](https://utcustomcontent.com/map/1506) | ⬜ |
| CTF-Lucius-HD-UT99 | CTF/iCTF | unrealxtx | [#1479](https://utcustomcontent.com/map/1479) | ⬜ |
| CTF-Maul-CE | CTF | KozAnd | [#1654](https://utcustomcontent.com/map/1654) | ⬜ |
| CTF-Mesopolis | CTF | BUAS Y2 D&P | [#1065](https://utcustomcontent.com/map/1065) | ⬜ |
| CTF-MiniArena | CTF | DarkHell | [#443](https://utcustomcontent.com/map/443) | ⬜ |
| CTF-MiningTown | CTF | BUAS Y2 D&P | [#1044](https://utcustomcontent.com/map/1044) | ⬜ |
| CTF-Mirage | CTF | DarkHell | [#458](https://utcustomcontent.com/map/458) | ⬜ |
| CTF-Niven-UT99 | CTF | Metalfist | [#611](https://utcustomcontent.com/map/611) | ⬜ |
| CTF-Nodemap | CTF | BUAS Y2 D&P | [#1051](https://utcustomcontent.com/map/1051) | ⬜ |
| CTF-November-IV | CTF | KozAnd | [#1697](https://utcustomcontent.com/map/1697) | ⬜ |
| CTF-November-UT99 | CTF | Metalfist | [#612](https://utcustomcontent.com/map/612) | ⬜ |
| CTF-November-Xaer0 | CTF | Xaero | [#1267](https://utcustomcontent.com/map/1267) | ⬜ |
| CTF-NovemberCE-Xaer0 | CTF | Xaero | [#1268](https://utcustomcontent.com/map/1268) | ⬜ |
| CTF-Noxion16-UT99 | CTF | Metalfist | [#613](https://utcustomcontent.com/map/613) | ⬜ |
| CTF-Nucleus-UT99 | CTF | Metalfist | [#614](https://utcustomcontent.com/map/614) | ⬜ |
| CTF-Observatory-WindowsNo | CTF | SWcer3bro | [#1513](https://utcustomcontent.com/map/1513) | ⬜ |
| CTF-OldBridge | CTF | BUAS Y2 D&P | [#1092](https://utcustomcontent.com/map/1092) | ⬜ |
| CTF-Orbital | CTF | — | [#261](https://utcustomcontent.com/map/261) | ⬜ |
| CTF-Orbital-SE-UT99 | CTF | Metalfist | [#617](https://utcustomcontent.com/map/617) | ⬜ |
| CTF-Orbital-UT99 | CTF | Metalfist | [#618](https://utcustomcontent.com/map/618) | ⬜ |
| CTF-OVERPASS | CTF | BUAS Y2 D&P | [#1096](https://utcustomcontent.com/map/1096) | ⬜ |
| CTF-P4ce-LE101-UT99 | CTF | Metalfist | [#619](https://utcustomcontent.com/map/619) | ⬜ |
| CTF-Paleo | CTF | Criizp | [#1482](https://utcustomcontent.com/map/1482) | ⬜ |
| CTF-Pistola_Shell | CTF | — | [#894](https://utcustomcontent.com/map/894) | ⬜ |
| CTF-Polaris_Shell | CTF | — | [#895](https://utcustomcontent.com/map/895) | ⬜ |
| CTF-PrisonPit | CTF | BUAS Y2 D&P | [#1087](https://utcustomcontent.com/map/1087) | ⬜ |
| CTF-PrisonWithoutPit | CTF | BUAS Y2 D&P | [#1133](https://utcustomcontent.com/map/1133) | ⬜ |
| CTF-Python Tass | CTF | BUAS Y2 D&P | [#1070](https://utcustomcontent.com/map/1070) | ⬜ |
| CTF-Quick-UnrealPUGs | CTF | {SoW}DeathMask | [#91](https://utcustomcontent.com/map/91) | ⬜ |
| CTF-RabbitHole | CTF | BUAS Y2 D&P | [#1077](https://utcustomcontent.com/map/1077) | ⬜ |
| CTF-Ranel | CTF | cafe | [#253](https://utcustomcontent.com/map/253) | ⬜ |
| CTF-ranel-Hz48 | CTF | Hanzo48 | [#1257](https://utcustomcontent.com/map/1257) | ⬜ |
| CTF-Ranel-IV | CTF | KozAnd | [#1528](https://utcustomcontent.com/map/1528) | ⬜ |
| CTF-Ranel-JE | CTF/iCTF | supsun | [#658](https://utcustomcontent.com/map/658) | ⬜ |
| CTF-Ratchet-UT99 | CTF | Metalfist | [#615](https://utcustomcontent.com/map/615) | ⬜ |
| CTF-RavenBreak_SHELL | CTF/iCTF | BloodK1nG | [#1657](https://utcustomcontent.com/map/1657) | ⬜ |
| CTF-Rektum | CTF | jrrtokin | [#1170](https://utcustomcontent.com/map/1170) | ⬜ |
| CTF-Relic | CTF | BUAS Y2 D&P | [#1059](https://utcustomcontent.com/map/1059) | ⬜ |
| CTF-RocketAbyss | CTF | Aeidus | [#1545](https://utcustomcontent.com/map/1545) | ⬜ |
| CTF-Ronsico | CTF | — | [#463](https://utcustomcontent.com/map/463) | ⬜ |
| CTF-Runoff | CTF | RadiclLarry | [#259](https://utcustomcontent.com/map/259) | ⬜ |
| CTF-SANCTUM | CTF | BUAS Y2 D&P | [#1114](https://utcustomcontent.com/map/1114) | ⬜ |
| CTF-ShoppingCentre | CTF | Danos | [#1423](https://utcustomcontent.com/map/1423) | ⬜ |
| CTF-SinkingFortress | CTF | BUAS Y2 D&P | [#1111](https://utcustomcontent.com/map/1111) | ⬜ |
| CTF-SkyTemple4 | CTF | Danos | [#1424](https://utcustomcontent.com/map/1424) | ⬜ |
| CTF-SpiderCrossings | CTF/iCTF | BloodK1nG | [#1656](https://utcustomcontent.com/map/1656) | ⬜ |
| CTF-Stadium | CTF | mika1102@live.nl | [#1068](https://utcustomcontent.com/map/1068) | ⬜ |
| CTF-Strident(shell) | CTF | Xaero | [#1253](https://utcustomcontent.com/map/1253) | ⬜ |
| CTF-Subrosa | CTF | BUAS Y2 D&P | [#1085](https://utcustomcontent.com/map/1085) | ⬜ |
| CTF-Subterranean | CTF | BUAS Y2 D&P | [#1069](https://utcustomcontent.com/map/1069) | ⬜ |
| CTF-SubwayShenanigans_v2 | CTF | Danos | [#1425](https://utcustomcontent.com/map/1425) | ⬜ |
| CTF-SubZero | CTF | KozAnd | [#1474](https://utcustomcontent.com/map/1474) | ⬜ |
| CTF-SwitchBack-mini | CTF | DarkHell | [#438](https://utcustomcontent.com/map/438) | ⬜ |
| CTF-SwitchBack-Pro2 | CTF/iCTF | DarkHell | [#419](https://utcustomcontent.com/map/419) | ⬜ |
| CTF-Talya | CTF | — | [#260](https://utcustomcontent.com/map/260) | ⬜ |
| CTF-Terra | CTF | cafe | [#78](https://utcustomcontent.com/map/78) | ⬜ |
| CTF-Terra-IV | CTF | KozAnd | [#1685](https://utcustomcontent.com/map/1685) | ⬜ |
| CTF-Test | CTF | Sarblade | [#1086](https://utcustomcontent.com/map/1086) | ⬜ |
| CTF-TestingGround180686 | CTF/TDM/DM | BUAS Y2 D&P | [#1040](https://utcustomcontent.com/map/1040) | ⬜ |
| CTF-ThornsClassic | CTF | — | [#804](https://utcustomcontent.com/map/804) | ⬜ |
| CTF-Titanpass_Shell | CTF | cafe | [#88](https://utcustomcontent.com/map/88) | ⬜ |
| CTF-Tower Heist | CTF | BUAS Y2 D&P | [#1112](https://utcustomcontent.com/map/1112) | ⬜ |
| CTF-TropicalIsland-v2 | CTF | Danos | [#1407](https://utcustomcontent.com/map/1407) | ⬜ |
| CTF-TropicalIsland-v3 | CTF | Danos | [#1426](https://utcustomcontent.com/map/1426) | ⬜ |
| CTF-Tutorial-UT99 | CTF | Metalfist | [#616](https://utcustomcontent.com/map/616) | ⬜ |
| CTF-TwinTombs | CTF/iCTF | DarkHell | [#393](https://utcustomcontent.com/map/393) | ⬜ |
| CTF-TwinTombs_LE | CTF | pblol | [#1319](https://utcustomcontent.com/map/1319) | ⬜ |
| CTF-UnrealAges | CTF | DarkHell | [#394](https://utcustomcontent.com/map/394) | ⬜ |
| CTF-UnrealAndAction | CTF | DarkHell | [#395](https://utcustomcontent.com/map/395) | ⬜ |
| CTF-UnrealAndAction-pro | CTF | DarkHell | [#396](https://utcustomcontent.com/map/396) | ⬜ |
| CTF-UnrealDrunklet | CTF | DarkHell | [#404](https://utcustomcontent.com/map/404) | ⬜ |
| CTF-UnrealDUKU | CTF | DarkHell | [#1892](https://utcustomcontent.com/map/1892) | ⬜ |
| CTF-UnrealInca | CTF | DarkHell | [#403](https://utcustomcontent.com/map/403) | ⬜ |
| CTF-UnrealSprint | CTF | DarkHell | [#402](https://utcustomcontent.com/map/402) | ⬜ |
| CTF-UnrealSprinta | CTF/iCTF | DarkHell | [#405](https://utcustomcontent.com/map/405) | ⬜ |
| CTF-UnrealStadium | CTF | DarkHell | [#400](https://utcustomcontent.com/map/400) | ⬜ |
| CTF-UnrealWars | CTF | DarkHell | [#401](https://utcustomcontent.com/map/401) | ⬜ |
| CTF-Utgardar | CTF | BUAS Y2 D&P | [#1057](https://utcustomcontent.com/map/1057) | ⬜ |
| CTF-Utopia | CTF | BUAS Y2 D&P | [#1049](https://utcustomcontent.com/map/1049) | ⬜ |
| CTF-Vaultcity | CTF | UTCC Content Admin | [#256](https://utcustomcontent.com/map/256) | ⬜ |
| CTF-VaultCity | CTF | JamesDong2004 | [#832](https://utcustomcontent.com/map/832) | ⬜ |
| CTF-Vaultcity-ut99 | CTF | firebird | [#307](https://utcustomcontent.com/map/307) | ⬜ |
| CTF-VaultCity_PB | CTF | pblol | [#1322](https://utcustomcontent.com/map/1322) | ⬜ |
| CTF-Virility | CTF | pb | [#255](https://utcustomcontent.com/map/255) | ⬜ |
| CTF-Virility_CE | CTF | cafe | [#772](https://utcustomcontent.com/map/772) | ⬜ |
| CTF-W00t-R3M2 | CTF/iCTF | AlDollaz | [#1941](https://utcustomcontent.com/map/1941) | ⬜ |
| CTF-w00t-sup | CTF | supsun | [#1015](https://utcustomcontent.com/map/1015) | ⬜ |
| CTF-WickedX | CTF | DarkHell | [#399](https://utcustomcontent.com/map/399) | ⬜ |
| CTF-WooT | CTF | DarkHell | [#454](https://utcustomcontent.com/map/454) | ⬜ |
| CTF-Útulek | CTF | BUAS Y2 D&P | [#1108](https://utcustomcontent.com/map/1108) | ⬜ |
| D-CTF-First | CTF | — | [#1291](https://utcustomcontent.com/map/1291) | ⬜ |
| DM-CastleStrike | CTF | Danos | [#1415](https://utcustomcontent.com/map/1415) | ⬜ |
| Feel Good Inc | CTF | Narayana | [#1229](https://utcustomcontent.com/map/1229) | ⬜ |
| Flakspamtest | CTF | supsun | [#444](https://utcustomcontent.com/map/444) | ⬜ |
| FR-MeltDown Texture Fix | CTF | Rafale9 | [#1347](https://utcustomcontent.com/map/1347) | ⬜ |
| Fr-MeltdownPG | CTF/FR | Ue4adept | [#893](https://utcustomcontent.com/map/893) | ⬜ |
| FS-ConeJump | CTF | supsun | [#442](https://utcustomcontent.com/map/442) | ⬜ |
| MyFirstMap | CTF | Ruby27 | [#1675](https://utcustomcontent.com/map/1675) | ⬜ |
| R's Magical Ice Fortress | CTF | FrankTheTank | [#1255](https://utcustomcontent.com/map/1255) | ⬜ |
| RevengeLE | CTF/iCTF | Waterkater | [#660](https://utcustomcontent.com/map/660) | ⬜ |
| Shadow | CTF | phantaci | [#691](https://utcustomcontent.com/map/691) | ⬜ |
| Subrosa | CTF | comrade_180388 | [#1084](https://utcustomcontent.com/map/1084) | ⬜ |
| Vaultcity_fps | CTF | — | [#1515](https://utcustomcontent.com/map/1515) | ⬜ |
| Wabajack | CTF | JackKnife | [#1658](https://utcustomcontent.com/map/1658) | ⬜ |

</details>

<details>
<summary><b>Instagib CTF (iCTF)</b> — 56 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| BBurner | iCTF | Narayana | [#1270](https://utcustomcontent.com/map/1270) | ⬜ |
| Coret UT4 Remake | iCTF/CTF | CoL_FuZi0 | [#1402](https://utcustomcontent.com/map/1402) | ⬜ |
| CrazyLadysLilPets | iCTF/BR | Narayana | [#1123](https://utcustomcontent.com/map/1123) | ⬜ |
| CTF Anfra files | iCTF | garuDa | [#1952](https://utcustomcontent.com/map/1952) | ⬜ |
| CTF LavaFury files | iCTF | garuDa | [#1951](https://utcustomcontent.com/map/1951) | ⬜ |
| CTF-1on1-Hourglass | iCTF/CTF | supsun | [#934](https://utcustomcontent.com/map/934) | ⬜ |
| CTF-2on2-SpaceLego | iCTF/CTF | DarkHell | [#1898](https://utcustomcontent.com/map/1898) | ⬜ |
| CTF-Access | iCTF | — | [#1138](https://utcustomcontent.com/map/1138) | ⬜ |
| CTF-andAction-NE | iCTF | KozAnd | [#965](https://utcustomcontent.com/map/965) | ⬜ |
| CTF-Anfractuous | iCTF | Nitro | [#2006](https://utcustomcontent.com/map/2006) | ⬜ |
| CTF-Attempt | iCTF | barsam2 | [#1761](https://utcustomcontent.com/map/1761) | ⬜ |
| CTF-Azcanize-LE102-UT99 | iCTF/CTF | unrealxtx | [#1480](https://utcustomcontent.com/map/1480) | ⬜ |
| CTF-Bloxeh | iCTF | — | [#1139](https://utcustomcontent.com/map/1139) | ⬜ |
| CTF-Bridge | iCTF/CTF | pajamaman992 | [#740](https://utcustomcontent.com/map/740) | ⬜ |
| CTF-DiamondSword | iCTF/CTF | Metalfist | [#1473](https://utcustomcontent.com/map/1473) | ⬜ |
| CTF-Drunklet-PRO | iCTF | garuDa | [#1140](https://utcustomcontent.com/map/1140) | ⬜ |
| CTF-Dynexubis | iCTF/CTF | informationoz | [#829](https://utcustomcontent.com/map/829) | ⬜ |
| CTF-Entropic | iCTF | barsam2 | [#1956](https://utcustomcontent.com/map/1956) | ⬜ |
| CTF-Extortion | iCTF | barsam2 | [#1352](https://utcustomcontent.com/map/1352) | ⬜ |
| CTF-FantasyDungeon | iCTF | supsun | [#819](https://utcustomcontent.com/map/819) | ⬜ |
| CTF-FP-Anfractous2-PRO | iCTF | Deaod | [#1145](https://utcustomcontent.com/map/1145) | ⬜ |
| CTF-Fragtion | iCTF | — | [#1141](https://utcustomcontent.com/map/1141) | ⬜ |
| CTF-Grudge | iCTF | UnrealBattles | [#746](https://utcustomcontent.com/map/746) | ⬜ |
| CTF-Iztac | iCTF | barsam2 | [#1922](https://utcustomcontent.com/map/1922) | ⬜ |
| CTF-Joust | iCTF | barsam2 | [#221](https://utcustomcontent.com/map/221) | ⬜ |
| CTF-Klondike | iCTF/CTF | barsam2 | [#1132](https://utcustomcontent.com/map/1132) | ⬜ |
| CTF-LavaFury | iCTF | garuDa | [#1142](https://utcustomcontent.com/map/1142) | ⬜ |
| CTF-LavaFury-5 | iCTF | garuDa | [#1935](https://utcustomcontent.com/map/1935) | ⬜ |
| CTF-Mesmerize | iCTF | UnrealBattles | [#744](https://utcustomcontent.com/map/744) | ⬜ |
| CTF-Nix | iCTF | supsun | [#631](https://utcustomcontent.com/map/631) | ⬜ |
| CTF-OverFlow | iCTF | UnrealBattles | [#743](https://utcustomcontent.com/map/743) | ⬜ |
| CTF-Overflow | iCTF | Nitro | [#2001](https://utcustomcontent.com/map/2001) | ⬜ |
| CTF-Pryxon | iCTF | Nitro | [#2055](https://utcustomcontent.com/map/2055) | ⬜ |
| CTF-Rankin-PRO | iCTF | garuDa | [#741](https://utcustomcontent.com/map/741) | ⬜ |
| CTF-Reflection | iCTF/CTF | cafe | [#780](https://utcustomcontent.com/map/780) | ⬜ |
| CTF-Reflection-LE | iCTF/CTF | cafe | [#1162](https://utcustomcontent.com/map/1162) | ⬜ |
| CTF-Rune | iCTF | barsam2 | [#1164](https://utcustomcontent.com/map/1164) | ⬜ |
| CTF-Rush | iCTF | barsam2 | [#1901](https://utcustomcontent.com/map/1901) | ⬜ |
| CTF-SpaceLego | iCTF/CTF | DarkHell | [#392](https://utcustomcontent.com/map/392) | ⬜ |
| CTF-Sprinta | iCTF | barsam2 | [#1959](https://utcustomcontent.com/map/1959) | ⬜ |
| CTF-Switchback files | iCTF | garuDa | [#1949](https://utcustomcontent.com/map/1949) | ⬜ |
| CTF-Switchback-PRO | iCTF | — | [#1136](https://utcustomcontent.com/map/1136) | ⬜ |
| CTF-Switchback-PRO2 | iCTF | garuDa | [#1945](https://utcustomcontent.com/map/1945) | ⬜ |
| CTF-TOMBS | iCTF/CTF | DarkHell | [#1121](https://utcustomcontent.com/map/1121) | ⬜ |
| CTF-Turbo | iCTF | garuDa | [#742](https://utcustomcontent.com/map/742) | ⬜ |
| CTF-w00t | iCTF | Nitro | [#2052](https://utcustomcontent.com/map/2052) | ⬜ |
| CTFw00t-v9 | iCTF | — | [#1642](https://utcustomcontent.com/map/1642) | ⬜ |
| Elite Movements (Only) | iCTF/CTF/DUEL/ELI/TDM | MasterPlayerLoRD. | [#1849](https://utcustomcontent.com/map/1849) | ⬜ |
| Halloween'08 | iCTF | Narayana | [#768](https://utcustomcontent.com/map/768) | ⬜ |
| ICTF-Anfractuous | iCTF | garuDa | [#751](https://utcustomcontent.com/map/751) | ⬜ |
| ICTF-Bleak | iCTF | UnrealBattles | [#750](https://utcustomcontent.com/map/750) | ⬜ |
| iCTF-Bloxeh | iCTF | UnrealPUGs | [#1780](https://utcustomcontent.com/map/1780) | ⬜ |
| ICTF-Command | iCTF | UnrealBattles | [#748](https://utcustomcontent.com/map/748) | ⬜ |
| iCTF-Sprinta | iCTF | UnrealPUGs | [#1779](https://utcustomcontent.com/map/1779) | ⬜ |
| iCTF-Ultra | iCTF | garuDa | [#1943](https://utcustomcontent.com/map/1943) | ⬜ |
| Pryxon | iCTF | Waterkater | [#659](https://utcustomcontent.com/map/659) | ⬜ |

</details>

<details>
<summary><b>FlagRun / Blitz (FR)</b> — 108 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| Aycombohon | FR | ployed | [#630](https://utcustomcontent.com/map/630) | ⬜ |
| CanyonWIP | FR | RicSim | [#272](https://utcustomcontent.com/map/272) | ⬜ |
| Chocolate Factory | FR | BrokenOnion | [#482](https://utcustomcontent.com/map/482) | ⬜ |
| Chopse | FR | ployed | [#1391](https://utcustomcontent.com/map/1391) | ⬜ |
| Cliffhanger | FR | ployed | [#639](https://utcustomcontent.com/map/639) | ⬜ |
| CYA | FR | ployed | [#818](https://utcustomcontent.com/map/818) | ⬜ |
| Diofra | FR | ployed | [#1392](https://utcustomcontent.com/map/1392) | ⬜ |
| Forever | FR/SIEGE | Heresiarch | [#1577](https://utcustomcontent.com/map/1577) | ⬜ |
| FR - Sprint | FR | — | [#1590](https://utcustomcontent.com/map/1590) | ⬜ |
| FR Dock | FR | NATO | [#102](https://utcustomcontent.com/map/102) | ⬜ |
| FR-8-Ball | FR | BloodK1nG | [#1881](https://utcustomcontent.com/map/1881) | ⬜ |
| FR-AlphainSpain | FR | MadeinSpain | [#1469](https://utcustomcontent.com/map/1469) | ⬜ |
| FR-andAction | FR | BloodK1nG | [#1915](https://utcustomcontent.com/map/1915) | ⬜ |
| FR-Aquarium | FR | BUAS Y2 D&P | [#1373](https://utcustomcontent.com/map/1373) | ⬜ |
| FR-Ashes | FR | tidu | [#1999](https://utcustomcontent.com/map/1999) | ⬜ |
| FR-Avast | FR | BUAS Y2 D&P | [#1366](https://utcustomcontent.com/map/1366) | ⬜ |
| FR-Basilica | FR | BloodK1nG | [#1845](https://utcustomcontent.com/map/1845) | ⬜ |
| FR-Blackstone-stock | FR | MauL | [#1455](https://utcustomcontent.com/map/1455) | ⬜ |
| FR-Blackstone-UC | FR | MauL | [#263](https://utcustomcontent.com/map/263) | ⬜ |
| FR-BrokenStreet | FR | BUAS Y2 D&P | [#1369](https://utcustomcontent.com/map/1369) | ⬜ |
| FR-Canyon_MMT | FR | madandy | [#2027](https://utcustomcontent.com/map/2027) | ⬜ |
| FR-CastleRush | FR | BUAS Y2 D&P | [#1388](https://utcustomcontent.com/map/1388) | ⬜ |
| FR-CastleTest | FR | tidu | [#864](https://utcustomcontent.com/map/864) | ⬜ |
| FR-CaveAssault | FR | BUAS Y2 D&P | [#1384](https://utcustomcontent.com/map/1384) | ⬜ |
| FR-Celtic Caves | FR | Greynick | [#496](https://utcustomcontent.com/map/496) | ⬜ |
| FR-Ceres | FR | RicSim | [#1341](https://utcustomcontent.com/map/1341) | ⬜ |
| FR-Cheops | FR | BloodK1nG | [#1883](https://utcustomcontent.com/map/1883) | ⬜ |
| FR-Chill | FR | Mogno | [#542](https://utcustomcontent.com/map/542) | ⬜ |
| FR-ChurchAttack | FR | BUAS Y2 D&P | [#1395](https://utcustomcontent.com/map/1395) | ⬜ |
| FR-Citadel | FR | BUAS Y2 D&P | [#1383](https://utcustomcontent.com/map/1383) | ⬜ |
| FR-Coastal | FR | RicSim | [#1765](https://utcustomcontent.com/map/1765) | ⬜ |
| FR-Crescendo | FR | nimatode | [#515](https://utcustomcontent.com/map/515) | ⬜ |
| FR-CWL | FR | Greynick | [#112](https://utcustomcontent.com/map/112) | ⬜ |
| FR-D-Day | FR | BloodK1nG | [#1848](https://utcustomcontent.com/map/1848) | ⬜ |
| FR-Decimatus | FR | bezy-boomsa | [#1566](https://utcustomcontent.com/map/1566) | ⬜ |
| FR-Diesel | FR/SIEGE | Hwy645Hitman | [#1193](https://utcustomcontent.com/map/1193) | ⬜ |
| FR-District | FR | BloodK1nG | [#1847](https://utcustomcontent.com/map/1847) | ⬜ |
| FR-District-CUP | FR | BloodK1nG | [#2044](https://utcustomcontent.com/map/2044) | ⬜ |
| FR-DormantCoastV1 | FR | Genesislozenge | [#505](https://utcustomcontent.com/map/505) | ⬜ |
| FR-Downtown | FR | BloodK1nG | [#2049](https://utcustomcontent.com/map/2049) | ⬜ |
| FR-Emberstorm | FR | BUAS Y2 D&P | [#1371](https://utcustomcontent.com/map/1371) | ⬜ |
| FR-EternalCaves | FR | unrealxtx | [#1344](https://utcustomcontent.com/map/1344) | ⬜ |
| FR-FacingWorlds | FR | BloodK1nG | [#1872](https://utcustomcontent.com/map/1872) | ⬜ |
| FR-Fallen | FR | BloodK1nG | [#1790](https://utcustomcontent.com/map/1790) | ⬜ |
| FR-Farage | FR | york_wbu | [#514](https://utcustomcontent.com/map/514) | ⬜ |
| FR-Flux_UT4 | FR | madandy | [#2026](https://utcustomcontent.com/map/2026) | ⬜ |
| FR-Fortress | FR | BUAS Y2 D&P | [#1362](https://utcustomcontent.com/map/1362) | ⬜ |
| FR-Foundry | FR | NATO | [#99](https://utcustomcontent.com/map/99) | ⬜ |
| FR-Free_Fallin_WIP | FR | Greynick | [#880](https://utcustomcontent.com/map/880) | ⬜ |
| FR-Garden | FR | BUAS Y2 D&P | [#1368](https://utcustomcontent.com/map/1368) | ⬜ |
| FR-Gardens | FR | tidu | [#1990](https://utcustomcontent.com/map/1990) | ⬜ |
| FR-GreenHill | FR | BloodK1nG | [#2045](https://utcustomcontent.com/map/2045) | ⬜ |
| FR-HighRoad-UC | FR | — | [#264](https://utcustomcontent.com/map/264) | ⬜ |
| FR-Hill | FR | BUAS Y2 D&P | [#1396](https://utcustomcontent.com/map/1396) | ⬜ |
| FR-HornWood | FR | tidu | [#942](https://utcustomcontent.com/map/942) | ⬜ |
| FR-Horus | FR | RicSim | [#476](https://utcustomcontent.com/map/476) | ⬜ |
| FR-Hydrodam | FR | BUAS Y2 D&P | [#1400](https://utcustomcontent.com/map/1400) | ⬜ |
| FR-Kargo | FR | unrealxtx | [#1345](https://utcustomcontent.com/map/1345) | ⬜ |
| FR-Kingscoast | FR | tidu | [#2022](https://utcustomcontent.com/map/2022) | ⬜ |
| FR-LavaGiant | FR | BloodK1nG | [#1873](https://utcustomcontent.com/map/1873) | ⬜ |
| FR-Library | FR | BUAS Y2 D&P | [#1375](https://utcustomcontent.com/map/1375) | ⬜ |
| FR-Lifted | FR | tidu | [#1292](https://utcustomcontent.com/map/1292) | ⬜ |
| FR-LostMemories | FR | m-mouse | [#1333](https://utcustomcontent.com/map/1333) | ⬜ |
| FR-LostTree | FR | bezy-boomsa | [#1565](https://utcustomcontent.com/map/1565) | ⬜ |
| FR-Mall | FR | BUAS Y2 D&P | [#1376](https://utcustomcontent.com/map/1376) | ⬜ |
| FR-Mars | FR | TheReckoning | [#540](https://utcustomcontent.com/map/540) | ⬜ |
| FR-Megapheus | FR | BloodK1nG | [#1882](https://utcustomcontent.com/map/1882) | ⬜ |
| FR-Meltdown2025 | FR | tidu | [#1972](https://utcustomcontent.com/map/1972) | ⬜ |
| FR-MeltNite | FR/SIEGE | krogtomarka | [#1886](https://utcustomcontent.com/map/1886) | ⬜ |
| FR-MiddlePoint | FR | BUAS Y2 D&P | [#1382](https://utcustomcontent.com/map/1382) | ⬜ |
| FR-Morbias | FR | BloodK1nG | [#1890](https://utcustomcontent.com/map/1890) | ⬜ |
| FR-Morbias_Gothic | FR | madandy | [#2028](https://utcustomcontent.com/map/2028) | ⬜ |
| FR-Morphine-Beta006 | FR/SIEGE | EnticingBanana | [#1399](https://utcustomcontent.com/map/1399) | ⬜ |
| FR-Nemphis | FR | unrealxtx | [#1320](https://utcustomcontent.com/map/1320) | ⬜ |
| FR-Nexus | FR | RicSim | [#1688](https://utcustomcontent.com/map/1688) | ⬜ |
| FR-NightCity | FR | BUAS Y2 D&P | [#1358](https://utcustomcontent.com/map/1358) | ⬜ |
| FR-Nova | FR | RicSim | [#332](https://utcustomcontent.com/map/332) | ⬜ |
| FR-NOVA_CUP | FR | RicSim | [#531](https://utcustomcontent.com/map/531) | ⬜ |
| FR-Oudegracht | FR | BUAS Y2 D&P | [#1359](https://utcustomcontent.com/map/1359) | ⬜ |
| FR-Ozone | FR | KozAnd | [#623](https://utcustomcontent.com/map/623) | ⬜ |
| FR-Pits | FR | BUAS Y2 D&P | [#1374](https://utcustomcontent.com/map/1374) | ⬜ |
| FR-Platforms | FR | twigs | [#966](https://utcustomcontent.com/map/966) | ⬜ |
| FR-Poundhouse | FR | tidu | [#1226](https://utcustomcontent.com/map/1226) | ⬜ |
| FR-Process | FR | BUAS Y2 D&P | [#1364](https://utcustomcontent.com/map/1364) | ⬜ |
| FR-Quarry | FR | KozAnd | [#792](https://utcustomcontent.com/map/792) | ⬜ |
| FR-RAILROADS | FR | BUAS Y2 D&P | [#1379](https://utcustomcontent.com/map/1379) | ⬜ |
| FR-RicSim_Bathroom | FR | BloodK1nG | [#1875](https://utcustomcontent.com/map/1875) | ⬜ |
| FR-RiverCity | FR | BUAS Y2 D&P | [#1370](https://utcustomcontent.com/map/1370) | ⬜ |
| FR-Rooftops | FR | RicSim | [#958](https://utcustomcontent.com/map/958) | ⬜ |
| FR-RuinCombat_FlagRun | FR | sleepingcj | [#891](https://utcustomcontent.com/map/891) | ⬜ |
| FR-Schwanstein | FR | BUAS Y2 D&P | [#1438](https://utcustomcontent.com/map/1438) | ⬜ |
| FR-SleepyHollow | FR | BUAS Y2 D&P | [#1381](https://utcustomcontent.com/map/1381) | ⬜ |
| FR-Spacecadet | FR | tidu | [#526](https://utcustomcontent.com/map/526) | ⬜ |
| FR-Split | FR | BUAS Y2 D&P | [#1397](https://utcustomcontent.com/map/1397) | ⬜ |
| FR-Station | FR | BUAS Y2 D&P | [#1398](https://utcustomcontent.com/map/1398) | ⬜ |
| FR-SteakIsland | FR | BloodK1nG | [#1894](https://utcustomcontent.com/map/1894) | ⬜ |
| FR-Testmap2 | FR | KozAnd | [#640](https://utcustomcontent.com/map/640) | ⬜ |
| FR-Thatcher_003 | FR | york_wbu | [#530](https://utcustomcontent.com/map/530) | ⬜ |
| FR-Theatre | FR | BUAS Y2 D&P | [#1372](https://utcustomcontent.com/map/1372) | ⬜ |
| FR-TheObservatory | FR | TheReckoning | [#538](https://utcustomcontent.com/map/538) | ⬜ |
| FR-Villa | FR | BUAS Y2 D&P | [#1380](https://utcustomcontent.com/map/1380) | ⬜ |
| Fudge Factory | FR | BrokenOnion | [#888](https://utcustomcontent.com/map/888) | ⬜ |
| Grim | FR | RicSim | [#1800](https://utcustomcontent.com/map/1800) | ⬜ |
| Heist+ | FR | ployed | [#1393](https://utcustomcontent.com/map/1393) | ⬜ |
| Honeycomb | FR | ployed | [#656](https://utcustomcontent.com/map/656) | ⬜ |
| Lost City of Loh-UC | FR/SIEGE | Shaddycat | [#1274](https://utcustomcontent.com/map/1274) | ⬜ |
| Meltdown_wip2 | FR/DM/CTF/TDM/iCTF | RedRexRotor | [#1674](https://utcustomcontent.com/map/1674) | ⬜ |
| MeltUp | FR | Doctor Beaver | [#319](https://utcustomcontent.com/map/319) | ⬜ |

</details>

<details>
<summary><b>Bunny Track (BT)</b> — 41 map, ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| BT 2P Dualrun | BT | BT Dev Team | [#519](https://utcustomcontent.com/map/519) | ⬜ |
| BT Air Race | BT | BT Dev Team | [#424](https://utcustomcontent.com/map/424) | ⬜ |
| BT Air Race 2 | BT | BT Dev Team | [#1147](https://utcustomcontent.com/map/1147) | ⬜ |
| BT Crack | BT | BT Dev Team | [#432](https://utcustomcontent.com/map/432) | ⬜ |
| BT Further | BT | BT Dev Team | [#1288](https://utcustomcontent.com/map/1288) | ⬜ |
| BT GBR | BT | BT Dev Team | [#425](https://utcustomcontent.com/map/425) | ⬜ |
| BT H.O.P | BT | Sebastien_Klof | [#854](https://utcustomcontent.com/map/854) | ⬜ |
| BT Indus12 | BT | BT Dev Team | [#433](https://utcustomcontent.com/map/433) | ⬜ |
| BT Joust | BT | BT Dev Team | [#434](https://utcustomcontent.com/map/434) | ⬜ |
| BT LavaKEK | BT | BT Dev Team | [#452](https://utcustomcontent.com/map/452) | ⬜ |
| BT Movement Training | BT | BT Dev Team | [#426](https://utcustomcontent.com/map/426) | ⬜ |
| BT Osiris | BT | Hyp3-R | [#859](https://utcustomcontent.com/map/859) | ⬜ |
| BT Pulse | BT | BT Dev Team | [#435](https://utcustomcontent.com/map/435) | ⬜ |
| BT RadicalTrials 1 | BT | BT Dev Team | [#429](https://utcustomcontent.com/map/429) | ⬜ |
| BT RadicalTrials 2 | BT | BT Dev Team | [#430](https://utcustomcontent.com/map/430) | ⬜ |
| BT Radioactive | BT | BT Dev Team | [#431](https://utcustomcontent.com/map/431) | ⬜ |
| BT Roaster | BT | Hyp3-R | [#484](https://utcustomcontent.com/map/484) | ⬜ |
| BT Rooms | BT | timiimit | [#868](https://utcustomcontent.com/map/868) | ⬜ |
| BT Rooms Training | BT | timiimit | [#872](https://utcustomcontent.com/map/872) | ⬜ |
| BT ScoobTest | BT | BT Dev Team | [#428](https://utcustomcontent.com/map/428) | ⬜ |
| BT Star Lab | BT | BT Dev Team | [#495](https://utcustomcontent.com/map/495) | ⬜ |
| BT Swamp Ruins | BT | BT Dev Team | [#436](https://utcustomcontent.com/map/436) | ⬜ |
| BT The Escape | BT | timiimit | [#675](https://utcustomcontent.com/map/675) | ⬜ |
| BT YouAreLOL | BT | BT Dev Team | [#427](https://utcustomcontent.com/map/427) | ⬜ |
| BT-Ancient_Halls | BT | Bengeance | [#486](https://utcustomcontent.com/map/486) | ⬜ |
| BT-Chantry | BT | vohzd | [#661](https://utcustomcontent.com/map/661) | ⬜ |
| BT-ChatoKEK | BT | BT Dev Team | [#860](https://utcustomcontent.com/map/860) | ⬜ |
| BT-CouilleNoire | BT | BT Dev Team | [#850](https://utcustomcontent.com/map/850) | ⬜ |
| BT-CrashOut | BT | Metalfist | [#976](https://utcustomcontent.com/map/976) | ⬜ |
| BT-Grenadier | BT | Sebastien_Klof | [#1191](https://utcustomcontent.com/map/1191) | ⬜ |
| BT-H.O.P Lite | BT | Sebastien_Klof | [#855](https://utcustomcontent.com/map/855) | ⬜ |
| BT-Happy2019 | BT | BT Dev Team | [#849](https://utcustomcontent.com/map/849) | ⬜ |
| BT-LTTT | BT | BT Dev Team | [#851](https://utcustomcontent.com/map/851) | ⬜ |
| BT-Oneshot | BT | AlQuebus | [#502](https://utcustomcontent.com/map/502) | ⬜ |
| BT-Planets_V1 | BT | thinking | [#474](https://utcustomcontent.com/map/474) | ⬜ |
| BT-Plinko | BT | ransom | [#517](https://utcustomcontent.com/map/517) | ⬜ |
| BT-RansomKeK | BT | BT Dev Team | [#1265](https://utcustomcontent.com/map/1265) | ⬜ |
| BT-Rumble_V1 | BT | thinking | [#481](https://utcustomcontent.com/map/481) | ⬜ |
| BT-Summit | BT | flow | [#1295](https://utcustomcontent.com/map/1295) | ⬜ |
| BT-Summit-FinalLevel | BT | flow | [#1937](https://utcustomcontent.com/map/1937) | ⬜ |
| BT-Training Grounds | BT | Sebastien_Klof | [#1192](https://utcustomcontent.com/map/1192) | ⬜ |

</details>

<details>
<summary><b>Domination (DOM)</b> — 12 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| DM-Ra-DOM | DOM | barsam2 | [#1556](https://utcustomcontent.com/map/1556) | ⬜ |
| DM-Rankin Remastered | DOM/SD/DUEL/DM | TomcaT | [#1840](https://utcustomcontent.com/map/1840) | ⬜ |
| DM-Under-sdom | DOM/DM | cafe | [#473](https://utcustomcontent.com/map/473) | ⬜ |
| DOM-Cannon | DOM | Flikswich | [#1522](https://utcustomcontent.com/map/1522) | ⬜ |
| DOM-Chill | DOM | Flikswich | [#1525](https://utcustomcontent.com/map/1525) | ⬜ |
| DOM-Cinder | DOM | Mr.Rubinshtein | [#828](https://utcustomcontent.com/map/828) | ⬜ |
| DOM-Condemned | DOM | Mr.Rubinshtein | [#825](https://utcustomcontent.com/map/825) | ⬜ |
| DOM-Cryptic | DOM | Mr.Rubinshtein | [#827](https://utcustomcontent.com/map/827) | ⬜ |
| DOM-Focus | DOM | Flikswich | [#1523](https://utcustomcontent.com/map/1523) | ⬜ |
| DOM-Ghardhen | DOM | Mr.Rubinshtein | [#826](https://utcustomcontent.com/map/826) | ⬜ |
| DOM-Rankin-LE | DOM | KozAnd | [#1554](https://utcustomcontent.com/map/1554) | ⬜ |
| DOM-Underland | DOM | Flikswich | [#1524](https://utcustomcontent.com/map/1524) | ⬜ |

</details>

<details>
<summary><b>Bombing Run (BR)</b> — 16 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| BR-Anubis | BR | n0niz | [#277](https://utcustomcontent.com/map/277) | ⬜ |
| BR-Bloxeh-Pro | BR | DarkHell | [#1144](https://utcustomcontent.com/map/1144) | ⬜ |
| BR-Disclosure | BR | n0niz | [#280](https://utcustomcontent.com/map/280) | ⬜ |
| BR-Grendelkeep | BR | n0niz | [#318](https://utcustomcontent.com/map/318) | ⬜ |
| BR-Hackfield | BR | the_hack | [#497](https://utcustomcontent.com/map/497) | ⬜ |
| BR-SpaceLego | BR | DarkHell | [#1151](https://utcustomcontent.com/map/1151) | ⬜ |
| BR-Thorns | BR/TDM/iCTF/CTF/ELI | n0niz | [#1118](https://utcustomcontent.com/map/1118) | ⬜ |
| BR-Tombs | BR | DarkHell | [#1148](https://utcustomcontent.com/map/1148) | ⬜ |
| BR-TwinTombs | BR | n0niz | [#265](https://utcustomcontent.com/map/265) | ⬜ |
| BR-TwinTombs-Pro | BR | DarkHell | [#412](https://utcustomcontent.com/map/412) | ⬜ |
| BR-UnrealAges | BR | DarkHell | [#494](https://utcustomcontent.com/map/494) | ⬜ |
| BR-UnrealDUKU | BR | DarkHell | [#1893](https://utcustomcontent.com/map/1893) | ⬜ |
| BR-UnrealSprint | BR | DarkHell | [#1149](https://utcustomcontent.com/map/1149) | ⬜ |
| BR-UnrealSprinta | BR | DarkHell | [#1129](https://utcustomcontent.com/map/1129) | ⬜ |
| BR-WickedX | BR | DarkHell | [#450](https://utcustomcontent.com/map/450) | ⬜ |
| BR-WooT | BR | DarkHell | [#1891](https://utcustomcontent.com/map/1891) | ⬜ |

</details>

<details>
<summary><b>Assault (AS)</b> — 1 map, ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| Meltdown | AS | fatJeff | [#874](https://utcustomcontent.com/map/874) | ⬜ |

</details>

<details>
<summary><b>Assault 2 (AS2)</b> — 22 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| AS-Bakara-2021 | AS2 | BloodK1nG | [#1573](https://utcustomcontent.com/map/1573) | ⬜ |
| AS-Ballistic-2021 | AS2 | BloodK1nG | [#1540](https://utcustomcontent.com/map/1540) | ⬜ |
| AS-Bridge | AS2 | BloodK1nG | [#1663](https://utcustomcontent.com/map/1663) | ⬜ |
| AS-Convoy-2021 | AS2 | — | [#1571](https://utcustomcontent.com/map/1571) | ⬜ |
| AS-Desertstorm-2021 | AS2 | BloodK1nG | [#1539](https://utcustomcontent.com/map/1539) | ⬜ |
| AS-Desolate-2021 | AS2 | BloodK1nG | [#1538](https://utcustomcontent.com/map/1538) | ⬜ |
| AS-Fallencity-2021 | AS2 | BloodK1nG | [#1532](https://utcustomcontent.com/map/1532) | ⬜ |
| AS-FewmoreDollars | AS2 | BloodK1nG | [#1572](https://utcustomcontent.com/map/1572) | ⬜ |
| AS-Frigate-2021 | AS2 | BloodK1nG | [#1534](https://utcustomcontent.com/map/1534) | ⬜ |
| AS-Guardia-2021 | AS2 | BloodK1nG | [#1552](https://utcustomcontent.com/map/1552) | ⬜ |
| AS-Hellraiser | AS2 | BloodK1nG | [#1175](https://utcustomcontent.com/map/1175) | ⬜ |
| AS-Huron-2021 | AS2 | BloodK1nG | [#1533](https://utcustomcontent.com/map/1533) | ⬜ |
| AS-Industrial-2021 | AS2 | BloodK1nG | [#1570](https://utcustomcontent.com/map/1570) | ⬜ |
| AS-Magmafort-2021 | AS2 | BloodK1nG | [#1543](https://utcustomcontent.com/map/1543) | ⬜ |
| AS-Nemphis-2021 | AS2 | BloodK1nG | [#1537](https://utcustomcontent.com/map/1537) | ⬜ |
| AS-Overgrown-2021 | AS2 | BloodK1nG | [#1569](https://utcustomcontent.com/map/1569) | ⬜ |
| AS-Overlord-2021 | AS2 | BloodK1nG | [#1542](https://utcustomcontent.com/map/1542) | ⬜ |
| AS-Riverbed-2021 | AS2 | BloodK1nG | [#1535](https://utcustomcontent.com/map/1535) | ⬜ |
| AS-Rook-2021 | AS2 | BloodK1nG | [#1541](https://utcustomcontent.com/map/1541) | ⬜ |
| AS-SavingChristmas | AS2 | BloodK1nG | [#1664](https://utcustomcontent.com/map/1664) | ⬜ |
| AS-Siege-2021 | AS2 | BloodK1nG | [#1553](https://utcustomcontent.com/map/1553) | ⬜ |
| AS-Subrosa-2021 | AS2 | BloodK1nG | [#1544](https://utcustomcontent.com/map/1544) | ⬜ |

</details>

<details>
<summary><b>Siege (SIEGE)</b> — 10 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| Double Loh Heaven | SIEGE/FR | HELLBNDR | [#869](https://utcustomcontent.com/map/869) | ⬜ |
| FR-City | SIEGE/FR | GSC | [#448](https://utcustomcontent.com/map/448) | ⬜ |
| FR-H21 | SIEGE/FR | unrealxtx | [#1417](https://utcustomcontent.com/map/1417) | ⬜ |
| FR-Invictus | SIEGE/FR | unrealxtx | [#1418](https://utcustomcontent.com/map/1418) | ⬜ |
| FR-MoonPatrol | SIEGE/FR | GSC | [#962](https://utcustomcontent.com/map/962) | ⬜ |
| FR-NecrisLohBeta | SIEGE/FR | krogtomarka | [#1885](https://utcustomcontent.com/map/1885) | ⬜ |
| FR-NecrisLohBetaoptimized | SIEGE/FR | krogtomarka | [#1884](https://utcustomcontent.com/map/1884) | ⬜ |
| FR-Ruination | SIEGE/FR | bezy-boomsa | [#1698](https://utcustomcontent.com/map/1698) | ⬜ |
| FR-ScrapYard | SIEGE/FR | GSC | [#871](https://utcustomcontent.com/map/871) | ⬜ |
| FR-U-Party | SIEGE/FR | GSC | [#298](https://utcustomcontent.com/map/298) | ⬜ |

</details>

<details>
<summary><b>Chaos/Loque (CL) (CL)</b> — 12 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| CL-ArchWays | CL | DarkHell | [#1209](https://utcustomcontent.com/map/1209) | ⬜ |
| CL-Artifact | CL | — | [#1211](https://utcustomcontent.com/map/1211) | ⬜ |
| CL-Blank | CL | — | [#1214](https://utcustomcontent.com/map/1214) | ⬜ |
| CL-DamRedux | CL | DarkHell | [#1210](https://utcustomcontent.com/map/1210) | ⬜ |
| CL-Elite | CL | DarkHell | [#1208](https://utcustomcontent.com/map/1208) | ⬜ |
| CL-Escalation | CL | DarkHell | [#1207](https://utcustomcontent.com/map/1207) | ⬜ |
| CL-LostTomb | CL | — | [#1219](https://utcustomcontent.com/map/1219) | ⬜ |
| CL-MeltdownVR | CL | DarkHell | [#1225](https://utcustomcontent.com/map/1225) | ⬜ |
| CL-Prinsta | CL | DarkHell | [#1216](https://utcustomcontent.com/map/1216) | ⬜ |
| CL-Testmap | CL | UnrealPUGs | [#1673](https://utcustomcontent.com/map/1673) | ⬜ |
| CL-Titan | CL | DarkHell | [#1215](https://utcustomcontent.com/map/1215) | ⬜ |
| MeltDown "VR" | CL | DarkHell | [#1221](https://utcustomcontent.com/map/1221) | ⬜ |

</details>

<details>
<summary><b>Star Battle (SB) (SB)</b> — 2 maps, all ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| CTF-BlackRiver | SB/iCTF/CTF | Metalfist | [#1230](https://utcustomcontent.com/map/1230) | ⬜ |
| CTF-Clarion | SB/CTF/iCTF | Metalfist | [#1234](https://utcustomcontent.com/map/1234) | ⬜ |

</details>

<details>
<summary><b>No gametype tagged (NONE)</b> — 81 map, ⬜</summary>

| Map | Gametypes | Creator | UTCC | Status |
|---|---|---|---|---|
| Broken File | — | AOClan | [#1813](https://utcustomcontent.com/map/1813) | ⬜ |
| Broken Map | — | AOClan | [#1812](https://utcustomcontent.com/map/1812) | ⬜ |
| Courtyard Deathmatch | — | Guadsquad777 | [#1792](https://utcustomcontent.com/map/1792) | ⬜ |
| CTF Talya files | — | garuDa | [#1950](https://utcustomcontent.com/map/1950) | ⬜ |
| CTF-Abreez-SE-UT99 | — | MetalFist | [#1752](https://utcustomcontent.com/map/1752) | ⬜ |
| CTF-Acrony | — | barsam2 | [#1948](https://utcustomcontent.com/map/1948) | ⬜ |
| CTF-Ahead | — | Stevelois | [#1745](https://utcustomcontent.com/map/1745) | ⬜ |
| CTF-BrokenLimits | — | Nitro | [#2010](https://utcustomcontent.com/map/2010) | ⬜ |
| CTF-Command | — | BloodK1nG | [#2050](https://utcustomcontent.com/map/2050) | ⬜ |
| CTF-Duku | — | barsam2 | [#2000](https://utcustomcontent.com/map/2000) | ⬜ |
| CTF-Infiltrate | — | Stevelois | [#695](https://utcustomcontent.com/map/695) | ⬜ |
| CTF-Lance | — | Narayana | [#1928](https://utcustomcontent.com/map/1928) | ⬜ |
| CTF-Mine | — | Narayana | [#1927](https://utcustomcontent.com/map/1927) | ⬜ |
| CTF-Nuance | — | barsam2 | [#1936](https://utcustomcontent.com/map/1936) | ⬜ |
| CTF-Rankin-PRO3 | — | garuDa | [#1934](https://utcustomcontent.com/map/1934) | ⬜ |
| CTF-Switchback | — | UnrealPUGs | [#1778](https://utcustomcontent.com/map/1778) | ⬜ |
| CTF-TomBofRa | — | Nitro | [#2054](https://utcustomcontent.com/map/2054) | ⬜ |
| Deck18 | — | MaCSyS | [#2039](https://utcustomcontent.com/map/2039) | ⬜ |
| DM-2vs2-Oceanic_UT4 | — | madandy | [#2032](https://utcustomcontent.com/map/2032) | ⬜ |
| DM-Abiogenesis | — | Aquilon | [#1679](https://utcustomcontent.com/map/1679) | ⬜ |
| DM-Akar | — | Stevelois | [#793](https://utcustomcontent.com/map/793) | ⬜ |
| DM-Akar CE | — | Stevelois | [#1644](https://utcustomcontent.com/map/1644) | ⬜ |
| DM-Alpu 2050 | — | Stevelois | [#1784](https://utcustomcontent.com/map/1784) | ⬜ |
| DM-Aly | — | Stevelois | [#795](https://utcustomcontent.com/map/795) | ⬜ |
| DM-Artemis | — | TomcaT | [#1593](https://utcustomcontent.com/map/1593) | ⬜ |
| DM-Aryth | — | Stevelois | [#697](https://utcustomcontent.com/map/697) | ⬜ |
| DM-AsteroidTemple | — | BUAS Y2 D&P | [#1643](https://utcustomcontent.com/map/1643) | ⬜ |
| DM-AW-SkatePark-V9 | — | Captain_Wetshat | [#1924](https://utcustomcontent.com/map/1924) | ⬜ |
| DM-AXIOM | — | AOClan | [#1680](https://utcustomcontent.com/map/1680) | ⬜ |
| DM-BIGBOX | — | sotger | [#1564](https://utcustomcontent.com/map/1564) | ⬜ |
| DM-BigBoxShell-v1 | — | sotger | [#1896](https://utcustomcontent.com/map/1896) | ⬜ |
| DM-Chroma | — | Stevelois | [#1116](https://utcustomcontent.com/map/1116) | ⬜ |
| DM-Chroma FPS | — | Stevelois | [#1233](https://utcustomcontent.com/map/1233) | ⬜ |
| DM-Coda | — | Stevelois | [#1249](https://utcustomcontent.com/map/1249) | ⬜ |
| DM-Contact-UT99 | — | niver | [#1670](https://utcustomcontent.com/map/1670) | ⬜ |
| DM-Conveyor | — | MoxNix | [#334](https://utcustomcontent.com/map/334) | ⬜ |
| DM-Cruel | — | Stevelois | [#1441](https://utcustomcontent.com/map/1441) | ⬜ |
| DM-Dakylian | — | Stevelois | [#948](https://utcustomcontent.com/map/948) | ⬜ |
| DM-DeadFall_Brutalist | — | Laurynas.D | [#1793](https://utcustomcontent.com/map/1793) | ⬜ |
| DM-Deck_UT3 | — | madandy | [#2020](https://utcustomcontent.com/map/2020) | ⬜ |
| DM-DeckTesting | — | Manta | [#1902](https://utcustomcontent.com/map/1902) | ⬜ |
| DM-Delta | — | Stevelois | [#694](https://utcustomcontent.com/map/694) | ⬜ |
| DM-DSSection8Refineryb | — | DarkSniper | [#1818](https://utcustomcontent.com/map/1818) | ⬜ |
| DM-Dystopia | — | Stevelois | [#1632](https://utcustomcontent.com/map/1632) | ⬜ |
| DM-Elik | — | Stevelois | [#876](https://utcustomcontent.com/map/876) | ⬜ |
| DM-EO-Portland | — | Heresiarch | [#1982](https://utcustomcontent.com/map/1982) | ⬜ |
| DM-Essence-II | — | MoxNix | [#1791](https://utcustomcontent.com/map/1791) | ⬜ |
| DM-Flux_UT4 | — | madandy | [#2021](https://utcustomcontent.com/map/2021) | ⬜ |
| DM-Fondation | — | Stevelois | [#1669](https://utcustomcontent.com/map/1669) | ⬜ |
| DM-FonDuality | — | Stevelois | [#1681](https://utcustomcontent.com/map/1681) | ⬜ |
| DM-FutureMine | — | Stevelois | [#1699](https://utcustomcontent.com/map/1699) | ⬜ |
| DM-Industrial | — | Wackemall | [#1977](https://utcustomcontent.com/map/1977) | ⬜ |
| DM-KillbillyBarn-UT2004-W | — | Dindrly | [#1889](https://utcustomcontent.com/map/1889) | ⬜ |
| DM-L.E.0. | — | Stevelois | [#1994](https://utcustomcontent.com/map/1994) | ⬜ |
| DM-NetherVille | — | Bah_Mee | [#1687](https://utcustomcontent.com/map/1687) | ⬜ |
| DM-Oblevia, part 1 | — | Stevelois | [#1478](https://utcustomcontent.com/map/1478) | ⬜ |
| DM-Oblevia, part 2 | — | Stevelois | [#1583](https://utcustomcontent.com/map/1583) | ⬜ |
| DM-Oblevia, part 2, Terra | — | Stevelois | [#1770](https://utcustomcontent.com/map/1770) | ⬜ |
| DM-OverDeath | — | BUAS Y2 D&P | [#1630](https://utcustomcontent.com/map/1630) | ⬜ |
| DM-Pressure | — | MoxNix | [#337](https://utcustomcontent.com/map/337) | ⬜ |
| DM-PSI | — | NPABeatdowns | [#1974](https://utcustomcontent.com/map/1974) | ⬜ |
| DM-Q3_DM17_UT4 | — | madandy | [#2016](https://utcustomcontent.com/map/2016) | ⬜ |
| DM-Qu0 | — | Stevelois | [#1444](https://utcustomcontent.com/map/1444) | ⬜ |
| DM-Rankin-J | — | MoxNix | [#649](https://utcustomcontent.com/map/649) | ⬜ |
| DM-SpacedOut | — | BUAS Y2 D&P | [#1620](https://utcustomcontent.com/map/1620) | ⬜ |
| DM-Spirit | — | barsam2 | [#105](https://utcustomcontent.com/map/105) | ⬜ |
| DM-Thaq | — | Stevelois | [#1365](https://utcustomcontent.com/map/1365) | ⬜ |
| DM-Trivial | — | Stevelois | [#1773](https://utcustomcontent.com/map/1773) | ⬜ |
| DM-Tyhoon_Shell | — | northern | [#1832](https://utcustomcontent.com/map/1832) | ⬜ |
| DM-Under_UT4 | — | madandy | [#2018](https://utcustomcontent.com/map/2018) | ⬜ |
| DM-Valas | — | Stevelois | [#1403](https://utcustomcontent.com/map/1403) | ⬜ |
| DM-Waisten | — | garuDa | [#1953](https://utcustomcontent.com/map/1953) | ⬜ |
| DM-Waisten-2k4 | — | Ouch | [#2056](https://utcustomcontent.com/map/2056) | ⬜ |
| DM-Waisten-Shell | — | KozAnd | [#1919](https://utcustomcontent.com/map/1919) | ⬜ |
| DM-Y z e n | — | Stevelois | [#1766](https://utcustomcontent.com/map/1766) | ⬜ |
| FR-Lucalis | — | m-mouse | [#1774](https://utcustomcontent.com/map/1774) | ⬜ |
| FR-Serenity_UT4 | — | madandy | [#2035](https://utcustomcontent.com/map/2035) | ⬜ |
| FR-Sprint | — | UnrealPUGs | [#1591](https://utcustomcontent.com/map/1591) | ⬜ |
| iCTF-Gauss | — | garuDa | [#1944](https://utcustomcontent.com/map/1944) | ⬜ |
| iCTF-Talya | — | garuDa | [#1942](https://utcustomcontent.com/map/1942) | ⬜ |
| U1-01-VortexRikers | — | unrealxtx | [#1783](https://utcustomcontent.com/map/1783) | ⬜ |

</details>

## ut4.timiimit.com

Crawled 2026-08-05: the site is the **UT4 master-server frontend** (server browser, rankings, instructions, account management) — it exposes **no public map index or download list**. Its map content lives in the master server's auth-gated cloudstorage/ruleset API and overlaps UTCC (hubs redirect to UTCC-hosted paks), so it contributes no additional maps beyond the UTCC list above. Re-check if timiimit ever publishes a content directory.
