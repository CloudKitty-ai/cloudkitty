# Seed 4's tail: `reanchor-s4x` (deviations entry 43)

Run reached the declared end: True. Missing: none.

**R-T: FADED.** **K1: GAIN KEPT.**

| leg at 40×40 | worlds | worlds with a 300+ streak | worst streak | median world's worst | aborts | team happiness | vs trunk s4 (mean; worlds up of worlds in the mean) | worst streak vs the 10M leg (fell / rose / same) |
|---|---|---|---|---|---|---|---|---|
| trunk s4 | 30 | 3 | 687 | 0 | none | 86.499 | n/a | n/a |
| no-head 2M | 30 | 9 | 719 | 182.5 | none | 89.018 | n/a | n/a |
| no-head final | 30 | 0 | 158 | 4.5 | none | 89.517 | n/a | n/a |
| re-anchored 10M | 30 | 24 | 1000 | 410 | 905004: 3913, 905010: 1128 | 88.418 | +2.093; 28/28 | n/a |
| extension 11M | 30 | 8 | 691 | 190.5 | none | 89.002 | +2.503; 30/30 | 24 / 6 / 0 |
| extension 12M | 30 | 1 | 475 | 41 | none | 88.702 | +2.203; 30/30 | 30 / 0 / 0 |

Extension 11M, the 30 worlds' worst streaks: [42, 47, 74, 96, 109, 109, 112, 139, 140, 141, 155, 161, 174, 187, 189, 192, 194, 214, 215, 225, 238, 275, 339, 370, 379, 513, 541, 616, 672, 691].

Extension 12M, the 30 worlds' worst streaks: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 13, 20, 35, 47, 49, 72, 76, 94, 96, 98, 99, 112, 115, 116, 149, 184, 299, 475].

| run | bin closes at | return | KL to the anchor |
|---|---|---|---|
| reanchor-s4 | 9,000,960 | 0.8966 | 0.2465 |
| reanchor-s4 | 10,002,432 | 0.9013 | 0.3135 |
| reanchor-s4x | 10,002,432 | 0.9012 | 0.3135 |
| reanchor-s4x | 11,000,832 | 0.9026 | 0.3383 |
| reanchor-s4x | 12,002,304 | 0.9012 | 0.3240 |

Probes (update, distress streak): [(3299, 0), (3349, 0), (3399, 0), (3449, 0), (3499, 0), (3549, 0), (3599, 0), (3649, 0), (3699, 0), (3749, 0), (3799, 0), (3849, 13), (3899, 6)].

Predictions:

- T1 FADING: NOT MET
- T3 GAIN KEPT: MET
- T2 fewer than 24 at 11M: MET
- T4 no harm stop, probes under 300: MET
