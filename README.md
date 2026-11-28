# factory-demo

A tiny repository that shows the "AI software factory" idea using
[GitHub Agentic Workflows](https://github.github.com/gh-aw/).

## What's inside

| Path | Purpose |
|---|---|
| `src/validator.py` | Sample code: Indian mobile number validation |
| `tests/` | pytest tests |
| `.github/workflows/ci.yml` | Deterministic CI: runs tests on every PR |
| `.github/workflows/pr-review.md` | Agent: reviews each pull request (Gemini) |
| `.github/workflows/issue-triage.md` | Agent: labels and answers new issues (Gemini) |
| `AGENTS.md` | Rules the agents must follow |
| `setup.sh` | Creates the GitHub repo, secret, labels; compiles workflows |

## The factory loop

1. A person opens an issue.
2. The triage agent labels it and replies. Small feature requests get `ai-task`.
3. A developer (or coding agent) opens a pull request.
4. CI runs the tests (quality gate) and the review agent comments.
5. A human merges. Bugs found later become new issues.

## Setup

```bash
# 1. Get a free key at https://aistudio.google.com
# 2. Install GitHub CLI and log in:  gh auth login
# 3. Run:
GEMINI_API_KEY=your_key ./setup.sh my-factory-demo
```

## Try it

- Open an issue: "Numbers with spaces after +91 should be accepted"
- Watch the **Actions** tab for the triage agent.
- Create a branch, change `src/validator.py`, open a PR, and watch CI + the review agent.

## Run tests locally

```bash
pip install -r requirements.txt
pytest -q
```

## Notes

- Free Gemini tier has rate limits and may use prompts to improve Google products.
  Don't put private code in a repo that uses it.
- Workflow frontmatter may change between gh-aw versions. If `gh aw compile`
  errors, check https://github.github.com/gh-aw/ .
