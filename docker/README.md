# Build containers

The container images used to compile, cook, and pak UT4 (UE5.8) and its maps.
None of them bake in the engine. The engine + UT project tree is bind-mounted
at `/ue` (or the host path) at run time, so the images stay small (Ubuntu 22.04
plus runtime/toolchain libraries).

These Dockerfiles used to live only as loose files on nixtop. They were moved
here on 2026-12-23 so the recipes are versioned with the map sources.

| Directory | Local tag | Registry tag | Used for |
|---|---|---|---|
| `ue58-build/` | `ue56-build:latest` | `ghcr.io/ut4-hub/ue56-build:5.8` | **Compile.** UBT / `Build.sh` for the editor, client, and server (toolchain, SDL, Vulkan, X11 dev libs). The tag still says `ue56` for historical reasons; scripts and workflows reference that name, so it was left as is. |
| `ue58-cook/` | `ue58-cook:latest` | (none) | **Cook.** `ue58-build` + the CEF/Slate runtime libs the editor-cmd needs to start headless for `-run=Cook`. |
| `ue58-editor/` | `ut4-mapport-editor:latest` | (none) | **Headless editor runtime** for the map converter (python commandlets, ticking editor, Lightmass, cook, UnrealPak) with lavapipe software Vulkan. Mirrors `docker/Dockerfile.editor` in [ut4-map-converter](https://github.com/itpick/ut4-map-converter) (commit `5be0820`, branch `fidelity-v4`). That repo is its canonical home, so keep the two in sync. |
| `ut4-arc-runner/` | `ut4-arc-runner:5.8` | `ghcr.io/ut4-hub/ut4-arc-runner:5.8` | **CI runner image** = `ue58-build` + the GitHub Actions runner. This was the image for the ARC runner `ut4-builder` on the old Talos cluster. Today `ut4-builder` is a plain self-hosted runner on picknode-02, so this image is only needed if CI goes back to Kubernetes. |

## Build

Build `ue58-build` first, because `ue58-cook` and `ut4-arc-runner` use it as their base:

```bash
docker build -t ue56-build:latest              docker/ue58-build
docker build -t ue58-cook:latest               docker/ue58-cook
docker build -t ut4-mapport-editor:latest      docker/ue58-editor
docker build -t ut4-arc-runner:5.8             docker/ut4-arc-runner
```

## Where they run

| Host | Role |
|---|---|
| **picknode-02** (192.168.69.2) | Linux compile / cook / pak, and map conversion. Engine trees in `/mnt/nvme/ut4/` (`ue58` = 5.8.0, `ue584` = 5.8.4). Self-hosted runner `picknode-02-linux` (label `ut4-builder`); `/engine` points at the active tree. |
| **old-router** (192.168.68.9) | Windows builds, in the libvirt VM `ue5-win-build` (engine at `C:\UnrealEngine`). Self-hosted runner `oldrouter-win-builder` (label `ut4-win`). Windows doesn't use these Linux containers. |

Typical compile:

```bash
docker run --rm -v /mnt/nvme/ut4:/mnt/nvme/ut4 -w /mnt/nvme/ut4/ue58 -u 1000:1000 -e HOME=/tmp \
  ue56-build:latest ./Engine/Build/BatchFiles/Linux/Build.sh UnrealTournament Linux Development \
  -project=/mnt/nvme/ut4/ue58/UnrealTournament/UnrealTournament.uproject -waitmutex
```
