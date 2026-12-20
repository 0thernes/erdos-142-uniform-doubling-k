# Replication Protocol (`erdos-142-uniform-doubling-k`)

This document gives the exact deterministic commands required to reproduce every machine-checked proof, negative control, exact-arithmetic audit, and checksum from a clean checkout.

## Prerequisites

- **Lean toolchain:** `leanprover/lean4:v4.35.0` via `elan` (zero Mathlib / zero external Lean dependencies).
- **Python:** Python `3.12+` (standard library only for `scripts/verify_suite1.py`; `pyyaml` and `jsonschema` optional for `tasks.py audit` schema check).
- **LaTeX (optional, for PDF rebuild):** `tectonic` (or `pdflatex` with `amsart`, `amsmath`, `amsthm`, `amssymb`, `hyperref`).

## Replay from a clean checkout or source archive

Use LF line endings and an unoptimized Python interpreter. Run the following at the project root.

```sh
python3 -B tasks.py audit
python3 -B tasks.py reproduce
```

1. The audit compares the entire sorted manifest with the Git index. In an extracted source archive it uses all files outside `.lake` and `__pycache__`. Keep build logs outside the archive. Install PyYAML and jsonschema for the optional project schema test.
2. Five test methods check how the verifier handles corrupt inputs. The arithmetic script checks five dual certificates, sample tree spans, the rate formula for $10\le k\le512$ and the exact finite maxima for $6\le k\le10$, $1\le N\le16$. See the [scope ledger](CLAIMS.md).
3. Lake builds the proof targets. All 15 reports must match [AXIOMS.txt](AXIOMS.txt). Six intentional warnings belong only to the isolated challenge. Both `lake env leanchecker --fresh PalomarSolution` and `lake env leanchecker --fresh NonVacuity` must succeed.
4. `lake env lean -DwarningAsError=true scripts/Refutations.lean` proves all three negations. Each file under `Falsify/` must exit 1 with exactly the expected JSON diagnostic at the expected position. An import error, missing file, unexpected success or crash fails the run. Reassess diagnostics when changing the Lean toolchain.

Use `python3 -B tasks.py test` for the tests and arithmetic only. To rebuild the paper separately, run `tectonic paper/Donahue_2026_all_k_uniform_doubling.tex` in a disposable copy. A rebuilt PDF can have different timestamps.

## Verification Boundaries

- Replaying proofs locally exercises the same Lean 4 kernel (`leanprover/lean4:v4.35.0`) and `leanchecker`. Independent human refereeing remains open (see [LIMITATIONS.md](LIMITATIONS.md)).
