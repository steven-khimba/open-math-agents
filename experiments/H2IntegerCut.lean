import Mathlib

namespace IntegerCut

def up (xs : List ℕ) := (xs.map (fun x => x+1)).prod

lemma high_product (xs : List ℕ) (T : ℕ)
    (h : ∀ x ∈ xs, T ≤ x+1) :
    T * up xs ≤ T * xs.prod + xs.length * up xs ∧ xs.prod ≤ up xs := by
  induction xs with
  | nil => simp [up]
  | cons x xs ih =>
    obtain ⟨hb,hc⟩ := ih (fun y hy => h y (by simp [hy]))
    have hx := h x (by simp)
    rw [show up (x :: xs) = (x+1)*up xs by simp [up], List.prod_cons, List.length_cons]
    refine ⟨?_, Nat.mul_le_mul (by omega) hc⟩
    nlinarith [Nat.mul_le_mul_left x hb, Nat.mul_le_mul_right (up xs) hx,
      Nat.zero_le (xs.length * up xs)]

lemma prod_lt_up (xs : List ℕ) (hn : xs ≠ []) : xs.prod < up xs := by
  cases xs with
  | nil => contradiction
  | cons x xs =>
    have hu : 0 < up xs := by
      unfold up
      apply List.prod_pos
      intro y h
      obtain ⟨z,_,rfl⟩ := List.mem_map.mp h
      omega
    have hc := (high_product xs 0 (by intros; omega)).2
    rw [List.prod_cons, show up (x :: xs) = (x+1)*up xs by simp [up]]
    nlinarith [Nat.mul_le_mul_left x hc]

theorem integer_cut (xs : List ℕ) (A B T : ℕ) (ha : 0 < A)
    (hn : xs ≠ []) (eqn : A * up xs = B * xs.prod)
    (ht : ∀ x ∈ xs, T ≤ x+1) : T ≤ (A+1)*xs.length := by
  have hx := prod_lt_up xs hn
  have hab : A+1 ≤ B := by
    by_contra! h
    have h' := Nat.mul_le_mul_right xs.prod (show B ≤ A by omega)
    exact (Nat.mul_lt_mul_of_pos_left hx ha).not_ge (eqn.le.trans h')
  have hp := Nat.mul_le_mul_left (A+1) (high_product xs T ht).1
  have hq : (A+1)*xs.prod ≤ A*up xs := by
    rw [eqn]
    exact Nat.mul_le_mul_right _ hab
  apply Nat.le_of_mul_le_mul_right _ (show 0 < up xs by omega)
  nlinarith [Nat.mul_le_mul_left T hq]

/-- The product formula gives a bound in terms of just the low rows. -/
theorem reduced_cut (lo hi : List ℕ) (T : ℕ) (hn : hi ≠ [])
    (bal : up lo * up hi = 2 * lo.prod * hi.prod)
    (ht : ∀ x ∈ hi, T ≤ x+1) :
    T ≤ (up lo / Nat.gcd (up lo) (2*lo.prod) + 1) * hi.length := by
  have hu : 0 < up lo := by
    unfold up
    apply List.prod_pos
    intro y h
    obtain ⟨z,_,rfl⟩ := List.mem_map.mp h
    omega
  let g := Nat.gcd (up lo) (2*lo.prod)
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hu
  have ha : g * (up lo / g) = up lo := Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)
  have hb : g * (2*lo.prod / g) = 2*lo.prod := Nat.mul_div_cancel' (Nat.gcd_dvd_right _ _)
  have pos : 0 < up lo / g := Nat.pos_of_ne_zero (by
    intro he
    rw [he,mul_zero] at ha
    omega)
  apply integer_cut hi (up lo/g) (2*lo.prod/g) T pos hn _ ht
  apply Nat.eq_of_mul_eq_mul_left hg
  rw [← mul_assoc, ha, ← mul_assoc, hb, bal]

#print axioms reduced_cut
end IntegerCut
