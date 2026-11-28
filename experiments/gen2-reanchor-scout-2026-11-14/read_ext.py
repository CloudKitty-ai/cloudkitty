#!/usr/bin/env python3
"""Seed 4's tail (deviations entry 43): the reads on `reanchor-s4x`, the re-anchor arm on seed 4 continued two bins.
  R-T  scored on the 12M checkpoint's 40×40 leg: n = worlds whose worst distress streak is 300 or more (an aborted
       world counts). FADED n ≤ 3 and no abort; FADING 4–12 and no abort; PERSISTS n ≥ 13 or any abort; UNSCORED the
       leg did not run (WORSE AT 11M if the 11M leg held more than two aborts); STOPPED a trainer harm stop.
  K1   the gain at 12M against trunk seed 4 (entry 41's A2, aborted worlds as there): GAIN KEPT / GAIN NOT KEPT.
Beside them, unscored: the 11M leg; per leg the median world's worst streak, the worlds whose worst streak fell and
rose against the recorded 10M leg, each aborted world's seats and shape; the bins; the probes; recorded comparators.
A leg is read only if its header names its seating's own file by sha256 (read_reanchor.leg).

    VIRTUAL_ENV=$A/.venv $A/.venv/bin/python3 -B read_ext.py --out reads/ext.json [--md]     (seconds)
    (A = ../minifriend-phase2-2026-11-06.) A leg that has not run is left out and named.
"""
import argparse
import json
import statistics
from pathlib import Path

import read_reanchor as RR

HERE, K, C, RC, RP = RR.HERE, RR.K, RR.C, RR.RC, RR.RP
RAW_EXT = HERE / "results-raw-ext"                          # results-raw and results-raw-seeds are hash-stamped
ARM_DIR, PARENT_DIR = HERE / "artifacts" / "reanchor-s4x", HERE / "artifacts" / "reanchor-s4"
END_REASON, END_UPDATE = "reanchor-ext-end", 3_906
FADED_MAX, FADING_MAX, ABORTS_11M = 3, 12, 2                # trunk seed 4's own count; half of the 10M leg's 24; the 10M leg's aborts
LEGS = {"11M": "reanchor-s4x-u3580", "12M": "reanchor-s4x-u3906"}


def ended(final):
    """True only if the run's final records this entry's end: the driver's own stop at update 3,906."""
    import torch
    if not Path(final).exists():
        return False
    ck = torch.load(final, map_location="cpu", weights_only=False)
    return bool(ck.get("stop_reason") == END_REASON and ck.get("update") == END_UPDATE)


def n300(rows):
    """Worlds whose worst distress streak is 300 or more; an aborted world's streak reached the line and counts."""
    return sum(r["max_distress_age"] >= 300 for r in rows.values())


def tail_word(n, aborts, leg_run=True, run_ended=True, aborts_11m=0):
    if not run_ended:
        return "STOPPED"
    if not leg_run:
        return "WORSE AT 11M" if aborts_11m > ABORTS_11M else "UNSCORED"
    if aborts or n > FADING_MAX:
        return "PERSISTS"
    return "FADED" if n <= FADED_MAX else "FADING"


def tail(rows):
    streaks = sorted(r["max_distress_age"] for r in rows.values())
    return {"worlds": len(rows), "n300": n300(rows), "worst_streak": streaks[-1], "median_worst": statistics.median(streaks), "streaks": streaks,
            "aborts": {str(s): r["aborted_streak"]["at_tick"] for s, r in rows.items() if "aborted_streak" in r},
            "aborted": {str(s): {"ticks": r["ticks"], "streak_by_seat": r["max_distress_age_seat"], "shape": [x for x in r["streak_shape"] if x["length"] >= 1000]}
                        for s, r in rows.items() if "aborted_streak" in r},
            "team_mean": sum(RR.R1C.R1.team(r) for r in rows.values()) / len(rows)}


def streak_pairs(rows, other):
    """World by world, this leg's worst streak against another leg's: how many fell, rose, stayed."""
    d = [rows[s]["max_distress_age"] - other[s]["max_distress_age"] for s in sorted(rows) if s in other]
    return {"fell": sum(v < 0 for v in d), "rose": sum(v > 0 for v in d), "same": sum(v == 0 for v in d)}


def probes(run_dir):
    return [(r["update"], r["max_distress_streak"]) for r in map(json.loads, (run_dir / "metrics.jsonl").open()) if r.get("probe")]


def read():
    trunk40, ten = C.battery_rows("g2-s4", 40), RR.leg("reanchor-s4", 40, RR.RAW_SEEDS)
    out = {"ended": ended(ARM_DIR / "policy-final.pt"), "missing": [], "legs": {}, "predictions": {},
           "recorded": {"trunk s4": tail(trunk40), "no-head 2M": tail(RR.leg("r6-nohead-s4-u651", 40, K / "results-raw")),
                        "no-head final": tail(RR.leg("p2u-nohead-s4", 40, C.RAW)), "re-anchored 10M": {**tail(ten), "vs_trunk": RR.paired_seed(ten, trunk40)}},
           "bins": {"reanchor-s4": RC.series(PARENT_DIR), "reanchor-s4x": RC.series(ARM_DIR) if (ARM_DIR / "metrics.jsonl").exists() else []},
           "probes": probes(ARM_DIR) if (ARM_DIR / "metrics.jsonl").exists() else []}
    rows = {}
    for at, name in LEGS.items():
        if (RP.legs_dir(name, 40, RAW_EXT) / f"{name}-g2cmp-30x20000.jsonl").exists():
            rows[at] = RR.leg(name, 40, RAW_EXT)
            out["legs"][at] = {**tail(rows[at]), "vs_trunk": RR.paired_seed(rows[at], trunk40), "streak_vs_10M": streak_pairs(rows[at], ten)}
        else:
            out["missing"].append(f"{name}@40")
    a11 = len(out["legs"]["11M"]["aborts"]) if "11M" in rows else 0
    t = out["legs"].get("12M")
    out["word"] = tail_word(t["n300"] if t else None, len(t["aborts"]) if t else None, bool(t), out["ended"], a11)
    out["gain"] = None if not t else ("GAIN KEPT" if RR.a2_seed(t["vs_trunk"]) else "GAIN NOT KEPT")
    if t:
        out["predictions"] = {"T1 FADING": out["word"] == "FADING", "T3 GAIN KEPT": out["gain"] == "GAIN KEPT"}
    if "11M" in rows:
        out["predictions"]["T2 fewer than 24 at 11M"] = out["legs"]["11M"]["n300"] < 24
    if out["probes"]:
        out["predictions"]["T4 no harm stop, probes under 300"] = bool(out["ended"] and max(s for _u, s in out["probes"]) < 300)
    return out


def md(out):
    L = ["# Seed 4's tail: `reanchor-s4x` (deviations entry 43)", "", f"Run reached the declared end: {out['ended']}. Missing: {', '.join(out['missing']) or 'none'}.", "",
         f"**R-T: {out['word']}.** **K1: {out['gain'] or 'n/a'}.**", "",
         "| leg at 40×40 | worlds | worlds with a 300+ streak | worst streak | median world's worst | aborts | team happiness | vs trunk s4 (mean; worlds up of worlds in the mean) | worst streak vs the 10M leg (fell / rose / same) |", "|---|---|---|---|---|---|---|---|---|"]
    def row(name, r):
        v, p = r.get("vs_trunk"), r.get("streak_vs_10M")
        return (f"| {name} | {r['worlds']} | {r['n300']} | {r['worst_streak']} | {r['median_worst']:g} | {', '.join(f'{a}: {b}' for a, b in r['aborts'].items()) or 'none'} | {r['team_mean']:.3f} | "
                f"{'n/a' if not v else format(v['mean'], '+.3f') + '; ' + str(v['positive']) + '/' + str(v['n'])} | {'n/a' if not p else str(p['fell']) + ' / ' + str(p['rose']) + ' / ' + str(p['same'])} |")
    L += [row(n, r) for n, r in out["recorded"].items()] + [row(f"extension {at}", r) for at, r in out["legs"].items()]
    for at, r in out["legs"].items():
        L += ["", f"Extension {at}, the 30 worlds' worst streaks: {r['streaks']}."]
        for s, a in r["aborted"].items():
            L.append(f"Aborted world {s}: {a['ticks']} ticks, streak by seat {a['streak_by_seat']}, shape {json.dumps(a['shape'])}.")
    L += ["", "| run | bin closes at | return | KL to the anchor |", "|---|---|---|---|"]
    L += [f"| {run} | {b['ticks']:,} | {b['ret']:.4f} | {b['kl']:.4f} |" for run, bins in out["bins"].items() for b in bins]
    L += ["", f"Probes (update, distress streak): {out['probes']}.", "", "Predictions:", ""] + [f"- {k}: {'MET' if v else 'NOT MET'}" for k, v in out["predictions"].items()]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--md", action="store_true")
    a = ap.parse_args()
    out = read()
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(out, indent=1) + "\n")
    if a.md:
        a.out.with_suffix(".md").write_text(md(out))
    print(md(out))
