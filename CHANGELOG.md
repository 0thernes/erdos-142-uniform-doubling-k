# Changelog

All notable changes to `erdos-142-uniform-doubling-k` are recorded here. Format follows Keep a Changelog and Semantic Versioning (`VERSION`).

## [Unreleased]

## [1.0.0] - 2026-12-15

### Added
- Complete Lean 4 formalization (`leanprover/lean4:v4.35.0`, `autoImplicit = false`, `relaxedAutoImplicit = false`) discharging all headline theorems with zero `sorry`, zero `admit`, zero `native_decide`, and zero custom axioms (`[propext, Classical.choice, Quot.sound]`).
- Palomar-ready isolated challenge/solution layout (`PalomarChallenge.lean`, `PalomarSolution.lean`, `NonVacuity.lean`, `VerifyAxioms.lean`, `comparator.json`, `formalization.yaml`, `STATEMENT_FIDELITY.md`).
- Three adversarial negative controls (`Falsify/*.lean`) verified to fail Lean 4 elaboration.
- Independent exact-arithmetic Python verifier (`scripts/verify_suite1.py`) requiring standard library only.
- Publication-ready AMS-LaTeX white paper (`paper/Donahue_2026_all_k_uniform_doubling.tex` and compiled `paper/Donahue_2026_all_k_uniform_doubling.pdf`, SHA-256 `e6d832f185d3fb90834acbdc7ed63ffad3f365457c4806b168611dc49cffbf21`).
- Full Build Standard v1.2.0 fundamentals, agent entry points (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/build-standard.mdc`, `llms.txt`, `llms-full.txt`), task runner (`tasks.py` and `justfile`), informational CI (`.github/workflows/ci.yml`), and SHA-256 checksum manifest (`SHA256SUMS.txt`).
