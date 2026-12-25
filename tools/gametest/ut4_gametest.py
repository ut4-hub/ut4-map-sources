#!/usr/bin/env python3
"""ut4_gametest.py - play a bot match and check that the game really works. No AI service, no clicking.

The installed UE 5.9 client plays a match between its own bots. While it runs, the script reads the game's own
counters (kills, deaths, flag pickups, captures, rounds) and then compares them with fixed rules.
The same numbers always give the same verdict.

  python3 ut4_gametest.py --suite smoke              three stock maps: deathmatch, CTF, Blitz
  python3 ut4_gametest.py --map FR-Loh-IV            one installed map (mode comes from the name)
  python3 ut4_gametest.py --map DM-Chill --watch     same test in a window at normal speed

Speed: every frame advances the game by exactly 1/30 s, and frames run as fast as the computer can make them. Bots,
damage and timers behave as at normal speed. The picture is drawn small and not shown; use --watch to see it. The script
does not judge how a map looks.

Exit code: 0 all passed, 1 something failed, 2 no verdict (for example no capture in the time), 3 the game crashed or
did not start. Needs a current Python 3 on Windows, macOS or Linux and no extra packages.
"""
import argparse, json, os, platform, re, subprocess, sys, tempfile, time
from pathlib import Path

FPS = 30
MODES = {"DM": "DM", "TDM": "TDM", "DUEL": "Duel", "CTF": "CTF", "FR": "FlagRun"}
FLAG_MODES = ("CTF", "FR")
SMOKE = [("DM-Chill", "DM"), ("CTF-Face", "CTF"), ("FR-Fort", "FR")]
EXES = {"Windows": ["UnrealTournament/Binaries/Win64/UnrealTournament.exe"],
        "Darwin": ["UnrealTournament.app/Contents/MacOS/UnrealTournament"],
        "Linux": ["UnrealTournament/Binaries/Linux/UnrealTournament"]}
SAMPLE = ["UTGameState MatchState", "UTPlayerState Kills", "UTPlayerState Deaths"]
SAMPLE_FLAG = ["UTTeamInfo Score", "UTPlayerState FlagCaptures", "UTCarriedObject ObjectState",
               "UTCarriedObject HoldingPawn"]
SAMPLE_FR = ["UTFlagRunGameState CTFRound"]


def find_client(root):
    """(executable, folder it runs in) below an install folder."""
    for sub in ("", "Linux", "LinuxNoEditor", "Windows", "WindowsNoEditor"):
        for rel in EXES.get(platform.system(), []):
            p = root / sub / rel
            if p.is_file():
                return p, root / sub
    return None, None


def map_url(name, base):
    """Rebuilt community maps live in /Game/RecoveredMaps; all others are found by name."""
    if name.startswith("/Game/"):
        return name
    if any(True for _ in base.rglob(name + "-Recovered-*.pak")):
        return "/Game/RecoveredMaps/" + name
    return name


def commands(mode, secs, samples):
    what = SAMPLE + (SAMPLE_FLAG if mode in FLAG_MODES else []) + (SAMPLE_FR if mode == "FR" else [])
    step = max(150, secs * FPS // samples)
    out = []
    for f in range(step, secs * FPS - len(what), step):
        out += ["%d:getall %s" % (f + i, w) for i, w in enumerate(what)]
    return ",".join(out)


def read_log(lines):
    """Counters from the `getall` samples in a client log."""
    r = {"in_progress": 0, "last_game_s": 0, "flag_pickups": 0, "rounds": 0, "no_gpu": False}
    best = {"Kills": {}, "Deaths": {}, "FlagCaptures": {}, "Score": {}}
    holder, rounds, active = {}, set(), False
    for line in lines:
        if "Failed to choose a D3D" in line:
            r["no_gpu"] = True
        m = re.search(r'CsvExecCommand : getall (.*)" \[Frame (\d+)\]', line)
        if m:
            active = True
            r["last_game_s"] = max(r["last_game_s"], int(m.group(2)) // FPS)
            continue
        m = re.search(r"\]\d+\) (\w+) \S+PersistentLevel\.(\S+?)\.(\w+) = (.*)$", line) if active else None
        if not m:
            continue
        cls, obj, prop, val = m.group(1), m.group(2), m.group(3), m.group(4).strip()
        if prop == "MatchState" and val.startswith("InProgress"):
            r["in_progress"] += 1
        elif prop == "CTFRound":
            rounds.add(val)
        elif prop == "HoldingPawn":
            if val != "None" and holder.get(obj) != val:
                r["flag_pickups"] += 1
            holder[obj] = val
        elif prop in best and (prop != "Score" or cls == "UTTeamInfo"):
            try:
                best[prop][obj] = max(best[prop].get(obj, 0), int(float(val)))
            except ValueError:
                pass
    r["rounds"] = len(rounds)
    for key, prop in (("kills", "Kills"), ("deaths", "Deaths"), ("captures", "FlagCaptures"), ("team_score", "Score")):
        r[key] = sum(best[prop].values())
    r["players"] = len(best["Kills"])
    return r


def judge(mode, r, exit_code, secs, min_kills=3):
    """(verdict, reason). Fixed rules on the counters, nothing else."""
    if r["no_gpu"] and not r["last_game_s"]:
        return "CRASH", "the game did not start: it found no usable graphics card (update the driver; on a PC without one try --extra -warp)"
    if exit_code == "time limit":
        return "NO VERDICT", "too slow: only %d of %d game seconds before the time limit (--timeout)" % (r["last_game_s"], secs)
    if exit_code != 0:
        where = "at game second %d" % r["last_game_s"] if r["last_game_s"] else "before the match"
        return "CRASH", "the game stopped (exit code %s) %s" % (exit_code, where)
    if not r["in_progress"]:
        return "FAIL", "the match never started"
    if r["players"] < 2:
        return "FAIL", "no bots joined"
    if r["kills"] < min_kills:
        return "FAIL", "only %d kills (need %d)" % (r["kills"], min_kills)
    if r["deaths"] < min_kills:
        return "FAIL", "%d kills but only %d deaths counted" % (r["kills"], r["deaths"])
    if mode in FLAG_MODES:
        if r["captures"] and r["team_score"]:
            return "PASS", "%d capture(s)" % r["captures"]
        if r["captures"]:
            return "FAIL", "a flag was captured but no team got a point"
        if not r["flag_pickups"]:
            return "FAIL", "nobody was seen carrying a flag"
        return "NO VERDICT", "the flag was carried but never captured; try a longer match (--seconds)"
    return "PASS", "%d kills" % r["kills"]


def run(exe, cwd, name, mode, a):
    out = Path(tempfile.mkdtemp(prefix="ut4test-" + re.sub(r"\W+", "_", name) + "-", dir=a.out))
    log = out / "game.log"
    url = "%s?Game=%s?BotFill=%d?SpectatorOnly=1" % (map_url(name, cwd), MODES[mode], a.bots)
    cmd = [str(exe)] + (["UnrealTournament"] if platform.system() != "Darwin" else []) + [
        url, "-nosound", "-unattended", "-nosplash", "-nocrashreports", "-NoCrashReportClient",
        "-userdir=" + str(out / "user"), "-abslog=" + str(log), "-csvCaptureFrames=%d" % (a.seconds * FPS),
        "-csvExecCmds=" + commands(mode, a.seconds, a.samples)]
    cmd += a.extra
    if a.watch:
        cmd += ["-windowed", "-ResX=1280", "-ResY=720", "-UseFixedTimeStep", "-fps=%d" % FPS,
                "-ExecCmds=t.MaxFPS %d" % FPS]
    else:
        cmd += ["-benchmark", "-fps=%d" % FPS, "-benchmarkseconds=%d" % (a.seconds + 5)]
        cmd += ["-nullrhi"] if a.no_graphics else ["-RenderOffscreen", "-windowed", "-ResX=640", "-ResY=360"]
    t0 = time.time()
    with open(out / "stdout.txt", "wb") as so:
        p = subprocess.Popen(cmd, cwd=str(cwd), stdout=so, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        limit, code = a.timeout or a.seconds * 3 + 300, None
        try:
            while code is None:
                code = p.poll()
                if code is None and time.time() - t0 > limit:
                    p.kill(); p.wait(); code = "time limit"
                elif code is None and a.watch and log.exists() and \
                        read_log(open(log, errors="replace"))["last_game_s"] >= a.seconds * 0.95:
                    p.terminate(); p.wait(); code = 0
                else:
                    time.sleep(1)
        except KeyboardInterrupt:
            p.kill(); raise
    wall = time.time() - t0
    r = read_log(open(log, errors="replace")) if log.exists() else read_log([])
    verdict, why = judge(mode, r, code, a.seconds)
    if verdict == "CRASH" and not r["last_game_s"] and not r["no_gpu"]:      # say why it did not start (missing library, blocked by the system...)
        tail = [t for t in (out / "stdout.txt").read_text(errors="replace").splitlines() if t.strip()][-1:]
        why += ": " + tail[0][:200] if tail else ""
    r.update(map=name, mode=mode, verdict=verdict, reason=why, exit_code=code, seconds_asked=a.seconds,
             wall_s=round(wall), speed=round(r["last_game_s"] / wall, 1) if wall else 0,
             graphics=not a.no_graphics, system=platform.platform(), log=str(log))
    (out / "result.json").write_text(json.dumps(r, indent=1))
    print("%-10s %-22s %s | kills %d, deaths %d, flag pickups %d, captures %d, rounds %d | %d game s in %d s (%.1fx)" % (
        verdict, name, why, r["kills"], r["deaths"], r["flag_pickups"], r["captures"], r["rounds"],
        r["last_game_s"], wall, r["speed"]), flush=True)
    print("           details: %s" % out, flush=True)
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--client", default=str(Path.home() / "UnrealTournament59"), help="install folder (default: %(default)s)")
    ap.add_argument("--map", action="append", default=[], help="map name; repeat for several")
    ap.add_argument("--mode", choices=sorted(MODES), help="default: from the map name")
    ap.add_argument("--suite", choices=["smoke"], help="smoke = DM-Chill, CTF-Face, FR-Fort")
    ap.add_argument("--seconds", type=int, default=240, help="length of the match in game seconds (default 240)")
    ap.add_argument("--bots", type=int, default=6)
    ap.add_argument("--samples", type=int, default=24, help=argparse.SUPPRESS)
    ap.add_argument("--no-graphics", action="store_true", help="experimental: much faster, but the current client crashes in it")
    ap.add_argument("--watch", action="store_true", help="show the match in a window at normal speed")
    ap.add_argument("--timeout", type=int, help="give up after this many real seconds")
    ap.add_argument("--extra", nargs=argparse.REMAINDER, default=[], help="extra arguments for the game, e.g. --extra -warp (must come last)")
    ap.add_argument("--out", help="folder for logs and results (default: the system's temp folder)")
    a = ap.parse_args()
    jobs = list(SMOKE) if a.suite else []
    for m in a.map:
        mode = a.mode or m.rsplit("/", 1)[-1].split("-")[0].upper()
        if mode not in MODES:
            ap.error("can't tell the mode of %s from its name; add --mode" % m)
        jobs.append((m, mode))
    if not jobs:
        ap.error("give --map NAME or --suite smoke")
    exe, cwd = find_client(Path(a.client).expanduser().resolve())
    if not exe:
        print("No UT4 client found in %s (use --client FOLDER)" % a.client); return 3
    if a.out:
        a.out = str(Path(a.out).expanduser().resolve()); os.makedirs(a.out, exist_ok=True)
    v = [run(exe, cwd, m, mode, a)["verdict"] for m, mode in jobs]
    print("%d of %d passed" % (v.count("PASS"), len(v)))
    return 3 if "CRASH" in v else 1 if "FAIL" in v else 2 if "NO VERDICT" in v else 0


if __name__ == "__main__":
    sys.exit(main())
