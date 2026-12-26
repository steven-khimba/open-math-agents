import Mathlib.Tactic
namespace OddLayerCost1052

-- A nonempty layer with no extra inputs cannot regain its degree.
theorem degree_drop {A f M u v : ℚ} (hv : 0 < v) (hm : 0 < M)
    (ha : 3*A ≤ 2*M) (hf : 0 < f) (hmax : f < 3/2)
    (h : M*u = A*f*v) : u < v := by
  have h₁ : 3*A*f ≤ 2*M*f := mul_le_mul_of_nonneg_right ha hf.le
  have h₂ : M*f < M*(3/2) := mul_lt_mul_of_pos_left hmax hm
  have h₃ : A*f < M := by linarith
  apply lt_of_mul_lt_mul_left _ hm.le
  rw [h]
  exact mul_lt_mul_of_pos_right h₃ hv

-- The zero-degree-difference case uses an even numerator and an odd denominator.
theorem parity_gap {a b : ℕ} (ha : Even a) (hb : Odd b) :
    1 ≤ |(a:ℚ) - b| := by
  obtain ⟨i,hi⟩ := ha
  obtain ⟨j,hj⟩ := hb
  rcases le_or_gt i j with hij | hij
  · have hh : a+1 ≤ b := by omega
    have hh' : (a:ℚ)+1 ≤ b := by exact_mod_cast hh
    linarith [neg_le_abs ((a:ℚ)-b)]
  · have hh : b+1 ≤ a := by omega
    have hh' : (b:ℚ)+1 ≤ a := by exact_mod_cast hh
    linarith [le_abs_self ((a:ℚ)-b)]

-- Geometric decay along any longest path to a marked leaf.
theorem parent {x y i : ℚ} (hx : 3 ≤ x) (hi : 0 < i)
    (h : 2*y ≤ (x+1)*i) : 3*y ≤ 2*x*i := by
  nlinarith [mul_le_mul_of_nonneg_right hx hi.le]

-- Q = M δ, B = γ I. The error estimates imply a cost for QB.
theorem balanced {p Q B I m : ℚ} (hb : 1 ≤ B) (hi : I ≤ B)
    (hm : m ≤ 3*B) (hq : B ≤ 2*Q)
    (hp : p ≤ B*(6*(I+m)+4)) : p ≤ 56*Q*B := by
  have hb' : 0 ≤ B := by linarith
  calc
    p ≤ B*(6*(I+m)+4) := hp
    _ ≤ B*(28*B) := mul_le_mul_of_nonneg_left (by linarith) hb'
    _ ≤ 56*Q*B := by nlinarith [mul_le_mul_of_nonneg_right hq hb']

#print axioms degree_drop
#print axioms parity_gap
#print axioms parent
#print axioms balanced
end OddLayerCost1052
