#!/usr/bin/env python3
"""
Independent Exact Verifier for Breakthrough Suite 1:
  Sharp All-k Uniform Interval Doubling & Binary-Tree Cantor Packing for r_k(N)

Verifies WITHOUT any LP solver (pure Python standard library + fractions.Fraction):
  1. Exact integer algebraic cancellation & all-remainder soundness of all 5 sharp
     mixed floor/ceiling dual certificates (k >= 6, 7, 9, 10, 12), proving zero slack
     variables and strict a + b <= W + separation for every N >= 1.
  2. Exact integer Binary-Tree Cantor Packing recurrence (treeGap + induction) and
     Theorem 4 Bernoulli rate (k = 10..512), comparing against universal ceiling 2 - 1/ceil(k/2).
  3. Exact brute-force values of r_k(N) for small (k, N), verifying both five
     lower bounds and exact attainment of the universal ceiling at N_0 = ceil(k/2).
  4. Optional CLI flag `--check-lean` verifies `lake build`, `VerifyAxioms.lean`,
     standalone `PalomarChallenge.lean`, `leanchecker`, and confirms all 3 `Falsify/`
     negative controls fail at the intended tactic. Separate positive proofs refute their statements.
"""

from __future__ import annotations

import json
import re
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

if not __debug__:
    raise SystemExit("Verification requires assertions. Disable Python optimization.")


def fl(D: int, a: int, N: int) -> int:
    return (a * N) // D


def cl(D: int, a: int, N: int) -> int:
    return (a * N + D - 1) // D


def verify_dual_certificates() -> None:
    # Exact dual certificates mirrored verbatim from UniformDoublingK/DualCerts.lean
    certs = [
        (6, 25, 17, 11, [
            (2, ("sub_ffc", 6, 19, 25)),
            (2, ("sub_ffc", 8, 17, 25)),
            (2, ("sub_ffc", 10, 15, 25)),
            (2, ("sub_ffc", 21, 4, 25)),
            (2, ("sub_ffc", 23, 2, 25)),
            (1, ("sep_fff", 6, 6, 15)),
            (2, ("sep_fcc", 8, 4, 15)),
            (2, ("sep_fcc", 10, 2, 15)),
            (1, ("sep_fff", 15, 25, 50)),
            (6, ("sep_ccc", 15, 25, 50)),
            (2, ("sep_fcf", 21, 19, 50)),
            (2, ("sep_fcf", 23, 17, 50)),
        ]),
        (7, 18, 21, 13, [
            (1, ("sub_ffc", 1, 16, 17)),
            (2, ("sub_ffc", 2, 16, 18)),
            (4, ("sub_ffc", 6, 12, 18)),
            (1, ("sub_ffc", 12, 6, 18)),
            (3, ("sub_ffc", 14, 4, 18)),
            (1, ("sub_ffc", 17, 1, 18)),
            (1, ("sep_fff", 1, 2, 4)),
            (1, ("sep_fcc", 2, 1, 4)),
            (1, ("sep_fcc", 4, 6, 12)),
            (4, ("sep_fcc", 6, 4, 12)),
            (1, ("sep_fff", 12, 18, 36)),
            (9, ("sep_ccc", 12, 18, 36)),
            (3, ("sep_fcf", 14, 16, 36)),
        ]),
        (9, 24, 32, 19, [
            (5, ("mono_ff", 24, 25)),
            (1, ("sub_ffc", 1, 23, 24)),
            (1, ("sub_ffc", 2, 22, 24)),
            (1, ("sub_ffc", 3, 21, 24)),
            (4, ("sub_ffc", 6, 18, 24)),
            (1, ("sub_ccc", 6, 18, 24)),
            (5, ("sub_ffc", 7, 17, 24)),
            (1, ("sub_ffc", 19, 5, 24)),
            (1, ("sub_ffc", 20, 4, 24)),
            (1, ("sub_ffc", 21, 3, 24)),
            (1, ("sub_ffc", 22, 1, 23)),
            (1, ("sub_ffc", 23, 1, 24)),
            (1, ("sep_fcc", 1, 6, 8)),
            (1, ("sep_fcc", 2, 5, 8)),
            (1, ("sep_fcc", 3, 4, 8)),
            (2, ("sep_fcc", 6, 1, 8)),
            (1, ("sep_fcc", 6, 3, 11)),
            (5, ("sep_fcc", 7, 8, 18)),
            (1, ("sep_fcc", 6, 11, 20)),
            (10, ("sep_ccc", 18, 24, 48)),
            (1, ("sep_fcf", 19, 23, 48)),
            (1, ("sep_fcf", 20, 22, 48)),
            (1, ("sep_fcf", 21, 21, 48)),
            (1, ("sep_fcf", 22, 20, 48)),
            (5, ("sep_fcf", 25, 17, 48)),
        ]),
        (10, 27, 19, 11, [
            (2, ("sub_ffc", 2, 25, 27)),
            (5, ("sub_ffc", 6, 21, 27)),
            (1, ("sub_ccc", 6, 21, 27)),
            (2, ("sub_ffc", 23, 4, 27)),
            (1, ("sep_fff", 2, 6, 9)),
            (1, ("sep_fcc", 2, 6, 9)),
            (2, ("sep_fcc", 6, 4, 12)),
            (2, ("sep_fcc", 6, 12, 21)),
            (1, ("sep_fcc", 9, 9, 21)),
            (9, ("sep_ccc", 21, 27, 54)),
            (2, ("sep_fcf", 23, 25, 54)),
        ]),
        (12, 22, 16, 9, [
            (1, ("sub_ffc", 2, 20, 22)),
            (5, ("sub_ffc", 4, 18, 22)),
            (1, ("sub_ffc", 18, 4, 22)),
            (1, ("sub_ffc", 20, 2, 22)),
            (1, ("sep_fff", 2, 4, 7)),
            (1, ("sep_fcc", 4, 2, 7)),
            (1, ("sep_fff", 4, 4, 9)),
            (1, ("sep_fcc", 4, 4, 9)),
            (1, ("sep_fcc", 7, 9, 18)),
            (1, ("sep_fcc", 9, 7, 18)),
            (1, ("sep_fff", 18, 22, 44)),
            (7, ("sep_ccc", 18, 22, 44)),
            (1, ("sep_fcf", 20, 20, 44)),
        ]),
    ]

    print("[1] Checking exact all-N dual certificates...")
    for k0, D, num, den, rows in certs:
        net: dict[tuple[str, int], int] = {}

        def add(key: tuple[str, int], val: int) -> None:
            net[key] = net.get(key, 0) + val

        for w, row in rows:
            assert w > 0
            tag = row[0]
            if tag == "mono_ff":
                _, a, b = row
                assert a <= b
                add(("f", b), w)
                add(("f", a), -w)
            elif tag == "sub_ffc":
                _, a, b, s = row
                assert a + b == s
                add(("f", a), w)
                add(("c", b), w)
                add(("f", s), -w)
            elif tag == "sub_ccc":
                _, a, b, s = row
                assert a + b == s
                add(("c", a), w)
                add(("c", b), w)
                add(("c", s), -w)
            elif tag in ("sep_fff", "sep_fcf", "sep_fcc", "sep_ccc"):
                _, a, b, W = row
                assert (k0 - 1) * (a + b) <= (k0 - 2) * W, f"Linear sep failed: {row}"
                fa_fn = fl if tag[4] == "f" else cl
                fb_fn = fl if tag[5] == "f" else cl
                fW_fn = fl if tag[6] == "f" else cl
                # Verify EVERY residue 0 <= rem < D AND directly for N = 1..3*D
                for rem in range(D):
                    va, vb, vW = fa_fn(D, a, rem), fb_fn(D, b, rem), fW_fn(D, W, rem)
                    assert va + vb <= vW, f"Width fail k0={k0} {row} rem={rem}: {va}+{vb}>{vW}"
                    assert (k0 - 1) * (va + vb) <= (k0 - 2) * vW + (k0 - 1), f"Sep fail {row} rem={rem}"
                for N in range(1, 3 * D + 1):
                    va, vb, vW = fa_fn(D, a, N), fb_fn(D, b, N), fW_fn(D, W, N)
                    assert va + vb <= vW
                    assert (k0 - 1) * (va + vb) <= (k0 - 2) * vW + (k0 - 1)
                add((tag[6], W), w)
                add((tag[4], a), -w)
                add((tag[5], b), -w)
            else:
                raise ValueError(tag)

        cN = net.pop(("f", D), 0) + net.pop(("c", D), 0)
        c2N = net.pop(("f", 2 * D), 0) + net.pop(("c", 2 * D), 0)
        assert all(v == 0 for v in net.values()), f"Non-zero residual for k0={k0}: {net}"
        assert c2N == den and -cN == num, f"Mismatch k0={k0}: got {-cN}/{c2N}, expected {num}/{den}"
        print(f"    PASS k >= {k0:2d} (D={D:2d}): {num}/{den} = {num/den:.6f} ({len(rows):2d} ineqs, 0 residuals)")


def tree_gap(k: int, s: int) -> int:
    return 0 if s <= k - 1 else (s - 2) // (k - 2)


def tree_span(k: int, d: int, g: int, m: int) -> int:
    if d == 0:
        assert m == 1
        return g
    if m <= (1 << (d - 1)):
        return tree_span(k, d - 1, g, m)
    a = m // 2
    b = m - a
    Wa = tree_span(k, d - 1, g, a)
    Wb = tree_span(k, d - 1, g, b)
    s = Wa + Wb
    gap = tree_gap(k, s)
    assert s + gap <= (k - 1) * (gap + 1)
    assert (k - 2) * gap <= s
    return s + gap


def verify_cantor_and_bernoulli() -> None:
    print("[2] Checking Binary-Tree Cantor Packing & Theorem 4 Bernoulli rate (sample tree spans, rate for k = 10..512)...")
    # Check exact integer treeSpan against continuous Cantor bound for sample (k, d, g, m)
    for k in (4, 5, 6, 8, 12, 16, 32, 64):
        for d in range(1, 6):
            for m in (1, min(3, 1 << d), 1 << d):
                for g in (1, 7, 100):
                    W = tree_span(k, d, g, m)
                    assert ((k - 2) ** d) * W <= m * ((k - 1) ** d) * g
    # Check Theorem 4 & ceiling gap for all k = 10..512
    for k in range(10, 513):
        d = k.bit_length()
        m = ((k - 3) * (k - 1 - d)) // (2 * (k - 1))
        assert 1 <= m <= (1 << d)
        assert 2 * m * ((k - 1) ** d) <= (k - 3) * ((k - 2) ** d)
        lb = Fraction(2 * m + 1, m + 1)
        ceil = Fraction(2 * ((k + 1) // 2) - 1, (k + 1) // 2)
        assert lb < ceil
    # Check featured Cantor corollaries
    for k0, d, m, num, den in [(8, 1, 2, 5, 3), (16, 3, 5, 11, 6), (20, 3, 7, 15, 8),
                               (32, 4, 12, 25, 13), (64, 5, 28, 57, 29), (128, 6, 59, 119, 60)]:
        assert 2 * m * ((k0 - 1) ** d) <= (k0 - 3) * ((k0 - 2) ** d)
        assert 1 <= m <= (1 << d)
        assert 2 * m + 1 == num and m + 1 == den
    print("    PASS Cantor tree packing (zero rounding loss) & Bernoulli rate verified for sample tree spans, rate for k = 10..512")


def exact_rk_bruteforce(k: int, N: int) -> int:
    # Exact backtracking branch-and-bound for small N
    best = 0
    chosen: list[int] = []
    chosen_set: set[int] = set()

    def forms_kap(x: int) -> bool:
        # Check if x is the largest element of a k-AP inside chosen_set U {x}
        for d in range(1, x // (k - 1) + 1):
            ok = True
            for j in range(1, k):
                if (x - j * d) not in chosen_set:
                    ok = False
                    break
            if ok:
                return True
        return False

    def dfs(pos: int, cur: int) -> None:
        nonlocal best
        if cur + (N - pos) <= best:
            return
        if pos == N:
            if cur > best:
                best = cur
            return
        if not forms_kap(pos):
            chosen.append(pos)
            chosen_set.add(pos)
            dfs(pos + 1, cur + 1)
            chosen_set.remove(pos)
            chosen.pop()
        dfs(pos + 1, cur)

    dfs(0, 0)
    return best


def verify_small_N_bruteforce() -> None:
    print("[3] Checking exact small-N values of r_k(N) via backtracking...")
    thresholds = {6: (17, 11), 7: (21, 13), 8: (5, 3), 9: (32, 19), 10: (19, 11)}
    for k, (num, den) in thresholds.items():
        vals = {N: exact_rk_bruteforce(k, N) for N in range(1, 17)}
        # Verify universal ceiling equality at N0 = ceil(k / 2)
        N0 = (k + 1) // 2
        assert vals[N0] == N0 and vals[2 * N0] == 2 * N0 - 1
        for N in range(1, 9):
            assert num * vals[N] <= den * vals[2 * N], f"Failed at k={k}, N={N}"
        print(f"    PASS k={k:2d}: r_k(1..16)={ [vals[n] for n in range(1, 17)] }, ceiling attained at N0={N0}: {vals[2*N0]}/{vals[N0]}")



# Record only the diagnostic fields relevant to each deliberate failure in Lean 4.35.
EXPECTED = {
    "BadCeiling.lean": (14, 26,
        'omega could not prove the goal:\na possible counterexample may satisfy the constraints\n  e ≥ 0\n  d ≥ 0\n  7*d - 4*e ≥ 1\n  c ≥ 1\n  b ≥ 0\n  a ≥ 0\n  5*a - 3*b ≥ 0\nwhere\n a := ↑(r 6 ((6 + 2 - 1) / 2))\n b := ↑(r 6 (2 * ((6 + 2 - 1) / 2)))\n c := ↑N\n d := ↑(r 6 N)\n e := ↑(r 6 (2 * N))'),
    "BadGap.lean": (9, 2,
        'Tactic `decide` proved that the proposition\n  fl 24 4 1 + cl 24 6 1 ≤ fl 24 12 1\nis false'),
    "BadMonotonicity.lean": (9, 2,
        'omega could not prove the goal:\na possible counterexample may satisfy the constraints\n  0 ≤ a ≤ 3\nwhere\n a := ↑(r 4 4)'),
}
AXIOMS = ["propext", "Classical.choice", "Quot.sound"]


def check_failure(name: str, result: subprocess.CompletedProcess) -> None:
    line, column, diagnostic = EXPECTED[name]
    assert result.returncode == 1 and not result.stderr.strip(), (name, result)
    # json.loads rejects a second diagnostic and any unstructured output.
    error = json.loads(result.stdout)
    assert error["severity"] == "error" and not error["isSilent"], error
    assert error["fileName"].replace(chr(92), "/") == "Falsify/" + name, error
    assert error["pos"] == {"line": line, "column": column}, error
    assert error["data"] == diagnostic, error


def check_reports(root: Path, output: str) -> None:
    source = (root / "VerifyAxioms.lean").read_text(encoding="utf-8")
    targets = re.findall(r"^#print axioms (\S+)$", source, re.M)
    cfg = json.loads((root / "comparator.json").read_bytes())
    assert len(set(targets)) == len(targets) == 15, targets
    assert targets[:6] == cfg["theorem_names"] and cfg["permitted_axioms"] == AXIOMS
    expected = [f"'{t}' depends on axioms: [{', '.join(AXIOMS)}]" for t in targets]
    assert (root / "AXIOMS.txt").read_text(encoding="utf-8").splitlines() == expected
    assert output.splitlines() == expected, output


def check_sources(root: Path) -> None:
    # Textual scope check. Lean checks the types and proofs separately.
    controls = root / "Falsify"
    assert {p.name for p in controls.glob("*.lean")} == set(EXPECTED)
    refutations = (root / "scripts/Refutations.lean").read_text(encoding="utf-8")
    assert refutations.count("\nexample : ") == len(EXPECTED)
    for name in EXPECTED:
        body = (controls / name).read_text(encoding="utf-8")
        claims = re.findall(r"^theorem \w+ : (.+) := by$", body, re.M)
        assert len(claims) == 1 and f"example : ¬ ({claims[0]}) := by" in refutations, name
    challenge = (root / "PalomarChallenge.lean").read_text(encoding="utf-8")
    solution = (root / "PalomarSolution.lean").read_text(encoding="utf-8")
    headers = re.findall(r"^theorem (.*?) := by\n  sorry$", challenge, re.M | re.S)
    assert len(headers) == 6
    for header in headers:
        assert solution.count("\ntheorem " + header + " :=\n") == 1, header


def verify_lean_and_falsify(repo_root: Path) -> None:
    print("[4] Checking Lean proof targets, dependencies, isolated template and controls...")
    check_sources(repo_root)

    def lake(*args: str, negative: bool = False) -> subprocess.CompletedProcess:
        result = subprocess.run(["lake", *args], cwd=repo_root, capture_output=True,
                                encoding="utf-8", timeout=900)
        if not negative and result.returncode:
            raise RuntimeError(f"{args} failed:\n{result.stdout}\n{result.stderr}")
        return result

    print(lake("build").stdout)
    audit = lake("env", "lean", "-DwarningAsError=true", "VerifyAxioms.lean")
    check_reports(repo_root, audit.stdout)
    print(audit.stdout)
    template = lake("env", "lean", "--json", "PalomarChallenge.lean")
    warnings = [json.loads(row) for row in template.stdout.splitlines()]
    assert len(warnings) == 6 and all(
        w["severity"] == "warning" and w["kind"] == "hasSorry"
        and w["fileName"] == "PalomarChallenge.lean" for w in warnings
    ), warnings
    print("    PASS six intentional placeholders in the isolated template")
    for target in ("PalomarSolution", "NonVacuity"):
        lake("env", "leanchecker", "--fresh", target)
        print("    PASS fresh kernel replay:", target)
    lake("env", "lean", "-DwarningAsError=true", "scripts/Refutations.lean")
    print("    PASS three constructive refutations")
    for name in EXPECTED:
        check_failure(name, lake("env", "lean", "--json", "Falsify/" + name, negative=True))
        print("    PASS expected failure:", name)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check-lean"]):
        raise SystemExit("Usage: verify_suite1.py [--check-lean]")
    verify_dual_certificates()
    verify_cantor_and_bernoulli()
    verify_small_N_bruteforce()
    if "--check-lean" in sys.argv:
        verify_lean_and_falsify(Path(__file__).resolve().parent.parent)
        print("Lean replay and controls passed.")
    print("Independent arithmetic checks passed.")
