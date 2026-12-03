import Mathlib

namespace Erdos1052

/-- A prefix denominator that has not reached the accuracy scale needs a
visible amount of gain from its unprocessed vertices. -/
theorem prefix_gap_le_remaining_gain {A G R delta separation : ℝ}
    (hprefix : A ≤ G) (hseparate : separation ≤ |R - A|)
    (hfull : |G - R| ≤ delta) (hdelta : delta ≤ separation / 2) :
    separation / 2 ≤ G - A := by
  have hnear := abs_le.mp hfull
  have h : |R - A| ≤ delta + (G - A) := abs_le.mpr ⟨by linarith, by linarith⟩
  linarith

/-- Before the gain-accuracy cutoff, updating a prefix product by at most
its square gives a uniform iterated-exponential cap. -/
theorem prefix_product_upper (D : ℕ → ℝ) (c : ℝ) (hc : 0 ≤ c)
    (hzero : D 0 ≤ 1) (hnonneg : ∀ i, 0 ≤ D i)
    {n : ℕ} (hstep : ∀ i < n, D (i + 1) ≤ c * (D i) ^ 2) :
    D n ≤ c ^ (2 ^ n - 1 : ℕ) := by
  induction n with
  | zero => simpa using hzero
  | succ n ih =>
      have prev := ih (fun i hi => hstep i (Nat.lt_succ_of_lt hi))
      have hn : 1 ≤ (2 : ℕ) ^ n := Nat.one_le_pow n 2 (by decide)
      have he : (2 : ℕ) ^ (n + 1) - 1 = (2 ^ n - 1) * 2 + 1 := by
        rw [pow_succ]
        omega
      calc
        D (n + 1) ≤ c * D n ^ 2 := hstep n (Nat.lt_succ_self n)
        _ ≤ c * (c ^ (2 ^ n - 1 : ℕ)) ^ 2 :=
          mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (hnonneg n) prev _) hc
        _ = _ := by
          rw [he, pow_add, pow_mul, pow_one]
          ring

end Erdos1052

#print axioms Erdos1052.prefix_gap_le_remaining_gain
#print axioms Erdos1052.prefix_product_upper
