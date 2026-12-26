import Mathlib.Tactic
namespace GlobalFive1052

theorem gaps (b c : ℚ)
    (h : (b=998390/1000000 ∧ c=998391/1000000) ∨
         (b=998570/1000000 ∧ c=998614/1000000) ∨
         (b=998640/1000000 ∧ c=998668/1000000)) :
    b < (1-1/2000000)*c := by
  rcases h with ⟨rfl,rfl⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩ <;> norm_num

theorem expansion (u v w : ℝ) (_hu : 0 ≤ u) (hv : 0 ≤ v)
    (incoming : (1-3/100000000)^2*u ≤ w)
    (outgoing : w ≤ (1-1/2000000)*v) :
    (1+1/2500000)*u ≤ v := by
  linarith

theorem balance (u v w : ℝ) (_hu : 0 ≤ u) (hv : 0 ≤ v)
    (incoming : (1-3/100000000)^2*u ≤ w)
    (outgoing : w ≤ (1-1/2000000)*u+4*v) :
    u ≤ 10000000*v := by
  linarith

theorem small_edge (s r k w : ℝ) (hk : 0 < k)
    (h1 : k*r ≤ w) (h2 : w ≤ s+1) : r ≤ (s+1)/k := by
  rw [le_div_iff₀ hk]
  linarith

#print axioms gaps
#print axioms expansion
#print axioms balance
#print axioms small_edge
end GlobalFive1052
