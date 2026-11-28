#!/usr/bin/env bash
# One-time setup: creates the GitHub repo, secrets, labels, and compiles the agent workflows.
# Prerequisites: git, GitHub CLI (gh) logged in via `gh auth login`.
# Usage: GEMINI_API_KEY=your_key ./setup.sh my-factory-demo
set -euo pipefail

REPO_NAME="${1:-factory-demo}"
: "${GEMINI_API_KEY:?Set GEMINI_API_KEY (free key from https://aistudio.google.com)}"

git init -b main
git add .
git commit -m "Initial commit: factory demo"

gh repo create "$REPO_NAME" --public --source=. --remote=origin --push

gh extension install github/gh-aw || gh extension upgrade gh-aw
gh aw secrets set GEMINI_API_KEY --value "$GEMINI_API_KEY"

for label in bug feature question documentation needs-info ai-task; do
  gh label create "$label" --force
done

gh aw compile
git add .github/workflows
git commit -m "Compile agentic workflows"
git push

echo "Done. Open an issue in the new repo to see the triage agent run."
