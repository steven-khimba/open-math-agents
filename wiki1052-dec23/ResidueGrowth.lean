import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Residue1052

theorem certificate (n : ℕ) (hn : 2 ≤ n) :
    0 ≤ 299*(n:ℝ)^2 - 1633*(n:ℝ) + 2208 := by
  by_cases he : n = 2
  · subst n; norm_num
  have h : (3:ℝ) ≤ n := by exact_mod_cast (show 3 ≤ n by omega)
  nlinarith [mul_nonneg (show 0 ≤ (n:ℝ)-3 by linarith)
    (show 0 ≤ 299*(n:ℝ)-736 by linarith)]

theorem rate (B y α u c : ℝ) (n : ℕ)
    (hy : 0 ≤ y) (ha : 0 ≤ α) (hc : 0 ≤ c)
    (hstep : y ≤ B+c) (hdiv : (n:ℝ)*y ≤ B)
    (h1 : u ≤ y) (h2 : u ≤ (n:ℝ)*α) :
    (1+8/15)*B + y + (8/15)*u ≤ (276/167)*(B+(8/15)*(y+α))+c := by
  by_cases hn : 2 ≤ n
  · have hk : (2:ℝ) ≤ n := by exact_mod_cast hn
    have pos : 0 < (n:ℝ) := by linarith
    have p := mul_nonneg (certificate n hn) hy
    have q := mul_le_mul_of_nonneg_left hdiv (le_of_lt pos)
    have r := mul_le_mul_of_nonneg_left h1 (show 0 ≤ 1336*(n:ℝ)-2208 by linarith)
    have s : 0 ≤ 299*B-297*y+2208*α-1336*u := by
      apply nonneg_of_mul_nonneg_right _ pos
      linarith
    linarith
  · have h : (n:ℝ) ≤ 1 := by exact_mod_cast (show n ≤ 1 by omega)
    have hu := mul_le_mul_of_nonneg_right h ha
    linarith

#print axioms certificate
#print axioms rate
end Residue1052
