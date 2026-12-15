# Contributing to `erdos-142-uniform-doubling-k`

This is a one-person, AI-assisted mathematical research repository following [Build Standard for LLMs v1.2.0](docs/build-standard.md).

## Workflow (Direct to `main`, No Gates)

- **Owner commits and pushes straight to `main`.** No pull requests, no feature branches, no branch protection, no required checks, and no git hooks (Build Standard Hard Rules R1–R4).
- **CI is informational.** Failing checks are findings to fix in follow-up commits on `main`.
- **Outside contributors and referees:** Please open a GitHub Issue or email `0_0@0thernes.art` with the exact file path, line number, finding class (`bug`, `error`, `issue`, `problem`, `concern`, `dilemma`, `conflict`, `gap`, `hole`, or `blindspot`), and a reproducible test case or Lean counterexample.

## Local Verification Commands

```bash
python3 tasks.py test
python3 tasks.py audit
python3 tasks.py reproduce
```
