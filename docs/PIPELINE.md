# Conversion pipeline (intended flow)

Status: **design only** - the automation below is not implemented yet.

1. A visitor clicks **Request conversion** on the catalog site. This opens a pre-filled
   `conversion-request.yml` issue form in `ut4-hub/ut4-map-sources` (label `conversion-request`).
2. A maintainer reviews the request and adds the **`approved`** label.
3. The label triggers a workflow on the self-hosted runner on **host-b**, which downloads the
   cooked UE4.15 pak from UTCC and runs `ut4-hub/ut4-map-converter` to reconstruct an editable UE 5.8 map.
4. The converted map (`.umap`/`.uasset` outputs plus `provenance.json` and the pak sha256) is committed
   and published to `ut4-map-sources`; the issue is commented on and closed.
5. `tools/build_catalog.py` runs again (README/status change), so the site status flips from
   *not started* to *converted* / *ported*.

## Storage: release assets, not Git LFS

Converted `.umap`/`.uasset` outputs should be published as **GitHub release assets**, not tracked with
Git LFS. The free LFS quota is only about 10 GB of storage/bandwidth, which a few hundred converted
maps would exhaust quickly; release assets have no such quota (2 GB per file limit). Keep only small
metadata in git.

## Site data refresh

- `python3 tools/build_catalog.py` regenerates `docs/data/maps.json` from `README.md` plus cached
  snapshots in `tools/cache/` (CI does exactly this; it never scrapes UTCC).
- `--snapshot-releases` refreshes the release snapshot by hand; the converted-maps snapshot (`tools/cache/converted.json`) is frozen.
- `tools/fetch_previews.py` is a one-time, resumable thumbnail fetcher (not run in CI).
