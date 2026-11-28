#!/usr/bin/env python3
"""Step-7 certification battery harness: the exp-006 `cert_harness6.py`
ported to the fog surface (schema 5: obs 408, heads 39 + 16 = 55) with
one torch policy PER SEAT, so a five-network roster can be read.

Seat specs (one per roster seat, in kitty id order):
  ppo:<slot>   `artifacts/ppo-fog-<slot>/policy-final.pt` (EntityPolicyV5,
               loaded by the shakeout trainer's own loader), greedy on
               both heads under the engine mask
  scripted     the engine's own behavior for that seat (needs_driven at
               four seats, playful at Biscuit's, as the config seats
               them) via ParallelEnv control=; the harness never
               drives these seats

Metrics verbatim from cert_harness6 (global_state.rs layout: PER_KITTY
32, happiness at 6, distress flags at 20..26): mean happiness, low_share
(< 45), floor_touches, max_distress_age (per-(kitty, need) flag streak),
team nash = the engine's per-tick team reward. One continuous world per
run (horizon = ticks), greedy, post-tick metric reads: kitty-eval's
convention, so the all-scripted leg must EXACT-MATCH kitty-eval
--brain needs_driven on the same seed and config (validation (a) of the
006 protocol, run before any battery leg).

    cert_harness_fog.py SEATING BAND [--seeds 30] [--ticks 20000]
                        [--config anchor-b3.toml] [--workers 6]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tomllib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPTS = HERE.parent
REPO = EXPTS.parent
sys.path.insert(0, str(EXPTS / "attn-oracle-2026-08-15"))
sys.path.insert(0, str(EXPTS / "fog-gen1-shakeout" / "trainer"))
sys.path.insert(0, str(EXPTS / "exp-006-character-gen"))
sys.path.insert(0, str(EXPTS))

LOW_HAPPINESS = 45.0
# reward.rs: Nash welfare = exp(mean ln(h/100 + eps)) - eps at p = 0, eps 0.01 (the
# [rl.reward] default; anchor-b3.toml sets none). The engine's reward uses UNCLAMPED
# happiness; the state carries the engine's clamped value, so `nash_state` equals the
# reward wherever no seat sits at the floor (floor_touches 0), which is every leg read
# so far. It exists so the all-scripted roster, which has no policy agent and therefore
# no reward stream, gets a paired team number.
REWARD_EPS, TERM_FLOOR = 0.01, 1e-4
PER_KITTY, HAP, DIST0 = 32, 6, 20
# global_state.rs per-kitty layout: needs 6 (sleep at 2), happiness, pos 2, activity one-hot 7
# (idle, rest, sleep, eat, drink, play, groom), social flag, partner present, partner index /
# (roster - 1), progress, distress 6, traits 6 (v1) / identity 14 (v2, spec 058 FR-009).
# Every within-block offset above sits in the prefix the two versions share; only the
# block STRIDE differs (32 vs 40). run_one re-keys PER_KITTY from the live state width
# via coverage_read.infer_block (one home for the inference), refusing unknown widths —
# before 2026-10-14 the 32 was unconditional and a v2 state was misread silently.
NEED_SLEEP, POS0, ACT0, SLEEP_ACT, PARTNER_PRESENT, PARTNER_IDX = 2, 7, 9, 2, 17, 18
NEED_BINS = (5.0, 10.0, 20.0, 40.0)  # beam-world screen: sleep need at a sleep start, bins <5, 5-10, 10-20, 20-40, >=40 (rule 4 read)
# enrichment-bonus screen (2026-09-26): play accounting on the global state.
# GATE_NEED_IDX = the five gate needs (Eat, Drink, Sleep, Cuddle, Bath; Play=3
# excluded); GATE_BINS bins a play start's WORST gate need (x100) as <15,
# 15-25, >=25 -- the trainer ramp's full / interior / zero regions.
PLAY_ACT = 5
GATE_NEED_IDX = (0, 1, 2, 4, 5)
GATE_BINS = (15.0, 25.0)
# enrichment-decay sweep (2026-09-26): the needs block. NEED_HIST_BINS
# histograms every cat-tick's worst gate need (x100) — the over-tending
# read; EAT_ACT/DRINK_ACT tick counts catch the tending shift itself.
NEED_HIST_BINS = (10.0, 15.0, 20.0, 25.0, 30.0)
EAT_ACT, DRINK_ACT = 3, 4
N_ACT, N_MSG = 39, 16
N_HEADS = N_ACT + N_MSG
OBS_DIM = 408
# Gen 2 trunk seats (`g2:<slot>`, schema 6 / obs_layout_v6): obs 399,
# heads 35 + 16 = 51 (gen2-cert-battery-2026-10-20/DECLARATION.md).
# A roster is ONE schema: g2 seats never mix with ppo/plan seats.
SCHEMA_DIMS = {"v5": (OBS_DIM, N_ACT, N_HEADS), "v6": (399, 35, 51)}
NEG_INF = float("-inf")
# CERT_ARTS: another pass's artifact root (beam-world screen tier 2, 2026-09-19); read at import so
# spawned workers see it too. Seat specs stay `ppo:<slot>` -> <root>/ppo-fog-<slot>/policy-final.pt.
ARTS = Path(os.environ["CERT_ARTS"]) if os.environ.get("CERT_ARTS") else HERE / "artifacts"
G2_ARTS = EXPTS / "gen2-trunk-training-2026-10-18" / "artifacts"
# Phase 2 arm seats (`p2:<slot>`, minifriend-phase2-2026-11-06/DECLARATION.md §6 R-1; the arm's policy with its
# frozen head inline, heads_online.P2Actor — one forward, every home): the same v6 schema as g2 seats.
P2_ARC = EXPTS / "minifriend-phase2-2026-11-06"
# The trunk continuation's finals (`g2:cont-s<k>`, gen2-trunk-continuation-2026-11-10/DECLARATION.md §6 R-1): the
# trunk's own policy class and seat kind, the artifact under that arc.
CONT_ARC = EXPTS / "gen2-trunk-continuation-2026-11-10"
# The re-anchor scout's final (`g2:reanchor-s1`, gen2-reanchor-scout-2026-11-14/DECLARATION.md §6 R-B): the trunk's
# policy class and seat kind, the artifact under that arc.
REANCHOR_ARC = EXPTS / "gen2-reanchor-scout-2026-11-14"
RESCUE_ARC = EXPTS / "scripted-rescue-probe-2026-11-14"
# The want-mask screen (want-mask-screen-2026-11-16/DECLARATION.md §3, deviations entry 42): seatings whose NAME starts
# with this hand every seat an observation with the want-intensity cells zeroed (mask_want_intensity). Schema 6 only.
WANT_MASK = "wantmask-"
V6_KINDS = ("g2:", "p2:")
DEFAULT_CONFIG = HERE / "anchor-b3.toml"


def artifact_path(spec):
    """The policy artifact a seat spec resolves to (one home: load_model
    and provenance both use it). `plan:<slot>` rides the ppo artifact."""
    kind, name = spec.split(":", 1)
    name, _, rung = name.partition("@")        # `<run>@u<update>`: that run's bin checkpoint (R-6's ladder rungs)
    leaf = f"ckpt-{rung}.pt" if rung else "policy-final.pt"
    if kind == "g2":
        if name.startswith("cont-"):
            return CONT_ARC / "artifacts" / name / leaf
        if name.startswith("reanchor-"):
            return REANCHOR_ARC / "artifacts" / name / leaf
        return G2_ARTS / f"ppo-g2-{name}" / leaf
    if kind == "p2":
        return P2_ARC / "artifacts" / name / leaf
    return ARTS / f"ppo-fog-{name}" / leaf

# Seat order = kitty id order in the config: Miso, Biscuit, Pumpkin, Kittybear, Clementine.
SEATINGS = {
    "scripted": ["scripted"] * 5,
    # Gen 1 candidate roster A (Experiments' proposal 2026-09-15 from RESULTS.md;
    # five distinct networks; the seats are the owner's after the battery):
    #   Miso cand-s2 · Biscuit cand-s1 (giver row 0, duets 62/1k, breach .018)
    #   Pumpkin dose-lo-s1 (clean on every seat over 108k ticks, nash .929)
    #   Kittybear cand-s4 · Clementine cand-s7
    "gen1-A": ["ppo:cand-s2", "ppo:cand-s1", "ppo:dose-lo-s1", "ppo:cand-s4", "ppo:cand-s7"],
    # Gen 2 trunk battery (step 8, DECLARATION.md 2026-10-20): the
    # CTDE-declared deployment shape — one artifact's weights in all
    # five seats, one seating per completed trunk seed.
    "g2-s1": ["g2:trunk-s1"] * 5,
    "g2-s2": ["g2:trunk-s2"] * 5,
    "g2-s4": ["g2:trunk-s4"] * 5,
    # Seating seeds (deviations entry 5; ROSTER-DECLARATION.md Phase B).
    "g2-s5": ["g2:trunk-s5"] * 5,
    "g2-s6": ["g2:trunk-s6"] * 5,
    "g2-s7": ["g2:trunk-s7"] * 5,
    # Seating analysis rotation (seating-analysis-g2-2026-10-21, owner
    # 2026-10-21 "I approve the five-roster rotation"): cyclic Latin square
    # over s1/s2/s4/s6/s7 — every network sits in every seat exactly once.
    **{f"g2-rot{r + 1}": [f"g2:trunk-{n}" for n in
                          ("s1", "s2", "s4", "s6", "s7")[r:] + ("s1", "s2", "s4", "s6", "s7")[:r]]
       for r in range(5)},
    # Swaps digest (battery DECLARATION §Swaps digest; alternates from
    # deviations entry 7, owner 2026-10-22 "Train the additional seeds so
    # we can run the swaps digest"): the certified roster rot2 with ONE
    # seat replaced by an alternate completed seed; `g2-rot2-swap<k>-<net>`
    # = rot2 with seat k (0 Miso .. 4 Clementine) holding trunk-<net>.
    **{f"g2-rot2-swap{k}-{n}": [f"g2:trunk-{m}" if i != k else f"g2:trunk-{n}"
                                for i, m in enumerate(("s2", "s4", "s6", "s7", "s1"))]
       for n in ("s8", "s9", "s10") for k in range(5)},
    # Mixed-roster test (MIXED-DECLARATION.md, owner 2026-10-20):
    # seat-balanced 2-2-1 rosters — across the three, every network
    # sits in every seat exactly once and each is the singleton once.
    "g2-mix1": ["g2:trunk-s1", "g2:trunk-s1", "g2:trunk-s2", "g2:trunk-s2", "g2:trunk-s4"],
    "g2-mix2": ["g2:trunk-s2", "g2:trunk-s4", "g2:trunk-s1", "g2:trunk-s4", "g2:trunk-s1"],
    "g2-mix3": ["g2:trunk-s4", "g2:trunk-s2", "g2:trunk-s4", "g2:trunk-s1", "g2:trunk-s2"],
    # Phase 2 (minifriend-phase2-2026-11-06/DECLARATION.md §6 R-1, declared 2026-11-06): per arm, (a) UNIFORM per
    # seed `p2u-<arm>-s<k>` — the arm's seed k in all five seats, paired with the recorded g2-s<k> uniform row;
    # (b) ROSTER-SHAPED `p2r-<arm>` — rot2 with Miso / Biscuit / Clementine's seats (trunk s2 / s4 / s1) taken by
    # the arm's s2 / s4 / s1, Pumpkin s6 and Kittybear s7 the trunk's.
    # The nohead s1 seat is the REPLACEMENT run p2-nohead-s1r (deviations entry 25, owner 2026-11-07 "A") and the
    # act10 s1 seat the REPLACEMENT run p2-act10-s1r (entry 26, owner 2026-11-07 "Act10 s1 replace and analyze the
    # failed seed"); the halted p2-nohead-s1 and p2-act10-s1 seat nowhere. The `both` arm (act15 cells ++ needs cells)
    # is the entry-27 canary arm (owner 2026-11-07 "Yes, let's supersede iii and go this route"), seated like the others.
    **{f"p2u-{arm}-s{k}": [f"p2:p2-{arm}-s{k}" + ("r" if (arm, k) in (("nohead", 1), ("act10", 1)) else "")] * 5
       for arm in ("act15", "act10", "nohead", "both") for k in (1, 2, 4)},
    # Phase 2b's needs-only arm (minifriend-needs-arm-2026-11-12/DECLARATION.md §6, deviations entry 36): uniform per seed.
    **{f"p2u-needs-s{k}": [f"p2:p2-needs-s{k}"] * 5 for k in (1, 2, 4)},
    # Phase 2c's true-needs arm (minifriend-true-needs-arm-2026-11-14/DECLARATION.md §6, deviations entry 37): the scout
    # seed, uniform ONLY — its seat reads the engine's state, a measurement that never shares a roster or is served.
    "p2u-truth-s1": ["p2:p2-truth-s1"] * 5,
    # its equal-length read (DECLARATION §6 R-1): the scout's bin checkpoint at update 3,906 (12,002,304 ticks).
    "p2u-truth-s1-u3906": ["p2:p2-truth-s1@u3906"] * 5,
    **{f"p2r-{arm}": [f"p2:p2-{arm}-s2", f"p2:p2-{arm}-s4", "g2:trunk-s6", "g2:trunk-s7",
                      f"p2:p2-{arm}-s1" + ("r" if arm in ("nohead", "act10") else "")]
       for arm in ("act15", "act10", "nohead", "both")},
    # The roster-shaped bar's two permuted TRUNK legs (DECLARATION §6 R-1, ruled 2026-11-06 "as recommended"):
    # rot2's three arm-replaceable seats (Miso, Biscuit, Clementine) hold s1 / s2 / s4 in the two cyclic
    # permutations distinct from rot2's own (s2, s4, s1); Pumpkin s6 and Kittybear s7 fixed.
    "g2-rot2-perm1": ["g2:trunk-s4", "g2:trunk-s1", "g2:trunk-s6", "g2:trunk-s7", "g2:trunk-s2"],
    "g2-rot2-perm2": ["g2:trunk-s1", "g2:trunk-s2", "g2:trunk-s6", "g2:trunk-s7", "g2:trunk-s4"],
    # The trunk continuation (gen2-trunk-continuation-2026-11-10 §6 R-1, declared 2026-11-11): the continued final
    # of trunk seed k in all five seats, paired with the recorded g2-s<k> and p2u-nohead-s<k> uniform rows.
    **{f"cont-s{k}": [f"g2:cont-s{k}"] * 5 for k in (1, 2, 4)},
    # R-6's checkpoint ladder (gen2-deviations.md entry 34): one bin checkpoint of a run in all five seats, at 40x40.
    # u651 (2,002,944 ticks): the re-anchor scout's call 5 (gen2-reanchor-scout-2026-11-14 §6 R-B, deviations entry 38).
    **{f"r6-nohead-s1-u{u}": [f"p2:p2-nohead-s1r@u{u}"] * 5 for u in (651, 1302, 2604, 3906)},
    # the same 2M rung on no-head seeds 2 and 4: the re-anchor arm's A3 comparator per seed (deviations entry 41).
    **{f"r6-nohead-s{k}-u651": [f"p2:p2-nohead-s{k}@u651"] * 5 for k in (2, 4)},
    # The scripted-rescue probe (scripted-rescue-probe-2026-11-14/DECLARATION.md §3, deviations entry 39): the no-head
    # final in all five seats under an eval-time overlay (rescue.py: T facts, P placebo, O observation-only). A
    # measurement: never seated, served or a teacher. The seating NAME carries the overlay (rescue.SEATINGS).
    **{f"rescue-{kind}": ["p2:p2-nohead-s1r"] * 5 for kind in ("T", "P", "O")},
    # The want-mask screen (entry 42): the no-head final and the true-needs final (both 15.0M, trunk seed 1), each in
    # all five seats under the want-intensity mask. A measurement: never seated, served or a teacher.
    WANT_MASK + "nohead-s1": ["p2:p2-nohead-s1r"] * 5,
    WANT_MASK + "truth-s1": ["p2:p2-truth-s1"] * 5,
    # The re-anchor arm (entry 38: the scout, seed 1; entry 41: seeds 2 and 4): each seed's final in all five seats.
    **{f"reanchor-s{k}": [f"g2:reanchor-s{k}"] * 5 for k in (1, 2, 4)},
    # Seed 4's tail (entry 43): `reanchor-s4` continued two more bins as `reanchor-s4x`; its 11M and 12M bin checkpoints.
    **{f"reanchor-s4x-u{u}": [f"g2:reanchor-s4x@u{u}"] * 5 for u in (3580, 3906)},
    **{f"r6-cont-s1-u{u}": [f"g2:cont-s1@u{u}"] * 5 for u in (3255, 3906, 4557, 5208, 5859)},
}
# rep1/rep2: the owner's tail replication of the seated roster (2026-09-15), two more
# disjoint 30-seed bands beyond the declared eval/stress pair
BANDS = {"eval": 870_001, "stress": 880_001, "probe": 40_001, "rep1": 890_001, "rep2": 895_001,
         # fog-deafening-2026-09-23: 4 arms x the SAME 30 seeds (paired by design)
         "deaf": 900_101,
         # world-size-screen-2026-09-24: the size x density grid, paired within config
         "wsize": 900_201,
         # gen2-comparator-legs: skeleton §7, 30 x 20k at 20/40/100 (owner
         # launched 2026-10-17); starts drawn per seed by the engine
         # ([starts] in the g2leg configs, draw-law v1)
         "g2cmp": 905_001}


def load_model(spec):
    """`scripted` -> None; `ppo:<slot>` -> a forward over observation rows; `plan:<slot>` -> the
    same forward under the beam planner (beam-world screen tier 3), which also reads the masks.
    Every callable takes (rows, masks); the plain forward ignores the masks."""
    if spec == "scripted":
        return None
    kind, name = spec.split(":", 1)
    if kind == "plan":
        sys.path.insert(0, str(EXPTS / "beam-world-screen-2026-09-19"))
        from beam_plan import BeamPlanner
        return BeamPlanner(load_model(f"ppo:{name}"))
    if kind == "p2":
        import torch
        sys.path.insert(0, str(P2_ARC))
        from heads_online import actor_from_artifact
        torch.set_num_threads(1)
        actor, _ck = actor_from_artifact(artifact_path(spec), n_obs=None)   # heads sized at the first call (rows per tick)
        return actor
    if kind == "g2":
        import torch
        sys.path.insert(0, str(EXPTS / "gen2-trunk-training-2026-10-18" / "trainer"))
        from model_v6 import EntityPolicyV6
        torch.set_num_threads(1)
        ck = torch.load(artifact_path(spec), map_location="cpu",
                        weights_only=True)
        policy = EntityPolicyV6(**ck["hyper"])
        policy.load_state_dict(ck["state_dict"])
        policy.eval()

        def fwd(rows, masks=None):
            with torch.no_grad():
                return policy(torch.from_numpy(rows)).numpy()
        return fwd
    if kind != "ppo":
        raise ValueError(spec)
    import torch
    from train_ppo_fog import load_policy_ckpt
    torch.set_num_threads(1)
    policy, _ck = load_policy_ckpt(artifact_path(spec))
    policy.eval()

    def fwd(rows, masks=None):
        with torch.no_grad():
            return policy(torch.from_numpy(rows)).numpy()
    return fwd


def beam_acc(roster):
    return {"sleep": [0] * roster, "on_beam": [0] * roster, "conducted": [0] * roster,
            "starts": [0] * roster, "start_dist": [[0, 0, 0, 0] for _ in range(roster)],
            "start_need_bins": [[0] * (len(NEED_BINS) + 1) for _ in range(roster)], "start_need_sum": [0.0] * roster}


def beam_account(st, beams, roster, width, height, prev_sleep, acc):
    """One tick of beam accounting on the global state (beam-world screen, 2026-09-19).

    Per seat: sleeping ticks; ticks asleep ON a beam tile; ticks asleep off-beam beside a
    direct partner who is on a beam (the spec-031 conduction case, read from the state's
    partner slot, without the engine's settled check); sleep starts (a tick asleep after a
    tick not asleep), the Chebyshev distance from the start tile to the nearest beam in the
    WORLD (0 / 1 / 2 / 3-or-more-or-none; Chebyshev by tier 1's declaration, a ring measure, NOT
    the engine's walk distance, which is `walk_distance`), and the sleep need at the start (binned by
    NEED_BINS; the low bins are the rule-4 farming read). Returns this tick's sleeping mask.
    """
    import numpy as np
    sleeping = np.zeros(roster, bool)
    pos = []
    for k in range(roster):
        b = k * PER_KITTY
        pos.append((int(round(float(st[b + POS0]) * width)), int(round(float(st[b + POS0 + 1]) * height))))
        sleeping[k] = int(st[b + ACT0:b + ACT0 + 7].argmax()) == SLEEP_ACT
    for k in range(roster):
        if not sleeping[k]:
            continue
        b = k * PER_KITTY
        acc["sleep"][k] += 1
        if pos[k] in beams:
            acc["on_beam"][k] += 1
        elif st[b + PARTNER_PRESENT] > 0.5:
            p = int(round(float(st[b + PARTNER_IDX]) * (roster - 1)))
            if pos[p] in beams:
                acc["conducted"][k] += 1
        if not prev_sleep[k]:
            acc["starts"][k] += 1
            d = min((max(abs(pos[k][0] - x), abs(pos[k][1] - y)) for x, y in beams), default=3)
            acc["start_dist"][k][min(d, 3)] += 1
            need = float(st[b + NEED_SLEEP]) * 100
            acc["start_need_bins"][k][sum(need >= edge for edge in NEED_BINS)] += 1
            acc["start_need_sum"][k] += need
    return sleeping


def walk_distance(a, b):
    """The engine's walking distance between two tiles: Manhattan. Direction is strictly N/E/S/W, so
    a walk costs |dx| + |dy| steps, adjacency is Manhattan 1, and priced travel is Manhattan plus terrain
    (`grid.rs`: Chebyshev "is *not* a walk cost", its one engine consumer is spawn spreading). Every
    lab instrument that asks "how far is X" or "is X within reach" uses this; the one Chebyshev measure
    in the lab is `beam_account`'s nearest-beam bin, kept as declared in tier 1 and labelled there."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


CLOCK_INDEX = OBS_DIM - 1  # the episode-clock input, the last float of the observation
TRAIN_HORIZON = 2000       # rl.episode.horizon default; the PPO episodes and the probes ran this clock

# --- Hearer-side deafening (fog-deafening-2026-09-23: F-026's fog-era re-run) ---
# Schema-5 layout (observe.rs block_widths; guarded by test_deafen_mask.py):
# SELF_BLOCK 85, KITTY_SLOT 63, four rows. Row-relative: message (recency,
# rate) pairs at 23 (HEAD_KINDS order, 15 kinds), want intensities at 53
# (WANT_KINDS order, 6), answers-me bits at 59 (HERE_KINDS order, 4).
KITTY0, KSLOT, N_KITTY_ROWS = 85, 63, 4
ROW_MSG, ROW_WANT, ROW_ANS, ROW_END = 23, 53, 59, 63
HEAD_WANT = [0, 1, 3, 4, 6, 7]   # HEAD_KINDS indices of the six want kinds
HEAD_HERE = [8, 9, 10, 11]       # HEAD_KINDS indices of the Here family
HEAD_FREE = [2, 5, 12, 13, 14]  # HEAD_KINDS indices of the free register: mew, purr, chirp (+ trill, ekekek reserves)
DEAF_ARMS = {
    "want": (HEAD_WANT, list(range(6)), []),
    "here": (HEAD_HERE, [], list(range(4))),
    "free": (HEAD_FREE, [], []),
    "all": (list(range(15)), list(range(6)), list(range(4))),
    # "rows" is not a kind mask: it erases every heard-only row (present 0,
    # live position) whole, leaving seen-row word content intact -- the
    # position-of-the-unseen channel alone (second collection, prereg-2.md).
    "rows": None,
    # "dir" keeps every heard row's true bearing and destroys its range:
    # the caller is projected to Manhattan distance --dir-r (tiles) along
    # the same bearing (third collection, prereg-3.md: a sweep of R values
    # anchored on dir_r_probe.py's measured heard-distance distribution).
    # Words and answers-me stay.
    "dir": None,
}


def mask_want_intensity(ob):
    """Zero, in place, the six want-intensity cells of each of the four kitty rows of schema-6 observations (N, 399):
    the need a friend's freshest want-call stamped. The call's kind, recency, rate and place stay, and every other
    cell (want-mask-screen-2026-11-16 §3; hearer-side, evaluation only)."""
    import obs_layout_v6 as L
    assert ob.shape[1] == L.OBS_DIM, ob.shape
    for off, _w in L.BLOCKS[:L.COUNTS["kitty"]]:
        ob[:, off + L.ROW_INTENSITY:off + L.ROW_INTENSITY + len(L.WANT_KINDS)] = 0.0
    return ob


def deafen(ob, deaf, dims=None):
    """Zero what hearing put in these observations, in place. Per kitty row:
    the deafened kinds' (recency, rate) pairs, their want intensities, and
    (here-derived) answers-me bits; then any row that exists only by a
    deafened call -- present 0, a live position, and no surviving message
    float -- is zeroed whole, because a deaf hearer would have had a Silent
    row (heard rows carry the call's position). Self-speech (the own message
    block in SELF) and element memory (sight-only, world.rs) stay: neither
    is hearing. The served roster seats no scripted brain, so no WaitForMe
    row exists to survive a mask that only knows HEAD_KINDS."""
    import numpy as np
    if deaf == "rows":
        for r in range(N_KITTY_ROWS):
            row = KITTY0 + r * KSLOT
            heard = (ob[:, row] == 0.0) & (ob[:, row + 3] > 0.0)
            ob[heard, row:row + KSLOT] = 0.0
        return
    if deaf == "dir":
        width, height, dir_r = dims
        for r in range(N_KITTY_ROWS):
            row = KITTY0 + r * KSLOT
            heard = (ob[:, row] == 0.0) & (ob[:, row + 3] > 0.0)
            dx = ob[heard, row + 1] * width
            dy = ob[heard, row + 2] * height
            k = dir_r / (np.abs(dx) + np.abs(dy))
            ob[heard, row + 1] = dx * k / width
            ob[heard, row + 2] = dy * k / height
            ob[heard, row + 3] = dir_r / (width + height)
        return
    kinds, wants, heres = DEAF_ARMS[deaf]
    for r in range(N_KITTY_ROWS):
        row = KITTY0 + r * KSLOT
        for k in kinds:
            ob[:, row + ROW_MSG + 2 * k:row + ROW_MSG + 2 * k + 2] = 0.0
        for w in wants:
            ob[:, row + ROW_WANT + w] = 0.0
        for h in heres:
            ob[:, row + ROW_ANS + h] = 0.0
        heard_only = (
            (ob[:, row] == 0.0)
            & (ob[:, row + 3] > 0.0)
            & (np.abs(ob[:, row + ROW_MSG:row + ROW_END]).max(1) == 0.0)
        )
        ob[heard_only, row:row + KSLOT] = 0.0


def needs_acc(roster):
    return {"worst_need_bins": [[0] * (len(NEED_HIST_BINS) + 1) for _ in range(roster)],
            "eat_ticks": [0] * roster, "drink_ticks": [0] * roster}


def needs_account(st, roster, acc):
    """One tick of needs accounting on the global state (enrichment-decay
    sweep, 2026-09-26). Per seat: the worst gate need binned by
    NEED_HIST_BINS (<10, 10-15, 15-20, 20-25, 25-30, >=30), and ticks in
    Eating / Drinking."""
    for k in range(roster):
        b = k * PER_KITTY
        worst = max(float(st[b + g]) for g in GATE_NEED_IDX) * 100
        acc["worst_need_bins"][k][sum(worst >= edge for edge in NEED_HIST_BINS)] += 1
        act = int(st[b + ACT0:b + ACT0 + 7].argmax())
        if act == EAT_ACT:
            acc["eat_ticks"][k] += 1
        elif act == DRINK_ACT:
            acc["drink_ticks"][k] += 1


def play_acc(roster):
    return {"ticks": [0] * roster, "starts": [0] * roster,
            "start_gate_bins": [[0] * (len(GATE_BINS) + 1) for _ in range(roster)],
            "starts_teammate_distressed": [0] * roster}


def play_account(st, roster, prev_play, acc):
    """One tick of play accounting on the global state (enrichment-bonus
    screen, 2026-09-26). Per seat: ticks in Playing; play STARTS (this tick
    Playing, previous tick not); the starter's worst gate need binned by
    GATE_BINS; starts while any TEAMMATE held an active distress flag."""
    playing = [False] * roster
    dist_any = [False] * roster
    for k in range(roster):
        b = k * PER_KITTY
        playing[k] = int(st[b + ACT0:b + ACT0 + 7].argmax()) == PLAY_ACT
        dist_any[k] = bool((st[b + DIST0:b + DIST0 + 6] > 0).any())
    for k in range(roster):
        if not playing[k]:
            continue
        acc["ticks"][k] += 1
        if not prev_play[k]:
            acc["starts"][k] += 1
            worst = max(float(st[k * PER_KITTY + g]) for g in GATE_NEED_IDX) * 100
            acc["start_gate_bins"][k][sum(worst >= edge for edge in GATE_BINS)] += 1
            if any(dist_any[j] for j in range(roster) if j != k):
                acc["starts_teammate_distressed"][k] += 1
    return playing


def disp_acc(roster):
    return {"together_ticks": [0] * roster, "group_count_sum": 0, "ticks": 0}


def disp_account(st, roster, width, height, acc):
    """One tick of the Gen 2 §9.5 dispersion read (K§4, INVESTIGATE;
    definition declared in gen2-cert-battery-2026-10-20/DECLARATION.md):
    kitties partition into connected components under walk adjacency
    (Manhattan distance <= 1, same tile included); together = in a
    component of size >= 2; group count = components this tick."""
    pos = []
    for k in range(roster):
        b = k * PER_KITTY
        pos.append((int(round(float(st[b + POS0]) * width)),
                    int(round(float(st[b + POS0 + 1]) * height))))
    parent = list(range(roster))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i in range(roster):
        for j in range(i + 1, roster):
            if walk_distance(pos[i], pos[j]) <= 1:
                parent[find(i)] = find(j)
    roots = [find(k) for k in range(roster)]
    sizes = {}
    for r in roots:
        sizes[r] = sizes.get(r, 0) + 1
    for k in range(roster):
        if sizes[roots[k]] >= 2:
            acc["together_ticks"][k] += 1
    acc["group_count_sum"] += len(sizes)
    acc["ticks"] += 1
    return [sizes[roots[k]] for k in range(roster)]


# Group holding (owner 2026-10-21: "That's a great metric, but for our
# certification process"; definition in gen2-cert-battery-2026-10-20/
# ROSTER-DECLARATION.md §Amendment): a cat is HELD on a tick when it is in
# a walk-adjacent group of >= 3, its eat or drink need is at or above
# spec 061's armed line, and it is not eating or drinking. Grouping alone
# is character; holding is the welfare signal.
HOLD_LINE, HOLD_GROUP = 75.0, 3


# Streak shape (owner 2026-10-21: "Agreed on 'parked at relief…' as a good
# test for characterizing streaks"; ROSTER-DECLARATION.md §Amendment 2):
# for each cat's longest per-(cat, need) distress run, the share of its
# ticks spent TENDING (the activity relieves that need), PARKED (standing
# in an activity that relieves a different need), IDLE, MOVING, or OTHER.
SHAPE_NEEDS = ("eat", "drink", "sleep", "play", "cuddle", "bath")
SHAPE_KINDS = ("tending", "parked", "idle", "moving", "other")


def shape_primary(act_slot, partnered):
    """The need an activity relieves for the cat itself (NeedKind index),
    or None: resting relieves cuddle only with a friend; grooming relieves
    the cat's own bath only when alone (grooming a friend relieves the
    friend's)."""
    if act_slot == 1:
        return 4 if partnered else None
    if act_slot == 6:
        return None if partnered else 5
    return {2: 2, 3: 0, 4: 1, 5: 3}.get(act_slot)


def shape_kind(need, act_slot, partnered, moved):
    p = shape_primary(act_slot, partnered)
    if p == need:
        return 0
    if moved:
        return 3
    if p is not None:
        return 1
    return 2 if act_slot == 0 else 4


def shape_acc(roster):
    return {"run": [[0] * 6 for _ in range(roster)],
            "cnt": [[[0] * 5 for _ in range(6)] for _ in range(roster)],
            "best": [None] * roster}


def _shape_close_run(acc, k, j):
    n = acc["run"][k][j]
    best = acc["best"][k]
    if best is None or n > best["length"]:
        acc["best"][k] = {"length": n, "need": SHAPE_NEEDS[j],
                          **{c: round(x / n, 4) for c, x in zip(SHAPE_KINDS, acc["cnt"][k][j])}}
    acc["run"][k][j] = 0
    acc["cnt"][k][j] = [0] * 5


def shape_update(flags, act_slot, partnered, moved, acc):
    """One tick. flags: per cat six distress booleans; act_slot: activity
    one-hot argmax; partnered: partner-present; moved: position changed."""
    for k in range(len(flags)):
        for j in range(6):
            if flags[k][j]:
                acc["run"][k][j] += 1
                acc["cnt"][k][j][shape_kind(j, act_slot[k], partnered[k], moved[k])] += 1
            elif acc["run"][k][j]:
                _shape_close_run(acc, k, j)


def shape_close(acc):
    for k in range(len(acc["run"])):
        for j in range(6):
            if acc["run"][k][j]:
                _shape_close_run(acc, k, j)
    return [b or {"length": 0} for b in acc["best"]]


def hold_acc(roster):
    return {"group3_ticks": [0] * roster, "held_ticks": [0] * roster,
            "held_longest": [0] * roster, "shared_hold_ticks": 0,
            "shared_hold_longest": 0, "_run": [0] * roster, "_shared_run": 0}


def hold_update(sizes, eat, drink, act_slot, acc):
    """One tick. sizes: each cat's group size; eat/drink: need values x100;
    act_slot: activity one-hot argmax (EAT_ACT / DRINK_ACT tend)."""
    held_now = 0
    for k in range(len(sizes)):
        grouped = sizes[k] >= HOLD_GROUP
        held = (grouped and (eat[k] >= HOLD_LINE or drink[k] >= HOLD_LINE)
                and act_slot[k] not in (EAT_ACT, DRINK_ACT))
        acc["group3_ticks"][k] += grouped
        acc["held_ticks"][k] += held
        acc["_run"][k] = acc["_run"][k] + 1 if held else 0
        acc["held_longest"][k] = max(acc["held_longest"][k], acc["_run"][k])
        held_now += held
    acc["shared_hold_ticks"] += held_now >= 2
    acc["_shared_run"] = acc["_shared_run"] + 1 if held_now >= 2 else 0
    acc["shared_hold_longest"] = max(acc["shared_hold_longest"], acc["_shared_run"])


def run_one(args):
    # The tail args are optional (older callers pass shorter tuples; the
    # deaf/dir_r extension silently broke the 7-tuple guard tests, found
    # 2026-09-26): pad with None = feature off.
    args = tuple(args) + (None,) * (11 - len(args))
    seating_name, seed, ticks, config_path, seats_override, control_brain, clock_mode, deaf, dir_r, abort_streak, record_dir = args
    # clock_mode "served": the engine's policy seam pins the clock input to 0 at deploy
    # (behavior.rs decide_sync: "No episode runs at deploy"); the harness does the same so
    # the battery reads the served condition. Verified 2026-09-15: with the clock pinned the
    # harness loop matches the served engine action for action (cloudkitty-server, seed
    # 40001, 14 ticks, five seats). "episode": the binding's t/horizon clock, the training
    # schedule, kept for the record.
    import cloudkitty
    import numpy as np

    with open(config_path, "rb") as f:
        cfg = tomllib.load(f)
    floor = cfg["happiness"]["floor"]
    kitties = cfg["kitty"]
    roster = len(kitties)
    seats = list(seats_override or SEATINGS[seating_name])
    assert len(seats) == roster, (seating_name, roster)
    # One schema per roster. g2 (v6) observations carry no episode-clock
    # input, so "served" is the only truthful clock mode, and the deafen
    # offsets are schema-5 — both refused up front, before the env.
    schema = "v6" if any(s.startswith(V6_KINDS) for s in seats) else "v5"
    if schema == "v6":
        assert all(s == "scripted" or s.startswith(V6_KINDS) for s in seats), seats
        assert clock_mode == "served", \
            f"g2 seats run clock=served only (no clock input exists): {clock_mode}"
        assert deaf is None, "deafen offsets are schema-5; refused for g2 seats"
    obs_dim, n_act, n_heads = SCHEMA_DIMS[schema]

    # control= names the seats the ENGINE drives; each keeps its configured behavior
    control = {f"kitty_{k['id']}": control_brain or k["behavior"]
               for k, s in zip(kitties, seats) if s == "scripted"}
    models = {s: load_model(s) for s in set(seats) if s != "scripted"}

    env = cloudkitty.ParallelEnv(str(config_path), control=control or None, horizon=ticks)
    obs, infos = env.reset(seed=seed)
    # Key the global-state stride off the live width (v1 32 / v2 40); the
    # within-block offsets (HAP, DIST0, ...) are prefix-shared. Module
    # global: the account helpers read it, one run per worker at a time.
    global PER_KITTY
    sys.path.insert(0, str(EXPTS / "gen2-corpus-reads-2026-10-13"))
    from coverage_read import infer_block
    PER_KITTY = infer_block(np.asarray(env.state()).size, roster)[1]
    names = list(env.possible_agents)
    expect = [f"kitty_{k['id']}" for k, s in zip(kitties, seats) if s != "scripted"]
    assert names == expect, (names, expect)
    seat_of = {f"kitty_{k['id']}": s for k, s in zip(kitties, seats)}
    if names:
        w = np.asarray(obs[names[0]], np.float32).shape[0]
        mw = len(infos[names[0]]["mask"])
        assert (w, mw) == (obs_dim, n_heads), (w, mw, schema)

    hap_sum = np.zeros(roster)
    low_ticks = np.zeros(roster, np.int64)
    dist_ticks = np.zeros(roster, np.int64)  # ticks with any distress flag up (F-026's whisper measure)
    floor_touches = np.zeros(roster, np.int64)
    dist_streak = np.zeros((roster, 6), np.int64)
    max_dist_age = 0
    max_dist_age_seat = np.zeros(roster, np.int64)
    reward_sum, n_ticks = 0.0, 0
    nash_state_sum = 0.0
    width, height = cfg["world"]["width"], cfg["world"]["height"]
    beams_acc = beam_acc(roster)
    prev_sleep = np.zeros(roster, bool)
    plays_acc = play_acc(roster)
    prev_play = [False] * roster
    needs_hist = needs_acc(roster)
    aborted_at = None
    # message head per policy seat: counts of the chosen head index per tick (0 = Silent, then HEAD_KINDS
    # order); scripted seats decide inside the engine and are not counted (beam-world screen tier 5, P4)
    msg_counts = {a: [0] * (n_heads - n_act) for a in names}
    disp = disp_acc(roster)
    hold = hold_acc(roster)
    shape = shape_acc(roster)
    prev_tiles = None
    # record_dir (Phase 2 legs): every policy seat's chosen (act, msg) per tick, so a leg is replayable by its
    # recorded actions for the after-the-fact reads (minifriend-phase2 R-2..R-5); nothing else is recorded here.
    rec_acts = np.zeros((ticks, len(names), 2), np.int16) if record_dir else None
    # the scripted-rescue probe's overlay (entry 39): None for every seating but rescue-T / -P / -O
    overlay = None
    if seating_name.startswith("rescue-"):
        sys.path.insert(0, str(RESCUE_ARC))
        import rescue
        overlay = rescue.make(seating_name, cfg, ticks)
        assert overlay is not None and seats == SEATINGS[seating_name] and len(names) == roster, "an overlay runs its own uniform seating only"
    # the want-mask screen (entry 42): off for every seating but wantmask-*
    want_mask = seating_name.startswith(WANT_MASK)
    assert not want_mask or (schema == "v6" and seats == SEATINGS[seating_name]), "the want mask runs its own schema-6 seating only"

    for _t in range(ticks):
        acts = {}
        if names:
            ob = np.stack([np.asarray(obs[a], np.float32) for a in names])
            if schema == "v5":
                if clock_mode == "served":
                    ob[:, CLOCK_INDEX] = 0.0
                elif clock_mode == "train":
                    # the training schedule: t / rl.episode.horizon (default 2000), cycling, no world reset
                    ob[:, CLOCK_INDEX] = (n_ticks % TRAIN_HORIZON) / TRAIN_HORIZON
            if deaf:
                deafen(ob, deaf, (width, height, dir_r))
            if want_mask:
                mask_want_intensity(ob)
            mk = np.stack([np.asarray(infos[a]["mask"], np.uint8) for a in names]).astype(bool)
            lg = np.zeros((len(names), n_heads), np.float32)
            for s, fwd in models.items():
                rows = [i for i, a in enumerate(names) if seat_of[a] == s]
                if rows:
                    # a truth-arm seat (heads_online.TRUTH_ARMS) reads the engine's start-of-tick state; no other seat does
                    kw = {"state": np.asarray(env.state(), np.float32)} if getattr(fwd, "wants_state", False) else {}
                    lg[rows] = np.asarray(fwd(ob[rows], mk[rows], **kw), np.float32)
            a0 = np.where(mk[:, :n_act], lg[:, :n_act], NEG_INF).argmax(1)
            g0 = np.where(mk[:, n_act:], lg[:, n_act:], NEG_INF).argmax(1)
            if overlay is not None:
                # the rule may replace a seat's ACT with one legal act; the message half (g0) is never handed to it,
                # and the observation-only rule is never handed the engine's state
                a0 = overlay.act(np.asarray(env.state(), np.float32) if overlay.wants_state else None, ob, mk, a0)
            acts = {a: (int(a0[i]), int(g0[i])) for i, a in enumerate(names)}
            for i, a in enumerate(names):
                msg_counts[a][int(g0[i])] += 1
            if rec_acts is not None:
                rec_acts[n_ticks, :, 0], rec_acts[n_ticks, :, 1] = a0, g0
        obs, rew, _term, _trunc, infos = env.step(acts)
        st = np.asarray(env.state(), np.float32)
        if names:
            reward_sum += float(rew[names[0]])
        n_ticks += 1
        h_norm = st[HAP:roster * PER_KITTY:PER_KITTY].astype(np.float64)
        nash_state_sum += float(np.exp(np.log(np.maximum(h_norm + REWARD_EPS, TERM_FLOOR)).mean()) - REWARD_EPS)
        for k in range(roster):
            b = k * PER_KITTY
            h = float(st[b + HAP]) * 100
            hap_sum[k] += h
            if h <= floor:
                floor_touches[k] += 1
            if h < LOW_HAPPINESS:
                low_ticks[k] += 1
            flags = st[b + DIST0:b + DIST0 + 6] > 0
            if flags.any():
                dist_ticks[k] += 1
            dist_streak[k] = np.where(flags, dist_streak[k] + 1, 0)
            age = int(dist_streak[k].max())
            max_dist_age_seat[k] = max(max_dist_age_seat[k], age)
            max_dist_age = max(max_dist_age, age)
        beams = {(x, y) for (_id, ty, x, y) in env.elements() if ty == "Sunbeam"}
        prev_sleep = beam_account(st, beams, roster, width, height, prev_sleep, beams_acc)
        prev_play = play_account(st, roster, prev_play, plays_acc)
        needs_account(st, roster, needs_hist)
        sizes = disp_account(st, roster, width, height, disp)
        hold_update(sizes,
                    [float(st[k * PER_KITTY + 0]) * 100 for k in range(roster)],
                    [float(st[k * PER_KITTY + 1]) * 100 for k in range(roster)],
                    [int(st[k * PER_KITTY + ACT0:k * PER_KITTY + ACT0 + 7].argmax())
                     for k in range(roster)], hold)
        tiles = [(int(round(float(st[k * PER_KITTY + POS0]) * width)),
                  int(round(float(st[k * PER_KITTY + POS0 + 1]) * height))) for k in range(roster)]
        shape_update([(st[k * PER_KITTY + DIST0:k * PER_KITTY + DIST0 + 6] > 0).tolist() for k in range(roster)],
                     [int(st[k * PER_KITTY + ACT0:k * PER_KITTY + ACT0 + 7].argmax()) for k in range(roster)],
                     [bool(st[k * PER_KITTY + PARTNER_PRESENT] > 0.5) for k in range(roster)],
                     [prev_tiles is not None and tiles[k] != prev_tiles[k] for k in range(roster)], shape)
        prev_tiles = tiles
        # Welfare-practice streak abort (owner ruled 2026-09-26; the F-053
        # 1,000-tick line is the reference): the leg stops the tick any
        # cat's distress streak REACHES the limit. None = never fires.
        if abort_streak is not None and max_dist_age >= abort_streak:
            aborted_at = n_ticks
            break

    if rec_acts is not None:
        Path(record_dir).mkdir(parents=True, exist_ok=True)
        np.savez_compressed(Path(record_dir) / f"acts-{seed}.npz", acts=rec_acts[:n_ticks], names=np.array(names),
                            seats=np.array(seats), seed=seed, ticks=n_ticks, config_sha256=hashlib.sha256(Path(config_path).read_bytes()).hexdigest(),
                            **(overlay.arrays() if overlay is not None else {}))
    return {
        **({"aborted_streak": {"limit": abort_streak, "at_tick": aborted_at}}
           if aborted_at is not None else {}),
        **({"overlay": overlay.report()} if overlay is not None else {}),
        "play": plays_acc,
        "needs": needs_hist,
        "beam": beams_acc,
        "streak_shape": shape_close(shape),
        "holding": {
            "group3_share": [round(t / max(1, n_ticks), 6) for t in hold["group3_ticks"]],
            "held_share": [round(t / max(1, n_ticks), 6) for t in hold["held_ticks"]],
            "held_longest": hold["held_longest"],
            "shared_hold_ticks": hold["shared_hold_ticks"],
            "shared_hold_longest": hold["shared_hold_longest"]},
        "dispersion": {
            "together_share": [round(t / max(1, disp["ticks"]), 6)
                               for t in disp["together_ticks"]],
            "mean_group_count": round(
                disp["group_count_sum"] / max(1, disp["ticks"]), 4)},
        "plan": {s: dict(m.stats) for s, m in models.items() if hasattr(m, "stats")},
        "msg": msg_counts,
        "seating": seating_name, "seats": seats, "seed": seed, "ticks": n_ticks, "clock": clock_mode,
        "nash": (reward_sum / max(1, n_ticks)) if names else None,
        "nash_state": nash_state_sum / max(1, n_ticks),
        "mean_happiness": (hap_sum / max(1, n_ticks)).round(4).tolist(),
        "low_share": (low_ticks / max(1, n_ticks)).round(6).tolist(),
        "floor_touches": floor_touches.tolist(),
        "max_distress_age": max_dist_age,
        "max_distress_age_seat": max_dist_age_seat.tolist(),
        "dist_ticks": dist_ticks.tolist(),
    }


def provenance(config_path, seats):
    """Stamp the run: config sha, binding, toolchain, and the sha of every policy artifact the
    seating actually uses (was: every artifact in SEATINGS, which breaks under CERT_ARTS)."""
    from census_provenance import binding_identity, stamp
    import cloudkitty
    rustc = subprocess.run(["rustc", "-V"], capture_output=True, text=True)
    return stamp(__file__, repo=REPO, extra={
        "config_sha256": hashlib.sha256(Path(config_path).read_bytes()).hexdigest(),
        "binding": getattr(cloudkitty, "__version__", "unknown"),
        "binding_engine": getattr(cloudkitty, "ENGINE_COMMIT", None),
        "rustc": rustc.stdout.strip() or None,
        "binding_artifacts": binding_identity(cloudkitty),
        "artifacts_root": str(ARTS),
        "artifacts": {s: hashlib.sha256(artifact_path(s).read_bytes()).hexdigest()
                      for s in sorted(set(seats)) if s != "scripted"},
    })


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seating", choices=list(SEATINGS))
    ap.add_argument("band", choices=list(BANDS))
    ap.add_argument("--seeds", type=int, default=30)
    ap.add_argument("--seed0", type=int, default=None)
    ap.add_argument("--ticks", type=int, default=20_000)
    ap.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--out-dir", type=Path, default=HERE / "results-raw" / "battery")
    ap.add_argument("--seat", action="append", default=[],
                    help="override one seat: INDEX=SPEC (report-only swaps)")
    ap.add_argument("--clock", choices=("served", "train", "episode"), default="served",
                    help="served = clock input pinned to 0 as the engine seam does (default); "
                         "train = (t mod 2000)/2000, the PPO/probe schedule, without world resets; "
                         "episode = the binding's t/horizon clock over the whole run (the pre-22:00 legs)")
    ap.add_argument("--control-brain", default=None,
                    help="validation only: force this engine brain on every scripted seat "
                         "(kitty-eval --brain NAME seats one brain everywhere)")
    ap.add_argument("--deaf", choices=tuple(DEAF_ARMS), default=None,
                    help="hearer-side deafening arm (fog-deafening-2026-09-23): zero the named "
                         "kind family in every policy observation before the forward")
    ap.add_argument("--dir-r", type=float, default=None,
                    help="dir arm only: the fixed heard Manhattan distance in tiles")
    ap.add_argument("--abort-streak", type=int, default=None,
                    help="welfare-practice stop (owner ruled 2026-09-26): abort the leg "
                         "when any cat's distress streak reaches N ticks; the row records "
                         "aborted_streak and its shortened tick count")
    ap.add_argument("--record-dir", type=Path, default=None,
                    help="Phase 2 legs: write every policy seat's chosen (act, msg) per tick to "
                         "<dir>/acts-<seed>.npz so the leg replays by its recorded actions")
    a = ap.parse_args()
    assert (a.deaf == "dir") == (a.dir_r is not None), "--dir-r goes with --deaf dir, both or neither"
    seats = list(SEATINGS[a.seating])
    tag = a.seating
    for ov in a.seat:
        i, spec = ov.split("=", 1)
        seats[int(i)] = spec
        tag += f"_s{i}-{spec.split(':', 1)[-1]}"
    seed0 = a.seed0 if a.seed0 is not None else BANDS[a.band]
    jobs = [(a.seating, seed0 + i, a.ticks, str(a.config), seats, a.control_brain, a.clock, a.deaf, a.dir_r, a.abort_streak,
             None if a.record_dir is None else str(a.record_dir)) for i in range(a.seeds)]
    if a.control_brain:
        tag += f"_val-{a.control_brain}"
    if a.deaf == "dir":
        tag += f"-deaf-dir-r{int(a.dir_r)}"
    elif a.deaf:
        tag += f"-deaf-{a.deaf}"
    # Clock suffixes are a v5 disambiguator (v6 has no clock input at
    # all: one truthful mode, no suffix — scout/leg filenames stay
    # seating-band-NxT for the run_legs gate).
    g2 = any(s.startswith(V6_KINDS) for s in seats)
    if not g2:
        if a.clock == "served" and any(s != "scripted" for s in seats):
            tag += "-c0"  # legs before 2026-09-15 22:00 ran the episode clock and carry no suffix
        elif a.clock == "train" and any(s != "scripted" for s in seats):
            tag += "-ctrain"
    a.out_dir.mkdir(parents=True, exist_ok=True)
    out = a.out_dir / f"{tag}-{a.band}-{a.seeds}x{a.ticks}.jsonl"
    with out.open("w") as f:
        f.write(json.dumps({"provenance": provenance(a.config, seats), "seats": seats,
                            "band": a.band, "seed0": seed0}) + "\n")
        with ProcessPoolExecutor(max_workers=a.workers) as ex:
            for r in ex.map(run_one, jobs):
                f.write(json.dumps(r) + "\n")
                f.flush()
                print(f"seed {r['seed']} nash {r['nash']} hap {r['mean_happiness']} "
                      f"mda {r['max_distress_age']} floor {r['floor_touches']}", flush=True)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
