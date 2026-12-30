#!/usr/bin/env bash
# archive-experiments.sh — one tar archive per experiments/<dir>, with a
# checksum manifest, for an off-machine copy of the lab's data.
#
#   experiments/tools/archive-experiments.sh <dest-dir> [name ...]
#
#   dest-dir  where the archives go; must be OUTSIDE the repo
#   name ...  experiment directory names to archive (default: every
#             directory under experiments/, plus `_toplevel` for the
#             loose files beside them)
#
# Reads experiments/, writes only under dest-dir. Symlinks are stored as
# links (several raw dirs are links into a sibling arc). Left out, because
# they rebuild: cargo `target` dirs (those holding CACHEDIR.TAG), `.venv`
# dirs (those holding pyvenv.cfg), `__pycache__`, `.DS_Store`. Every
# directory left out is listed in dest-dir/EXCLUDED.txt.
#
# Written beside the archives:
#   MANIFEST.sha256  one line per archive, in `shasum -c` format
#   MANIFEST.tsv     archive, member count, bytes, sha256
#   EXCLUDED.txt     the directories left out
#
# A rerun skips every archive already in the manifest, so an interrupted
# run resumes. Do not run it while a leg or a trainer is writing.
#
#   ARCHIVE_COMPRESS=gzip|zstd|none   default gzip (restores anywhere);
#                                     zstd is several times faster but
#                                     needs zstd wherever it is restored
#
# Check a copy (after an upload, a download):
#   cd <dir with the archives> && shasum -a 256 -c MANIFEST.sha256
# Restore one arc:
#   tar -xf <name>.tar.gz -C <repo root>
set -euo pipefail

[ $# -ge 1 ] || { sed -n '2,33p' "$0" >&2; exit 2; }
ROOT=${ARCHIVE_ROOT:-$(git -C "$(dirname "$0")" rev-parse --show-toplevel)}
ROOT=$(cd "$ROOT" && pwd -P)
[ -d "$ROOT/experiments" ] || { echo "archive: no experiments/ under $ROOT" >&2; exit 2; }

case "$1" in /*) dest=$1 ;; *) dest=$PWD/$1 ;; esac
shift
# Refuse a destination inside the repo BEFORE creating it: nothing this
# script writes may land in the tree it is copying.
probe=$dest
while [ ! -d "$probe" ]; do probe=$(dirname "$probe"); done
probe=$(cd "$probe" && pwd -P)
case "$probe/" in "$ROOT"/*) echo "archive: $dest is inside the repo ($ROOT); pick a destination outside it" >&2; exit 2 ;; esac
mkdir -p "$dest"
DEST=$(cd "$dest" && pwd -P)

case "${ARCHIVE_COMPRESS:-gzip}" in
  gzip) ext=.tar.gz;  zflag=(-z) ;;
  zstd) ext=.tar.zst; zflag=(--zstd) ;;
  none) ext=.tar;     zflag=() ;;
  *) echo "archive: ARCHIVE_COMPRESS must be gzip, zstd or none" >&2; exit 2 ;;
esac

cd "$ROOT"
if [ $# -gt 0 ]; then names=("$@"); else
  names=(_toplevel)
  for d in experiments/*/; do d=${d%/}; names+=("${d#experiments/}"); done
fi

# What rebuilds and is left out. A directory merely NAMED target or .venv
# is kept unless it carries the marker its builder writes.
PRUNE=( \( -type d -name target -exec test -e '{}/CACHEDIR.TAG' \; \)
     -o \( -type d -name .venv -exec test -e '{}/pyvenv.cfg' \; \)
     -o \( -type d -name __pycache__ \) )

touch "$DEST/MANIFEST.sha256" "$DEST/EXCLUDED.txt"
[ -s "$DEST/MANIFEST.tsv" ] || printf '# experiments at %s, archived %s\n# archive\tmembers\tbytes\tsha256\n' \
  "$(git -C "$ROOT" rev-parse --short=8 HEAD 2>/dev/null || echo unknown)" "$(date -u +%FT%TZ)" > "$DEST/MANIFEST.tsv"
list=$(mktemp "${TMPDIR:-/tmp}/archive-list.XXXXXX"); trap 'rm -f "$list"' EXIT

done_n=0 skip_n=0
for name in "${names[@]}"; do
  base=$name$ext out=$DEST/$name$ext
  if [ -f "$out" ] && grep -q "  $base\$" "$DEST/MANIFEST.sha256"; then
    echo "have  $base"; skip_n=$((skip_n + 1)); continue
  fi
  if [ "$name" = _toplevel ]; then
    find experiments -mindepth 1 -maxdepth 1 ! -type d ! -name .DS_Store -print0 > "$list"
  else
    [ -d "experiments/$name" ] || { echo "archive: experiments/$name is not a directory" >&2; exit 2; }
    find "experiments/$name" \( "${PRUNE[@]}" \) -prune -o -name .DS_Store -o -print0 > "$list"
    find "experiments/$name" \( "${PRUNE[@]}" \) -prune -print >> "$DEST/EXCLUDED.txt"
  fi
  want=$(tr -cd '\0' < "$list" | wc -c | tr -d ' ')
  echo "write $base ($want members)"
  tar -c ${zflag[@]+"${zflag[@]}"} -f "$out.partial" --no-recursion --null -T "$list"
  # Read the archive back whole: the member count proves it is readable
  # end to end and holds exactly the listed entries.
  got=$(tar -tf "$out.partial" | wc -l | tr -d ' ')
  [ "$got" = "$want" ] || { echo "archive: $base member count $got, expected $want; left as $base.partial" >&2; exit 1; }
  sha=$(shasum -a 256 "$out.partial" | cut -d' ' -f1)
  bytes=$(wc -c < "$out.partial" | tr -d ' ')
  mv "$out.partial" "$out"
  # A redone archive replaces its old lines.
  grep -v "  $base\$" "$DEST/MANIFEST.sha256" > "$list" || true; cat "$list" > "$DEST/MANIFEST.sha256"
  grep -v "^$base	" "$DEST/MANIFEST.tsv" > "$list" || true; cat "$list" > "$DEST/MANIFEST.tsv"
  printf '%s  %s\n' "$sha" "$base" >> "$DEST/MANIFEST.sha256"
  printf '%s\t%s\t%s\t%s\n' "$base" "$want" "$bytes" "$sha" >> "$DEST/MANIFEST.tsv"
  done_n=$((done_n + 1))
done
LC_ALL=C sort -u -o "$DEST/EXCLUDED.txt" "$DEST/EXCLUDED.txt"
echo "archived $done_n, already had $skip_n, in $DEST"
echo "check a copy with: cd <its dir> && shasum -a 256 -c MANIFEST.sha256"
