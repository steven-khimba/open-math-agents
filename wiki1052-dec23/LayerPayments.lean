import Mathlib.Tactic
namespace LayerPayments1052

theorem cancellation {L V J A N : ℚ} (h : J ≠ 0) (hn : N ≠ 0)
    (ha : A = L*V/(J*N)) :
    A-1 = (L*V-J*N)/(J*N) := by
  rw [ha, sub_div, div_self (mul_ne_zero h hn)]

-- If two rational ratios have bounded denominator and lie very
-- close to one, then their cross-products cannot differ.
theorem collision (a b c d : ℕ)
    (h₁ : a*d < b*c+1) (h₂ : b*c < a*d+1) : a*d = b*c := by omega

theorem sep {u v J D : ℝ} (hv : 0 < v)
    (h : u ≤ 2*v) (hJ : J ≤ D) (hs : 0 ≤ J) : u*J ≤ 2*v*D :=
  (mul_le_mul_of_nonneg_right h hs).trans
    (mul_le_mul_of_nonneg_left hJ (by positivity))

theorem window {A R L δ : ℝ} (hd : 0 < δ)
    (ha : A=L*R) (hr : R = 1+δ)
    (he : |(L-1)*R| ≤ δ/2) : δ/2 ≤ A-1 ∧ A-1 ≤ 2*δ := by
  rw [abs_le] at he
  constructor <;> linarith

theorem terminal {A δ x : ℝ} (hx : 0 < x)
    (ha : 1/x ≤ A-1) (hb : A-1 ≤ 2*δ) : 1 ≤ 2*δ*x :=
  (div_le_iff₀ hx).mp (ha.trans hb)

#print axioms cancellation
#print axioms collision
#print axioms sep
#print axioms window
#print axioms terminal
-- The bound is for the denominator of the quotient, independently
-- of the denominators of the two ratios.
theorem quotient_gap (r s M : ℚ) (a b : ℕ)
    (hM : 0 < M) (hb : 0 < b) (hbM : (b:ℚ) ≤ M)
    (hs : 1 ≤ s) (h : |r-s| < 1 / M)
    (heq : r * b = s * a) : r = s := by
  have hdiff : |r-s| * b < 1 :=
    (mul_le_mul_of_nonneg_left hbM (abs_nonneg (r-s))).trans_lt
      ((lt_div_iff₀ hM).mp h)
  have hlo : -(1:ℚ) < (r-s) * b := by
    have ht := mul_le_mul_of_nonneg_right (neg_le_abs (r-s)) (Nat.cast_nonneg (α:=ℚ) b)
    linarith
  have hhi : (r-s) * b < 1 := by
    have ht := mul_le_mul_of_nonneg_right (le_abs_self (r-s)) (Nat.cast_nonneg (α:=ℚ) b)
    linarith
  have hab : a = b := by
    rcases lt_trichotomy a b with hlt | eq | hgt
    · have hcast : (a:ℚ)+1 ≤ b := by exact_mod_cast Nat.succ_le_of_lt hlt
      nlinarith
    · exact eq
    · have hcast : (b:ℚ)+1 ≤ a := by exact_mod_cast Nat.succ_le_of_lt hgt
      nlinarith
  rw [hab] at heq
  exact mul_right_cancel₀ (by exact_mod_cast hb.ne') heq

#print axioms quotient_gap
end LayerPayments1052
