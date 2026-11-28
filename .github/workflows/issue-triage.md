---
on:
  issues:
    types: [opened]
engine: gemini
permissions:
  contents: read
  issues: read
safe-outputs:
  add-labels:
  add-comment:
---

# Issue Triage Agent

A new issue was opened. Triage it.

1. Choose labels from this list only: bug, feature, question, documentation.
   Add "needs-info" if steps to reproduce or expected behavior are missing.
2. Post one friendly comment: thank the reporter, restate the issue in one
   sentence, and ask for missing details only if "needs-info" applies.
3. If it is a small, clear feature request, also add the label "ai-task".

Do not close issues. Do not promise timelines.
