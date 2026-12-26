import Mathlib.Tactic
namespace RateReturn1052

-- Conjugate valuations agree in a finite normal extension of a henselian
-- field. In a hypothetical immediate extension, approximate the element
-- by a ground-field scalar and average the conjugates.
theorem trace_descent {K : Type*} [Field K] (v : K → ℝ)
    (ultra : ∀ a b, a ≠ 0 → b ≠ 0 → a+b ≠ 0 → min (v a) (v b) ≤ v (a+b))
    (x c : K) (hx : x ≠ 0) (hc : c ≠ 0) (hd : x-c ≠ 0)
    (close : v x < v (x-c)) (avg : v (x-c) ≤ v c) : False := by
  have h := ultra (x-c) c hd hc (by simpa using hx)
  rw [sub_add_cancel, min_eq_left avg] at h
  exact (not_lt_of_ge h) close

theorem finite_filter (s : Finset ℚ) (u : ℚ) (hu : u ∈ s) :
    ∏ j ∈ s, (u-j) = 0 := by
  exact Finset.prod_eq_zero hu (sub_self u)

theorem rate_line (u v w A B C D : ℝ)
    (h : v = A+B*u) (g : w=C+D*u) :
    D*(v-A) = B*(w-C) := by rw [h,g]; ring

#print axioms trace_descent
#print axioms finite_filter
#print axioms rate_line
end RateReturn1052
