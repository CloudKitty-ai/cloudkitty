# Reimplementation review — decision record (2026-12-26)

The owner asked whether a clean reimplementation of CloudKitty would pay
for itself. The answer, ruled 2026-12-26 in the Product thread: no
rewrite. The engine gets a small set of surgical refactors under replay
parity (Product's lane); the experiments stack gets a shared library
layer extracted in place (Experiments' lane, with Product as the engine
counterpart); the architectural seams a reimplementation would have
bought are deferred to the Gen 3 wall, where the roadmap already prices
a schema move. This file records the findings and the ruling so the
question is not re-litigated.

The review answered a Professor-thread brief (reimplementation review
brief, 2026-12-26, in the Professor lane outside this repo). Everything
below was read at main `497658ee` on 2026-12-26. Verify any line count
or file claim against the tree before acting on it; this is a record,
not a live index.

## What the review found

**The engine is in better shape than its reputation.** Two of the
brief's complexity candidates describe work that already landed:

- Config hygiene shipped in spec 049. The retired 2.x keys, the
  `kitty.rs` snapshot-restore shims, and the section-absence defaults
  are gone (CHANGELOG, 3.0.0 entry). What remains is one deliberately
  inert key, `groom_cuddle_relief` (spec 054), kept so the frozen
  `evals/v2` and `evals/v3` configs still parse, plus the foreign-table
  loads (`[rl]`, `[plugins]`, `[watchdog]`, `[stuck_detector]`) that
  other crates parse out of the same file. `experiments/ROADMAP.md`
  still lists the cleanup as open; the roadmap is stale, not the code
  dirty.
- The two scripted behaviours no longer overlap. Spec 059 merged them
  into one parameterized teacher with presets; `NeedsDriven` and
  `Playful` survive as thin delegators pinned byte-equal to the old
  brains by `tests/goldens/preset-traces.json`.
- Observation schemas 4, 5 and 6 do not coexist in code. There is one
  v6 encoder (`observe.rs`), a read-only v5 column table for recorded
  data, and schema 4 only in comments; old artifacts are refused at
  load, not translated.
- The three large files are mostly tests. `world.rs` (5,483 lines) is
  about 2,150 lines of production code; `config/mod.rs` (5,130) about
  1,864; `action.rs` (3,785) about 1,091.

**The accidental complexity that is real, in `crates/`:**

- The apply-slot verdict pipeline (prune, validate, consent, needy,
  durations) is written three times: `world.rs` (the served path),
  `apply_slot_verdict` in `world.rs` (a test probe), and
  `cloudkitty-rl/src/mask.rs`. The mask copy omits consent and needy on
  purpose; that divergence is declared (ruling eb9e860b) and is the
  mask blindness recorded in `BACKLOG.md` P1.
- Refusal reasons are derived after the fact: `refusal_reason` re-runs
  validation instead of the gates returning a reason.
- `expand.rs` (960 lines, plus its bin and `tests/expansion.rs`, 1,268
  lines in all) is the spec 035 surface-expansion tool. It targets the
  schema-4 surface, two bumps old, and is very likely dead.

**The experiments stack is where a restructuring pays.** The coupling
is one-way and silent: older dated directories act as live libraries
for newer ones, reached by `sys.path` edits (309 tracked Python files
carry one).

- `attn-oracle-2026-08-15` is the policy library for 15+ later
  directories. There is one policy lineage (model v4 → v5 → v6);
  Gen 2's "new model" files are a critic only, and the Gen 2 and
  minifriend trainers import `EntityPolicyV6` from attn-oracle by path.
- `fog-gen1-cert/cert_harness_fog.py` (899 lines) is imported by 18
  directories, gen 1.5 screens and Gen 2 arcs alike.
- The PPO trainer chain is copy-and-edit across 13 `trainer/` dirs
  (the exp-001 → gen2 pair shares about 70% of its lines); core
  helpers (`gae`, `masked_dist`, `collect_fragment`) are redefined in
  six to nine directories.
- `minifriend-phase2-2026-11-06/p2_common.py` acts as a project-wide
  registry of artifact paths and SHA pins, imported by six directories.
- Three gitignored virtualenvs are shared across arcs
  (`exp-006-character-gen`, `minifriend-phase2-2026-11-06`,
  `exp-001-bc-mappo/trainer`).

An edit to any of these load-bearing directories can silently change a
later arc's results. That is the defect a library layer removes.

**The evidence base prices any dynamics change high.** Doctrine rule 9
means a dynamics-moving rewrite invalidates the 13 certified policies
in `policies/registry.toml`, the findings register, and the frozen
eval suites (whose configs are sha-pinned; the manifest says evolution
means a new `evals/v4/`). The registry identifies a policy by artifact
sha alone, with no engine commit, so invalidation would be silent. And
the replay-parity safety net is local: the 1,884 recorded
`acts-*.npz` files live under gitignored `results-raw/` dirs on one
machine. Replay parity is provable today, but only here.

## The ruling

Owner, 2026-12-26: Product owns the engine refactor; Experiments owns
the experiments-side improvements, working with Product. No rewrite
beside the old code, no reimplementation in place beyond the items
below.

**Engine refactor (Product), each its own spec per the spec-first
rule, equivalence standard: replay parity.** The acceptance suites
exist: `joint_action_parity.rs` (byte-for-byte over 5,000+ ticks, RNG
included), `determinism.rs`, the fog-continuity digests, the goldens,
and `binding_continuity.py` at any binding rebuild.

1. Unify the verdict pipeline: one ordered path returning a verdict
   with its reason, with a declared public-only mode for the mask. The
   mask's consent- and needy-blindness is a ruled contract (spec 049
   R2, ruling eb9e860b), not a bug to fix in passing; the BACKLOG P1
   mask-blindness entry is the place where changing it would be
   weighed.
2. Refusal reasons returned by the gates rather than re-derived by
   `refusal_reason`.
3. Confirm `expand.rs` dead, then delete it with its bin and tests
   (likely a housekeeping PR rather than a spec: deletion, not
   behaviour).

**Experiments library (Experiments).** Extract the shared layer in
place; dated directories keep their role as historical record and new
arcs import the library. Extraction candidates, ranked by duplication:
the PPO core, the v6 model/tokenizer stack, the cert harness, the leg
runner, and the provenance/SHA-pin helpers. The acceptance test per
extraction is the one `BINDING.md` already uses: the arc's committed
reads reproduce bit-identically through the new import path. Scope and
sequencing against the open Gen 2 queue are Experiments' to propose on
the owner's word.

**Deferred to the Gen 3 wall** (the roadmap's one cheap schema-move
moment): the versioned observation-schema module shared by engine,
trainers, masks and readers; the per-cat welfare decomposition in
`reward.rs` (the self-vs-other weight pilot and rescue accounting both
need it; the team-scalar module already exists); the goal/option
action layer (the scripted-rescue overlay is the prototype); and the
recorded-acts answer for external minds. These belong in the Gen 3
planning documents, not here.

## Open calls (the owner's)

- **Replay bundle.** Whether to commit a minimal replay kit — one acts
  file, config and binding pins per certified policy — so replay
  parity stops depending on one machine's gitignored raws. Small, and
  it is the acceptance-test kit for every future engine refactor.
- **ROADMAP consolidation.** `experiments/ROADMAP.md` predates the
  ruled plan; the Gen 3 / LLM-ladder / 1.0 items live in the four
  `roadmap-inputs-*` files. Whether it gets a consolidation pass, and
  in whose lane.
