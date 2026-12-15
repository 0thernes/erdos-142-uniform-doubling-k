# Architecture (`erdos-142-uniform-doubling-k`)

## Overview

Zero-Mathlib Lean 4.35.0 formalization and AMS-LaTeX paper proving sharp all-k uniform interval doubling bounds and exact binary-tree Cantor packing for r_k(N).

## Verification & Proof Pipeline

```mermaid
flowchart LR
    C["PalomarChallenge.lean (statement surface)"] -. "signature match" .- S["PalomarSolution.lean (zero-sorry proofs)"]
    M["Core Lean Modules"] --> S
    S --> A["VerifyAxioms.lean + AXIOMS.txt"]
    S --> K["leanchecker (kernel re-check)"]
    S --> N["NonVacuity.lean (concrete instances)"]
    F["Falsify/*.lean (3 negative controls)"] --> V["scripts/verify_suite1.py (--check-lean)"]
    A --> V
    K --> V
    V --> H["SHA256SUMS.txt + tasks.py audit"]
    P["paper/Donahue_2026_all_k_uniform_doubling.tex"] --> PDF["paper/Donahue_2026_all_k_uniform_doubling.pdf"]
```

## Module Structure

- `UniformDoublingK/Basic.lean` — Definition of $k$-AP-free subsets, `r k N`, monotonicity, subadditivity, and exact integer gap separation lemma.
- `UniformDoublingK/CantorTree.lean` — Exact integer gap operator `treeGap`, recursive binary-tree packing construction, and Theorems 1–2.
- `UniformDoublingK/UniversalCeiling.lean` — Attainment of the exact ceiling $M - 1/\lceil k/M \rceil$ at $N_0 = \lceil k/M \rceil$ (Theorem 3).
- `UniformDoublingK/AsymptoticRate.lean` — Integer Bernoulli inequality, $d = \lceil \log_2(k+1) \rceil$ specialization, first-order $2 - 2/k - O(\log k/k^2)$ rate, and $\lim_{k \to \infty} = 2$ (Theorems 4–5).
- `UniformDoublingK/DualCerts.lean` — Mixed floor/ceiling dual linear-combination certificates for $k \ge 6, 7, 8, 9, 10, 12, 16$ and higher Cantor corollaries (Theorem 6).
- `PalomarChallenge.lean` / `PalomarSolution.lean` / `NonVacuity.lean` / `VerifyAxioms.lean` — Isolated Palomar challenge, disjoint proof discharge, non-vacuity witnesses, and axiom audit.
- `Falsify/{BadCeilingExceedsTwo,BadSmallK3,BadRateBeatCeiling}.lean` — Three adversarial negative controls.


## Design Boundaries

- `PalomarSolution.lean` never imports `PalomarChallenge.lean`, preventing circular proof discharge.
- Both `autoImplicit = false` and `relaxedAutoImplicit = false` are enforced in `lakefile.toml`.
- All mathematical claims are explicitly tracked in [CLAIMS.md](../CLAIMS.md) with runnable checks and concrete refutation conditions; boundaries are recorded in [LIMITATIONS.md](../LIMITATIONS.md).
