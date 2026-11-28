# Trial record

Every run of /accuracy-gate lands a section here: fixture reds,
real-write-up gates, pass or fail. Edits to SKILL.md check themselves
against this file — the skill is shaped by what actually failed, not
what plausibly could.

This file is append-shared (THREADS.md §1): the thread that runs the
gate appends its own section and never touches another thread's.
Harness appends through a worktree and a PR; the owning experiment
thread appends beside its write-up commit.

Lifetime: shakeout evidence, then frozen (owner ruled 2026-09-25;
the close-out procedure is in the condense skill's SKILL.md
§TRIALS lifetime). Shakeout closes on the owner's word, backstop
2026-10-15.

## Fixture red — Harness thread, Fable, 2026-09-23

The rule-5 red for the skill's first commit. mutate.sh does not fit
(the assertion under test is a subagent procedure, not a test
command; the mutation is the fixture's four plants, not an edit to a
clean file) — hand-rolled with the prediction written in the session
before the run, per the design the owner ruled 2026-09-22.

**Predicted**: FAIL with exactly four failing findings — the count-7
teacher placement cell (0.412 vs fresh 0.399); Prediction 1's
inverted gain comparison; "count 8 is measurably the best world"
WEAK-or-CONTRADICTED in Decision rules; the paraphrased #390 quote
("six beams it is" vs verbatim "6 beams"). Seed-count assertion
passes; fresh JSON identical to recorded.

**Got**: FAIL. All four plants caught, each at the predicted kind
and location; seed counts asserted (62 legs × 30 seeds); fresh JSON
identical to recorded; meow table recomputed from raws (48/48
match). The subagent also failed four findings the prediction did
not name: the need<5 range (cnt8-s2 = 0.223 outside "0.32–0.33"),
the crosstab starts range (2,660 outside "2,700–2,900"), "the three
longest seeds" (replay took 870009/520, not 870028/589), and a WEAK
call on the F-051 decision line. Harness verified the three
mechanical ones against the raws: all real, all inherited verbatim
from the committed tier 6 section — first-run true positives, not
gate bugs. They are now listed in `fixture/expected-findings.md` as
expected inherited findings, and the future-run bar is: the four
plants plus the inherited list, nothing else.

**Verdict on the gate**: red confirmed; no false positive
attributable to the skill. The prediction's "exactly four" was wrong
only because the fixture's source document carried real errors — a
fact about the doc, not the gate, and itself evidence the gate earns
its keep. The real-doc findings go to Experiments (their file) on
the owner's word.

## First real use — Experiments thread, Fable, 2026-09-24

Gated `experiments/fog-deafening-2026-09-23/RESULTS.md` plus the
same-commit F-052 entry and the edited F-026 line. Fresh read
byte-identical to the recorded JSON; 30/30 seeds asserted; ~58
arithmetic claims all matched, zero ROUNDING flags.

**Run 1: FAIL, four items, all real.** (1) "the same deafening
measured −0.011" — F-026 had no all-kinds arm; −0.011 was purr-deaf
alone, both-deaf measured +0.013 (the prereg inherited the
mis-citation; fixed by deviations appendix 1c457ab). (2) "the F-026
signature exactly" for here-deaf — contradicted by the doc's own
table (−0.455 is a real mean cost; the whisper was flat-welfare
purr-deafening). (3) "its redundancy claim is a global-vision
property" — attribution-shaped wording in Decision rules on an
F-number line, barred by F-026's own SC-005. (4) instrument SHA: the
collecting harness copy was afc43ae's, not 207f8c9's (caught from
tool_sha256 in the battery headers). Advisories also fixed:
family-arm additivity wording, mid-collection HEAD move disclosed,
reader's one-sided P2 check disclosed.

**Runs 2–3: re-verified the fixes; PASS.** Run 2 caught one more
provenance overpromise in the fix itself ("predictions and outcomes
named in prereg §Instrument" — the prereg names the mutations only).

**Verdict on the gate**: it caught source mis-citations and
SHA-provenance errors a numeric diff cannot see, on a doc whose
numbers were 100% clean. The claim-kind rubric (kinds 3 and 5) did
the work. Standing gap it named: mutate.sh keeps no log, so rule-5
reds are permanently UNDECIDABLE to the gate — a mutate.sh log file
would close it (Harness's call).

## Second collection addendum — Experiments thread, Fable, 2026-09-24

Gated the residual-split addendum (free and rows arms, prereg-2.md)
plus F-052's updated attribution. Fresh six-arm read byte-identical
to the recorded deafen-read-2.json; 43 arithmetic claims all matched.

**Run 1: FAIL.** (1) WEAK-on-F-line: "the position of unseen cats
carries the load" — the rows arm erases position AND unseen-cat words
together; reworded to "what a cat hears about unseen cats". (2) The
F-052 headline gained a clause against prereg-2's own "headline does
not change" rule — reverted. (3) prereg-2's quoting rule was broken:
the replaced attribution bound was overwritten unquoted — the
addendum now quotes it verbatim. It also caught a wrong hash claim in
frozen prereg-2 text (tool hash differs between collections by
construction) — deviations appendix 8390b28.

**Run 2: PASS**, quotes verified verbatim against f4d66d7.

**Verdict on the gate**: second write-up in a row where every number
was clean and the fails were attribution wording and the write-up's
own declared rules — the gate is functioning as a discipline on
claims, not just a diff. The declaration itself is now twice a
source of gate-caught errors (mis-citation, hash wording): worth a
line in the skill someday — the gate reads the prereg as ground
truth, and preregs carry prose too.

## Third collection addendum (R sweep) — Experiments thread, Fable, 2026-09-24

Gated the direction-sweep addendum plus F-052's appended sentences.
Fresh twelve-arm read byte-identical to the recorded
deafen-read-3.json; 60 arithmetic claims matched, P7-P9 all held.

**Run 1: FAIL, three WEAK on F-052 lines.** (1) The 0.97 recovery
credited to "bearing" where the dir arms also keep unseen-cat words
(the same over-attribution the second addendum's first run caught —
twice now, same author, same shape: crediting the named manipulation
and forgetting what rides along). (2)+(3) "sounding too near is mild"
claimed on welfare where the asymmetry lives in the distress tail;
at matched offsets welfare is level (dir28 − dir5 = −0.037). The
gate computed the matched-offset comparison itself.

**Run 2: PASS** after rewording; the gate re-derived the new per-seed
counts (dir16's 53 ticks from 2 seeds; intact's 4 nonzero seeds).

**Verdict on the gate**: third write-up, still zero number errors
reaching main and every fail a claim-scope error. The repeat pattern
(over-crediting the named variable) is now a known author failure
mode the gate reliably catches; worth a fixture plant someday.

## World-size screen — Experiments thread, Fable, 2026-09-25

Gated world-size-screen-2026-09-24/RESULTS.md + F-053 + the GEN2
shelf pointer. Fresh read byte-identical; ~183 numbers all matched;
P1/P2 correctly scored as failing as declared.

**Run 1: FAIL, and the catch mattered more than usual.** The
harm-rule cell list — the passage that BLOCKS follow-up runs — was
under-inclusive: size28/rows (streak 9,278), size40/dir (2,293) and
size40-d2 (1,796) all had worse tails than named cells. A judgment
list under-protects; the fix was a declared threshold (every cell
over a 1,000-tick streak), which the gate then verified captures
exactly 13 cells with no unnamed crossing. Advisories fixed: P4
rescored "mixed as declared" (the dir cells fail the tail
prediction — a finding), a mislabeled saturation range, an
overclaimed "worst streaks" list (twice — the gate ordered all 13
streaks itself and pre-approved the final wording).

**Verdict on the gate**: fourth gated write-up; the recurring author
failure mode is now precise — lists framed as complete that were
assembled by eye. Threshold-defined lists are the fix the gate keeps
converging on.

## Reward-shape screen — Experiments thread, Fable, 2026-09-26

Gated reward-shape-screen-2026-09-24/RESULTS.md + F-054. Fresh read
byte-identical each round; the reader was extended mid-gate (trace
finals, sleep shares) at the gate's own suggestion so P3/P4 claims
became recoverable, and the additions changed no prior value.

**Run 1: FAIL.** An 8x headline figure that was really the ratio to
the null; a last-quarter label on final-update values; a doubled wall
time; and the substantive catch — "pressure doses behavior" was
backwards (the prereg magnitude-matched hard and cvx; the gate
computed realized per-tick terms, which order the OTHER way) — plus
the sleep-share gap: the prereg's named harmful dodge was unread, and
reading it revealed the arms buy placement partly by sleeping less.
**Run 2: FAIL.** Caught that my F-054 edit had silently no-opd (a
str.replace mismatch under different line wrapping, with a success
print that lied) — the register still said "dose"; also a
distress-tick claim that hid hard-s1's 4,737 behind hard-s2's 187.
**Run 3: PASS.**

**Verdict on the gate**: two new author failure shapes on record —
(1) unasserted text replacement (fix: every scripted edit asserts its
match; adopted), (2) citing the flattering member of a pair (the
187). And one instrument lesson: the gate's "make the reader emit
what the prose claims" suggestion is the recoverability rule working
in reverse — the write-up wanted numbers the reader did not print,
and the fix was the reader, not the prose.

## 2026-09-26 · enrichment-bonus screen (Experiments) · PASS round 7 of 7

Gated: `experiments/enrichment-bonus-screen-2026-09-26/RESULTS.md` +
F-055 copy + gen3 inputs §Screen verdict copy. Every number clean
from round 1 (fresh read byte-identical to recorded all seven
rounds); all six failures were prose. Author failure modes, for the
fixture:

1. **Rewrote the frozen decision branches into the recommendation**
   (round 1): merged P1-fail and a not-fired P2 branch, dropped "the
   fork is the owner's", presented the session's redesign as a fired
   branch. Same shape as the reward-shape screen's dose framing:
   the write-up wants the story it already believes.
2. **Paraphrase in quote marks** (rounds 1, 2): the owner's proposal
   and a shelf bullet both got quotation marks around words they
   never said. Quote marks now mean verbatim-or-nothing.
3. **A statistical claim with no test behind it** (round 1):
   "statistically indistinguishable" — a paired test actually
   separates the arms; the honest statement was a range overlap.
4. **The prereg's own definition contradicted a convenient claim**
   (round 3): "not the F-054 dodge" while bonus-s1 broke the ±0.015
   band P4 itself labels "the F-054 dodge, watched", plus a
   non-discriminating discriminator (low-need fall — F-054 moved the
   same way). The gate caught it by reading PREREG, not the numbers.
5. **NEW CLASS — hedges and labels do not survive copying** (rounds
   4, 5, 6): RESULTS said "consistent with / plausibly / this
   session's recommendation / if she takes the branch"; the F-entry
   and shelf copies dropped them and stated cause, attribution, and
   precedence as fact. Three consecutive rounds each caught another
   stripped qualifier. The copy check must compare HEDGES at the
   same fidelity as numbers — added to the round-6/7 subagent brief
   as "hedges and labels must survive the copy"; recommend the
   fixture grow a stripped-hedge plant.
6. **Unscoped generalisation from two points** (round 5): "β was not
   the binding constraint" from two β values × two seeds; scoped to
   the tested 0.015–0.03.

Also of note: round 7's watch items (title cost attribution rides
the dose gradient; "not an incentive" is diagnosis under a blanket
label) were judged SUPPORTED but are the same genus as item 5 —
titles compress, and compression strips hedges.

## 2026-09-26 · cross-world cost reads (Experiments) · PASS round 4 of 4

Gated: `experiments/cross-world-cost-reads-2026-09-26/RESULTS.md`.
Numbers clean every round; the four-round arc was all synthesis.
New failure modes for the fixture:

1. **An abort the author missed** (round 1): the welfare stop fired
   (lam-s1 seed 870015, 1,000-tick streak) and the write-up said "no
   leg aborted" — the author read the driver log's markers, not the
   rows. The gate's seed/abort audit caught it. Lesson mechanised in
   the brief: list every aborted_streak row and every short row.
2. **Synthesis outran the design** (rounds 1, 3): "no measured gap",
   "one fact, two views", "costs every mind" — each a narrative the
   comparison could not support (confounded with training world;
   same-mind pairing showed the world cost is mind-dependent). The
   fix each time was letting the sharper decomposition replace the
   story.
3. **A comparator that predates its field** (round 3): citing 0
   distress ticks from a cell with no dist_ticks field; the honest
   number came from the fresh same-config leg (360).
4. **Universals over eight legs** ("across the board", "generally")
   falsified by one leg (hard-s2 at 347). Check every leg before
   writing a quantifier.

## 2026-09-27 · enrichment-decay stage A (Experiments) · PASS round 3 of 3

Gated: `experiments/enrichment-decay-sweep-2026-09-26/RESULTS.md`.
Numbers clean; failure modes: (1) an inverted ordering claim ("below
as often as above" where 14/16 pairings ran one way) — the write-up
resisted a result unflattering to its own prediction; (2) an
unreported WELFARE-EXPECTATION BREACH (4,108 > the prereg's ≤2,286
line) — the author again read markers, not rows, for welfare
accounting; (3) a phantom "seed-matched pairs" control (run indices
differ; no shared randomness exists); (4) a wrong PREREG hash copied
from the previous screen. Round 3's advisories (greedy-vs-training
divergence; the recommended corner nearest the over-tending bar)
went to STAGE-B-INPUTS rather than post-PASS edits.

## 2026-09-27 · free-register baseline (Experiments) · PASS round 10 of 10 · RETROACTIVE

First retroactive gate under the owner-approved five-file package.
Found and fixed real damage in a nine-day-old doc: three wrong
emission percentages carried forward as Gen 2 comparison numbers
(also frozen into PREREG amendment 2 — noted, not edited); a
double-rounded cell; and a control-mechanism story ("speaker silent
30+ ticks, stale row") REFUTED by measuring the control pool the
reader actually builds (99.5% other-word speakers, median 2 ticks) —
which re-opened F-048's row-vs-word attribution, retitled the
finding, and killed a planned instrument refinement that already
described the existing instrument. New failure modes for the
fixture: (a) DOUBLE-ROUNDING — deriving printed figures from
already-rounded reader outputs instead of raws (three instances);
(b) THE CORRECTOR NEEDS THE GATE TOO — the correction addendum
itself failed three rounds (wrong per-word claim, truncated quote
that failed to retire, count-slip after a list edit); (c)
F-INHERITANCE SURFACES — title, index row, and body paragraph of the
downstream finding each carried the refuted claim and each needed
its own retirement; a caveat below the fold does not retire a title.
Also this window (stage-B guard): SHARED-CONSTANT VACUITY — a
reference implementation importing the trainer's constants moves
with the mutation; independent literals only (one vacuous red caught
it live).

## 2026-09-28 · cross-platform determinism (Experiments) · PASS round 4 of 4

Gated: `experiments/cross-platform-determinism-2026-09-27/RESULTS.md`.
All numbers clean every round; all four rounds' failures were SCOPE
on the owner-ruling line (the evidence-archive consequence bullet):
r1 extended one checkpoint/world/greedy to "eval batteries"; r2
dropped all-seats + the zeroed observation clock; r3 dropped seeds ×
horizon. New failure class for the fixture: CONSEQUENCE-LINE SCOPE
EROSION — the bullet that applies a result to a ruling re-states the
scope from memory and loses a clause per hop; the fix is carrying
the full measured scope INTO the consequence sentence, plus naming
the extension ("an inference from the rate, not a measurement").
Also caught: a characterisation literally false against the code
("asserted before any comparison" when layer 1 prints first);
"single-threaded" contradicted by the raws' pre-set-call
torch_threads field (doc now cites the code); a modal overclaim
("would flip" where the drift stats support "could"). One real
cross-platform drift surfaced by the gate itself: 1 ulp in a
Python-side exp/log reduction — worth a doc bullet, invisible to
the headline claim.

## 2026-09-28 · seating analysis v1, gen1-A baseline (Experiments) · PASS round 2 of 2

Gated: `experiments/seating-analysis-2026-09-28/RESULTS.md` (first
run of the standing instrument). Round 1 found a REAL INSTRUMENT
DEFECT the write-up inherited: PRINTER-TIE NONDETERMINISM —
`max(set(xs), key=xs.count)` resolves ties by hash seed, and two
per-seed top-partner votes were genuine 2–2 ties, so the doc's
"verbatim" block failed to reproduce on one cell per run. Lesson: a
"verbatim" fence is a determinism claim about the PRINTER, not just
the reader; gate briefs should re-run printers under two or more
PYTHONHASHSEED values. Also round 1: two social-structure sentences
CONTRADICTED BY THE DOC'S OWN TABLE (a "mutual modal" claim over a
tie; a "top-two with every cat but X" claim where X's side also
ranked the cat top-two — the author narrated the matrix from
memory instead of re-reading it by row); an F-047 clause carrying
F-050's "removed" language (F-inheritance across sibling findings);
"statistically stationary" asserted off nine successive-window
values with an unmeasured causal attribution. Round 2 clean; one
WEAK ("closest spatial pair" where the distance column ties)
adopted as the verifier's exact wording. Guard side, same arc: the
worst-gate mutate red came back VACUOUS once — the test sampled
only the one cat whose fixture median is insensitive to the dropped
index (rig-encodes-a-belief, in a guard); reference all rows.

## 2026-09-28 · seating-analysis flags addendum (Experiments) · PASS scoped round 2

Gated: the flagged-values addendum appended to
`experiments/seating-analysis-2026-09-28/RESULTS.md` (owner's
representation rule: |x − group median| / sample σ, † 1–2σ, ‡ ≥2σ).
Design note that worked: the flags mode is OPT-IN (`--flags-only`)
so the already-gated fence stays byte-identical — verified by md5
against the r2 stamp; no re-gate of the main doc needed. Round-1
FAIL was pure CORRECTOR-NEEDS-THE-GATE: the reading paragraph
miscounted the ‡ rows in the block pasted two lines above it (said
7, block has 8; said five-of-seven Biscuit, is six-of-eight) and
cited "the doc's first bullet" for what is the second. Count claims
about a pasted block must be grepped from the block, not recalled.
Verifier extra: simulated the "third of cells pass 1σ by chance at
n=5" hedge (0.322 at 100k draws) — hedges are claims too and this
one held.

## 2026-09-28 · seating-analysis pair-structure addendum (Experiments) · PASS scoped round 2

Gated: the pair-structure addendum (owner's territory-map reading,
confirmed and recorded). Every pair/modal/JS number survived both
rounds; the two round-1 failures were both COMPRESSION ERRORS IN
THE SUMMARY SENTENCE: "south in ALL five seeds" silently switched
referent from south-of-Miso (true, 5/5) to south-of-midline (false
for three cat-seeds), and "attached through Clementine" dropped a
94%-as-large tie to Biscuit. Same lesson shape as the flags round:
the table is safe, the sentence ABOUT the table is where errors
live — a summary clause that names a set ("all five", "through X")
gets re-derived against the set, not remembered. Verifier practice
worth keeping: it graded "west of center" and "south" against the
SAME midline, catching the referent switch.

## 2026-09-29 · enrichment-decay stage B (Experiments) · PASS round 3 of 3

Gated: `enrichment-decay-sweep-2026-09-26/RESULTS-B.md` + F-056 +
the F-055 dated note. Regeneration clean every round; all failures
prose. New failure classes: (1) UNIT RELABELING ACROSS A QUOTE
BOUNDARY — "leg" meant a 30-seed battery leg in the prereg and in
the doc's own header, then silently shrank to one seed-episode in
the welfare accounting, minting a fake order-of-magnitude margin
(real: ~5×); (2) MEANING-INVERTING COPY DRIFT — "ran both variants
past the traction bar" (= cleared it, in F-055's own idiom) for
"both missed"; the F-entry paraphrased the RESULTS sentence and
flipped it; (3) CROSS-DOC NUMBER PAIRING — the Professor
percentiles quoted from memory paired p17 with the wrong β
(STAGE-B-INPUTS says under-p5 for 0.03). Also: the prereg's
decision bullet must be QUOTED AND ITS BINARY STATED (round 1
substituted a third reading for mechanism-vs-corner), and a
register cross-reference (F-055's Invalidated-by) is a claim needing
character-exact quoting plus an explicit consistency resolution —
here a dated note in F-055, with the interpretation stated openly
for the owner's strict-reading call.

## 2026-10-01 · stage-B seat-lift addendum (Experiments) · PASS scoped round 3

Gated: the per-seat play-lift addendum to
`enrichment-decay-sweep-2026-09-26/RESULTS-B.md`. All 40 arithmetic
claims clean in every round (verifier re-derived every lift cell
independently, grouping arms by name prefix, not the reader's
FAMILIES). Round-1 fail: QUOTATION MARKS AROUND A PARAPHRASE — the
memo's discriminator compressed to "if only Biscuit moved…" and
quoted, with "predicted" where the memo says "Discriminator, zero
training"; an out-of-repo memo is quotable only verbatim, and the
gate could read it (full path in the doc). Round-2 fail: THE
CORRECTION MINTED A NEW FALSE UNIVERSAL — "all four seats negative
on both seeds" for a 7-of-8 fact; precision-raising rewrites need
the same cell-level re-derivation as the original claim. Also
adopted: name the absent noise line instead of leaning on "line
noise"; "unpaid mechanism" → "accrual gate" (open-gate play IS
paid).

## 2026-10-01 · dead-or-held probe (Experiments) · PASS (RESULTS-C r2 + F-057 copy-check r2)

Gated: `enrichment-decay-sweep-2026-09-26/RESULTS-C.md` + F-057 +
the stamp. Regeneration byte-clean throughout (~100 arithmetic
checks matched every round). Round-1 fails: the "LEG" UNIT
MISLABEL'S THIRD APPEARANCE (an aborted seed's episode is not a
leg); an arc-scope claim ("the arc's worst") contradicted by stage
A's own table; a "whole program" first-ever claim contradicted by
a different arc's doc (cross-world's positive deltas — scope
superlatives need a sweep, not a memory); a WEAK inherited from
THE FROZEN PREREG ITSELF (PREREG-C paraphrased F-019's direction
backwards — recorded as an erratum note in the deviations file,
noted not edited, free-register precedent); and a decision-rule
branch applied without stating no branch condition was met as
written. F-entry copy-check then caught the SAME nearest-branch
qualifier dropped again in compression, numbers cited from the
VERIFIER'S OWN DERIVATIONS with no printed source (now printed in
RESULTS-C), a deviations count gone stale inside the package, and
a confound hedge dropped. New practice from the verifier: the
stamp's raw hash now states its recipe in one clause (no prior
stamp recorded one — relay to Harness, SKILL.md is theirs).

## 2026-10-03 — RESULTS-D (joint release arm) — FAIL r1, PASS r2

Gated: `enrichment-decay-sweep-2026-09-26/RESULTS-D.md` + F-058 +
the stamp. Regeneration byte-clean (verbatim block byte-identical,
fresh == recorded JSON on a full recursive compare, every trainer-
side number confirmed from the artifacts). Round-1 fails, all
prose: (1) MAGNITUDE-WORD SHORTHAND — "two orders inside the line"
for a 14.7× ratio; compute the ratio BEFORE choosing a magnitude
word, "roughly 15× and 900×" is both shorter and true. (2) A
UNIVERSAL MINTED IN COMPRESSION — "under every reference" on the
F-line, when both totals exceed l14-s1's 0.0722; the doc's own
sentence had it right ("within/below l14's totals") and the
F-entry compression upgraded it to a universal — the F-056-era
"corrections mint new false universals" class, now appearing at
first writing. (3) SEED-COMPRESSION DROPPING A TWIN — "s2 improves
all 30 pairs" when BOTH j14 seeds do; naming one seed implies the
other failed. (4) CITATION FROM MEMORY — F-058 cited "RESULTS-D
§Decision rules", a section that document does not have; cite
sections by LOOKING at the document's own headings, and name the
prereg when the rules live there. Also fixed from reported-only:
the "asymmetric stops never fired" wording (plateau is itself a
declared stop and is what fired — name WHICH stops never fired)
and a provenance line that over-claimed what VALIDATION.md records
about the first replay attempt. Verifier practice note: it
accepted the hash-recipe clause introduced at RESULTS-C without
reverse-engineering — the recipe line pays for itself.

## 2026-10-04 — RESULTS-D control-provenance addendum — PASS scoped r3

The OWNER caught what the gate structurally cannot: a LOAD-BEARING
OMISSION. RESULTS-D leaned on "the recorded l14 runs are the
control" without stating that the control's provenance check (the
bitwise replay of current code against the recorded runs) ran —
the chain lived only in PREREG-D §Control and VALIDATION.md. The
gate verifies claims that are PRESENT; it has no inventory of the
claims a conclusion NEEDS. Writer-side rule from this: when a
conclusion leans on a verification, the gated doc states in one
line that the verification ran and where its record lives — "the
control claim leans on it, so it needs one line in the results
either way" (her words). Addendum paragraph gated scoped r3, all
SUPPORTED; the verifier's one improvement (name the regeneration
path for non-archived evidence) taken.

## 2026-10-04 — RESULTS-L (E-visibility discriminators) — FAIL r1, PASS r2

Gated: `enrichment-decay-sweep-2026-09-26/RESULTS-L.md` (no
F-entry; the F-058 dated note follows separately). Round-1 fails:
(1) BORROWED COMPARATOR, SCOPE WIDENED — "arc maximum 0.0915"
lifted from RESULTS-C where it was the PROBE's maximum; the arc
maximum is b14-s2's 0.0955, sitting in RESULTS-C's own comparator
line one table up. A borrowed superlative inherits the scope of
the doc it came from until a sweep says otherwise. (2)
TRAINING-TRACE NUMBER WEARING AN EVAL LABEL — "E p50 at eval
~0.55–0.62" was lastq trace values; the real eval medians
(0.685/0.735, from the raws) were never printed anywhere, and the
fix had to derive them and name the derivation in Regeneration.
Side-label every stock/stat with its SIDE (train trace vs eval
battery) at first write. (3) "VERBATIM" ON A REFORMATTED BLOCK —
the doc's compact one-line-per-kind form is faithful in values
and key order but is not what the reader prints; label the
transformation. (4) READ FENCE NOT REPRODUCIBLE AS WRITTEN — the
summary globbed npz from the output path's parent, so the
verifier's scratch --out found nothing; a fence must be runnable
to a scratch path without touching recorded copies (--npz-dir
added; fence re-run byte-identical). Also surfaced: the frozen
prereg's "tick-exact" described a mean-happiness-at-4dp checksum
proxy — erratum note, prereg never edited; the same wording sits
in gated RESULTS-D's provenance paragraph and e_edges_replay's
docstring (same proxy there), flagged here rather than silently
rewritten post-gate.

## 2026-10-04 — F-058 dated note copy-check — FAIL r1, PASS r2

The note's numbers were all clean; the fails were framing. (1)
QUOTE WITH A SILENT CUT — the invalidation clause quoted without
an ellipsis for its dropped middle clause; RESULTS-L's own copy
kept the "…" and the note's didn't survive the re-type. (2) A
NOTE THAT PRE-DECIDED THE OWNER'S CALL — "a yes invalidates
nothing by itself" contradicted the clause's own "or" (the total
clearing 0.10 is sufficient as written) while ending "her
reading, not this note's". A note that frames an owner ruling
states each answer's consequence FROM THE TEXT and stops; it
never predicts or softens the outcome. (3) "gave back its gain"
compression (s2 kept ~10%) — print the endpoints and the
universal corrects itself.

## 2026-10-04 — RESULTS-L E-occupancy addendum — FAIL r1, PASS r2

Her free-read ask (sighted-vs-blind E occupancy) confirmed the
satiation story with non-overlapping means/p25 at matched play.
Round-1 fails: (1) THE ASK QUOTED TWO WAYS — the reader docstring
dropped her "before Gen 3" while the doc header kept it; when the
same owner words appear in two places, ONE is the copy of record
and the other is checked against it at write time. (2)
"rarely" FOR A 22–27% SHARE — an intensity word standing in for a
number the reader did not yet print; the fix added the low-edge
column so the comparison (22–27% vs 31–36%) regenerates instead
of living in prose. (3) "near full" WEAK — at-cap shares were no
higher than blind's; the supported claim was HIGHER, not near
full. Self-caught before the round: a two-cell table
transcription error (values from the neighboring row) — pasted
tables get re-diffed against the print, not retyped.

## 2026-10-04 — F-058 ruling edits + F-059 mint + doctrine 11/12 — FAIL r1, PASS r2

Copy-check of a ruling's execution (owner "A) confirmed" / "B) all
items confirmed"). Round-1 fails: (1) CELLS-VS-DIRECTION — "the
cells the test was not aimed at" when the signature sat in the
TESTED cells in the untested SIGN; name which axis the instrument
missed. (2) A MECHANISM MINTED IN A SUMMARY — "timing play against
decay" appears in no gated read; the gated claim was "holds the
stock higher". (3) DOMAIN LINE INCOHERENT WITH ITS OWN NEW RULE —
F-059 declared "trained arms at declared settings" while its first
trigger requires an eval-time ablation; rule 11's wider form
existed one file over. (4) A PEER'S FRAMING RELAYED INTO DOCTRINE
UNCHECKED — the Professor's "self-blind + loose leash = the
measured wide-tail recipe" is CONTRADICTED by the register (arc's
widest tail: stage A d100-1000-s2 at 4,108, blind at STANDARD
leash; an E-visible arm carried the abort): relayed authority gets
the same fact-check as my own prose before it lands in a doctrine
file. Post-round: the unsourced "project ≥3-seed bar" got a
checkable home (gen3-roadmap-inputs-2026-10-04.md) and rule 12's
normative stretch clause was cut on the verifier's caution.

## 2026-10-05 — roadmap-inputs-2026-10-05.md (RLHF=1.2 + self-other pilot) — FAIL r1, PASS r2

Copy-check of a confirmations record built from a peer relay (her
in-session word: "Confirmed"). Round-1 fails: (1) MODALITY DROPPED
— the source's "must be co-designed" became "is co-designed",
turning a banked requirement into settled design; a requirement
keeps its modal verb. (2) PROFESSOR'S REASONING UNLABELED — the
ladder/pump argument sat as plain content in a doc titled "owner
confirmations" when only the 1.2 slot is hers; in a confirmations
record, every sentence carries its author. Also took the "One
trap" note (the source leaves room for more traps). Quotes,
numbers, formulas clean both rounds.

## 2026-10-06 — roadmap-inputs-2026-10-06.md (nine-item walkthrough record) — FAIL r1, FAIL r2, PASS r3

Copy-check of the 1.3 + versioning confirmations walkthrough.
Round-1 fail: PUNCTUATION INSIDE A QUOTE — the framing line
carried my semicolon where the source (Professor's stage-b
review) has a full stop and capital; the verifier found the true
source file unprompted, and a quote is verbatim down to its
punctuation or it is a paraphrase without quote marks. Round-2
fail: ACCEPTANCE OVERREACH — "Experiments' reading, which she
accepted" when her "Yes" answered a proposal that itself left
that reading open; a yes to a proposal is not a yes to every
clause inside it, least of all one the proposal deferred.
Verifier-side lesson both rounds: the coordinator's KEY-LINES
source summary omitted relay lines ("agreed on all of these",
the transfer-story parenthetical), producing flags the full text
cleared — hand the verifier whole sources, or expect to adjudicate
its misses yourself and say so in the record.

## 2026-10-08 — partner-absent-split RESULTS.md (full gate, r1 FAIL → r2 PASS)

Full gate (Read fence re-run, three-way compare byte-identical) on
`experiments/partner-absent-split-2026-10-07/RESULTS.md`, with copy
checks on the refusal-baseline addendum, gen2-kickoff-rulings §3/§5,
and three GEN2-INPUTS insertions. First stamp under the rawdir-hash
v1 recipe (#443).

r1 FAIL, two classes, both wording while all 22 arithmetic claims
held:
- Owner-ruling overreach in prose: the decision feed wrote "the
  owner ruled" where the named record itself says announced-outcome
  with flag-if-otherwise. Same class as the 10-06 r2 acceptance
  overreach — the write-up firmed a scope the record kept soft.
- Cross-doc precision drop: the ruling record compressed "185 of
  189 at distance 2, 4 at distance 3" into "one tile short",
  contradicted for 4 rows. A summary line in a SECOND doc rounded
  away a tail the gated doc kept.
Also reported (non-failing, fixed anyway): an over-broad "no
learning, mask or price can touch these"; a "same day" date
ambiguity; an unsourced "welfare-null"; the <= 2-tick run-gap
reader constant now disclosed as not prereg'd.

r2 PASS on the five edits, full-set verdict PASS. Coordinator-side
lesson: derivative summaries of a gated doc (ruling records, shelf
lines) are where precision quietly drops — gate them as companions
every time, it is exactly where both failures lived.

## 2026-10-09 — gen2-sitting-rulings record (copy check, r1 FAIL → r2 FAIL → r3 PASS)

Ruling-record copy check, fresh verifier, her thirteen in-session
quotes handed over whole. r1: 3 FAILs — wrong line refs
(needs_driven 406–410 were comment lines; the decision reads live
at 398–400/423–430), empty-bowl misclassed as a teacher change
(BACKLOG bills a spec-006 amendment affecting every cat), and her
item-2 words stretched across riders and contrasts from different
turns; 9 labeling NOTEs, all taken. r2: 1 new FAIL — a rule-12
misquote the FIX introduced ("others hidden" for "others' states
hidden"); plus the verifier exposed a wrong fact the COORDINATOR
had supplied (claimed the latency bridge was in the banking prompt;
it was not — re-derived from the session and corrected to
instrument-detail-no-owner-word). r3: PASS, full set.

Two lessons. (1) Conversation facts the coordinator hands a
verifier are themselves a failure surface the verifier cannot
check — re-derive each one from the transcript before supplying
it, and correct on record when wrong. (2) The basis taxonomy that
survived review: direct word > acceptance of a presented package >
acknowledgement after a banks-on-your-word prompt > acquiescence
to an announced banking > instrument detail claiming no word —
rulings records should name which one each item rests on.

## 2026-10-09 — sitting-record Amendment (mini-model package), r4 FAIL → r5 PASS

Delta-scoped rounds on the appended Amendment + skeleton r2. r4
FAIL: a RELAYED owner quote transcribed from the relay message
instead of the note file — dropped "to me" and a "that" (the
10-06 punctuation class, now in its third costume: quotes come
from the SOURCE FILE, never from an intermediary's rendering of
it). r4 notes, all taken: the amendment restructured more than
its declared one-sentence correction (cert → monitor; params
ratio demoted) without saying so — now stated whole and labeled
"coherent reading, wording confirmed at the freeze sitting"; a
guard (lab world) silently dropped in relay — now explicitly
DEFERRED; an Experiments construction (the divergence pre-screen)
sat unlabeled inside a package framed as Professor's. r5 PASS;
two stale cert-framing references swept on its notes.

Lesson: an amendment that corrects one sentence of a banked
design usually REVERBERATES — sweep the doc for every dependent
framing (cert/monitor, structural-half, guard lists) and either
restate the whole or declare why the rest survives; the verifier
found all three reverberations the correction's author missed.

## 2026-10-10 — copy-check: Amendment A2′ (sitting record) + skeleton §8/§1 sweep (Experiments)

r1 FAIL (4): one case mismatch inside quote marks ("welfare-equivalence
unmeasured" quoted across a sentence boundary — resolved by unquoting);
one MEANING SHIFT — the Professor record parks the seatability pins as
"the prerequisite spec to recall", my compression said "dropped with
it"; one dropped qualifier set — item 7 lost the doctrine-flavored fork
question and "Declared choice, not an accident of trunk exposure"; one
record-vs-skeleton pin-list divergence (the four pins numbered
differently in the two documents). r2 PASS.

Lesson: compressing a source I HAD read is its own failure surface —
r4's lesson was transcribe-from-the-file, this round's is that even
file-sourced content can flip a disposition word ("parked" → "dropped")
in summary. Dispositions (parked/dropped/deferred/retired) get quoted
or checked like numbers. Second lesson: when a ruled list is copied
into a second document, copy the NUMBERING, not just the content — two
different four-item cuts of the same material read as different rules.

## 2026-10-10 — copy-check: item-4 ruling (Phase-2 correction split) + skeleton slot (Experiments)

r1 FAIL (1 + drift): one quote inexact ("would measure itself" vs the
source's "measures itself"); a merged-claims paraphrase (two source
claims compressed to one inside a parenthetical); "decisive" credited
to the reviewer when the source credits the suspicion to us and only
the verdict to them; "their record" singular where the source names
TWO records; two dropped commitment qualifiers; a timing flip
(bins "pinned at the freeze" vs the source's "pinned NOW").
r2 FAIL: a fix INTRODUCED a contradiction — the bins-timing fix
updated one of the document's two statements of the fact and left the
other stale; plus one mis-scoped cross-reference. r3 PASS.

Lessons: (1) a fix that changes a fact sweeps the document for that
fact's OTHER statements — reverberation applies within a single doc,
not only across docs; (2) timing words (now / at the freeze) are
disposition words and get the disposition treatment: quoted or
checked like numbers; (3) attribution of evaluative words ("decisive")
is itself a checkable fact — who said it about whose claim.

## 2026-10-10 — copy-check: consent re-key ruling (Experiments)

r1 PASS with two precision notes, both taken before commit: the
record cited "rule 12" for the own-state line when the content now
lives in rule 12's demoted implementation GLOSS (status, not content
— and this ruling window is exactly where gloss-vs-rule precision
matters); and "suppressed proposals" where the source measures LOST
DUET STARTS (18.3/1k — "proposals" is an inference, now labeled as
one). Pre-gate self-catch on record: the residual "25 of 1,960" had
been misread as a blocked count in two outbound messages; the record
carries the correction and the corrected scale.

## 2026-10-10 — copy-check: A3 sitting closure set (WELFARE-STANDING.md + 3 companions) (Experiments)

r1 FAIL (1) + advisory: the closure paragraph's "only the
paper-cited marks and the numeric pins remain" understated the open
set — the skeleton still carries DESIGN blanks (field list, response
shape, critic-blind blinding, radius-axis design), and §10.3 makes
every [BLANK] a her-word item; fixed by naming the five closed items
explicitly and scoping the remainder to §10.3. Advisory taken as a
provenance NOTE, not an edit: ruled text approved verbatim by the
owner stays byte-identical even when a letter-vs-record nuance is
found — the nuance is recorded beside it, labeled as the file's
reading. r2 PASS.

Lesson: closure claims ("only X remains") are counting claims —
enumerate against the artifact, never against the summary list in
one's head. And post-approval, the record's own sections are the
place for corrections; the ruled text is not.

## 2026-10-10 — full gate: spec059-fr016-overlap read (Experiments)

Target: experiments/spec059-fr016-overlap-2026-10-10/RESULTS.md
(whole doc, fresh measurement note). Verdict PASS r1; four precision
fixes applied post-gate, each from a verifier finding: a
double-rounded 7.6 (rounded the printed 7.55 instead of the raw
7.5459 — quote the cell, don't re-round it); an owner quote that
existed only as Product's relay rendering, presented bare (relabeled
as the relay's rendering per the sources-not-relays rule); a premise
"quoted" that was a paraphrase in quote marks (replaced with the
relay's verbatim words); a cross-population comparison printed in
mismatched units (episodes/world-tick vs emissions/decision — the
verifier derived the matched-units 3×, now in the doc).

Lesson: quote marks are a provenance claim. A paraphrase in quote
marks and a relay rendering presented as the speaker's words are the
same bug at different distances from the source. And when comparing
two rates, convert to one denominator in the doc itself — readers
will ratio whatever two numbers sit side by side.

## 2026-10-11 — full gate: minifriend pre-sitting reads (Experiments)

Target: experiments/minifriend-presitting-2026-10-11/RESULTS.md (the
assessment of the Professor relay + the grave-density and
relief-latency power reads). Verdict PASS r1; four post-gate
precision fixes, no number wrong.

Findings worth keeping:
- The verifier caught an UNSOURCED threshold the session believed
  was ruled: "45/70/90 are the sitting's pinned bins". The ruling
  (gen2-sitting-rulings-2026-10-08.md §3(d)) pins happiness 45/70
  plus the 90 distress edge — 45/70 are happiness edges, not need
  bins. The doc had borrowed the numbers onto a different axis and
  inherited the word "pinned" with them. Fixed to read-time choices
  with the real citation, in the doc and both reader docstrings.
- Method label: "two-sample power" overstated a
  shift-against-null-reference design (baseline treated as known →
  printed powers optimistic). The direction strengthened the doc's
  conclusion, but the label was still wrong. Named the design and
  the direction in the doc.
- A stated n-range ("needs 200–500 episodes") silently assumed one
  stratum's latency shape generalized; eat@0.70 sat inside the range
  with half the power. Restated in power terms with the
  counterexample inline.
- Mixed CI bases in one table column (@200/@100/@20 beside @full-n)
  — unified at full n.

Lesson: a number carried from a ruling keeps its axis, not just its
value. "45/70" pinned for happiness is not "45/70" pinned for need
pressure, and the word "pinned" travels with the axis. And name the
statistical design you actually ran, even when the honest label only
makes your conclusion stronger.

## 2026-10-12 — addendum gate: happiness-mass read + skeleton candidates (Experiments)

Target: Read 3 of experiments/minifriend-presitting-2026-10-11/RESULTS.md
plus copy check of the new [CANDIDATE] block in the Gen 2 skeleton §9
item 2. PASS; four post-gate fixes, no number wrong.

Findings worth keeping:
- "A bar on the population MEAN" — welfare.rs's MIN_MEAN_HAPPINESS is
  per kitty (one run-mean check each, :314), not a population
  aggregate. The doc's point survived; the word "population" was
  invented in the retelling.
- The session quoted the swaps digest's "under one happiness point"
  as trained-vs-scripted. It is arm-vs-arm; the real
  trained-vs-scripted lift is +4.30 to +6.67 per seat in the gate
  table three paragraphs earlier. Two comparisons living in one
  section, and the wrong one got carried.
- "Thins the low bins" was stated as fact off per-seat means; the
  trained tail is unmeasured (no trained-seat state raws exist).
  Marked as inference.

Lesson: a section can hold two deltas with different comparators;
check which comparator a quoted number belongs to before carrying
it. And a directional claim about a TAIL needs tail evidence or an
inference label — means do not measure tails (house rule already:
tails and floors, never means).

## 2026-10-12 — addendum gate r1 FAIL, r2 PASS: trained-tail read (Experiments)

Target: the trained-tail addendum to minifriend-presitting RESULTS.md
Read 3 + skeleton rider (b). r1 FAIL — the first real FAIL on a live
doc. The session compared the trained below-45 tail (cert battery)
against the bc-corpus scripted rate and called it "roughly two
orders thinner". The verifier found the battery's own SAME-WORLD
all-scripted legs (same config_sha256, same seed0, same files
directory): paired, the thinning is 16x pooled (61x eval, 8.5x
stress). Most of the claimed effect was the gap between two
corpora, not training. Also caught: a worst CELL quoted beside a
MEAN (same-world worst cells: trained 0.03% vs scripted 0.16%), and
"Phase 2's own bin-occupancy output" when the skeleton's own text
puts the first trained bin read at Phase 1 (frozen-trunk offline
heads). r2 PASS after restating on the paired legs, with the reader
extended to print both legs.

Lesson: before reaching across corpora for a comparator, ask
whether the raw bundle you are already holding contains its own
paired control — this one did, two files away, with the seed base
in the filename. Paired within-run controls beat between-run maxima
is already the house rule for measurements; it is the rule for
COMPARATORS too. And a worst cell never sits beside a mean.

## 2026-10-12 — copy check r1 FAIL, r2 PASS: relay-integration candidates (Experiments)

Target: four new [CANDIDATE] blocks in gen2-prereg-skeleton
(§6 reward-provenance + flow trigger; §9 items 11–13), drafted on
the owner's word "Let's integrate all three into the freeze" from
the banked Professor relay + the pre-sitting reads. Copy check
only (no Regeneration block; sources = the relay note, RESULTS
reads 1–2, relief-latency.json). r1 FAIL, six findings: a power
RANGE cut to its top end (0.71–0.77 at 200 became "0.77");
"usable episode counts" where the source says usable READ (the
source's own counterexample: eat@0.70 holds 465 episodes yet
power 0.45); the wrong receipt id (our banking-confirmation
receipt 8f53f409 written where the relay's receipt 93afbe70
belongs); "stays rejected" implying a ruling no source records
(the relay says the flat invariant "overreaches as written" — and
its round 2 item 4 orders the distinction recorded so her
efficacy quote is never used as a burden-shifter, which the draft
also hadn't done); the assessment's own carve-out dropped
(observation-feature consumption with ground-truth reward must
not trip the trigger); a dissolution claim stripped of its
condition ("unless implementation conflates the two legs"). r2
PASS on the changed lines.

Lesson: integration drafting is a third kind of carry — not
numbers from a JSON, not quotes from a ruling, but POSITIONS from
an advisory source — and positions decay the same ways: a range
becomes its best end, a verdict ("overreaches") becomes a ruling
("rejected"), a conditional loses its condition. And two receipt
ids for one exchange (theirs and ours) will swap unless each is
labeled with whose it is at first write.

## 2026-10-13 — copy check r1 FAIL, r2 FAIL, r3 PASS: freeze-sitting agenda (Experiments)

Document: experiments/gen2-freeze-agenda-2026-10-13.md — a
navigation agenda compiling every skeleton [BLANK]/[CANDIDATE]
with recommendations where measured grounds exist. Three rounds,
fresh subagent each.

r1 FAIL (one completeness gap, five fidelity findings): the
two-half §4 blank's empty-bowl half dropped entirely; "never the
gate" stripped from the efficacy-word sentence (the same
condition-stripping class as the relay-integration r1); the
quoted invariant reworded inside quotation marks ("never from a
model" for "never from an agent's model"); margin/min-n VALUES
claimed shared across gate/trigger/§9.2 where the skeleton shares
only bins/strata; read-2's power table moved from §9.12 (its
home) to §9.2 and stated as settled, cuddle-only caveat dropped;
sitting decisions (final start shares + remedy) filed under a
"no sitting decision" heading.

r2 FAIL (two new, smaller): an unattributed source phrase
("pinned with the margin/min-n values") grew an invented owner
(§8.4); a one-item blank widened ("tail quantile" became "tail
quantile + min-n"). r3 PASS, five fresh spot checks held.

Lesson: compilation drafting decays like integration drafting,
plus two of its own modes — a phrase the source leaves
unattributed gets an owner INFERRED at the copy (name the
ambiguity instead), and a blank's scope grows to cover what the
surrounding body text declares (quote the blank line itself,
file the body's declarations separately). Headings are claims
too: an item filed under "no decision" inherits that claim.

## 2026-10-15 — copy check r1-r16: in-session ruling records + the held randomized-starts note (Experiments)

Scope: skeleton §6/§7 ruling records + agenda §7 line (cleared r11),
run_legs docstrings (cleared r11/r10-r11), then the held requirements
note (r11-r16, committed after r16's fixes on the owning thread's
read — a held draft for Product, re-scrutinized at relay). Sixteen
rounds, fresh subagent each; findings narrowed monotonically: quote
fidelity → stripped conditions → attribution of mechanism under
RULED/AMENDED tags → attribution of framing → runnability of claimed
checks. New decay modes for the lesson set:
- Design detail INHERITS a RULED tag: anything in a ruled bullet not
  explicitly marked Experiments' reads as the owner's. Mark every
  clause; "her words are the quoted X" must itself be exactly true.
- An acceptance check written from intent, not surfaces: "byte
  equality of the world" when only arrays are readable; "category
  per its draw" when no draw echo exists; a cross-check sampler that
  cannot reproduce the engine's stream. State the runnable form or
  name the missing capability.
- UNDERSTATING the repo is a miss too: the note demanded a kitty
  snapshot accessor that --trace already ships (r16). Claiming a
  capability is missing gets checked like claiming one exists.
- The checker is blind to session-only facts: owner quotes and
  session context must be supplied in the prompt as ground truth,
  and anything only the session can back gets cited to the session
  or cut (the worst-case-bench clause, r13).

## 2026-10-21 — play-decomposition-g2 RESULTS, three rounds (Experiments)

Scope: the whole write-up (R1–R5 tables + Summary), fresh subagent each
round; reader regenerated to the scratchpad, fresh JSON byte-identical
to the recorded one every round; 345 table cells matched from round 1.
- Round 1 FAIL, 3 CONTRADICTED: all three were generalisations over the
  five cats that one or two cats broke ("groom moved slightly up or not
  at all": Pumpkin −0.014 ± 0.002; "no tending activity lost share";
  "eat, drink and cuddle each carry as much or more [than play]":
  Biscuit's play was her largest term). Four ROUNDING notes (a chain of
  rounded cells not summing; "+5.5" for a 5.55 mean; a range whose low
  end was exactly 0).
- Round 2 FAIL: a 4-dp figure typed one digit off (0.1091 for 0.10931);
  a MECHANISM sentence false in the code ("not gated differently":
  `playful_comfort` is a teacher rule, never engine physics, so the
  networks were under one gate and the teacher under two — found by
  reading teacher.rs, not the config); "reds on record" with nothing in
  git to show (mutate.sh keeps no log; the record is the landing
  commit's message, now said so).
- Round 3 PASS (34 prose figures, 15 characterisations, 7 provenance).
Lessons: (1) every "each / every / all / none" over five cats gets
re-derived per cat before it is written; (2) a sentence about WHO is
gated by WHAT is a code claim, read the call site; (3) a 4-dp chain in
a rounding note is four more numbers to check; (4) say where the reds
live before the gate asks.

## 2026-10-21 — gen2-cert-battery §Owed reads + three companions, three rounds (Experiments)

Scope: one new section on existing rows (dispersion, §8.5 trigger, F-050
beam placement) plus copy checks of the F-050 dated note, the doctrine
rule 7 worked example and the GEN2-INPUTS shelf entry. Numbers matched
from round 1 (132 checked).
- Round 1 FAIL, 3 CONTRADICTED: "Pumpkin is the one seat below her
  teacher" (Clementine was too; the fence asserted only Pumpkin, so it
  passed vacuously); "2–2.5×" for ratios 2.51 / 2.00 / 1.71; "six beams
  at every size" (the count scales with area, 6 / 24 / 150; the density
  is what held). Also found a wrong seat→network label the fence had
  encoded wrongly too ([0, 1, 2] for [0, 1, 4]).
- Round 2 FAIL: a "two halves stay open" sentence left standing after
  the 057 half was found met.
- Round 3: section PASS; the doctrine companion failed on one word
  ("served teacher" for a scripted comparator on a lab config), fixed
  post-round.
Lessons: (1) an "only X" claim needs a fence assert on the SET, not on
X; (2) a config fact quoted from memory ("six beams") is a provenance
claim, read the toml at each size; (3) after rewriting one clause of a
sentence, re-read the sentence; (4) "served" means the deployed config,
not the lab's comparator.


## 2026-10-22 — radius-cell-g2 RESULTS (whole document), two rounds (Experiments)

Scope: a new arc's write-up (2 × 2 on 30 worlds, four reads), gated
whole; ~117 arithmetic cells, all matched from round 1, 0 rounding.
- Round 1 FAIL, 1 CONTRADICTED + 1 provenance miss + 2 WEAK + 1
  disclosure: "a fifth of the teacher's" for ratios 0.147 (means) and
  0.52 (maxima); "+5.566 ± 0.623 (§Phase C)" where §Phase C prints
  the mean alone and the SD lives in §"§8.5, the declared future
  read"; a Clementine clause attributed a per-seat happiness-gap
  finding to the owed reads, which print none (their Clementine line
  is beam placement); a Scope line placed the S§6 trained-at-radius
  arm at 40×40 (it is declared at the served 20×20); the recorded
  law row (S5) ran on the probe config (vocabulary unarmed) under an
  earlier binding than the cell rows, undisclosed. The gate verified
  the two byte-identities that make the undisclosed differences
  inert; the reader now prints them, with config/binding sha per row.
- Round 2 PASS (~126 arithmetic, 3 threshold, ~19 characterisations,
  ~22 provenance; 3 UNDECIDABLE = the mutate reds, no log).
Lessons: (1) a ratio written as a fraction word ("a fifth") is a
number: compute it before writing it; (2) a citation names the
SECTION that prints the figure at the precision quoted, not the
section the figure is famous from; (3) "as X found" is a provenance
claim about X's text, read X; (4) when a recorded row is reused as
one cell of a design, its config AND binding sha go in the write-up
beside the new rows', and any difference is shown inert or stated.

## 2026-10-22 — gen2-cert-battery §s4/s7 tail reads, two rounds (Experiments)

Scope: a replay-backed section (six worlds, seven runs, per-seat early
stop). The Read fence re-exposes covered minds, so round 2 was told to
reuse round 1's fresh JSON (deep-identical to the recorded; replay
deterministic) instead of replaying a third time — stated on the stamp.
- Round 1 FAIL, 3 CONTRADICTED + 2 WEAK: the reader's placement order
  listed out of table order (first two swapped); "three needs" for six
  cases that cover two; "Phase B" applied to s4's worlds (step-8
  battery) and "Phase A rows" for s4's battery rows; "resting with
  Miso on 24 of 25 ticks" (24 = CHOSEN RestWithKitty0, rest activity
  20, and the kitty slot is nearest-first, not a name); "drank sated
  on 22 ticks" (chosen 22, activity 11); "no cat in sight" where the
  reader records walk-adjacency; an unscoped "289–587 ticks longer".
  Also caught outside the section: the Read header's "~5 min" (about
  a minute) and the docstring's welfare range.
- Round 2 FAIL, 1 CONTRADICTED + 5 WEAK: the round-1 fix itself was
  wrong ("the nearest cat's slot": kitty slots are permanent by id,
  spec 049 FR-011, so slot 0 from Biscuit IS Miso — round 1's ground
  was the critter/element fill rule); "replayed once" beside "ran
  twice"; a shortfall computed as if Pumpkin's window were the 641
  run; Biscuit's chosen count without its activity share; a Phase C
  parked/idle split implied as this reader's; "six of six tails"
  where three of the six are under the section's own 300 bar.
- Round 3 PASS (~96 arithmetic, 7 threshold, 21/22 characterisations,
  13 provenance; 1 WEAK fixed post-round, 1 UNDECIDABLE closed by the
  landing commit's message). The first replay pass was gate-reused for
  rounds 2 and 3 (welfare), stated on the stamp.
Lessons: (1) a chosen-action count and an activity share are two
numbers; say which; (2) a kitty slot index names a neighbour, never a
cat; (3) "in sight" needs a sight field — alone_share is adjacency;
(4) phase names are provenance: look the world up in the phase
definition before labelling it; (5) list a reader's classification in
the table's order or not at all; (6) a gate's correction is a claim
too — check the subagent's ground (FR-011) before adopting it; (7) a
word the section defines ("tail" = 300+) binds every later count.

## 2026-10-22 — FINDINGS F-060..F-063 + three addenda, copy check, three rounds (Experiments)

Scope: four new entries minted at the Gen 2 step-8 close plus dated
Gen 2 addenda on F-044, F-045, F-053; copy-check form. Every number
matched from round 1 (~130 checked, 0 rounding).
- Round 1 FAIL: F-063 dropped the tail reads' own window caveat on
  the 641; "(both gated)" where one section was fence-checked only;
  "the one eat case" after a second had been read; the F-053
  addendum called the trained-at-size branch answered when Gen 2
  trained at 20×20 only. WEAK: a header reading as one network doing
  two seatings' failures; "not tending" against a groom fall; an
  invalidation clause with no data domain; "#389" for spec 061.
- Round 2 FAIL: the new invalidation clause FIRED on the entry's own
  evidence (a stream with 8 distress ticks, 0 sated-drink = 0%);
  an unsourced parenthetical in a Re-verify line.
- Round 3 PASS; one wording note ("a rotation's five worlds" →
  "the rotation's 25 cat-worlds") fixed post-round.
Lessons: (1) before writing an invalidation clause, run it on the
entry's own evidence; (2) an F-entry inherits every caveat of the
section it cites, including caveats added in that section's own
gate rounds; (3) "both gated" is a provenance claim: look for the
stamp; (4) a header is read alone — scope words that live only in
the body are missing from the index.

## 2026-10-22 — gen2-cert-battery §Swaps digest + two companions, two rounds (Experiments)

Scope: a ten-leg digest read on recorded rows (reader seconds), the
trunk arc's alternates readout (fence), and an F-043 addendum (copy).
- Round 1 FAIL, 1 arithmetic: a sentence about the swapped seat's own
  gain quoted the TEAM sign counts from the table (18/26) where the
  seat's own counts are 17/29 — two columns of the same JSON, the
  fence guarded only the table's. Also: a quoted phrase off by a
  hyphen ("local hole" / "local-hole"); the addendum dropped the
  section's two stated exceptions. The gate also re-derived every
  cell from the raws without the reader (0 misses).
- Round 2 PASS.
Lessons: (1) when prose names a count beside a different column's
number, the fence asserts THAT count too; (2) a quoted phrase is
verbatim or it is paraphrase — hyphens count; (3) an addendum that
summarises a section inherits the section's exceptions.

## 2026-10-23 — minifriend-phase1 RESULTS (whole document), two rounds (Experiments)

Scope: a new arc's full write-up (60 collected worlds, six trained
heads, reads R1–R6) with a five-line Read fence (seconds each) and
four guard runners. Fresh JSON byte-identical to the recorded in
both rounds; every number matched from round 1 (~430 checks).
- Round 1 FAIL, prose only: "both declared before the data" where
  one limitation was the reader's own observation; an F-063 citation
  attached to the wrong seat (F-063 is s7, Kittybear's seat, and the
  "lived ticks" it credited did not exist: set L had no grave tick);
  "28 keys" for a lookup that can take 15; a reds citation naming
  commits whose messages say "Reds follow" and a commit not yet
  made; "more than twenty times" true for one head and false for the
  other (18.5×); a mechanism ("the likely reason") asserted for a
  pooled fall that the subagent showed was a pool-composition effect
  and went the other way per friend for DR; a run-mean happiness
  range stated "on every seat" that held only for set-averaged seats
  (34 of 250 worlds outside it); and a WEAK line in the R2 paragraph
  confining NF's optimism to two friends where R4 shows it on four.
- Round 2 PASS; three WEAK characterisations outside decision lines
  reworded after the round ("distressed together" → "in GRAVE
  together"; "not a table lookup on the visible row" → on activity
  and partner only; the upper-bound hedge tied to the reason that
  supports it).
Lessons: (1) an explanatory "likely reason" for a pooled number is a
characterisation the gate WILL test per friend: either declare and
read the split, or report the number bare; (2) a citation to an
F-number carries the seat/network the finding is about: re-read the
entry's claim line before attaching it; (3) "declared before the
data" is a provenance claim with a diff to check (the declaration at
the pre-data commit), not a memory; (4) a commit-message citation
for reds is checked with `git log --format=%B`; "Reds follow" is not
a record; (5) when a range is stated "on every X", say what is
averaged, or the gate reads it per world.

## 2026-10-23 — minifriend-phase1 RESULTS re-read after a retrain, rounds 3–4, and the F-064 copy check that forced it (Experiments)

Scope: the same document after the heads were retrained (bath weight
1.0 → 0.1), plus the FINDINGS entry F-064 minted from it.
- F-064 copy check, round 1 FAIL (narrow): bath numbers quoted
  without the head label (they were NF's), a dropped hedge ("upper
  bound" vs "best read as an upper bound"), the R4 lift caveat
  missing from the entry.
- F-064 copy check, round 2 FAIL: the claim line named "past the
  1.10 tolerance" where the declared clause is 1.10 × DR plus the
  between-seed SD (Clementine was past 1.10 too, inside her SD).
  OUTSIDE ITS COPY SCOPE the subagent read the trainer against the
  prereg and found bath fitted at weight 1 where the prereg says
  "EXCLUDED/downweighted" and the declaration "excluded from the
  estimate loss": a real departure the owning thread had pinned
  before training without noticing. Remedy: deviations entry 10,
  retrain at 0.1 (no new rollout), re-read, re-gate; the gated first
  read stays in git as superseded.
- RESULTS round 3 FAIL: one mechanical miss — the reader's guard
  runner hard-coded the smoke run's path, which the owning thread had
  moved aside with the superseded pass; "5 passed" was a stale claim.
  Every number matched. Two notes taken: G holds sliding cases too
  (early relief then re-entry), and a title with dates in two
  timezones.
- RESULTS round 4 PASS (five guard runners at their stated counts,
  fresh JSON byte-identical).
Lessons: (1) a copy-check subagent that reads the INSTRUMENT against
the prereg, not only the prose against the section, catches what the
numbers cannot show — ask for it explicitly; (2) moving a raw dir
breaks any guard that names it: re-run every guard runner the doc
counts, not only the ones whose code changed; (3) a claim line that
compresses a two-part decision rule into its first part misstates the
rule; (4) an "excluded/downweighted" prereg word is a constraint on
the loss, and an engineering pin written before training still
answers to it — pins get the rule-8 check too.
- F-064 copy check rounds 3–4 (2026-10-23, on the re-read's entry):
  round 3 FAIL — the entry carried the declaration's older bracket
  ("sliding cases are W's") after the section had been corrected to
  W's late entries and G's re-entries, and the claim line dropped the
  headline's "narrow"; round 4 PASS. Lesson (5): when a section is
  corrected in a gate round, re-read every downstream text that
  copied the earlier wording — the entry and the declaration bracket
  both had it.

## 2026-10-23 — minifriend-phase1b RESULTS (whole document) + the F-065 copy check (Experiments)

Scope: the per-cat grave / head-width arc's RESULTS.md, one section
set, with the F-065 entry minted from it gated as a copy check in
round 2.
- RESULTS round 1 FAIL: every number matched the fresh read (about
  410 reader-backed cells, about 55 world-check values, about 70
  derived values, no rounding cases; fresh JSON byte-identical) and
  six prose claims contradicted them — "every cell beyond seed noise"
  (DR's 12/24 ratios are not READ), a per-friend range quoted for
  "either head" from NF's cells only, "lower all-states than in sight
  for both heads at every width" (NF at 48 reads higher), the
  friends-exceeding set at width 12 missing Pumpkin, a 23–39% range
  that joined the in-sight minimum to the all-states maximum, and
  "width narrows the gap" where a falling ratio widens it — plus six
  WEAK (an illustration using a friend whose excess changes sign; "the
  same proportion" where DR's common ratio is larger; a bias trend
  called monotone that is not; a pooling sentence that contradicted
  itself; mixed bases in a world count; cat-episodes where cat-ticks
  were meant). Provenance: the training set was described as using
  Phase 1's validation worlds, but the carve is seeded by the arc's
  split seed and differs (the counts matched, the worlds did not); one
  Phase 1 quote dropped a word without an ellipsis. FENCE DEFECT: the
  strata-count line regenerated a different file once the Collect
  fence's L/W/G symlinks existed (the counter pooled every set
  present). Remedy: `count_strata.py --sets` (guard c4, red on
  record), the fence repointed, the recorded file regenerated
  (per-set and pooled cells identical, one new key); all prose
  corrected; runtimes re-measured.
- RESULTS round 2 FAIL + F-065 copy check FAIL: numbers all matched
  again (three ROUNDING notes on printed-cell differences). RESULTS:
  one CONTRADICTED scope claim ("the G side pools four friends" holds
  in sight only; all-states covers Pumpkin on G at 744), one
  provenance miss (the c4 red had run but was recorded nowhere — its
  commit said "Red follows" and the RESULTS cited "the c4 commit
  message"), one fence defect (the read line printed the markdown to
  stdout and nothing wrote `phase1b-read.md`), eight WEAK (a "worst"
  that holds at two widths of three; a validation-world list placed
  so it read as Phase 1's; a seed-noise explanation that held on two
  classes of three; "tens of points²" for moves of 56–213; a causal
  "the register changed it" where heads, training set and carve also
  changed; "a third of the loss was hidden by the cue" where the
  ratio bounds a difference, not a share; "in common states" for
  seats that pass through ADJACENT; a DR-larger-than-NF ratio inside
  the SDs). F-065: the claim inverted the base ("a third harder"
  where G over P 0.651 means the per-cat worlds are half again as
  hard), a mean quoted as a bound ("within about 60 ticks"), NF-only
  and in-sight-only percentages stated for both heads and both
  versions, scope words carried from F-064 not the section, an
  ostrich citation to §9 item 2 where the section cites §8 item 4, an
  index row that condensed the heading. Remedy: the reader's "wrote"
  line to stderr and the fence redirecting stdout; the c4 red
  recorded in the declaration; every sentence reworded to the cells
  it claims; the declaration's own world count corrected in a dated
  bracket.
- RESULTS round 3 PASS + F-065 copy check PASS (about 730 cells exact,
  about 95 derived numbers, four byte-identical outputs including the
  markdown, three guard runners at their counts, instrument matched).
  Four WEAK wordings reported ("Phase 1's all-grave read" for cells
  that pool L, W and G, W supplying about a tenth of the in-sight
  grave samples; a happiness range attributed to G that Phase 1 gives
  for W and G together; "near 1,000" beside a cell of 1245.18;
  baseline factors unlabelled as marginal) and one F-065
  self-contradiction (a bar worded "READ above 1 − SD" that fires at
  1 − SD). All five tightened without a number changing; round 4 run
  on the tightened text so the stamp names the text gated.
- RESULTS round 4 FAIL + F-065 copy check FAIL: numbers exact (about
  830). One CONTRADICTED sentence, introduced by the round-2 fix: "a
  per-friend DR difference is rarely more than a seed difference"
  (5 of 10 neighbouring-width moves exceed the larger cell SD); two
  WEAK labels the round-3 pass had missed ("all-grave worlds" on two
  more Phase 1 evaluation-world cells); F-065's second invalidation
  clause worded "READ at or above 1", which the READ rule cannot fire
  at 1 (consistent form: at or above 1 − SD, firing at 0.947), and a
  heading that paired "24.3" with Phase 1 where it is these heads on
  G. Remedy: the sentence restated without the quantifier, the labels
  repointed, the clause rewritten, the heading qualified; round 5.
- RESULTS round 5 PASS (about 560 cells and about 100 derived numbers,
  four byte-identical outputs, guards at their counts, instrument
  matched; two WEAK wordings reported and scoped after the verdict
  without a number changing). F-065 copy check FAIL on one dropped
  qualifier ("propagated into the ratio"), restored; round 6 = a
  copy-only subagent on F-065 and the two scoped sentences.
- F-065 copy check round 6 FAIL (copy-only, stricter reader): no
  number wrong; dropped qualifiers — "does not isolate the cue's
  share", "at the start", the heads/training-set/carve reason for the
  reversal, widths on the heading's ostrich figures, "in proportion";
  plus F-064 vocabulary ("friend sliding") and a declaration phrase
  ("the register Phase 2 will meet") not carried by RESULTS. All
  restored or replaced with RESULTS' own words.
- F-065 copy check round 7 FAIL: no number wrong; "in sight" dropped
  on two Promotion figures (all-states cells differ: −8.67, 20.80) and
  the NF/in-sight label dropped on the heading's 0.651 parenthetical;
  "at the capped width" and "no feedback into any policy" not
  RESULTS' terms. All labelled; round 8.
- F-065 copy check round 8 FAIL: no number wrong; "Phase 1's worlds"
  for the training set (takes in its evaluation worlds, which R5b
  reads), one unlabelled in-sight pair (0.651 / 0.702), and the
  heading's "every cell monotonically" beside a bias clause where DR's
  bias is not monotone ("every loss cell"). Fixed; round 9.
- F-065 copy check round 9 FAIL: one mismatch, "at reset" dropped
  from the heading (the claim's boundary, grave start vs lived
  distress); seven advisories (a dropped "in squared error", "because
  it is the largest cell", "and only just", a width on two biases, the
  34-of-41 wording, "stop earlier", a width on a bar) all applied.
  Round 10.
- F-065 copy check round 10 FAIL: one word — the coverage counts
  labelled "in sight" but not "GRAVE" (the DA in-sight counts differ);
  four advisories ("about", "all-states GRAVE samples", "pooled" on
  the bias triplets, "about a tenth from W") applied. Round 11.
- F-065 copy check round 11 PASS (no counted mismatch; five
  advisories left as written). Six copy-only rounds for one entry:
  every failure a dropped label, never a number.
Lessons: (6) a reader that counts "every set present" is a fence
hazard the moment a regeneration step adds files beside the raws —
the fence must name what it reads; (7) when a split module re-carves
validation under the arc's own seed, "Phase 1's validation worlds" is
a claim about worlds, not counts — derive the list, do not infer it
from equal counts; (8) a range quoted "at every width and both
versions" must be taken over all the cells it claims, not the
visible table's; (9) a ratio under 1 reads "A easier" or "B harder by
1/q", never "B harder by 1 − q" — write the base down before the
adjective; (10) a red that ran is not on record until a durable text
names it — the mutate output is not that text; (11) a fix written
inside a gate round is new prose and carries new quantifiers — reread
every sentence a fix adds against the cells before re-gating, and
prefer stating the numbers to summarising them with "rarely" or
"mostly"; (12) an F-entry condenses, and every condensation drops a
label — write the entry with the version (in sight / all-states) and
the head on EVERY figure first, then cut words, never labels; a
copy-only round costs a tenth of a full round, so run it before the
full gate, not after.

## 2026-10-24 — minifriend-phase1c RESULTS (whole document) + the F-066 copy check (Experiments)

Scope: the structured-discrete-head arc's RESULTS.md (three widths,
nine runs, 1b's width-24 comparators re-read), one section set; the
F-066 entry gated as two copy-only rounds run BEFORE the full gate
passed (lesson 12), against the write-up as it then stood.
- RESULTS round 1 FAIL: every number matched (about 560 printed
  numbers; fresh JSON byte-identical to the recorded; 4,407 seed
  counts equal; 8 guards); three prose claims contradicted — the
  epoch-cap mechanism stated backwards ("falling by less than the
  margin" when the loss kept beating the margin inside every window),
  the R4c reliability table printing seed 1's bin count beside a
  seed-mean fraction (a READER labelling fault: fixed by carrying the
  count per seed, `calibration_block` extracted so guard t8 could
  exercise it on a hand case, red on record), and a common-state
  "at every width" claim true only in sight; five weak wordings
  (a per-epoch contrast confounded with stop time; "tens of points";
  "grave mass" for a combined probability; "lower as width grows" on
  18 of 22 cells; "steeper rate" on overlapping spreads) all applied.
- RESULTS round 2 FAIL: numbers all matched again; two one-phrase
  contradictions — the signature rule quoted without its sign
  condition (Phase 1's rule is lift ≥ 1.5 AND grave bias negative; a
  provenance miss too), and "nine-wide" per-epoch time taken over
  whole runs (314–326 s while nine ran, 232–324 s whole-run); two weak
  ("every SD cell" → "every pooled SD loss cell"; "at a rate at
  least NF's" on overlapping spreads) applied.
- F-066 copy round 1 FAIL: five counted — "−15" for −15.01; a quoted
  phrase ("approach helps") not in the write-up; a third "rung"
  folded into an "about equal parameters" claim that covers two;
  "22.5k" for 22,519; "quantities the regression heads do not emit"
  stated nowhere in the write-up; thirteen advisories (dropped "in
  sight" / "about" / width labels; "regression head" as a new label;
  a hand-off sentence without its caveat) all applied.
- F-066 copy round 2 PASS: no counted mismatch; five advisories
  ("its parameters" ambiguous; an F-065 attribution the sentence did
  not make; the hand-off restated as the two READ ratios with the
  under-training caveat; "reads for SD only"; "by need") applied.
- RESULTS round 3 PASS: about 410 reader-backed cells and about 170
  derived numbers matched; nine thresholds all sourced; three weak
  reported ("two-moded" unmeasured; a "hardest" ordering true in its
  in-sight context; the provenance pin narrower than the sentence),
  one wording ambiguity ("at each step"), three undecidable
  mechanisms; a note outside the claims — the declaration's compute
  expectation (90 s per epoch, one to three hours) missed by an order
  of magnitude (165–326 s, 10–14 h). All four applied after the
  verdict without a number changing.
Lessons: (13) a reader that prints a per-seed count beside a
seed-mean statistic must say whose count it is — print all seeds or
none; (14) a quoted rule carries ALL its conditions ("lift ≥ 1.5"
without "grave bias negative" flags positive cells the rule does
not); (15) a per-epoch time quoted "nine-wide" is a time measured
while nine ran, not the whole-run median of a run launched into the
batch — slice the metrics at the launch and finish instants; (16) a
declaration's compute expectation is a claim the RESULTS must close
out when it misses, welfare-cost or not; (17) running the F-entry copy
check in parallel with the full gate's later rounds works when the
rounds only move wording — re-run it only if a NUMBER moves.

## 2026-10-24 — minifriend-phase1d RESULTS (whole document) + the F-067 copy check (Experiments)

Scope: the two-reads arc (the SD filter's spread; a 25-param logistic
grave probability on the frozen 1b states), one section set; the
F-067 entry gated as three copy-only rounds (lesson 12) against the
write-up as it then stood, re-checked by eye against the final text.
- RESULTS round 1 FAIL: every table cell matched (fresh read
  byte-identical; counts equal; 4 guards); one range wrong (AUROC
  "0.9985–0.9993" excluded two of its own values, 0.9981 and 0.9983);
  one WEAK in the decision section ("SD's one better cell" — the
  read shows three: the above-0.7 gap, the ADJACENT mean, the bins
  below 0.5); one provenance miss (the Professor's P2 quoted with
  "(SD-w16: 0.474)" cut and no ellipsis); four weak wordings applied
  ("no width at all" at n = 100; "not in doubt" with one SD seed above
  the probe's mean; a thresholding-consumer claim that confused
  ranking with operating points; a provenance claim the reader did
  not back but guard t4 did).
- RESULTS round 2 FAIL: numbers all matched; one WEAK in the decision
  section ("none of the three enters the rule" — the gap is a
  condition of B and of C's first branch); one ROUNDING (9.4 for
  9.35 points); two weak ("'clamp' = any mass" against a 1e-12
  threshold; "on the diagonal" for a 0.047 miss in one bin) applied.
- F-067 copy round 1 FAIL (five): "better where it differs" (the
  write-up names SD's better cells); "sweep the whole belief into the
  top bin within 100 ticks" (sd still 0.133–1.021 at 100); a
  thresholding-consumer clause the write-up reverses; an NF-vs-DR
  "unmoved" characterisation the write-up does not make; "the cap
  question is unmoved" likewise; fourteen advisories applied.
- F-067 copy round 2 FAIL (six): the head's label ("structured
  discrete head" is not F-066's "structured discrete belief head");
  "ahead on common" not in the write-up; "above SD in every version"
  without "on the grave mean"; "0.783" without "in sight"; two
  min–max ranges the draft derived from printed cells (reproduction
  2.4–4.5 × 10⁻⁷; stop epochs 74–112) → replaced by the six printed
  values each.
- F-067 copy round 3 PASS; three advisories applied ("applied as
  declared" attached to the rule not the reading; a two-finding list
  inconsistent with the sentence's opening; "after 100 ticks").
- RESULTS round 3 FAIL: numbers all matched; one WEAK in the decision
  section, this session's own fix from round 2 — "the gap enters only
  the B and C clauses, which Δ < 0 rules out", when C's second branch
  (Δ < −s) needs Δ < 0 and is excluded by |Δ| ≤ s instead; four weak
  ("no mass has reached the top bin" for ≤ 1e-12; bin counts cited
  where grave counts were meant; an illustration that ran against its
  claim; "mass over 90" for a combined probability) applied.
- RESULTS round 4 PASS: about 180 cells, 110 prose numbers, 40 derived
  figures, 20 provenance/threshold items; 44 characterisations
  supported, 1 undecidable; one wording note ("as low" → "lower")
  applied after the verdict.
Lessons: (18) a fix written inside the decision section is a new
claim about the rule and gets re-read against the rule's text, branch
by branch — round 3's failure was round 2's remedy; (19) a range the
write-up derives (min–max over runs) must be computed from the
printed cells, never typed from memory of the headline (the AUROC
"0.9985" was the in-sight floor, not the floor over versions); (20) a
copy check counts a derived range the write-up never prints — list
the printed values or print the range in the write-up first; (21)
when a sentence cites counts as evidence, cite the quantity the
claim is about (grave samples in a bin, not samples in a bin), even
when both support it.

## 2026-10-24 — minifriend-phase1d RESULTS §Addendum (which need, latency) + the F-068 copy check (Experiments)

Scope: the addendum section only (the document's earlier sections
gated the same day); F-068 as three copy-only rounds.
- Round 1 FAIL: every number matched (fresh read byte-identical; 6
  guards); one WEAK on a line naming an F-number (SD's slow climb
  attributed to "F-067's under-confident bins below 0.7" — F-067 says
  the probe's below 0.5; the support was this document's own R2d(a));
  and a structural disclosure the section lacked: 200 of 288 episodes
  begin at the world's first tick (group P's per-cat grave starts), so
  "detected at onset" there is the prior; the reader also had a latent
  defect (the anticipation guard read across slice boundaries; fired 0
  times). Remedy: reset / mid-world split, slice-relative anticipation,
  world-start false-alarm split, rules scored as declared with the
  mid-world numbers disclosed, t6 extended with a red.
- Between rounds the session filled four table rows from memory for
  cells its filtered printout had hidden (SD-w16 P ≥ 0.5, DR-h24+p ≥
  0.5, both mean rules; 14 cells wrong) and caught them itself by
  printing the JSON before relaunching — lesson 19 again, at table
  scale.
- Round 2 PASS: 372 cells, ~170 prose numbers, ~30 derived; 4 weak
  outside the zones (an extended guard's red run but unrecorded; a
  definition missing a conjunct the code requires; an unscoped
  "half or more"; "two thirds" for 0.69), 1 rounding, 1 pointer.
- F-068 copy rounds: 1 FAIL (four: the head's label; two rules
  restated without their scope; "per seed" dropped; a "hers to
  declare" the write-up does not say); 2 PASS (three advisories); 3
  PASS after the split (five advisories applied).
Lessons: (22) a per-tick detection read on worlds that START in the
condition must class onsets by whether the world began there — a
prior is not a detection, and the declared split hid it; (23) a
guard's red is on record only when the declaration says so — "Red
follows" in a commit message is not the record; (24) a definition in
prose must carry every conjunct the code tests ("at the tick before"
hid "and at onset"); (25) never fill a table from a filtered
printout — print every cell the table has, or paste the reader's
rows.

## 2026-10-24 — Mini-friend Phase 1d RESULTS §Addendum 2 (the operating-point sweep), Experiments thread

Three rounds, fresh subagent each; every round regenerated the read
byte-identically and found no table cell wrong (the tables were pasted
from the reader's markdown, lesson 25 applied).
- Round 1 FAIL: two mechanism claims CONTRADICTED by a read-only test
  the subagent ran on the saved outputs ("run splitting" for a rise
  that is world-start runs escaping a first-tick exclusion;
  "anticipation" for ticks that mostly sit after episodes), one
  unmarked word change inside a quotation. The round also surfaced a
  structural fact the section had no column for (nearly every
  "mid-world" false-alarm run starts within the first ~100 ticks) →
  post-read addition with a guard and red, headline rewritten.
- Round 2 FAIL: an "only" clause ("the only false-alarm column higher
  at the low end") that four printed columns contradicted; a per-seed
  range (0–11) filled from the seed mean (0–22 per seed). Seven WEAK.
- Round 3 PASS: ~512 cells, ~150 prose numbers, ~35 derived; 3 weak
  (applied), 3 roundings.
Lessons: (26) a mechanism named in prose is a claim — measure it
before writing it, or write "unmeasured"; the subagent could test it
read-only in minutes and did; (27) "only" and "every" clauses are
checked against every printed column, so enumerate the columns
instead; (28) a "per seed" range comes from the per-seed cells, never
from a seed mean × n; (29) an exclusion defined by one tick ("not
starting at the first tick") understates a transient that lasts a
hundred — when a column's definition rests on a boundary, print the
distribution past it before naming the column.

## 2026-10-25 — Mini-friend Phase 1d RESULTS §Addendum 3 (the burn-in), Experiments thread

Three rounds, fresh subagent each; every round regenerated the read
byte-identically and found no table cell or prose number wrong (tables
pasted from the reader's markdown; per-seed values pulled from the JSON
before writing, lesson 28 applied).
- Round 1 FAIL: a mechanism CONTRADICTED by the subagent's read-only
  test — a false-alarm rise written up as "one part … unmeasured"
  truncation was the truncation case in full, measurable in minutes;
  the clean-slice composition and a set's dimensions wrong; a per-seed
  range unscoped. → reader column with a red, per-set composition
  printed, prose rebuilt.
- Round 2 FAIL: one wording in a scored expectation ("moot where none
  is running") that the full grid contradicted — the overshoot cells
  are exactly the ones with episodes still running. Three WEAK.
- Round 3 PASS: ~590 cells, ~150 prose numbers, 18 derived, both
  full-grid claims re-derived; 1 weak (applied), 1 undecidable.
Lessons: (30) when a first run shows the data is not what the
declaration assumed (here: no onset after tick 100), measure the shape
of the data itself — onset offsets, slice composition — and make those
reader columns BEFORE drafting a sentence; the first draft's errors
were all in the unmeasured description of the sets, not in the cells;
(31) "unmeasured" is not a safe word for a mechanism the reader could
measure — the gate measures it and fails the doc; (32) an expectation
scored over "every cell" is scored over the full grid, not the printed
cross-sections — print the full-grid counts (held / over / empty) in
the scoring sentence; (33) a scoring sentence that explains WHY a
column deviates ("moot where none is running") is a mechanism claim
and gets checked cell by cell.

## 2026-10-26 — Mini-friend Phase 1d RESULTS §Addendum 4 (history and state), Experiments thread

Two rounds, fresh subagent each; both regenerated the read
byte-identically and found no table cell or prose number wrong
(tables pasted from the reader's markdown; per-seed values pulled from
the JSON before writing; the two post-read columns measured before
any sentence was drafted, lesson 30 applied — the write-up's errors
were again outside the cells).
- Round 1 FAIL: four provenance misses — the Professor's four
  registered predictions paraphrased inside quotation marks — and one
  CONTRADICTED sentence: "the fitted worlds hold no grave beyond a
  world's first 322 ticks", refuted by the validation (601) and
  evaluation (779) figures the same sentence listed. Five WEAK, one
  rounding, one undecidable (a peer note's hash moved after receipt).
- Round 2 PASS: ~1,000 cells (diff-empty block), ~95 prose numbers,
  ~15 derived, 18 provenance located with the four quotations
  character-identical, 30 characterisations supported with the
  mechanism claims tested read-only; two advisories applied.
Lessons: (34) a peer's registered prediction is quoted verbatim from
their note or written without quotation marks as a paraphrase — the
owner-quotation rule (round-1 precedents in §Addendum and §Addendum
2) covers registered predictions too, and a paraphrase in quotes is a
provenance miss per prediction; (35) a sentence that states a bound
and then lists the numbers must not be refuted by its own list —
scope the bound to the role it holds for (here the training worlds)
and state the other roles as the exceptions they are; (36) describe a
guard's timing from the code, not from the declaration's phrasing
("before anything else runs" was the declaration's; the code checks
per seed before that seed's head is used).
The F-069 copy check ran as three copy-only rounds: round 1 FAIL
(four dropped qualifiers — threshold, group, per seed, the
reproduction check's scope — and three over-reaches: "settled" where
the section says the state does not settle, "unanswered" without the
section's "slow crossing", and a claim about what a future set would
ask that no cited source makes); round 2 FAIL (nine L-scoped
convergence figures left under the title's per-cat default scope);
round 3 PASS (about 134 numbers, 27 characterisations, 9 provenance;
four wording drifts noted, none failing). Lesson (37): when an
F-entry opens with a default scope phrase, every figure from another
world set, threshold or role must carry its own scope in the same
clause — the default scope converts an unscoped number into a wrong
one.

## 2026-10-26 — Mini-friend Phase 1d RESULTS §Addendum 5 (the knee), Experiments thread

Three rounds, fresh subagent each; every round regenerated the read
byte-identically (20,391 numeric leaves) and found no table cell or
prose number wrong. Both failures were sentences about the reader's
own denominator, written from memory of what the column "should"
mean rather than from the code.
- Round 1 FAIL: one CONTRADICTED legend sentence (the false-alarm
  column's denominator given as 60 × H ticks; the reader divides by
  the whole spliced index, 9,204 + 200 H). Four WEAK, one unsourced
  bar ("above 0.85"), one heading-level advisory.
- Round 2 FAIL: the corrected sentence over-reached the other way
  ("mostly donor-segment ticks" holds at H ≤ 20 only). Three WEAK on
  per-seed scoping (one SD seed's control at H = 10 / 20 left
  unmentioned where that seed was cited as the exception).
- Round 3 PASS: verbatim block diff-empty, 11 derived, 6 bars sourced,
  4 provenance, 21 characterisations with per-seed claims checked
  against the JSON arrays; one WEAK and one scoping note applied after
  the verdict.
Lessons: (38) a sentence about how a column is computed is a
mechanism claim about the reader — derive it from the code (or
back-compute it from the JSON, runs ÷ rate) before writing it, and
state its composition per row when the composition changes across
rows; (39) when a seed is cited by name as an exception, every
per-seed caveat that applies to that seed travels in the same
sentence — the section's own per-seed standard at one H binds it at
every H.
The F-070 copy check ran as two copy-only rounds: round 1 FAIL (five
misses, all scoping — an NF-only denominator sentence extended to both
heads, an SD caveat that put the H = 10 / 20 figures inside an "H ≤ 5"
clause and dropped "clean only from H = 50", the heading's SD clause
without its per-seed exception and SDs, a strata recommendation with
no source, and 0.98 / 0.66 for the section's 0.978 / 0.658); round 2
PASS (about 94 numbers, 1 quotation, 28 characterisations; four
borderline notes, none a miss). Lesson (40): an F-entry's "what it
hands on" sentence is sourced like any other — if the declaration
says only "the strata are set from this number", the entry says that
and the section's numbers, not this thread's suggested boundaries
(those belong in the message to the peer, where they are labelled as
a suggestion).

## 2026-10-30 — Needy set RESULTS §11 step 3 (the scripted scout), Experiments thread

Three rounds, fresh subagent each; every number in both tables, the
sizing and the prose regenerated and matched (round 1: about 213
arithmetic, 6 sourced thresholds, 12 provenance, 5 undecidable).
- Round 1 FAIL: two CONTRADICTED prose claims. (a) "2 worlds whose
  first mask was bath alone" — only one was; the other was already
  grave when its first mask opened (its crossing counted unmasked).
  (b) "n5 holds on all 200 worlds" while the per-window loop ran arm
  N's 50 only. Fixes: name both worlds; extend the loop to arm E (the
  reds re-run and re-confirmed). One WEAK ("while relief runs",
  unmeasured) rewritten as counts.
- Round 2 FAIL: the rewritten counts carried a hand-derived gap
  quartile labelled "past the close" while computed from the release
  step — off by one on every value in the index named. Fix: the gap
  moved into the reader (`unmasked_after_release`) so the Read fence
  regenerates it, and the sentence names the quantity the reader
  computes.
- Round 3 PASS: the sentence regenerated and re-derived in one index.
Lessons: (41) a count the doc states that no reader prints is a hand
derivation the gate cannot regenerate — put it in the reader before
writing it, which also settles its index; (42) an explanation offered
for a count ("bath alone") is a per-world claim — check it per world,
not against the count it explains; (43) a guard's coverage sentence
("on all N worlds") is a claim about the loop, read from the loop.

## 2026-10-30 — Needy set RESULTS §11 step 3, the second scripted block addendum, Experiments thread

One round PASS (97 arithmetic, 4 sourced thresholds, 5
characterisations, 6 provenance, 0 undecidable). The subagent also
flagged, out of scope, a sentence in the next section gone stale by
the addendum ("on all 200 worlds" after the pool grew to 250); fixed
before the commit. Lesson (44): an addendum that grows a dataset
re-dates every coverage sentence in the sections it does not touch —
grep the doc for the old count before gating.

## 2026-10-31 — Needy set RESULTS §11 step 3, amendment 1 (the onset edge, its checks, the re-scout), Experiments thread

Two rounds. Round 1 FAIL: a line naming F-053 said a covered seat at a
998-tick streak "would have aborted its world under S1" while S1 fires
at or over 1,000 (the subagent read `abort_due` and n1); and the
declaration's copy of the model's expectations said "about 0.06" where
the table has 0.000 + 0.033. Two run stamps carried the session's
minute, not the log's. Round 2 PASS (about 215 arithmetic, 6 sourced
thresholds, 10 characterisations with 1 WEAK "matched" reworded, about
14 provenance, 5 undecidable); fresh reads byte-identical to the
recorded ones. Lessons: (45) a sentence that reasons from a threshold
("two ticks under the line, so it would have…") is a claim about the
comparison operator — read the guard, not the number; (46) a
declaration amendment's expectation bullet is a COPY of a table and is
checked as one, "about" or not; (47) run stamps come from the log's
first and last lines, never from the session's clock.

## 2026-10-31 — Needy set RESULTS §11 step 4 (the covered scout and S2), Experiments thread

Two rounds. Round 1 FAIL on four prose points while all 225 table
cells held: a "median of the other nine" that was the median of all
ten; "the widest spread" said of a read that was not the widest; a
quoted phrase attributed to the declaration's §10 when it was this
file's own earlier section; and F-043 cited for a world outside its
stated scope (four networks plus a scripted seat, not a five-network
roster). Round 2 PASS (264 arithmetic, 5 sourced thresholds, 10
characterisations with 1 WEAK reworded, 14 provenance, 6 undecidable);
fresh reads byte-identical. The subagent also caught a wording defect
in the ruled declaration itself (§7 S2 says "needy minus teacher" and
then "a drop") and that the reader had uncommitted edits the recorded
JSON depended on. Lessons: (48) a summary statistic "without X" is
recomputed on the set without X, every time, not read off the full
set's printout; (49) "widest", "largest", "only" are claims over a
named set — name the set in the sentence; (50) a phrase quoted from
"the declaration" is grepped in the declaration before the sentence
is written; the author's own earlier prose is the usual source; (51)
an F-number carries its finding's scope — cite it only where that
scope holds, else describe the mechanism without the number.

## 2026-10-31 — Needy set RESULTS §11 step 5 (the set ran; the run record), Experiments thread

Two rounds. Round 1 FAIL on one characterisation tied to an owner
ruling while all 24 table cells held: the run-record header said the
record "is read on nothing the reads of steps 6 and 7 are declared
on", but §5 declares R8 on the same covered happiness, distress and
streak quantities, and the record pooled the confirming half before her
pick (call 6: "the confirming seeds stay unread until then"). Rewritten
as a stated deviation that goes to her. Also WEAK: 87.49 labelled "the
S2 scale" beside unpaired gaps of 1.04 and 1.06; rounding: the driver's
2,030 s counter against the stamps' 2,031 s. Round 2 PASS (37
arithmetic, 5 sourced thresholds, 14 characterisations with 2 WEAK
reworded, 12 provenance, 1 undecidable); fresh read byte-identical; the
subagent read the collector to confirm S1 reads every covered streak
live. Lessons: (52) "reads nothing X is declared on" is a claim about
the declaration's text — grep every R-read's definition before writing
it, and name the halves a record pools; (53) a welfare record that
touches the confirming half is a deviation from a ruled call, stated
as one, not a footnote; (54) a baseline figure named beside unpaired
means must not carry a paired read's label; (55) a run's duration is
the stamps' difference, and a counter the driver prints is reported
as the driver's.

## 2026-11-01 — Needy set RESULTS §11 step 6 (R4, the ladder, on the tuning half), Experiments thread

Four rounds; the tables were exact in every round. Round 1 FAIL on
four bullets that generalised past the tables ("higher at every cell"
held in 12 of 20; "N-H3 and N-H4 do not" held for N-H4 alone), three
prose numbers ("shorter than 10 ticks" against lengths of exactly 10;
"a tenth" from the onset law's weight where the half showed 21 of 115;
a range whose lower end was the excepted stratum's own gap) and one
provenance miss (the read's SHA omitted an uncommitted serialisation
edit). Round 2 FAIL on the reader: the subagent recomputed anticipation
from §4's wording ("an alarm run that starts inside") and found the
reader counting any alarm tick in the window, and the "runs at offset B
left out" column dropping whole observer-episodes; the reader was
fixed, its guard re-redded, the read re-run and the change recorded.
Round 3 FAIL on three mechanism sentences the records contradicted
(which tick a run starts at; whether it spans the onset), no number
moving. Round 4 PASS conditional on the gate record being appended in
the same commit; the subagent recomputed P(grave) for all 180 worlds
and re-ran the pre-fix reader from a scratch copy to confirm what
moved. Lessons: (56) a reader built from a declaration's prose is
gated against that prose by a recompute, not by its own tests — the
owning thread's guard (n16) recomputed the owning thread's reading;
(57) a mechanism sentence ("the run starts at tick 1", "spans the
onset") is a claim about the records and is checked on them before it
is written, as a number would be; (58) a generalisation over a table
("every cell", "every stratum") is counted against the whole table
before it is written, with the exceptions named; (59) a per-seed
figure quoted as a seed mean says when one seed carries it; (60) a
section that points at its own gate record must carry one in the
commit that lands it; (61) `mutate.sh`'s test command must be the bare
test, never a pipe — a trailing `grep` makes every cycle VACUOUS.

## 2026-11-01 — Needy set RESULTS §11 step 7 (R1–R3, R5–R8, the four predictions) + the F-071 copy check, Experiments thread

Three rounds; the reader reproduced exactly in every round (about 560
numbers, md byte-identical). Round 1 FAIL on four characterisations the
records contradicted (a curve called "flatter" that rose where the
comparator fell; "sleep anticipated most" where another need led in one
stratum; an eligible-episode count quoted as the in-sight count; "the
alarm follows the crossing in most episodes" where no stratum reached
half), two arithmetic misses (a cell-size floor of 8 against a true 4;
pair extremes off in the third decimal because the reader averaged
per-seat means rounded to 2 dp instead of reusing the S2 read's own
quantity), the guard table's observed column still "(pending)" after
the reds had run, a §6 companion read ("the mask-anchored version is
printed beside it") not printed, and a FINDINGS entry carrying scope
facts (board size, radius, F-043, start values, the strata edges, the
cat-tick total) that the section never stated. Fixed with four reader
additions, the table filled, a scope paragraph and rewording. Round 2
FAIL on two one-liners (a bin clause reversed; a cat-tick total
attributed to one step where 80,000 of it was another's). Round 3 PASS
with 3 WEAK reworded; the subagent also caught a docstring naming a
gate the code never called. Lessons: (62) a FINDINGS entry copies from
the section, so every scope fact the entry needs is written into the
section first, in a paragraph of its own; (63) a §-numbered read that
says "printed beside it" is a column the reader must emit, checked
against the declaration before the reader is declared; (64) the guard
table's observed column is filled in the same edit that records the
red, never left for the write-up; (65) a comparative sentence
("flatter", "most", "both", "follows in most") is a claim about a
specific set of cells — count them before writing it; (66) a reader
that re-derives a quantity another gated read already defines reuses
that read's function, so the two cannot drift by rounding; (67) a
docstring's claim about the code ("through `refuse_unless`") is a
provenance claim the gate checks against the code.

## 2026-11-01 — Probe-rise read RESULTS.md (whole file) + the F-071 addendum, deviations 15 and the timeline lines (copy checks), Experiments thread

Four rounds; the reader reproduced exactly in every round (459 table
cells, md byte-identical but for the run time). Round 1 FAIL on a
family range taken from the cells remembered rather than the family
(0.149 for 0.087), on "the only rise cell" where five cells of a
sibling family also sat inside the budget (copied into all three
companions), on "a tenth" true of one family only on the F-071 line,
and on a re-rounded range in a companion. Round 2 FAIL on "crossings
fall mostly before tick 199" where the window TICKS do and 16 of 35
crossings do, on "the alarm on at the crossing" written for an
anticipation figure, and on the F-071 sentence missing its family
word and the middle-ground cells. Round 3 FAIL on "before the
crossing" without "past the first alarmable tick" on the F-071 line.
Round 4 PASS; one WEAK (tables called copies when they add derived
columns) reworded after, and six unescaped `|` in cell names fixed
after. Lessons: (68) a family word in a superlative ("the only rise
cell") is a set-membership claim — name the family every time, and
check the sibling families before writing "only"; (69) "the alarm on
before the crossing", "a run starting before the crossing" and "past
the first alarmable tick" are three quantities — write the one the
column measures, with its qualifier, every time it appears, F-lines
included; (70) a range over a family is computed over the whole
family from the JSON, never from the rows in view; (71) "mostly" names
a set — ticks or episodes — and the sentence must say which; (72) a
companion's status word ("gated") is a claim the gate reads: leave it
out until the stamp exists; (73) a rule-5 prediction that names which
world fails first needs that world's own figures (whether any
observer detects at the cell), not the stratum mean; (74) a cell name
containing `|` breaks a Markdown table silently — escape at write
time, in the reader's md too (left raw in this arc's `reads/rise.md`,
noted in the RESULTS header).

## 2026-11-02 — Mini-friend Phase 1e RESULTS.md (whole doc) + F-072 + deviations 16 + timeline + DECLARATION §13 amendment 1

Three rounds; the reader reproduced exactly in every round (about 370
table cells, six JSONs leaf-equal but for `seconds`, all six md files
byte-identical; the ten raw-dir hashes recomputed). Round 1 FAIL on
"0.0 ticks in every stratum" (T-H0's latency is the burn-in, 2.0), on
"on lived worlds that excess is absent" where the doc's own R-C table
has L / W / G at 1.60×, on "the control silent" (0.013 at H = 100) and
"under 0.013" (0.0133), on a clock range "−9.4 from 100 on" (−9.66 at
1,000), and on "the per-world figures are in the JSON" (they are in
the collection log, on a different stream, 73.17 vs the read's 73.19).
Round 2 FAIL on "no other cell was read on the confirming half" after
the registered point had been (two cells), on an unscoped "no
first-tick transient above 0.05" (true on the tuning half, false on
the lived worlds), on F-072 copying coarser digits than RESULTS
printed (−9.38 for −9.35; stratum bounds absent from RESULTS), and on
an F-071 quote paraphrased inside quote marks. Round 3 PASS; two WEAK
reworded after. The gate also named a confound the design does not
separate (more data vs late-grave coverage), now in Limitations and
F-072's caveats. Lessons: (75) a status word — "absent", "silent",
"no other" — is checked against every group and every cell the doc's
own tables hold, not the group the sentence has in mind; (76) "every
stratum" includes the reset stratum, whose latency is the burn-in by
construction — name the strata the figure covers; (77) a property
measured on one set ("no first-tick transient") is stated for that
set; the doc's other tables are the first place it fails; (78) a
companion copies the doc's printed digits, never a re-rounding of
them, and every definition it uses (stratum bounds) must be printed in
the doc it cites; (79) a quotation of a prior finding is a substring
of that finding's heading or it is not in quote marks; (80) the
pointer "in the JSON" is a provenance claim: open the JSON before
writing it, and name the stream when two readers print the same
quantity differently; (81) when the gate names a confound the design
does not separate, it goes into Limitations and the F-entry's caveats
before the stamp, not into a reply.

## 2026-11-03 — Mini-friend Phase 1e diagnostics RESULTS.md (whole doc) + F-073 + deviations 17 + timeline

Four rounds; the reader reproduced exactly in every round (six reads,
about 573k JSON leaves equal but for `seconds`, all md byte-identical;
no new raws, hash not applicable). Round 1 FAIL on a WEAK in Decision
rules ("even more approach-shaped" for an approach-OR-GRAVE share whose
surplus was grave-after), on six D5 cells printed at 5 decimals from a
reader that stores 4 (0.00530 for 0.00527), and on nine companion
digits coarser than the doc's (51 for 51.3, 0.62 for 0.6232). Round 2
FAIL on an unscored expectation judged at one point ("about equal" at
the ladders' crossing) that reversed over 8 of 11 matched comparisons,
on a companion "11.6" the doc had reworded to "11–12", and on an F-068
attribution paraphrased ("the lived evaluation worlds hold none"
against "the lived worlds hold none at all, which is evidence of
rarity, not absence"). Round 3 FAIL on F-073's "four accountings"
after round 2's fix had recounted RESULTS to "three". Round 4: RESULTS
clean; one companion count word ("a tenth" for 0.090) replaced by the
digit after the round and checked by grep; stamped PASS round 4.
Lessons: (82) a round's fix that changes a COUNT or STATUS word in the
doc is swept through every companion by grep before the next round —
the companion copied the declaration's count, and the doc moved; (83)
a count word in a companion ("a tenth", "51-tick") is a copy item like
a digit: write the doc's digit; (84) "at equal X" comparisons are read
against the other ladder interpolated at matched X over its whole
range, both heads, not at the one point where the curves cross; (85) a
doc prints a summary at the precision the reader STORES (4 decimals
here), never one digit more; (86) an attribution in parentheses is held
to the substring rule like a quotation — quote it or drop the claim's
specifics.

## 2026-11-03 — Mini-friend act predictor Phase 1 RESULTS.md (whole doc) + F-074 + deviations 18 + timeline

Two rounds; the reader reproduced exactly in both (three reads, about
28,000 JSON leaves equal but for `seconds`, the md files byte-identical,
the 720 + 192 cell counts equal, the twelve heads' sha256 equal to their
done.json; no new collected raws, hash not applicable). Round 1 FAIL on
one CONTRADICTED sentence: "the tuning half's B10 figures hold within
0.002 everywhere except the silent cells" — true of top-1 and macro
recall (at most 0.0013), false of log-loss (heard 1.443 → 1.446,
0.0034); and one WEAK: "almost always heard (47.4%)" printed heard's
share of all samples for a claim about out-of-sight samples (0.993).
Round 2 PASS with notes; three scope words added after the pass and
recorded on the stamp. Lessons: (87) a "within X everywhere" claim
covers every metric the section prints, not the one the writer had in
mind — name the metrics, or print the largest move per metric; (88) a
share in brackets carries the claim's own denominator ("almost always
heard" needs heard / out-of-sight, not heard / all); (89) a ranking word
over classes ("largest on eat, chase and idle") names its measure — the
per-class recall gap and the share of the top-1 gap rank the same
classes differently.

## 2026-11-04 — Act-head calibration RESULTS.md (whole doc) + F-075 + deviations 19 + timeline + MINIFRIEND-RECIPE §6/§7 bullets, Experiments thread

Seven rounds, fresh subagent each; PASS on round 7. Every number
reproduced in every round (three reads re-run from the Read fence,
leaf-equal JSON, byte-identical md); all six FAILs were wording,
provenance or rule-application. Reader change mid-gate: `read_score`
applied the tempering rule per arm where the declaration says "a head";
corrected to per head, recorded in RESULTS, the reading put to the owner
because it was chosen after the read.

Lessons:

90. **Check units before "too coarse / too fine".** "A 0.01 temperature
    step is too coarse to remove a 0.015 probability gap" compared a
    step on one scale with a gap on another; one step actually moves
    mean top-prob by 0.002–0.004. Derive the step's effect from the data
    before claiming resolution limits.
91. **A decision rule's rationale is a claim.** The rule "B20 not
    registered" was applied correctly; its declared rationale ("the
    log-loss gain is what a temperature supplies for free") was
    contradicted by the same read (a temperature recovers 0.0003 of a
    0.047 gap). Apply the rule as written, say the rationale failed,
    send the consequence to the owner — never restate the rationale as
    the finding.
92. **Apply per-unit rules at the declared unit.** "A head" meant one
    trained seed everywhere else in the declaration; the reader quietly
    used the arm's seed mean. When the unit is only read into the text
    after the numbers exist, print both readings and mark the choice as
    post-read, for the owner's word.
93. **"Every X" must cover the excluded X.** "Fitted temperatures
    0.97–1.03 in every regime" was false for the regime the fit excluded
    (silent, 0.79–0.97). Name the exclusion in the same sentence.
94. **"Ran on that commit" is a provenance claim per read.** A score
    read re-run on a corrected working-tree reader is not on the commit;
    say which read ran where, and cite the file that holds the seconds.
95. **Width, parameters and "tripling".** B30 has 3.03× the parameters
    at 2.08× the width; "tripling its width" is false. Name the quantity
    the multiplier applies to.
96. **A pending owner word is never written as settled.** Every place a
    frozen value appears carries the same caveat (whose reading, chosen
    when, her word confirms or overrides, which value is at stake); the
    gate found the caveat incomplete in three places across two rounds,
    including a missing "only". Write the caveat once, then copy it
    verbatim into every companion.

## 2026-11-05 — Act-head parameter ladder RESULTS.md (whole doc) + deviations 20 + timeline, Experiments thread

Five rounds, fresh subagent each; PASS on round 5. Every number
reproduced in every round (four reads re-run from the Read fence,
leaf-equal JSON, byte-identical md, fifteen heads' sha256 equal); every
FAIL was wording or companion copy. Rounds 3 and 4 passed RESULTS.md
itself and failed only on the companions. No reader changed.

Lessons:

97. **Name the axis a superlative runs on.** "The weak end on every
    axis" was false because the smallest head had the LOWEST ECE; "on
    every accuracy axis" was true. A head can be worst at predicting and
    best at knowing it.
98. **A qualifier that scopes a universal travels with every copy.**
    "No cell over the trigger" needs "registered"; "every arm is
    honest" needs "in its registered cells"; a companion that drops the
    qualifier fails on its own. Four of the nine catches this run were
    the same qualifier dropped in a different place.
99. **"Fitted" and "applied" are different verbs.** Fifteen temperatures
    were fitted and reported; none was adopted. "No temperature is
    fitted" contradicted the doc's own fit table; "fitted for adoption"
    is what the ruling means.
100. **Extending a finding's reading past its declared span is a new
    claim.** F-075's "size does not move the ranking" was declared for
    B30 − B10 (bar 0.02); across B5 → B30 the heard span is 0.022. Say
    the span, say the bar's origin, say the excess against the seed SD.
101. **A companion's series carries the surface, the subject and the
    horizon.** "log-loss 1.149 / … / 1.042" without "tuning half,
    covered friends, y0" is ambiguous when RESULTS also prints the
    lived-world and y10 series for the same arms; "gain per 1,000
    parameters" without "log-loss" is ambiguous beside a top-1 series.
102. **Round the derived figure from the unrounded means, and say so.**
    Gaps computed from 3-dp table cells came out one unit off in three
    places; "from the unrounded means" on the sentence settles which
    arithmetic the gate should do.

## 2026-11-05 — ladder RESULTS addendum: B15's confirming-half read (Experiments)

One round, PASS. Fresh read leaf-equal; 52 reader-backed cells with 0
ROUNDING; 21 derived figures SUPPORTED (tuning-half bounds re-derived from
unrounded means both ways); one WEAK outside the fail zones, reworded
after the pass. The subagent could not write its report file under the
scratchpad (harness block) and returned the report as its message; the
owning thread copied nothing from it, the stamp is the thread's.

Lessons:

103. **A "reads the same" sentence names its comparator and its cell
    scope.** "The arm-N group reads the same within 0.002" was true
    against the arm-N tuning cells with the silent ones excluded and
    false against the all-arm group at y10 heard (0.0024); the earlier
    sentence's "but the silent ones" does not carry into the next.
104. **A guard suite that retrains a smoke head moves the raw-dir hash.**
    Running the act arc's `test_act.py` rewrote two smoke directories
    and the store hash changed; say so in the provenance line and have
    the gate confirm the real heads' sha256 against their done.json
    instead of expecting the old hash.

## 2026-11-06 UTC (2026-11-05 local) — Phase 2 entry gate RESULTS (Experiments)

Three rounds, PASS at round 3; every number equal in all three (about
267 arithmetic claims, 162 table cells by script, 0 mismatch, 0
ROUNDING; counts, md diffs, head sha256s and both raw-dir hashes all
equal). Round 1 FAIL on three characterisations: the title's UTC date
(the run crossed midnight UTC), "rested, ate or idled" as F's rosier
grave cases when the rows where she ate are pessimistic, and "353 was
typical" when 353 sits at the 89th percentile of worlds. Round 2 FAIL on
a claim the round-1 fix introduced: the re-step probe called "one tick
of one world" when its saved outputs show two worlds, and the
substitution pair cited in the reverse direction from the probe's.
Round 3 re-checked the one rewritten bullet only, with the round-1 fresh
JSON kept on disk (no re-run of the Read fence; the reads had not
changed). The subagent's reports came back as messages; the stamp is
the thread's.

Lessons:

105. **The UTC date comes off the run log, not the calendar.** A
    late-evening local run lands on the next UTC day; the title names
    both or the gate reads the log and fails it.
106. **A sentence rewritten for the gate is a new claim.** The round-1
    fix added "one tick of one world" from memory; the probe outputs in
    the scratchpad said two. Re-derive what the fix asserts before
    re-submitting, not only what it replaced.
107. **A substitution pair has a direction.** "Rest predicted where she
    moved" and "move predicted where she rested" are different rows
    with different numbers (0.27 of 15 vs 0.61 of 18); name the
    predicted class and the applied class every time.
108. **"Typical" is a distributional claim.** Give the percentile or the
    median, or drop the word; one world's count against a heavy tail
    is not typical at any count.
109. **An example list of cases is checked per item.** "Rested, ate or
    idled" fails on "ate" alone (2 rows, pessimistic) even though the
    sentence's pooled figure is right; list the cases the rows support
    and say the list is partial.

## 2026-11-09 — Phase 2 RESULTS (Experiments; the whole document, one section set)

Eight rounds, PASS at round 8. Every reader-backed number matched from
round 1: each reader regenerated fresh in the native checkout (r1 eight
times; r2 episodes for all 26 recorded legs; r4 / r5 on one declared
leg, p2u-act15-s1-20, 19.5 / 24.7 min, the other 20 legs each counted
UNDECIDABLE-by-regeneration under the document's own rule; canary
needs-leg + score; r6; both diag reads) and byte-identical to the
recorded `reads/`. Rounds 1–7 FAILED on 24 hand-written sentences in
all: round 1 ten CONTRADICTED (a mislabelled R-4 column, an unplaced-p90
explanation, "not read" for a column the rows carried, "never
recovering" when every run recovered for a few probes, ECE and R-5
ranges quoted from one regime or one run short, a roster gap called
inside an edge it exceeds, "beat its trunk by the most" with a one-seed
arm above it) and six provenance (u3900 / u4880 written where the last
training update was u3906 / u4882); round 2 three (the slip's own
explanation wrong — those were ten-update log lines, not probes; "five of
seven" where the set was eight; "the one column read" after the fill had
added two); round 3 one count ("four of six" → five); round 4 one date
(R-6 recorded 2026-11-07 local, written 11-06); round 5 one false
"first recorded" (the trunk arc had printed the s6 / s7 hashes
2026-10-20); round 6 one arithmetic ("~60M" not spent = one seed, two
seeds = 80–120M) and one count (nohead "seven" legs → nine); round 7 one
count (attempts before "four" guards → three). Each FAIL also surfaced
WEAK items, all fixed before the next round. The subagents' reports
came back as messages; the stamp is the thread's.

Lessons:

110. **Fill from the reader's own md, verbatim, and prose only what a
    reader printed.** Every one of the 24 defects was a sentence the
    thread composed; none was a number a reader wrote. A hand-written
    range or count is a claim with no reader behind it and needs its own
    recompute before it goes in.
111. **Every count word is a check item.** "Five of seven", "four of
    six", "seven legs", "four of them": each was wrong by one because
    the set was enumerated from memory. Count the set in the data, in
    the same breath as writing the word.
112. **A correction is a new claim (lesson 106 again, twice over).** The
    round-1 fix explained the u3900 slip wrongly; the round-2 fix of
    that was right. The round-1 R-3 fill made the round-1 "one column
    read" sentence stale two paragraphs later. Re-read every sentence
    that cites the thing you changed.
113. **"First recorded" and "no earlier value" are provenance claims
    against the whole repo.** The s6 / s7 hashes had been printed three
    weeks earlier in another arc's RESULTS; grep the repo for the value
    before writing that nothing printed it.
114. **"Not spent" is multiplied like "spent".** One seed's exposure was
    written for two seeds because the figure was copied from the entry
    rather than recomputed from seeds × seats × ticks.
115. **A gate that reuses earlier rounds' fresh outputs stays a gate.**
    Rounds 2–8 re-ran only the cheap readers and re-compared the long
    replays' round-1 outputs against the record each time (`cmp`), so
    each round still regenerated the cheap half and verified the
    expensive half had not drifted; the 14-hour full replay was declared
    in the document and run once.

## 2026-11-11 — Phase 2 RESULTS §R-5 addendum, deviations entry 30 (Experiments)

Four rounds, PASS at round 4; fresh subagent each round, native
checkout, Read fence only. Same-commit copy checks: entry 30's `Status:
CLOSED` paragraph and the timeline paragraph. Every reader-backed number
matched from round 1: round 1 regenerated two of the 21 legs fresh
(p2r-act15 20 B, p2u-nohead-s2 40 A; byte-identical to `reads/r5cf/`)
and the table; rounds 2–4 regenerated the table only (byte-identical
each time) and copy-checked the 21 leg files, each round re-deriving
every prose range, median, count and leg list with its own script from
the leg JSONs.

- Round 1: PASS, three WEAK characterisations, all hand-written: "the
  gap shrinks" (the heard gap does not on two 100×100 legs); a by-size
  range placed after "the other 17 legs" that covered all 21; "mostly
  composition" (true for seen, about half for heard). The subagent also
  noticed the addendum's divergence column is a different field from the
  frozen table's (one leg prints 0.181 against 0.180) and that a
  timeline sentence had no backing in the addendum. All rewritten on
  ratios added to the reader's summary; the changed text was re-gated.
- Round 2: FAIL, one provenance CONTRADICTED: "the one leg then read" —
  the cited commit held two legs (one per mode). The slip was copied
  from entry 30's own grounds; the closure carries a dated CORRECTION.
- Round 3: FAIL, one provenance miss: a red dated by its commit day
  (2026-11-10) where its log ran 2026-11-09 and the sibling red in the
  same sentence was dated by run day. Two WEAK: "over the same range"
  for two ranges 0.001 / 0.004 apart; "refuses a partial or misnamed leg
  file (red …)" where only the partial half had a red — the misnamed
  half was redded through mutate.sh before round 4.
- Round 4: PASS; 263 arithmetic, 1 threshold, 6 characterisation (1
  WEAK, left as gated: "each from the table's summary lines" over two
  facts that also carry a non-summary sentence), 15 provenance, 21
  UNDECIDABLE-by-regeneration.

Lessons:

116. **A PASS with WEAK sentences that you then rewrite is not a gated
    text.** Round 1 passed; fixing its three WEAK sentences produced the
    two sentences that failed rounds 2 and 3. Re-gate after any edit,
    including edits the gate itself prompted (lesson 112 once more).
117. **Quoting a record does not verify it.** "The one leg read" was
    entry 30's wording, quoted faithfully and false: check a quoted
    count against the commit it describes, and correct the source with a
    dated note.
118. **One date convention per sentence.** A red has a run day and a
    commit day; say which, and use the same one for every red named
    beside it.
119. **An assert with two halves owes two reds.** `a and b` redded
    through `a` alone says nothing about `b`; the write-up's "partial or
    misnamed" claimed both.
120. **Point the fresh subagent at git history and file mtimes for
    provenance, not only at current text.** Rounds 2–3 found what round
    1 could not because the brief said so.

## 2026-11-15 — re-anchor scout RESULTS (Experiments; the whole document, one section)

`experiments/gen2-reanchor-scout-2026-11-14/RESULTS.md`, deviations
entry 38. Two rounds, fresh subagents, the Read fence only (three
readers and a grep of the training log; about 7 minutes a round).
Fresh JSON byte-identical to the recorded reads in both rounds.

- Round 1: **FAIL**. One CONTRADICTED arithmetic claim: the covered-cost
  total read 19.6M against the declared 20M because it left out the
  thirteen probes (0.39M), a line of the declaration's own cost table.
  Fixed in the document.
- Round 2: **PASS**. About 122 arithmetic, 6 threshold, 14
  characterisation (2 WEAK, outside Decision rules: "with one change" /
  "with nothing else reset" omit the arm's fresh episode-seed stripe),
  1 undecidable (scout verdicts), 17 provenance. The WEAK sentences
  were left as gated and named in the stamp, not rewritten (lesson
  116). Raw-dir hash v1:1dee3d0f5cdd5fa9.

Lessons:

121. **A cost total owes every line of the declared cost table.** The
    write-up summed what the session ran by hand (training, legs) and
    dropped what the trainer ran for it (probes). Rebuild the total
    from the declaration's table, line by line.
122. **A WEAK sentence can be disclosed instead of rewritten.** Naming
    it in the stamp keeps the gated text gated and costs no third
    round; rewrite only when the sentence would mislead a decision.

## 2026-11-15 — true-needs arm RESULTS (Experiments; the whole document, one section)

`experiments/minifriend-true-needs-arm-2026-11-14/RESULTS.md`,
deviations entry 37. One round, a fresh subagent, the Read fence only
(three readers, greps of the training log and leg logs, two one-line
dumps of leg rows; about 9 minutes). Fresh outputs identical to the
recorded reads.

- Round 1: **PASS**. About 135 arithmetic, 12 threshold, 27
  characterisation (1 WEAK, outside Decision rules: "the nine cells …
  hold her true five hidden needs, happiness, bath and grave flag"
  names eight values for nine cells), 0 undecidable, 24 provenance.
  The WEAK sentence was left as gated and named in the stamp (lesson
  122). Raw-dir hash v1:73ea859f9a835ed2.

Lessons:

123. **Give the gate a Read line for every row the document quotes
    from a raw file no reader prints.** The scout rows and the stopped
    world's row were two one-line dumps in the Read fence; without
    them those table cells would have been undecidable (the re-anchor
    run's one undecidable was exactly this).
124. **The gate can surface an instrument disagreement the document
    never cites.** Here: a replay's any-flag streak (984) against the
    harness row's streak (908) on a comparator world. Record it where
    the instruments live; it is not a verdict input.

## 2026-11-16 — scripted-rescue probe RESULTS (Experiments; the whole document, one section)

`experiments/scripted-rescue-probe-2026-11-14/RESULTS.md`, deviations
entries 39 and 40. Two rounds, fresh subagents, the Read fence only
(one reader, about 2 minutes; three one-line dumps of scout rows, run
headers and the placebo scout's aborted world). Fresh outputs
identical to the recorded reads in both rounds.

- Round 1: **FAIL**. Two provenance misses: the document put all four
  legs at one HEAD where the O leg's run log and raw headers name a
  later commit (reader-only diff), and it counted twelve mutants for
  guards s1–s6 where the record holds eleven and a re-run of another
  arc's guard. It also reported as WEAK "the cat that aborted was
  never a rescuer in that world: the abort is not attributed to the
  overlay": the cat was the placebo's target in 8 of 10 missions,
  seven back to back through its whole streak. The session checked
  that against the raw row and the baseline's same world, corrected
  deviations entry 40, and rewrote the section.
- Round 2: **PASS**. About 151 arithmetic, 9 threshold, 16
  characterisation (1 WEAK, outside Decision rules: "Team happiness
  cannot see this mechanism" rests on an unmeasured gap), 1
  undecidable, 20 provenance. The WEAK sentence was left as gated and
  named in the stamp (lesson 122). Raw-dir hash v1:30f8458327ec7069.

Lessons:

125. **A true clause can carry a conclusion it does not support.**
    "Never a rescuer" was correct and came from the record; "so not
    attributed" needed the other role, the target, which nobody had
    read. When a sentence clears a mechanism, check every role the
    mechanism gives a cat, off the raw row.
126. **A correction taken from a reviewer gets the raw check one's
    own claim would.** The session had verified the reviewer's fact
    and adopted its inference; the gate's WEAK was the first read of
    the row itself.
127. **Each leg's HEAD comes from its own header.** One "LEGS RUN at
    HEAD" line for a batch is wrong the moment a commit lands between
    two legs; quote per leg, from the run log or the raw header.

## 2026-11-16 — want-mask screen RESULTS (Experiments; the whole document, one section)

`experiments/want-mask-screen-2026-11-16/RESULTS.md`, deviations entry
42. One round, a fresh subagent, the Read fence only (two reader
commands and a grep of the run logs; about 6 minutes). Fresh outputs
identical to the recorded reads.

- Round 1: **PASS**. About 86 arithmetic, 10 threshold, 17
  characterisation (2 WEAK, outside Decision rules: "does not move"
  and "are not substitutes" read a 1.6% relative rise between two
  legs as flat, with no noise band), 0 undecidable, 14 provenance.
  The WEAK sentences were left as gated and named in the stamp
  (lesson 122). Raw-dir hash v1:07b15bb45990372c.

Lessons:

128. **A "flat" needs its noise band declared with the read.** R-2
    compared one share on two legs; the declaration gave the sign
    test (higher, under a factor of two) and no band for "the same".
    The next read of this shape declares what difference counts as
    none.

## 2026-11-16 — re-anchor arm, seeds 2 and 4 RESULTS (Experiments; the whole document, one section)

`experiments/gen2-reanchor-scout-2026-11-14/RESULTS-seeds.md`,
deviations entry 41: a new file beside the scout's gated `RESULTS.md`,
which was not edited. One round, a fresh subagent, the Read fence only
(the seeds read, a tail dump, R-C and R-D per seed, greps of the
training and leg logs; about 12 minutes). Fresh outputs identical to
the recorded reads.

- Round 1: **PASS**. About 185 arithmetic, 12 threshold, 16
  characterisation (none WEAK), 1 undecidable (a regression check of
  the seed-1 reader, outside the fence), about 30 provenance. Raw-dir
  hash v1:dbc32b1cbdd036a6.

Lessons:

129. **A replication goes in its own file.** Extending a gated
    document un-gates it; a sibling file with its own Read fence and
    its own raw directory keeps both stamps true.
130. **Declare a cell for every way a leg can end.** The extension
    priced a training stop and a scout abort and gave a finished leg
    with aborted worlds only a pairing rule, so the declared word and
    the tail disagreed. The write-up reports both and folds neither;
    the next declaration of this shape gives the tail its own word.


## 2026-11-28 — re-anchor arm, seed 4 extended two bins RESULTS (Experiments; the whole document, one section)

`experiments/gen2-reanchor-scout-2026-11-14/RESULTS-ext.md`,
deviations entry 43: a third file beside the gated `RESULTS.md` and
`RESULTS-seeds.md`, neither edited, with its own raw directory
(`results-raw-ext`). One round, a fresh subagent, the Read fence only
(the extension's read, R-C with three more rows, greps of the training
and leg logs; under a minute). Fresh outputs byte-identical to the
recorded reads.

- Round 1: **PASS**. About 80 arithmetic, 8 threshold, 9
  characterisation (1 WEAK, outside Decision rules: "by more than two
  points" is true of both means and of every world at 11M, and one
  world at 12M reads +1.826), 0 undecidable, about 35 provenance. The
  WEAK sentence was left as gated and named in the stamp (lesson 122);
  the session checked it on the raw rows before stamping. Raw-dir hash
  v1:105ae4c4e285c771.

Lessons:

131. **A sentence that joins "every world" to a size claims the size
    of every world.** The count (30 of 30) and the mean (+2.203) were
    both right; the sentence welded them. State the per-world count
    and the mean as two clauses.
132. **A full-state checkpoint cadence decides where a run can be
    extended.** The arm's end wrote the policy alone, five updates
    past the trainer's last full state, so the extension is a sibling
    from update 3,250. A driver that may be extended writes the full
    state at its declared end.
