module
-- SPDX-License-Identifier: Apache-2.0
import PalomarSolution

/- Each example negates the entire corresponding declaration in Falsify/.
   These proofs stand independently of the diagnostics from failed tactics. -/
open UniformDoublingK.Palomar UniformDoublingK.Core UniformDoublingK.DualCerts

example : ¬ (¬ (∀ N : Nat, 1 ≤ N → 7 * r 6 N ≤ 4 * r 6 (2 * N)) → False) := by
  intro claim
  apply claim
  intro bound
  have bad := bound 3 (by decide)
  have low : r 6 3 = 3 := r_eq_self_of_lt (by decide)
  have high : r 6 6 ≤ 6 - 1 := r_lt_self_of_ge (by decide) (by decide)
  change 7 * r 6 3 ≤ 4 * r 6 6 at bad
  omega

example : ¬ (fl 24 4 1 + cl 24 6 1 ≤ fl 24 12 1) := by
  decide

example : ¬ (r 4 4 = 4) := by
  have high : r 4 4 ≤ 4 - 1 := r_lt_self_of_ge (by decide) (by decide)
  omega
