import Mathlib.Tactic
namespace ThreeChains1052

theorem retained {A B D : ℝ} (hB : 2*512/513 ≤ B)
    (hd : D ≤ 9/2999) (ha : B*(1-D) ≤ A) : 2*994/1000 < A := by
  calc
    _ < (2*512/513:ℝ)*(1-9/2999) := by norm_num
    _ ≤ B*(1-D) := mul_le_mul hB (by linarith) (by norm_num) (by linarith)
    _ ≤ A := ha

theorem bands (k : ℕ) (h : 0 < k) (hu : k < 32) :
    k%2=1 ∨ k%4=2 ∨ k%8=4 ∨ k%16=8 ∨ k=16 := by omega

theorem lower (e : ℕ) (he : 0 < e) (h : 6*73^31*293 ∣ e) :
    10^61 < e := by
  exact lt_of_lt_of_le (by norm_num : (10:ℕ)^61 < 6*73^31*293) (Nat.le_of_dvd he h)

#print axioms retained
#print axioms bands
#print axioms lower
end ThreeChains1052
