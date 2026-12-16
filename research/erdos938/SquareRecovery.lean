import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace E938
variable {K : Type*} [CommRing K] [LinearOrder K] [IsStrictOrderedRing K]

/-- Errors in the two real square roots, with S = b^(3/2), R = 1/L. -/
theorem square_recovery (U L R S a c e f : K)
    (he : S*a = U-e) (hf : S*c = L*U-f) :
    S*(c-R*a) = (L-R)*U + (R*e-f) ∧
    S*(c-L*a) = L*e-f := by
  constructor
  · linarith only [hf, congrArg (fun z : K => R*z) he]
  · linarith only [hf, congrArg (fun z : K => L*z) he]

omit [LinearOrder K] [IsStrictOrderedRing K] in
theorem square_difference (W U S beta d : K)
    (h : S*beta = W*U + d) :
    W^2*U^2 - S^2*beta^2 = -d*(2*W*U+d) := by
  rw [← mul_pow, ← mul_pow, h]
  ring

/-- Cancellation of the projective common ideal and of the other embedding.
H is the multiplicative height, A the permitted loss, T the second maximum.
Numerical constants may be absorbed into A. -/
theorem square_cancellation (H G A L U T b : K)
    (lower : L^2*U^2*T ≤ H*G)
    (upper : b*(H*G) ≤ A*(L^4*U)*(L*U*T))
    (hb : 0 ≤ b) (hp : 0 < L^2*U^2*T) :
    b ≤ A*L^3 := by
  apply le_of_mul_le_mul_right _ hp
  calc
    _ ≤ b*(H*G) := mul_le_mul_of_nonneg_left lower hb
    _ ≤ _ := upper
    _ = _ := by ring

#print axioms square_recovery
#print axioms square_difference
#print axioms square_cancellation
end E938
