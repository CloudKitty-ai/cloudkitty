#!/usr/bin/env bash
# Guards for archive-experiments.sh: archive a small tree, restore it, and
# compare. Run from anywhere: bash experiments/tools/test_archive_experiments.sh
set -u
SCRIPT=$(cd "$(dirname "$0")" && pwd -P)/archive-experiments.sh
T=$(mktemp -d "${TMPDIR:-/tmp}/archive-test.XXXXXX"); trap 'rm -rf "$T"' EXIT
pass=0 fail=0
ok()  { pass=$((pass + 1)); }
bad() { fail=$((fail + 1)); echo "FAIL $1"; }
check() { if eval "$2"; then ok; else bad "$1"; fi; }

# The tree: data, an empty dir, a name with a space, a link into a sibling
# arc, the three kinds of rebuildable dir, and a dir merely NAMED target.
E=$T/repo/experiments
mkdir -p "$E/arc-a/results-raw/sub" "$E/arc-a/empty" "$E/arc-a/target/debug" \
         "$E/arc-a/.venv/bin" "$E/arc-a/__pycache__" "$E/arc-b/target" "$E/arc-b/results-raw"
printf 'rows\n' > "$E/arc-a/results-raw/sub/legs.jsonl"
head -c 4096 /dev/urandom > "$E/arc-a/results-raw/w.npz"
printf 'x\n' > "$E/arc-a/name with space.txt"
printf 'Signature: 8a477f597d28d172789f06886806bc55\n' > "$E/arc-a/target/CACHEDIR.TAG"
printf 'obj\n' > "$E/arc-a/target/debug/big.o"
printf 'home = /x\n' > "$E/arc-a/.venv/pyvenv.cfg"
printf 'py\n' > "$E/arc-a/.venv/bin/python"
printf 'pyc\n' > "$E/arc-a/__pycache__/m.pyc"
printf 'the regression target\n' > "$E/arc-b/target/keep.txt"
printf 'P4\n' > "$E/arc-b/results-raw/P4.jsonl"
ln -s ../../arc-b/results-raw "$E/arc-a/results-raw/P"
printf 'top\n' > "$E/README.md"
printf 'junk\n' > "$E/arc-a/.DS_Store"

run() { ARCHIVE_ROOT=$T/repo ARCHIVE_COMPRESS=${COMPRESS:-gzip} bash "$SCRIPT" "$@"; }

# What a restore must equal: the tree minus what rebuilds.
cp -R "$T/repo" "$T/want"
rm -rf "$T/want/experiments/arc-a/target" "$T/want/experiments/arc-a/.venv" \
       "$T/want/experiments/arc-a/__pycache__" "$T/want/experiments/arc-a/.DS_Store"

D=$T/dest
run "$D" > "$T/run1.out" 2>&1; rc=$?
check "t1 the run exits 0 (got $rc: $(tail -1 "$T/run1.out"))" '[ $rc = 0 ]'

mkdir -p "$T/got"
for a in "$D"/*.tar.gz; do tar -xf "$a" -C "$T/got" 2>/dev/null; done
tree() { (cd "$1" && find experiments | sort); }
check "t2 the restored file list equals the tree minus what rebuilds" \
  '[ "$(tree "$T/got")" = "$(tree "$T/want")" ]'
check "t3 restored contents are identical" 'diff -r "$T/want/experiments" "$T/got/experiments" > /dev/null 2>&1'
check "t4 the sibling link is restored as a link, same target" \
  '[ -L "$T/got/experiments/arc-a/results-raw/P" ] && [ "$(readlink "$T/got/experiments/arc-a/results-raw/P")" = ../../arc-b/results-raw ]'
check "t5 every archive has a manifest line and the manifest verifies" \
  '[ "$(ls "$D"/*.tar.gz | wc -l | tr -d " ")" = "$(wc -l < "$D/MANIFEST.sha256" | tr -d " ")" ] && (cd "$D" && shasum -a 256 -c MANIFEST.sha256 > /dev/null 2>&1)'
check "t6 the manifest's member count for arc-a equals the restored entry count" \
  '[ "$(awk -F"\t" "\$1==\"arc-a.tar.gz\"{print \$2}" "$D/MANIFEST.tsv")" = "$(cd "$T/got" && find experiments/arc-a | wc -l | tr -d " ")" ]'
check "t7 EXCLUDED.txt names exactly the three rebuildable dirs" \
  '[ "$(cat "$D/EXCLUDED.txt")" = "$(printf "experiments/arc-a/.venv\nexperiments/arc-a/__pycache__\nexperiments/arc-a/target")" ]'

# A rerun keeps what the manifest already holds.
before=$(cat "$D/MANIFEST.sha256"); stamp=$(stat -f %m "$D/arc-a.tar.gz" 2>/dev/null || stat -c %Y "$D/arc-a.tar.gz")
sleep 1; run "$D" > "$T/run2.out" 2>&1
after=$(stat -f %m "$D/arc-a.tar.gz" 2>/dev/null || stat -c %Y "$D/arc-a.tar.gz")
check "t8 a rerun rewrites nothing" '[ "$before" = "$(cat "$D/MANIFEST.sha256")" ] && [ "$stamp" = "$after" ]'

# An archive the manifest does not vouch for is redone, not trusted.
grep -v '  arc-b.tar.gz$' "$D/MANIFEST.sha256" > "$T/m" && cat "$T/m" > "$D/MANIFEST.sha256"
printf 'truncated' > "$D/arc-b.tar.gz"
run "$D" > "$T/run3.out" 2>&1
check "t9 an archive missing from the manifest is rewritten and verifies" \
  '(cd "$D" && shasum -a 256 -c MANIFEST.sha256 > /dev/null 2>&1) && tar -tf "$D/arc-b.tar.gz" > /dev/null 2>&1 && [ "$(grep -c "arc-b.tar.gz" "$D/MANIFEST.sha256")" = 1 ]'

# Nothing is ever written inside the tree being copied.
run "$T/repo/experiments/backup" > "$T/run4.out" 2>&1; rc=$?
check "t10 a destination inside the repo is refused and not created (rc $rc)" \
  '[ $rc != 0 ] && [ ! -e "$T/repo/experiments/backup" ]'

echo "$pass passed, $fail failed"
[ "$fail" = 0 ]
