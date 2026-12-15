# Replication Protocol (`erdos-142-uniform-doubling-k`)

This document gives the exact deterministic commands required to reproduce every machine-checked proof, negative control, exact-arithmetic audit, and checksum from a clean checkout.

## Prerequisites

- **Lean toolchain:** `leanprover/lean4:v4.35.0` via `elan` (zero Mathlib / zero external Lean dependencies).
- **Python:** Python `3.12+` (standard library only for `scripts/verify_suite1.py`; `pyyaml` and `jsonschema` optional for `tasks.py audit` schema check).
- **LaTeX (optional, for PDF rebuild):** `tectonic` (or `pdflatex` with `amsart`, `amsmath`, `amsthm`, `amssymb`, `hyperref`).

## Clean-Clone Verification Steps

1. Verify single-version consistency, Build Standard v1.2.0 controls, and SHA-256 manifest:
   ```bash
   python3 tasks.py audit
   ```
2. Build all Lean modules and verify zero `sorry` / zero custom axioms / `leanchecker` acceptance / all 3 `Falsify/*.lean` rejections:
   ```bash
   python3 tasks.py reproduce
   ```
3. Or execute every step individually:
   ```bash
   lake build
   lake env lean VerifyAxioms.lean
   lake env lean PalomarChallenge.lean
   lake env leanchecker PalomarSolution
   lake env leanchecker NonVacuity
   python3 scripts/verify_suite1.py --check-lean
   ```

## Expected Output

- `lake build` exits `0` with zero errors.
- `VerifyAxioms.lean` prints every headline theorem depending strictly on `[propext, Classical.choice, Quot.sound]`, matching `AXIOMS.txt`.
- `lake env leanchecker PalomarSolution` and `lake env leanchecker NonVacuity` both exit `0`.
- `scripts/verify_suite1.py --check-lean` exits `0`, confirming all exact-arithmetic invariants and confirming every `Falsify/*.lean` negative control exits non-zero.
- `python3 tasks.py checksums` verifies every file digest in `SHA256SUMS.txt`.

## Verification Boundaries

- Replaying proofs locally exercises the same Lean 4 kernel (`leanprover/lean4:v4.35.0`) and `leanchecker`. Independent human refereeing remains open (see [LIMITATIONS.md](LIMITATIONS.md)).
