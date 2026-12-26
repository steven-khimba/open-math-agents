import Mathlib.Tactic
namespace ExitMass1052

theorem positive_gap {q J k M : ℕ} (hq : 1 ≤ q)
    (h : M * q^J < 2 * q^k) (hm : 2 ≤ M) : J < k := by
  by_contra! hle
  have hh : q^k ≤ q^J := Nat.pow_le_pow_right hq hle
  exact (not_le_of_gt h) (Nat.mul_le_mul hm hh)

theorem localise {q V B : ℝ} {d : ℕ} (hq : 0 < q)
    (hd : 1 ≤ d) (hb : 0 ≤ B)
    (h : V ≤ q^d * (1+B/q)) : V ≤ (q+B)^d := by
  have h1 : 1 ≤ 1+B/q := le_add_of_nonneg_right (div_nonneg hb hq.le)
  have h2 := pow_le_pow_right₀ h1 hd
  rw [pow_one] at h2
  have he : q*(1+B/q)=q+B := by field_simp
  calc
    _ ≤ q^d * (1+B/q)^d := h.trans (mul_le_mul_of_nonneg_left h2 (by positivity))
    _ = _ := by rw [← mul_pow, he]

theorem width {q r V B : ℝ} {d : ℕ} (hq : 0 < q)
    (hb : 0 ≤ B)
    (hu : V ≤ (q+B)^d) (hl : r^d < V) : r < q+B := by
  by_contra! hn
  exact (not_le_of_gt (hl.trans_le hu)) (pow_le_pow_left₀ (by positivity) hn d)

theorem suffix_weight {q w : ℝ} (hw : 1 ≤ w)
    (hsmall : w ≤ q) : 1 / w ≥ 1 / q := by gcongr

end ExitMass1052
#print axioms ExitMass1052.positive_gap
#print axioms ExitMass1052.localise
#print axioms ExitMass1052.width
#print axioms ExitMass1052.suffix_weight
