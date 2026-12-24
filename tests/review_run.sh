#!/usr/bin/env bash
# Does `review` find the planted faults? Runs tests/review-cases against one version of the plugin.
#
#   tests/review_run.sh <plugin folder> <result.json> [more options for `claude plugin eval`]
#
# Compare two versions by running it twice with the same options. The cases may not stand in the plugin itself,
# because it holds text only, so this puts plugin and cases together in a temporary folder.
set -euo pipefail
cases="$(cd "$(dirname "$0")" && pwd)/review-cases"
plugin="$(cd "$1" && pwd)"
result="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
shift 2
stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
cp -R "$plugin" "$stage/agentcraft"
mkdir "$stage/agentcraft/evals"
cp -R "$cases"/*/ "$stage/agentcraft/evals/"
for case in "$stage"/agentcraft/evals/*/; do
  cat > "$case/setup.sh" <<SETUP
set -euo pipefail
export GIT_AUTHOR_NAME=dev GIT_AUTHOR_EMAIL=dev@example.com GIT_COMMITTER_NAME=dev GIT_COMMITTER_EMAIL=dev@example.com
git init -q -b main
cp -R "${case%/}/base/." .
git add -A && git commit -qm "Current version"
git switch -q -c feature/change
cp -R "${case%/}/change/." .
git add -A && git commit -qm "The change"
SETUP
done
claude plugin eval "$stage/agentcraft" --ablation none --scaffold --trust-plugin --no-publish --threshold 0 \
  --allow-tools Bash --model claude-opus-5-6 --judge-model sonnet --json "$result" "$@"
