import Mathlib.Tactic
namespace OrderMatching1052

-- Two equal cofactors in the same interval for the exponent of 3.
theorem distinct (d B i j : ℕ) (h : i < j)
    (hi : B * 3^i % d = 1 % d) (hj : B * 3^j % d = 1 % d)
    (short : 3^(j-i) % d ≠ 1 % d) : False := by
  have eq : B * 3^j = (B * 3^i) * 3^(j-i) := by
    rw [mul_assoc, ← pow_add, Nat.add_sub_of_le h.le]
  rw [eq, Nat.mul_mod, hi, ← Nat.mul_mod, one_mul] at hj
  exact short hj

-- A maximal matching covers all the neighbours of unmatched sources.
theorem cover {α β : Type} (R : α → β → Prop) (s : Set α) (t : Set β)
    (maximal : ∀ i j, i ∉ s → j ∉ t → ¬ R i j) (i : α) (hi : i ∉ s) :
    {j | R i j} ⊆ t := by
  intro j hj
  by_contra hn
  exact maximal i j hi hn hj

-- Paying for the few large cofactors before applying the smooth number bound.
theorem cutoff (n k : ℕ) (h C T : ℝ) (ht : 0 < T)
    (total : k*T ≤ C*h) (gap : C*h < n*T) : k < n := by
  exact_mod_cast (lt_of_mul_lt_mul_right (total.trans_lt gap) ht.le)

#print axioms distinct
#print axioms cover
#print axioms cutoff
end OrderMatching1052
