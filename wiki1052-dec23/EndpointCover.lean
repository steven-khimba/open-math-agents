import Mathlib.Tactic
namespace EndpointCover1052

-- The class coordinate when the next multiplier is appended.
theorem next_coordinate (P R o : ℝ) (hp : 0 < P) (ho : 0 < o) :
    (R+P*o)/(P*o) = 1+(R/P)/o := by
  field_simp
  ring

-- The affine map for an already read suffix of denominator M.
theorem prepend_map (b M o t : ℝ) (hm : 0 < M) (ho : 0 < o) :
    b+(1+t/o)/M = (b+1/M)+t/(M*o) := by
  field_simp
  ring

theorem cover_tail (b M o t D : ℝ) (hm : 0 < M) (ho : 0 < o)
    (ht : 1 ≤ t) (ht' : t ≤ 2) (hd : 0 < D) (hc : D ≤ M*o) :
    b+1/M ≤ b+(1+t/o)/M ∧ b+(1+t/o)/M ≤ b+1/M+2/D := by
  rw [prepend_map b M o t hm ho]
  have h : 0 < t := by linarith
  constructor
  · exact le_add_of_nonneg_right (by positivity)
  · have hdiv : t/(M*o) ≤ 2/D := by
      rw [div_le_div_iff₀ (by positivity) hd]
      nlinarith
    linarith

theorem mod_three (x y o : ℕ) (e : y+1=o*x)
    (hx : x%3=1) (hy : y%3=1) : o%3=2 := by
  have h := congrArg (fun z : ℕ => z%3) e
  change (y+1)%3=o*x%3 at h
  rw [Nat.mul_mod, hx, Nat.mul_one, Nat.mod_mod] at h
  omega

#print axioms next_coordinate
#print axioms cover_tail
#print axioms mod_three
end EndpointCover1052
