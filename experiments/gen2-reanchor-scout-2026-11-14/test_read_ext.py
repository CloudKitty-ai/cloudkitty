#!/usr/bin/env python3
"""Guards y1–y3 of read_ext.py (deviations entry 43), each red on record before the first read. No mind decides here.

    VIRTUAL_ENV=$A/.venv $A/.venv/bin/python3 -B test_read_ext.py [y1 ...]      (A = ../minifriend-phase2-2026-11-06)
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import read_ext as X  # noqa: E402
RR = X.RR


def y1():
    """The tail word: FADED to 3, FADING 4 to 12, PERSISTS from 13 or on any abort; the cells for a leg not run and a stop."""
    w = X.tail_word
    got = [w(3, 0), w(4, 0), w(12, 0), w(13, 0), w(2, 1), w(None, None, False), w(None, None, False, True, 3), w(None, None, False, True, 2), w(0, 0, True, False)]
    assert got == ["FADED", "FADING", "FADING", "PERSISTS", "PERSISTS", "UNSCORED", "WORSE AT 11M", "UNSCORED", "STOPPED"], f"the tail word reads {got}"


def y2():
    """On recorded rows: the recorded 10M leg (two aborted worlds) and trunk seed 4's 40×40 leg."""
    ten, trunk = RR.leg("reanchor-s4", 40, RR.RAW_SEEDS), RR.C.battery_rows("g2-s4", 40)
    t = X.tail(ten)
    got = (t["n300"], len(t["aborts"]), t["median_worst"], X.tail_word(t["n300"], len(t["aborts"])))
    assert got == (24, 2, 410, "PERSISTS") and sorted(t["aborted"]) == ["905004", "905010"], f"the recorded 10M leg reads {got}, aborted {sorted(t['aborted'])}"
    tt = X.tail(trunk)
    assert (tt["n300"], len(tt["aborts"]), tt["worst_streak"], X.tail_word(tt["n300"], len(tt["aborts"]))) == (3, 0, 687, "FADED"), f"trunk seed 4's leg reads {tt['n300']}, {tt['aborts']}, {tt['worst_streak']}"
    d = [ten[s]["max_distress_age"] - trunk[s]["max_distress_age"] for s in sorted(ten)]
    p = X.streak_pairs(ten, trunk)
    assert len(d) == 30 and p == {"fell": sum(v < 0 for v in d), "rose": sum(v > 0 for v in d), "same": sum(v == 0 for v in d)} and p["rose"] > p["fell"], f"the paired streaks read {p}"
    assert X.streak_pairs(ten, ten) == {"fell": 0, "rose": 0, "same": 30}


def y3():
    """A run reads as ended only if its final records this entry's end: the extension's own final does; the recorded
    `reanchor-s4` final (the scout's end, update 3,255) and a missing file do not."""
    assert X.ended(X.ARM_DIR / "policy-final.pt"), "the extension's final does not read as ended"
    assert not X.ended(X.PARENT_DIR / "policy-final.pt") and not X.ended(X.ARM_DIR / "no-such.pt"), "a run that did not reach the declared end reads as ended"


GUARDS = {"y1": y1, "y2": y2, "y3": y3}

if __name__ == "__main__":
    names = sys.argv[1:] or list(GUARDS)
    for n in names:
        GUARDS[n]()
        print(f"{n} ok", flush=True)
    print(f"{len(names)} passed")
