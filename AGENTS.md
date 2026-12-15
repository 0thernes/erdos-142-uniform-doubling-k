# AGENTS.md — `erdos-142-uniform-doubling-k`

## Project

Zero-Mathlib Lean 4.35.0 formalization and AMS-LaTeX paper proving sharp all-k uniform interval doubling bounds and exact binary-tree Cantor packing for r_k(N).

- **Author:** Alexander Stephen Donahue (`ORCID: 0009-0006-8168-9648`, Independent Researcher, Spokane, Washington; `0_0@0thernes.art`)
- **Status:** Active research formalization (`VERSION`: `1.0.0`), **unrefereed**. Erdős Problem #142 remains **OPEN**.
- **Toolchain:** `leanprover/lean4:v4.35.0` (zero Mathlib / zero external Lean dependencies); Python `3.12+`.
- **Standard:** [Build Standard for LLMs v1.2.0](docs/build-standard.md) and manifest [repo.yaml](repo.yaml).

## Hard Rules (Build Standard v1.2.0 R1–R8)

- **R1:** Nothing may gate, block, or slow a commit or push (no branch protection, no required checks, no commit signing, no git hooks).
- **R2:** Commit and push straight to `main` (no PRs, no feature branches).
- **R3:** CI (`.github/workflows/ci.yml`) is informational only.
- **R4:** No Dependabot/Renovate, no PR templates, no CodeRabbit, no `.github/copilot-instructions.md`, no `FUNDING.yml`.
- **R5:** One-person lean, plain text over ceremony.
- **R6:** Never fabricate any theorem, axiom check, number, citation, DOI, or SWHID; never assert unformed legal entity names (`Independent Researcher, Spokane, Washington` only).
- **R7:** Classify every finding strictly as one of: `bug`, `error`, `issue`, `problem`, `concern`, `dilemma`, `conflict`, `gap`, `hole`, `blindspot`.
- **R8:** Precedence: owner instruction > hard rules > standard items > ecosystem conventions.

## Commands (Verified Runnable)

```bash
python3 tasks.py setup      # verify Python 3.12+ and Lean toolchain availability
python3 tasks.py test       # run exact-arithmetic verifier (no Lean rebuild)
python3 tasks.py reproduce  # full lake build, VerifyAxioms, leanchecker, and Falsify negative controls
python3 tasks.py audit      # check VERSION/CITATION/CHANGELOG sync, repo.yaml schema, R4, llms-full, SHA256SUMS
python3 tasks.py checksums  # verify all hashes in SHA256SUMS.txt
```

## Proof Integrity Invariants

1. Zero `sorry`, zero `admit`, zero `native_decide`, zero `bv_decide`, and zero custom `axiom` declarations anywhere outside `PalomarChallenge.lean`'s isolated challenge stubs.
2. Every theorem in `VerifyAxioms.lean` must depend strictly on `[propext, Classical.choice, Quot.sound]`.
3. Every negative control in `Falsify/*.lean` must fail Lean 4 elaboration with a non-zero exit code.
4. Keep `PalomarSolution.lean` strictly disjoint from `PalomarChallenge.lean`.
5. After editing any tracked file, regenerate `llms-full.txt` (`python3 tasks.py llms`) and `SHA256SUMS.txt` (`python3 tasks.py regen-checksums`), then re-run `python3 tasks.py audit`.
