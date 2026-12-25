#!/usr/bin/env python3
"""Checks of the verdict rules on made-up logs; needs no game: python3 tools/gametest/test_ut4_gametest.py"""
import unittest
import ut4_gametest as g


def log(samples):
    """samples: list of (game second, [(class, object, property, value), ...])"""
    out = []
    for sec, rows in samples:
        out.append('[x][ 1]LogCsvProfiler: Display: CsvExecCommand : getall X" [Frame %d]' % (sec * g.FPS))
        for i, (c, o, p, v) in enumerate(rows):
            out.append("[x][ 1]%d) %s /Game/M.M:PersistentLevel.%s.%s = %s" % (i, c, o, p, v))
    return out


def match(kills=5, deaths=5, caps=0, score=0, holder="None", state="InProgress"):
    return [("UTGameState", "GS_0", "MatchState", state),
            ("UTPlayerState", "PS_0", "Kills", kills), ("UTPlayerState", "PS_1", "Kills", 0),
            ("UTPlayerState", "PS_0", "Deaths", deaths), ("UTPlayerState", "PS_0", "FlagCaptures", caps),
            ("UTTeamInfo", "T_0", "Score", score), ("UTCarriedObject", "F_0", "HoldingPawn", holder)]


class Rules(unittest.TestCase):
    def verdict(self, mode, rows, code=0, sec=119):
        return g.judge(mode, g.read_log(log([(10, match(0, 0)), (sec, rows)])), code, 120)[0]

    def test_dm(self):
        self.assertEqual(self.verdict("DM", match()), "PASS")
        self.assertEqual(self.verdict("DM", match(kills=0)), "FAIL")
        self.assertEqual(self.verdict("DM", match(deaths=0)), "FAIL")

    def test_flags(self):
        pawn = "Pawn'/Game/M.M:PersistentLevel.P_3'"
        for mode in ("CTF", "FR"):
            self.assertEqual(self.verdict(mode, match(caps=1, score=1, holder=pawn)), "PASS")
            self.assertEqual(self.verdict(mode, match(caps=1, holder=pawn)), "FAIL")
            self.assertEqual(self.verdict(mode, match(holder=pawn)), "NO VERDICT")
            self.assertEqual(self.verdict(mode, match()), "FAIL")

    def test_crash_and_no_match(self):
        self.assertEqual(self.verdict("DM", match(), code=-11, sec=60), "CRASH")
        self.assertEqual(self.verdict("DM", match(), code=-11), "CRASH")       # also in the last seconds
        self.assertEqual(self.verdict("DM", match(), code="time limit", sec=40), "NO VERDICT")
        self.assertEqual(g.judge("DM", g.read_log([]), 0, 120)[0], "FAIL")
        self.assertEqual(g.judge("DM", g.read_log([]), 127, 120)[0], "CRASH")

    def test_no_graphics_card(self):
        r = g.read_log(["[x][ 0]LogD3D12RHI: Error: Failed to choose a D3D12 Adapter."])
        verdict, why = g.judge("DM", r, 0, 120)                              # the game itself exits with 0 here
        self.assertEqual(verdict, "CRASH")
        self.assertIn("graphics card", why)

    def test_counters_keep_the_highest_value(self):
        r = g.read_log(log([(10, match(4, 6)), (20, match(0, 0))]))          # a player who left or was reset
        self.assertEqual((r["kills"], r["deaths"]), (4, 6))


if __name__ == "__main__":
    unittest.main()
