#!/usr/bin/env python3
"""The re-anchor scout's thin driver (DECLARATION.md §3, §4; deviations entry 38): `reanchor-s1` is trunk seed 1's
own run resumed EXACTLY as `cont-s1` was (the continuation's `prepare` and `apply_deltas`, called, never copied; the
trainer's own `--resume` path) with these deltas and no other. No trainer file is edited: the deltas are set on the
imported modules and undone when the run returns.

  1. THE ANCHOR is trunk seed 1's final policy (by sha256), not the BC clone: the trainer builds its anchor from its
     init pin, and the resume then loads the checkpoint's policy over the init — the same weights, bit for bit.
  2. A fresh episode-seed stripe: run index 125 (SEED-BANDS.md, claimed 2026-11-14), segment 1 by the resume rule.
  3. TWO BINS: the run ends at update 3,255 inclusive (10,002,432 lineage ticks). `--total-ticks` stays 20,000,000 so
     the schedules continue the trunk's own from progress 0.40 (no restart, no warm-up); the stop is taken here, before
     the first fragment of update 3,256 is collected, and writes `policy-final.pt` (and the closing bin's
     `ckpt-u3255.pt`, as the continuation's checkpoints).
The harm stops are the trainer's own, armed as written; the plateau stop is off (it cannot fire in two bins).

    VIRTUAL_ENV=$A/.venv caffeinate -s nohup $A/.venv/bin/python3 -B train_ppo_reanchor.py [--seed 2|4] > artifacts/reanchor-s<seed>.log 2>&1 &
    (A = experiments/minifriend-phase2-2026-11-06, the declared binding; launched on the owner's word only. An
    interrupted run is re-run with the same command: the trainer's resume rule continues it one segment on.)
    --stop-update N --out-dir <scratch>: the guards' short runs (test_reanchor.py); never a declared run.

THE EXTENSION (deviations entry 43, her word 2026-11-28; seed 4 only): `--seed 4 --extend` continues `reanchor-s4` two
more bins as `reanchor-s4x`, to update 3,906 inclusive (12,002,304 lineage ticks). The anchor does not move. The
trainer keeps its full state every 50 updates and the end at 3,255 wrote the policy alone, so the extension resumes
from the arm's last full checkpoint (update 3,250), copied byte for byte into `artifacts/reanchor-s4x/`, on segment 2
by the trainer's resume rule. Nothing under `artifacts/reanchor-s4/` is written.

    VIRTUAL_ENV=$A/.venv caffeinate -s nohup $A/.venv/bin/python3 -B train_ppo_reanchor.py --seed 4 --extend > artifacts/reanchor-s4x.log 2>&1 &
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

import torch

HERE = Path(__file__).resolve().parent
CONT_ARC = HERE.parent / "gen2-trunk-continuation-2026-11-10"
sys.path.insert(0, str(CONT_ARC))
import train_ppo_cont as D  # noqa: E402
T = D.T

STOP_UPDATE = 3_256                                         # the first update NOT run: the last is 3,255 (two bins)
# trunk seed -> (run index, the sha256 of that trunk seed's final = p2_common.TRUNK_FINAL_SHA). Seed 1 is the scout
# (entry 38); seeds 2 and 4 are deviations entry 41 (her word 2026-11-16), run indices claimed in SEED-BANDS.md.
SEEDS = {1: (125, "a22b8713f517f794dd441ffe59a07004953c3e7637166093dbf78dee1f458364"),
         2: (126, "4040554abaaa1b4255fce455bbccfcadea65d0d61f3aa0396269c0fc7acba086"),
         4: (127, "69d7248c7c33395173889ee068dcf86f7a7e9e18ed4dab59dd316f03ed94b690")}


def arm(seed):
    """(name, trunk slot, run index, anchor path, anchor sha256) of the arm on trunk seed `seed`."""
    index, sha = SEEDS[seed]
    slot = f"trunk-s{seed}"
    return f"reanchor-s{seed}", slot, index, D.TRUNK_ARC / "artifacts" / f"ppo-g2-{slot}" / "policy-final.pt", sha


NAME, TRUNK_SLOT, RUN_INDEX, ANCHOR, ANCHOR_SHA256 = arm(1)  # the scout's, kept for its guards and readers
ARGV_TAIL = []                                              # nothing: --total-ticks stays the trainer's 20,000,000
EXT_STOP_UPDATE = 3_907                                     # entry 43: the first update NOT run; the last is 3,906 (two more bins)
EXT_SEEDS = (4,)                                            # the extension is declared on seed 4 alone


def prepare_ext(seed, out):
    """Entry 43: the byte copy of the arm's own last full checkpoint (update 3,250), the record the trainer resumes."""
    src = HERE / "artifacts" / f"reanchor-s{seed}" / "checkpoint.pt"
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out / "checkpoint.pt")
    assert T.sha256(out / "checkpoint.pt") == T.sha256(src), "the copy differs from the arm's checkpoint"
    return T.sha256(src)


class Done(Exception):
    """The declared end: raised before the stop update's first fragment is collected."""


def run(out=None, stop=None, seed=1, ext=False):
    NAME, TRUNK_SLOT, RUN_INDEX, ANCHOR, ANCHOR_SHA256 = arm(seed)
    assert not ext or seed in EXT_SEEDS, f"the extension is declared on seed {EXT_SEEDS} alone (deviations entry 43)"
    NAME, declared, end = (NAME + "x", EXT_STOP_UPDATE, "reanchor-ext-end") if ext else (NAME, STOP_UPDATE, "reanchor-end")
    stop = declared if stop is None else stop
    out = Path(out) if out else HERE / "artifacts" / NAME
    assert stop == declared or HERE / "artifacts" not in out.resolve().parents, "a short run never writes under artifacts/"
    assert T.sha256(ANCHOR) == ANCHOR_SHA256, f"{ANCHOR} is not trunk seed {seed}'s final"
    keep = (T.PLATEAU_BINS, T.schedules, T.collect_fragment, sys.argv, T.PINS["init_clone"])
    try:
        D.SLOT[NAME] = TRUNK_SLOT
        parent = None
        if ext and not (out / "checkpoint.pt").exists():
            parent = prepare_ext(seed, out)                 # the arm's own last full checkpoint, byte for byte
        elif not (out / "checkpoint.pt").exists():
            D.prepare(NAME, out)                            # the continuation's own byte copy and resume record
        D.apply_deltas(NAME, out)                           # plateau stop off; ckpt-u<update>.pt at every closed bin
        T.SLOTS[NAME] = (T.SLOTS[TRUNK_SLOT][0], RUN_INDEX)
        T.PINS["init_clone"] = str(ANCHOR)
        inner_schedules, inner_collect, at = T.schedules, T.collect_fragment, {}

        def schedules(update, total_updates, args):
            at["update"] = update
            return inner_schedules(update, total_updates, args)

        def collect_fragment(runner, policy, critic, vstats, fragment):
            if at["update"] >= stop:
                u = at["update"] - 1
                rec = {"hyper": policy.hyper, "state_dict": policy.state_dict(), "arm": NAME, "update": u, "ticks": (u + 1) * D.TPU}
                if D.closes_bin(u):
                    torch.save(rec, out / f"ckpt-u{u}.pt")
                torch.save({**rec, "stop_reason": end, "anchor_sha256": ANCHOR_SHA256}, out / "policy-final.pt")
                raise Done
            return inner_collect(runner, policy, critic, vstats, fragment)

        T.schedules, T.collect_fragment = schedules, collect_fragment
        (out / "reanchor-manifest.json").write_text(json.dumps({
            "name": NAME, "trunk_slot": TRUNK_SLOT, "run_index": RUN_INDEX, "seed_stripe": T.seed_stripe(RUN_INDEX),
            "anchor": str(ANCHOR), "anchor_sha256": ANCHOR_SHA256, "stop_update": stop, "end_ticks": stop * D.TPU,
            "declared": stop == declared, **({"parent_checkpoint_sha256": parent} if parent else {}),
            "git_head": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=HERE).stdout.strip()}, indent=1) + "\n")
        sys.argv = ["train_ppo_g2.py", "--slot", NAME, "--resume", "--out-dir", str(out)] + ARGV_TAIL
        try:
            T.main()
        except Done:
            print(f"END: update {stop - 1} inclusive, {stop * D.TPU} lineage ticks -> {out / 'policy-final.pt'}", flush=True)
            return
        raise SystemExit("the trainer returned before the declared end (a stop or the cap): owner-routed, never auto-resumed")
    finally:
        T.PLATEAU_BINS, T.schedules, T.collect_fragment, sys.argv, T.PINS["init_clone"] = keep
        T.SLOTS.pop(NAME, None)
        D.SLOT.pop(NAME, None)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--stop-update", type=int, default=None)
    ap.add_argument("--seed", type=int, default=1, choices=sorted(SEEDS))
    ap.add_argument("--extend", action="store_true", help="deviations entry 43: reanchor-s4 continued two more bins as reanchor-s4x")
    a = ap.parse_args()
    assert (a.out_dir is None) == (a.stop_update is None), "a declared run writes artifacts/<arm> and stops at its declared update; anything else is the guards'"
    run(a.out_dir, a.stop_update, a.seed, a.extend)
