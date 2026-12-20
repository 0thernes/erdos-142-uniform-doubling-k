# Sharp All-$k$ Uniform Interval Doubling and Binary-Tree Cantor Packing for $r_k(N)$

[![CI](https://github.com/0thernes/erdos-142-uniform-doubling-k/actions/workflows/ci.yml/badge.svg)](https://github.com/0thernes/erdos-142-uniform-doubling-k/actions/workflows/ci.yml)

Zero-Mathlib Lean 4.35.0 formalization and AMS-LaTeX paper proving sharp all-k uniform interval doubling bounds and exact binary-tree Cantor packing for r_k(N).

**Active** · Version `1.0.0` · 15 December 2026 · **Unrefereed** · **Erdős Problem #142 remains OPEN**

- **Author:** Alexander Stephen Donahue ([ORCID `0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648), Independent Researcher, Spokane, Washington)
- **Contact / Web / GitHub:** `0_0@0thernes.art` · `https://0thernes.art` · `https://github.com/0thernes`
- **Toolchain:** `leanprover/lean4:v4.35.0` (zero Mathlib / zero external Lean dependencies); `autoImplicit = false`, `relaxedAutoImplicit = false`
- **Licenses:** `Apache-2.0` (Lean/Python code) · `CC-BY-4.0` (manuscript & documentation)
- **Software Heritage SWHID:** [`swh:1:snp:39471a954d48990597ad9fc37df16690cb95633d`](https://archive.softwareheritage.org/swh:1:snp:39471a954d48990597ad9fc37df16690cb95633d) (request `2765473`, `accepted/succeeded/full`, 2026-12-15)

[**Quickstart**](#quickstart) · [**Usage**](#usage) · [**Claims & Falsification**](CLAIMS.md) · [**Limitations**](LIMITATIONS.md) · [**Replication**](REPLICATION.md) · [**Architecture**](docs/architecture.md) · [**White Paper**](paper/Donahue_2026_all_k_uniform_doubling.pdf) · [**License**](LICENSE)

## What the Lean statements say

Let $r_k(N)$ denote the maximum size of a $k$-term arithmetic-progression-free subset of $\{0, 1, \dots, N-1\}$.

1. **Theorems 1–2 (`all_k_cantor_doubling`, `all_k_general_multiplier_cantor`) — Exact Integer Binary-Tree Cantor Packing:**
   Using `treeGap k s := if s ≤ k - 1 then 0 else (s - 2) / (k - 2)`, for every multiplier $M \ge 2$, $k \ge M+2$, depth $d$, and leaf count $1 \le m \le 2^d$ with $M m (k-1)^d \le (k-1-M)(k-2)^d$, $(mM+1)r_k(N) \le (m+1)r_k(MN)$ for every $N \ge 1$.
2. **Theorem 3 (`universal_ceiling_all_M`) — Exact Universal Upper Ceiling:**
   For every $M \ge 2$ and $k \ge M+1$, $N_0 = \lceil k/M \rceil$ gives $\inf_{N \ge 1} r_k(MN)/r_k(N) \le M - 1/\lceil k/M \rceil$.
3. **First-order rate and uniform convergence.** For $k\ge10$, set $d$ equal to the bit length of $k$ and $m=\lfloor (k-3)(k-1-d)/(2(k-1))\rfloor$. The fourth Lean result proves $m\ge1$ and $(2m+1)r_k(N)\le(m+1)r_k(2N)$ for every $N\ge1$. The paper derives the lower bound $2-2/k-O(\log k/k^2)$ for the infimum of the ratios. The fifth Lean result gives, for every integer $q\ge1$, a threshold in **$k$** above which the ratio is at least $2-1/q$ for every positive $N$.
4. **Fixed thresholds.** The following are lower bounds for every $N\ge1$. First-order agreement as $k$ grows leaves the best constant at an individual $k$ undetermined.

| Source | Lower thresholds for $k$ | Guaranteed ratios in the same order |
|---|---|---|
| [Sixth comparison theorem](PalomarSolution.lean) | 6, 7, 8, 9, 10, 12, 16 | 17/11, 21/13, 5/3, 32/19, 19/11, 16/9, 11/6 |
| [Four separate corollaries](UniformDoublingK/DualCerts.lean) | 20, 32, 64, 128 | 15/8, 25/13, 57/29, 119/60 |

**Scope for Erdős #142.** These quantifiers leave [eventual near-doubling at fixed $k=3$](https://github.com/0thernes/erdos-142-atlas/issues/9) open. The separate [all-prefix strict-quarter theorem](https://github.com/0thernes/erdos-142-atlas/blob/55c7981d9144c6d05a0a051f758d0a3d0f1f859c/lab/strict_quarter/Audit.lean) needs no such hypothesis.

## Quickstart

Prerequisites: Lean `leanprover/lean4:v4.35.0` (`elan`) and Python `3.12+`.

```bash
python3 tasks.py setup
python3 tasks.py test
python3 tasks.py reproduce
python3 tasks.py audit
```

## Usage

### Common path (exact-arithmetic check)

```bash
python3 scripts/verify_suite1.py
```

### Full replay

Run `python3 -B tasks.py reproduce`. It builds the proofs once, compares all 15 dependency reports, checks six challenge headers and runs fresh kernel replays of `PalomarSolution` and `NonVacuity`. The isolated challenge template has six intentional placeholders.

### Why there are two checks for each false statement

The [negative files](Falsify/) must each produce one specific Lean diagnostic. A failed tactic alone cannot establish that a claim is false. [Refutations.lean](scripts/Refutations.lean) proves the negation of each entire statement. For example, $r_6(3)=3$ and $r_6(6)\le5$, so the proposed $7/4$ bound would imply $21\le20$. The [test suite](scripts/test_verifier.py) also exercises missing files, changed statements, unexpected errors and incomplete dependency output.

## Limitations

See [LIMITATIONS.md](LIMITATIONS.md) for the full epistemic, formalization, and verification boundaries. In particular, this work is **unrefereed**, prepared with AI assistance under human direction, and does **not** resolve Erdős Problem #142.

## Citation & Integrity

The source identifies version 1.0.0 in [CITATION.cff](CITATION.cff). The [v1.0.1 archive](https://github.com/0thernes/erdos-142-uniform-doubling-k/releases/tag/v1.0.1) is a separate release record. Cite the exact commit for subsequent [verification changes](CHANGELOG.md). Run `python3 tasks.py checksums` to compare the file list and hashes against [SHA256SUMS.txt](SHA256SUMS.txt). The manifest excludes itself.
