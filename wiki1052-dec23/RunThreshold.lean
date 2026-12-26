import Mathlib.Tactic

namespace RunThreshold1052

-- S = sT. The clipped charge can have either sign.
def charge (S h : ℝ) : ℝ := min S (h-S) - max (S-h) 0
def reserve (S h : ℝ) : ℝ := S + max (S-h) 0

theorem leaf (S h : ℝ) : charge S h + reserve S h ≤ h := by
  unfold charge reserve
  linarith [min_le_right S (h-S)]

theorem unary (S h k : ℝ) (hS : 0 ≤ S) :
    charge S h + reserve S h ≤ min S (min h k) + reserve S k := by
  unfold charge reserve
  rcases le_total S (min h k) with hs|hs
  · rw [min_eq_left hs]
    linarith [min_le_left S (h-S), le_max_right (S-k) 0]
  · rw [min_eq_right hs]
    rcases le_total h k with hk|hk
    · rw [min_eq_left hk]
      linarith [min_le_right S (h-S), le_max_right (S-k) 0]
    · rw [min_eq_right hk]
      linarith [min_le_left S (h-S), le_max_left (S-k) 0]

theorem branch (S h k l : ℝ) :
    charge S h + reserve S h ≤ reserve S k + reserve S l := by
  unfold charge reserve
  linarith [min_le_left S (h-S), le_max_right (S-k) 0, le_max_right (S-l) 0]

theorem nonneg {S : ℝ} (hS : 0 ≤ S) (h : ℝ) : 0 ≤ reserve S h := by
  unfold reserve
  linarith [le_max_right (S-h) 0]

theorem pieces (S h : ℝ) :
    charge S h = min (2*S) h + min S h - 2*S := by
  unfold charge
  have hm : min S (h-S) = min (2*S) h - S := by
    rcases le_total S (h-S) with he|he
    · rw [min_eq_left he, min_eq_left (show 2*S ≤ h by linarith)]
      ring
    · rw [min_eq_right he, min_eq_right (show h ≤ 2*S by linarith)]
  rw [hm]
  rcases le_total S h with he|he
  · rw [min_eq_left he, max_eq_right (show S-h ≤ 0 by linarith)]
    ring
  · rw [min_eq_right he, max_eq_left (show 0 ≤ S-h by linarith)]
    ring

#print axioms leaf
#print axioms unary
#print axioms branch
#print axioms nonneg
#print axioms pieces
end RunThreshold1052
