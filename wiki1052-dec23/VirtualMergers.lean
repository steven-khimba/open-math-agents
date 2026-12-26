import Mathlib.Tactic
namespace VirtualMergers1052

theorem virtual_payment (v d r q : ℕ) (hr : Odd r) (h : q ∣ v^d+1) :
    q ∣ v^(d*r)+1 := by
  refine dvd_trans h ?_
  rw [pow_mul]
  simpa only [one_pow] using hr.nat_add_dvd_pow_add_pow (v^d) 1

-- The cost along an edge when a nonsplit column is rounded up.
theorem lost_bits {a e l b : ℝ} (h : (e-a)*l ≤ b) :
    e*l ≤ a*l+b := by linarith

-- Exact weighted valuation remaining after rounding.
theorem residual {ι : Type} (s : Finset ι) (c a r : ι → ℚ) (b z : ℚ)
    (h : b + ∑ i ∈ s, c i * r i = z) :
    b + ∑ i ∈ s, c i * a i - z = -∑ i ∈ s, c i * (r i-a i) := by
  simp only [mul_sub, Finset.sum_sub_distrib]
  linarith

theorem strict_loss {a e c : ℚ} (h : a < e) (hc : 0 < c) :
    c*a - c*e < 0 := sub_neg.mpr (mul_lt_mul_of_pos_left h hc)

-- All external valuations are nonnegative in the putative balanced product.
theorem outside {u v t b : ℝ} (hv : |v| ≤ b)
    (h : u+v=t) : u+|v| ≤ t+2*b := by
  linarith [(abs_le.mp hv).1]

-- The contradiction for a strictly positive integer gap.
theorem impossible (u w : ℕ) (h : w < u) (B : ℝ)
    (hw : (w:ℝ) ≤ B) (hB : 0 < B)
    (hg : (u:ℝ) - w < (w:ℝ)/B) : False := by
  have hh : (w:ℝ)+1 ≤ u := by exact_mod_cast Nat.succ_le_of_lt h
  linarith [(div_le_one hB).mpr hw]

#print axioms virtual_payment
#print axioms lost_bits
#print axioms residual
#print axioms strict_loss
#print axioms outside
#print axioms impossible
end VirtualMergers1052
