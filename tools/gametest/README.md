# Game test

`ut4_gametest.py` lets the installed UE 5.9 client play a match between its own bots and checks the game's own counters.
Fixed rules decide the result. No AI service is involved, and nothing is sent anywhere.

```
python3 ut4_gametest.py --suite smoke        # DM-Chill, CTF-Face, FR-Fort
python3 ut4_gametest.py --map FR-Loh-IV      # an installed map
```

| Mode | PASS needs |
|---|---|
| all | the match ran, bots joined, at least 3 kills and 3 deaths, no crash |
| CTF, Blitz (FR) | also a flag capture, and a point for a team |

A flag that was carried but never captured is NO VERDICT, not a failure: good defenders can hold for a whole match.
Exit codes: 0 all passed, 1 failed, 2 no verdict, 3 crashed or did not start. Each run leaves `game.log` and `result.json`.

**Speed.** Each frame advances the game by exactly 1/30 s (`-benchmark -fps=30`), and frames run as fast as the computer
can make them. This is safer than the `slomo` command, which makes each step longer, so fast shots and falls are calculated
more coarsely than in a real match.

`python3 test_ut4_gametest.py` checks the rules themselves on made-up logs and needs no game.
