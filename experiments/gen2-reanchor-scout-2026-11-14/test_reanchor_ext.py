#!/usr/bin/env python3
"""Guards x1–x6 of the extension `reanchor-s4x` (deviations entry 43); each red on record via scripts/mutate.sh
--expect before the run. x1 / x2 / x5 share one ZERO-update resume; x2's KL line, x3 and x4 share one ONE-update run
(3,072 ticks, segment 2's first seeds). Both write to scratch directories only; nothing under artifacts/ is written.

    VIRTUAL_ENV=$A/.venv $A/.venv/bin/python3 -B test_reanchor_ext.py [x1 ...]      (A = ../minifriend-phase2-2026-11-06)
"""
import functools
import json
import sys
import tempfile
from pathlib import Path

import torch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_reanchor as TR  # noqa: E402  (the scout's guards: the spy run, deep equality, the seed-band rows)
R, D, T, same = TR.R, TR.D, TR.T, TR.same

SEED, ARM, RESUME = 4, "reanchor-s4x", 3_250
PARENT = HERE / "artifacts" / "reanchor-s4"
PARENT_SHA = "111b71c2c3b6074fa62014005b7cc4728ad8cbab745570632e6f806582ea3646"     # reanchor-s4/checkpoint.pt, read 2026-11-28
FINAL_SHA = "1f7c739f73099fe29f0f8d3f9c6b67e988e857f9127e7ec5ad205a527ff65ed5"      # reanchor-s4/policy-final.pt (RESULTS-seeds.md)
TRUNK_DIR = D.TRUNK_ARC / "artifacts" / "ppo-g2-trunk-s4"
CONT = D.HERE / "artifacts" / "cont-s4"
load = lambda p: torch.load(p, map_location="cpu", weights_only=False)      # noqa: E731


@functools.cache
def dry():
    return TR._run(RESUME, SEED, True)


@functools.cache
def one():
    return TR._run(RESUME + 1, SEED, True)


def x1():
    """The resume record is reanchor-s4's last full checkpoint, byte for byte, and the trainer built from it."""
    m = dry()
    sha, rk = T.sha256(m["out"] / "checkpoint.pt"), load(m["out"] / "checkpoint.pt")
    man = json.loads((m["out"] / "reanchor-manifest.json").read_text())
    ok = sha == PARENT_SHA == T.sha256(PARENT / "checkpoint.pt") == man.get("parent_checkpoint_sha256") and (rk["update"], rk["segment"]) == (RESUME, 1)
    assert ok, f"the resume record is not reanchor-s4's last checkpoint (copy sha {sha[:12]}, update {rk['update']}, segment {rk['segment']}, manifest {str(man.get('parent_checkpoint_sha256'))[:12]})"
    assert same(dict(m["policy"][0].state_dict()), dict(rk["policy"])), "the resumed policy differs from the checkpoint's"
    for i, key in enumerate(("opt_pi", "opt_v")):
        got, want = m["adam"][i].state_dict()["state"], rk[key]["state"]
        assert len(want) > 0 and same(got, want), f"{key}'s state differs from the checkpoint's"
    assert (man["name"], man["declared"]) == (ARM, False) and T.sha256(PARENT / "policy-final.pt") == FINAL_SHA, "the recorded 10M final moved"


def x2():
    """The anchor has not moved: trunk seed 4's final, not the re-anchored final; the KL to it is the arm's, not zero."""
    m = dry()
    trunk, moved = load(TRUNK_DIR / "policy-final.pt")["state_dict"], load(PARENT / "policy-final.pt")["state_dict"]
    anchor = dict(m["policy"][1].state_dict())
    assert not same(dict(trunk), dict(moved)), "the re-anchored final equals the trunk final: the guard cannot tell them apart"
    assert same(anchor, dict(trunk)) and m["manifest"]["init_sha256"] == TR.p2_common.TRUNK_FINAL_SHA[SEED] == T.sha256(TRUNK_DIR / "policy-final.pt"), \
        f"the anchor is not trunk seed 4's final (manifest init {m['manifest']['init_sha256'][:12]}, anchor equals the re-anchored final: {same(anchor, dict(moved))})"
    kl = one()["rows"][0]["kl_anchor"]
    assert 0.2 <= kl <= 0.6, f"KL to the anchor over the first update is {kl} (the arm read 0.374 at update 3,250)"


def x3():
    """No schedule restart: the first update's index, entropy coefficient, learning rate and beta are cont-s4's at
    update 3,250; the segment is 2."""
    row = one()["rows"][0]
    cont = next(r for r in map(json.loads, (CONT / "metrics.jsonl").open()) if "kl_anchor" in r and r["update"] == RESUME)
    keys = ("update", "ent_coef", "lr", "kl_beta")
    got, want = [row[k] for k in keys], [cont[k] for k in keys]
    assert want == [3250, 0.005506912442396313, 0.0003, 0.04], want
    assert got == want and row["segment"] == 2, f"the first update's schedule differs from cont-s4's: {dict(zip(keys, got))}, segment {row['segment']}, against {dict(zip(keys, want))}"


def x4():
    """The run ends where it is told to, and the declared end is the close of the twelfth bin."""
    m = one()
    last, fin = m["rows"][-1]["update"], load(m["out"] / "policy-final.pt")
    assert (last, len(m["rows"])) == (RESUME, 1), f"the run ends at update {last} after {len(m['rows'])} updates (stop asked: {RESUME + 1})"
    assert (fin["update"], fin["ticks"], fin["arm"], fin["stop_reason"]) == (RESUME, (RESUME + 1) * D.TPU, ARM, "reanchor-ext-end"), (fin["update"], fin["arm"], fin["stop_reason"])
    assert R.EXT_STOP_UPDATE == 3_907 and R.EXT_STOP_UPDATE * D.TPU == 12_002_304 and 3_581 * D.TPU == 11_000_832, R.EXT_STOP_UPDATE
    assert [u for u, _t in D.bin_checkpoints(RESUME, R.EXT_STOP_UPDATE)] == [3_255, 3_580, 3_906], D.bin_checkpoints(RESUME, R.EXT_STOP_UPDATE)
    for args, what in (((None, RESUME + 1, SEED, True), "a short run was allowed to write under artifacts/"),
                       ((Path(tempfile.mkdtemp(prefix="reanchor-")), RESUME, 2, True), "an extension of seed 2 was allowed")):
        try:
            R.run(*args)
        except AssertionError:
            continue
        raise AssertionError(what)


def x5():
    """The extension draws run index 127 on segment 2, and the stripe's SEED-BANDS row names it."""
    man = dry()["manifest"]
    lo, hi = T.seed_stripe(127)
    assert (man["run_index"], man["segment"], man["seed_base"]) == (127, 2, lo + 2_000) == (127, 2, 2_640_002_000), \
        f"the extension draws run index {man['run_index']}, segment {man['segment']}, seed base {man['seed_base']}"
    own = [b[2] for b in TR._bands() if (b[0], b[1]) == (lo, hi)]
    assert len(own) == 1 and "`reanchor-s4`" in own[0] and "`reanchor-s4x`" in own[0] and "segment 2" in own[0], f"the stripe's SEED-BANDS row does not name the extension: {own}"


def x6():
    """The two seatings seat the extension's own bin checkpoints; the recorded seating still seats the recorded final."""
    sys.path.insert(0, str(HERE.parent / "fog-gen1-cert"))
    import cert_harness_fog as H
    for u in (3_580, 3_906):
        name = f"{ARM}-u{u}"
        p = H.artifact_path(H.SEATINGS[name][0])
        assert H.SEATINGS[name] == [f"g2:{ARM}@u{u}"] * 5 and p == HERE / "artifacts" / ARM / f"ckpt-u{u}.pt", f"{name} seats {H.SEATINGS[name][0]} at {p}"
    old = H.artifact_path(H.SEATINGS["reanchor-s4"][0])
    assert old == PARENT / "policy-final.pt" and T.sha256(old) == FINAL_SHA, f"reanchor-s4 seats {old}"


GUARDS = {"x1": x1, "x2": x2, "x3": x3, "x4": x4, "x5": x5, "x6": x6}

if __name__ == "__main__":
    names = sys.argv[1:] or list(GUARDS)
    for n in names:
        GUARDS[n]()
        print(f"{n} ok", flush=True)
    print(f"{len(names)} passed")
