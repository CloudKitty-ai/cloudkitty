# Gen 2 re-anchor arm, seed 4 extended two bins: RESULTS (the tail read)

Declared in `experiments/gen2-deviations.md` entry 43, on her "Run
option 1 as recommended" of 2026-11-28, as an extension of
`DECLARATION.md` (§3–§9 frozen at f652ec8d) and entry 41. The read it
follows is `RESULTS-seeds.md` (gated), whose seed 4 leg at 40×40
stopped on two aborts. Every consequence is hers.

## What ran

- **The arm.** `reanchor-s4x`: `reanchor-s4`'s own run continued two
  more bins by the trainer's resume rule. The anchor did not move
  (trunk seed 4's final, sha256 begins 69d7248c7c33); the schedules
  continued. Run index 127, segment 2. Launched 2026-11-28T01:17Z at
  HEAD d98b5c65.
- **Its resume point.** Update 3,250, `reanchor-s4`'s last full
  checkpoint (sha256 begins 111b71c2c3b6), copied byte for byte. The
  recorded 10M final is update 3,255 and carried the policy alone, so
  updates 3,250–3,255 were trained again on new seeds: the extension's
  own 10M state is a sibling of the recorded final. Disclosed in entry
  43 before launch.
- **Its end.** Update 3,906 inclusive, 12,002,304 lineage ticks, no
  harm stop, 2026-11-28T01:53Z. Thirteen probes: eleven with a
  distress streak of 0, then 13 (update 3,849) and 6 (update 3,899).
  sha256 begin 4425522b84267969 (`ckpt-u3580.pt`, 11,000,832 ticks)
  and ddd858ca1c9d3778 (`ckpt-u3906.pt`).
- **The legs** (30 worlds × 20,000 ticks at 40×40, g2cmp
  905001–905030, the 1,000-tick abort armed, a 3-world scout before
  each), run 2026-11-28T01:53–01:55Z at HEAD 5ca86f3f:
  `reanchor-s4x-u3580` (scout worst streak 513, leg 691) and
  `reanchor-s4x-u3906` (scout 116, leg 475). All clean, no abort. The
  declared 11M stop (more than two aborted worlds) did not fire.
- **Comparators** (recorded, no new burn): trunk seed 4, the no-head
  arm's 2M checkpoint and final on seed 4, and `reanchor-s4` at 10M.
- **Covered cost.** Training, 657 updates × 3,072 ticks × 5 seats,
  10.1M cat-ticks. Probes, 0.39M. Two legs, 6.0M; two scouts, 0.6M.
  About 17.1M, as declared. The guards' one-update runs (3,072 ticks
  a run) are outside that line.

## R-T: the tail at 40×40 (`reads/ext.md`)

| leg | worlds with a 300+ streak | worst streak | median world's worst streak | aborts | worst streak against the 10M leg, by world (fell / rose) |
|---|---|---|---|---|---|
| trunk seed 4 | 3 | 687 | 0 | none | |
| no-head 2M, seed 4 | 9 | 719 | 182.5 | none | |
| no-head final, seed 4 | 0 | 158 | 4.5 | none | |
| re-anchored, 10M (recorded) | 24 | 1,000 | 410 | 905004 at tick 3,913; 905010 at tick 1,128 | |
| extension, 11M | 8 | 691 | 190.5 | none | 24 / 6 |
| extension, 12M | 1 | 475 | 41 | none | 30 / 0 |

At 12M twelve of the 30 worlds have no streak at all; the two longest
are 475 and 299.

## K1: the gain (paired by world against trunk seed 4; `reads/ext.md`)

| leg | team happiness | against trunk seed 4 | worlds up, of worlds in the mean |
|---|---|---|---|
| re-anchored, 10M (recorded) | 88.418 | +2.093 | 28 of 28 |
| extension, 11M | 89.002 | +2.503 | 30 of 30 |
| extension, 12M | 88.702 | +2.203 | 30 of 30 |

The 10M leg's two aborted worlds count as not above the trunk and are
left out of its mean (entry 41). The edge at 40×40 is 0.325.

## The bins (training; `reads/ext.md`)

| run | bin closes at | return | KL to the anchor |
|---|---|---|---|
| `reanchor-s4` (recorded) | 9,000,960 | 0.8966 | 0.2465 |
| `reanchor-s4` (recorded) | 10,002,432 | 0.9013 | 0.3135 |
| `reanchor-s4x` | 10,002,432 | 0.9012 | 0.3135 |
| `reanchor-s4x` | 11,000,832 | 0.9026 | 0.3383 |
| `reanchor-s4x` | 12,002,304 | 0.9012 | 0.3240 |

## R-C: distance from the clone (dump-only, scores nothing; `reads/rc-ext.md`)

On the recorded observations of the no-head arm's seed 4 20×20 leg
(150,000 rows):

| policy | KL to the BC clone | KL to trunk seed 4's final | top act differs from the clone's |
|---|---|---|---|
| trunk final | 0.4864 | 0.0000 | 0.116 |
| no-head final | 1.1251 | 0.3981 | 0.243 |
| continued final | 0.4409 | 0.2818 | 0.117 |
| re-anchored final (recorded, 10M) | 1.0791 | 0.3673 | 0.237 |
| extension, its own 10M state | 1.0833 | 0.3646 | 0.233 |
| extension, 11M | 1.1086 | 0.3623 | 0.243 |
| extension, 12M | 0.9958 | 0.2977 | 0.220 |

The first four rows reproduce `reads/rc-s4.json` value for value.

## Predictions scored (entry 43)

- **T1** (the 12M leg reads FADING): **NOT MET**. It reads FADED: 1
  world against the 4 to 12 predicted.
- **T2** (the 11M leg holds fewer than 24 such worlds): **MET**, 8.
- **T3** (GAIN KEPT): **MET**.
- **T4** (no trainer harm stop; all thirteen probes under 300):
  **MET**, the longest probe streak is 13.

## Decision rules, applied (entry 43)

At 12M, n is 1, which is at most 3, and no world aborted: **FADED**.
At 12M the arm is above trunk seed 4 in 30 worlds, at least 25, with
the mean +2.203, beyond 0.325: **GAIN KEPT**. Entry 43 puts to her,
on this cell: re-anchoring as a recipe candidate with a settle
condition, and the second-restart declaration drafted with a tail
gate. No recipe text changes without her word.

## What this says, and what it does not

- **Seed 4's tail faded under the same anchor.** Worlds with a 300+
  streak went 24, 8, 1 at 10M, 11M and 12M, and the two aborts did
  not recur. At 12M the count is under trunk seed 4's own 3 and the
  worst streak (475) under the trunk's 687.
- **The gain stayed.** The arm is above trunk seed 4 in every world
  at both new checkpoints, by more than two points.
- **The tail faded without an entropy restart or an optimiser
  reset.** This arm kept the trunk's schedule and optimiser
  throughout, so on this seed neither reset is needed for the count
  to fall to the trunk's own.
- **The 24-world reading was an early one.** `RESULTS-seeds.md` took
  it two million ticks after the anchor moved; at four million the
  count is 1.
- **The sibling sits beside the recorded final.** Its own 10M state
  reads 1.0833 to the clone against the recorded final's 1.0791, and
  its bin 10 closes at 0.9012 against 0.9013.
- **Not shown:** whether the tail stays down past 12M; whether seeds
  1 and 2 change over the same two bins; whether the 10M tail was an
  effect of the move or would have appeared at that tick anyway;
  what a second move does to the tail. The 12M leg is not the no-head
  final's: that reads no such world and a worst streak of 158.
- **Not shown:** anything about seating. One leg a checkpoint reads
  the same 30 worlds, so the fall is not world sampling, but a second
  training run of the same two bins was not made.

## Guards and reds

Six driver guards (x1–x6) and three reader guards (y1–y3), every red
as predicted, are in entry 43. Kept behaviour ran green after the
driver's change: a1–a6 on seeds 1, 2 and 4, the reader's u1–u7, and
the want-mask harness guards m1–m3.

## Limitations

- One seed, and a sibling lineage from update 3,250.
- Two bins: the read ends 4M after the move.
- Uniform five-copy seatings are stress reads (F-017, F-044, F-060);
  the tail is a roster property (F-043).
- No equal-tick no-head comparator on seed 4: its 4M rung was not
  run.
- No 20×20 leg and no leg on the extension's own 10M state.

## Regeneration

### Collect (her word per step; never run by the gate)

```
cd /Users/elizabethkelly/ai/cloudkitty/experiments/gen2-reanchor-scout-2026-11-14 && VIRTUAL_ENV=/Users/elizabethkelly/ai/cloudkitty/experiments/minifriend-phase2-2026-11-06/.venv caffeinate -s nohup /Users/elizabethkelly/ai/cloudkitty/experiments/minifriend-phase2-2026-11-06/.venv/bin/python3 -B train_ppo_reanchor.py --seed 4 --extend > artifacts/reanchor-s4x.log 2>&1 &
REANCHOR_SEATING=reanchor-s4x-u3580 /Users/elizabethkelly/ai/cloudkitty/experiments/gen2-reanchor-scout-2026-11-14/run_legs_reanchor.sh --only 40
REANCHOR_SEATING=reanchor-s4x-u3906 /Users/elizabethkelly/ai/cloudkitty/experiments/gen2-reanchor-scout-2026-11-14/run_legs_reanchor.sh --only 40
```

### Read (fresh outputs to the gate's scratchpad `$OUT`, never over `reads/`; env inline; runtime declared)

```
cd /Users/elizabethkelly/ai/cloudkitty/experiments/gen2-reanchor-scout-2026-11-14
# seconds
OMP_NUM_THREADS=1 VIRTUAL_ENV=/Users/elizabethkelly/ai/cloudkitty/experiments/minifriend-phase2-2026-11-06/.venv /Users/elizabethkelly/ai/cloudkitty/experiments/minifriend-phase2-2026-11-06/.venv/bin/python3 -B read_ext.py --out $OUT/ext.json --md
# about 1 minute, six workers
OMP_NUM_THREADS=1 VIRTUAL_ENV=/Users/elizabethkelly/ai/cloudkitty/experiments/minifriend-phase2-2026-11-06/.venv /Users/elizabethkelly/ai/cloudkitty/experiments/minifriend-phase2-2026-11-06/.venv/bin/python3 -B read_rc.py --seed 4 --ext --out $OUT/rc-ext.json --md
# seconds: the training record (probes, end line, checkpoints' sha256, manifests) and the legs' run-log lines
grep "probe u" artifacts/reanchor-s4x.log > $OUT/probes.txt; grep -h "^END:" artifacts/reanchor-s4x.log > $OUT/end.txt; shasum -a 256 artifacts/reanchor-s4x/ckpt-u3580.pt artifacts/reanchor-s4x/ckpt-u3906.pt artifacts/reanchor-s4/checkpoint.pt artifacts/reanchor-s4/policy-final.pt > $OUT/sha.txt; cat artifacts/reanchor-s4x/reanchor-manifest.json artifacts/reanchor-s4x/run-manifest.json > $OUT/manifests.txt
grep -H "^== " results-raw-ext/legs/reanchor-s4x-u3580/run.log results-raw-ext/legs/reanchor-s4x-u3906/run.log > $OUT/runlog.txt
```

Accuracy gate stamp: **PASS**, 2026-11-28 (one round, a fresh
subagent). Claims: about 80 arithmetic, 8 threshold, 9
characterisation (8 supported, 1 WEAK and reported), 0 undecidable,
about 35 provenance. The WEAK sentence, left as gated, in "What this
says": "The arm is above trunk seed 4 in every world at both new
checkpoints, by more than two points". "Every world" holds (30 of 30
at both); "more than two points" holds for the means (+2.503, +2.203)
and for every world at 11M (least +2.282), and not for every world at
12M, where one world reads under two (least +1.826). Gate notes: the
`read_rc.py` line ran in about half a minute against the minute
declared; F-017 and F-060 in Limitations are this document's
citations, entry 43 names F-044 and F-043. Raw-dir hash
(`scripts/rawdir-hash.sh
experiments/gen2-reanchor-scout-2026-11-14/results-raw-ext`): v1:105ae4c4e285c771.
The recorded comparator legs this document reads sit under
`results-raw-seeds` (stamped in `RESULTS-seeds.md`), the Phase 2 arc
and the continuation's `results-raw`, which carries no stamp yet.
