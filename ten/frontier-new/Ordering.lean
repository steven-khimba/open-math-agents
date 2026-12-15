import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Data.List.Perm.Basic

namespace Ordering

def defect (xs : List ℕ) : ℕ :=
  let n := (xs.map (· + 1)).prod
  let d := 2 * xs.prod
  (d - n) / Nat.gcd d n

def peak : List ℕ → ℕ
  | [] => 1
  | x :: xs => max (defect (x :: xs)) (peak xs)

-- Lists are in deletion order. The first two inequalities force deletion of
-- 7, and the third forces deletion of 81 from the surviving pair.
theorem greedy_failure :
    defect [41,81] < defect [7,41] ∧ defect [41,81] < defect [7,81] ∧
    defect [41] < defect [81] ∧
    peak [7,81,41] = 20 ∧ peak [81,41,7] = 17 ∧
    peak [7,41,81] = 40 ∧ peak [41,7,81] = 239 ∧
    peak [41,81,7] = 239 ∧ peak [81,7,41] = 20 := by decide

inductive Path {α : Type} (edge : α → α → Prop) (cost : α → ℕ) (cap : ℕ) :
    α → α → Prop where
  | done {x} : cost x ≤ cap → Path edge cost cap x x
  | step {x y z} : cost x ≤ cap → edge x y → Path edge cost cap y z →
      Path edge cost cap x z

theorem lower_certificate {α : Type} {edge : α → α → Prop} {cost : α → ℕ}
    {cap threshold : ℕ} (inside : α → Prop)
    (boundary : ∀ x y, inside x → edge x y → ¬ inside y → threshold ≤ cost y)
    {start finish : α} (path : Path edge cost cap start finish)
    (first : inside start ∨ threshold ≤ cost start) (last : ¬ inside finish) :
    threshold ≤ cap := by
  induction path with
  | done h => exact le_trans (first.resolve_left last) h
  | @step x y z h e _ ih =>
    rcases first with hi|hc
    · apply ih _ last
      by_cases hy : inside y
      · exact Or.inl hy
      · exact Or.inr (boundary x y hi e hy)
    · exact le_trans hc h

#print axioms greedy_failure
#print axioms lower_certificate
end Ordering
