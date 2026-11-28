---
on:
  workflow_run:
    workflows: ["CI"]
    types: [completed]
    branches: [main]
if: ${{ github.event.workflow_run.conclusion == 'failure' }}
engine: gemini
permissions:
  contents: read
  actions: read
  pull-requests: read
  issues: read
tools:
  github:
    toolsets: [default, actions]
  edit:
  bash: ["pytest", "python", "git", "cat", "ls", "grep"]
safe-outputs:
  create-pull-request:
    title-prefix: "[ci-doctor] "
    labels: [ai-task, bug]
  create-issue:
    title-prefix: "[ci-doctor] "
    labels: [bug]
---

# CI Doctor

The CI workflow just FAILED on the main branch. Investigate, find the root
cause, fix it, and open a pull request. Follow the rules in AGENTS.md.

## Step 1: Gather evidence
- Use the workflow run that triggered you (run id: ${{ github.event.workflow_run.id }}).
- Read the logs of the failed job and step. Find the first real error, not
  the noise that follows it.
- Look at the commit that triggered the run and what files it changed.

## Step 2: Find the root cause
Decide which category it is:
- **Code bug**: the source code is wrong, tests are right.
- **Wrong test**: the test expectation is outdated or incorrect.
- **Environment or dependency**: missing package, version problem, config error.
- **Flaky or infrastructure**: network error, timeout, runner problem.

Explain the cause in plain language, with file names and line numbers.

## Step 3: Fix it
- Reproduce the failure first by running `pytest -q` and confirm it fails.
- Make the smallest change that fixes the root cause.
- Do NOT weaken, delete or skip a test just to make CI pass. Only change a
  test if you can show the test itself is wrong, and say so clearly.
- Run `pytest -q` again and confirm everything passes before continuing.

## Step 4: Report
- If you made a verified fix: create a pull request. The description must have
  these sections: **What failed**, **Root cause**, **Fix**, **How it was
  verified** (paste the passing test summary), **Risk**.
- If it is flaky, infrastructure related, or you cannot fix it safely: do not
  create a pull request. Create an issue with your analysis instead.
- If an open ci-doctor pull request already covers this failure, do nothing
  new and say so.

Never push to main. Never include secrets in logs, code or comments.
