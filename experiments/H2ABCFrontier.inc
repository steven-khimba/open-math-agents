
namespace SuccessorPower

/-- Replace a factor q of the current product by q+1. The factor may come
from any branch, including one created by an earlier replacement. -/
inductive Sweep (X T : ℕ) : ℕ → ℕ → Prop
  | start : Sweep X T 0 (X+1)
  | step {k u q : ℕ} : Sweep X T k (u*q) → T ≤ q → Sweep X T (k+1) (u*(q+1))

lemma sweep_shift {X T k P : ℕ} (hs : Sweep X T k P)
    (ht : T ≤ 2*X) (hk : 2*(k+1) ≤ T) :
    ∃ b : ℕ, 0 < b ∧ P = X+b ∧ T*b ≤ 2*(k+1)*X := by
  induction hs with
  | start => exact ⟨1, by decide, rfl, by simpa using ht⟩
  | @step k u q prev hq ih =>
    obtain ⟨b,hb,he,h⟩ := ih (by omega)
    have hbx : b ≤ X := by
      apply Nat.le_of_mul_le_mul_left _ (by omega : 0 < T)
      exact h.trans (Nat.mul_le_mul_right _ (by omega))
    have hu : T*u ≤ 2*X := by
      calc
        _ ≤ q*u := Nat.mul_le_mul_right u hq
        _ = X+b := by rw [mul_comm, he]
        _ ≤ _ := by omega
    refine ⟨b+u, by omega, by rw [mul_add, mul_one, he, add_assoc], ?_⟩
    rw [mul_add]
    exact (Nat.add_le_add h hu).trans_eq (by ring)

/-- Use the actual shift of a product, avoiding any loss for short branches. -/
theorem exact_shift_bound (d : ℕ) (hd : 0 < d) :
    ∃ B : ℕ, ∀ z X b Q i j w : ℕ, 0 < z → z < 1269 → 0 < X →
    (∃ h : ℕ, X = 2 ^ h ∨ X = z ^ h) →
    0 < b → b*Q ≤ X → 2^i * z^j * w = X+b →
    X * w ^ d ≤ Q ^ d → X ≤ B := by
  obtain ⟨K,hK⟩ := smooth_shift (of_classical (d+d-1) (by omega)
    OAI.NumberTheory.ABC.abc.variants.lt_constant_mul)
  refine ⟨K, ?_⟩
  intro z X b Q i j w hz hz' hx hp hb hsmall he hgap
  have ha := hK z X b i j w hz hz' hx hb hp he.symm
  have hpow : X * (b*w)^d ≤ X^d := by
    calc
      _ = b^d * (X*w^d) := by rw [mul_pow]; ring
      _ ≤ b^d * Q^d := Nat.mul_le_mul_left _ hgap
      _ ≤ _ := by rw [← mul_pow]; exact Nat.pow_le_pow_left hsmall _
  have hf : X^2 * X^(d+d-1) ≤ K * X^(d+d) := by
    calc
      _ ≤ X^2 * (K * (b*w)^(d+d-1+1)) := Nat.mul_le_mul_left _ ha
      _ = K * (X * (b*w)^d)^2 := by rw [show d+d-1+1 = d+d by omega, pow_add]; ring
      _ ≤ K * (X^d)^2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hpow _)
      _ = _ := by rw [pow_add, sq]
  rw [← pow_add, show 2+(d+d-1) = d+d+1 by omega, pow_succ, mul_comm (X^(d+d))] at hf
  exact Nat.le_of_mul_le_mul_right hf (pow_pos hx _)

/-- Simultaneous successor bound. The residual factor w is measured after
all k replacements, irrespective of how many branches were traversed. -/
theorem frontier_bound (d : ℕ) (hd : 0 < d) :
    ∃ B : ℕ, ∀ z X k Q i j w : ℕ, 0 < z → z < 1269 → 0 < X →
    (∃ h : ℕ, X = 2 ^ h ∨ X = z ^ h) →
    0 < Q → (k+1)*Q ≤ X →
    Sweep X (2*(k+1)*Q) k (2^i * z^j * w) →
    X * w ^ d ≤ Q ^ d → X ≤ B := by
  obtain ⟨K,hK⟩ := exact_shift_bound d hd
  refine ⟨K, ?_⟩
  intro z X k Q i j w hz hz' hx hp hQ hk hs hgap
  obtain ⟨b,hb,he,ht⟩ := sweep_shift hs
    (by rw [mul_assoc]; omega) (Nat.le_mul_of_pos_right _ hQ)
  have hsmall : b*Q ≤ X := by
    apply Nat.le_of_mul_le_mul_left _ (by positivity : 0 < 2*(k+1))
    rw [mul_comm b, ← mul_assoc]; exact ht
  exact hK z X b Q i j w hz hz' hx hp hb hsmall he hgap

/-- Two distinct branches of 2^21+1, stopping at powers of 2 and 3. -/
example : Sweep (2^21) 5 6 (2^12 * 3^6 * 1) := by
  have h1 : Sweep (2^21) 5 1 (387*(5419+1)) :=
    .step (u := 387) (q := 5419) (.start) (by decide)
  have h2 : Sweep (2^21) 5 2 (7740*(271+1)) :=
    .step (u := 7740) (q := 271) h1 (by decide)
  have h3 : Sweep (2^21) 5 3 (48960*(43+1)) :=
    .step (u := 48960) (q := 43) h2 (by decide)
  have h4 : Sweep (2^21) 5 4 (126720*(17+1)) :=
    .step (u := 126720) (q := 17) h3 (by decide)
  have h5 : Sweep (2^21) 5 5 (207360*(11+1)) :=
    .step (u := 207360) (q := 11) h4 (by decide)
  have h6 : Sweep (2^21) 5 6 (497664*(5+1)) :=
    .step (u := 497664) (q := 5) h5 (by decide)
  exact h6

example : 2^12 * 3^6 * 1 = (2^21 : ℕ) + 888832 ∧
    888832*2 ≤ (2^21 : ℕ) ∧ (2^21 : ℕ) * 1^21 ≤ 2^21 := by decide

#print axioms exact_shift_bound
#print axioms frontier_bound
end SuccessorPower
