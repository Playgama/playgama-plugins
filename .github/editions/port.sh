#!/usr/bin/env bash
set -euo pipefail

usage="usage, in a clean checkout of the edition's branch: bash <a checkout of main>/.github/editions/port.sh claude-directory|openai-directory"
[ $# -eq 1 ] || { echo "$usage" >&2; exit 2; }
edition=$1
here=$(cd "$(dirname "$0")" && pwd)
list="$here/$edition.files"
[ -f "$list" ] || { echo "no file list for $edition ($list)" >&2; exit 2; }
[ "$(git branch --show-current)" = "$edition" ] || { echo "check out $edition first" >&2; exit 2; }
[ -z "$(git status --porcelain)" ] || { echo "the working tree is not clean" >&2; exit 2; }

git fetch -q origin
if git merge-base --is-ancestor origin/main HEAD; then
  echo "$edition already has everything main has"
  exit 0
fi
base=$(git merge-base HEAD origin/main)
git merge --no-ff --no-commit origin/main >/dev/null 2>&1 || true

removed=0
while IFS= read -r path; do
  if ! grep -qxF -- "$path" "$list"; then
    git rm -q -f -- "$path"
    removed=$((removed + 1))
  fi
done < <(git ls-files | sort -u)

echo "merged origin/main into $edition (not committed); removed $removed file(s) the edition doesn't carry"
changed=$(git diff --name-only "$base" origin/main | grep -xF -f "$list" || true)
if [ -n "$changed" ]; then
  echo
  echo "main changed these files of the edition; port each change by hand, in the edition's own words:"
  printf '  %s\n' $changed
  echo "  (main's change to one: git diff $base origin/main -- <file>)"
fi
conflicts=$(git diff --name-only --diff-filter=U)
if [ -n "$conflicts" ]; then
  echo
  echo "conflicts to resolve:"
  printf '  %s\n' $conflicts
fi
echo
echo "then: python3 -I $here/check.py $edition .   bump the version, and commit"
