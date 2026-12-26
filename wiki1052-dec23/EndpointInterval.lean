import Mathlib.Tactic
namespace EndpointInterval1052

theorem interval_step (P R o : ℕ) (hp : 0 < P) (ho : 2 ≤ o)
    (lo : P < R) (hi : R ≤ 2*P) :
    P*o < R+P*o ∧ R+P*o ≤ 2*(P*o) := by
  constructor <;> nlinarith

theorem separated (p u P R Q S h j : ℕ) (hp : 2 ≤ p) (hu : 0 < u)
    (hx : P < R) (hy : S ≤ 2*Q) (hq : 0 < Q) (hj : h < j) :
    P*u*p^h*S < Q*u*p^j*R := by
  have hh : 2*p^h ≤ p^j := by
    calc
      _ ≤ p*p^h := Nat.mul_le_mul_right _ hp
      _ = p^(h+1) := by rw [pow_succ, Nat.mul_comm]
      _ ≤ _ := Nat.pow_le_pow_right (by omega) hj
  have hz : 0 < p^h := by positivity
  calc
    _ ≤ P*u*p^h*(2*Q) := Nat.mul_le_mul_left _ hy
    _ = Q*u*(2*p^h)*P := by ring
    _ < Q*u*(2*p^h)*R := Nat.mul_lt_mul_of_pos_left hx (by positivity)
    _ ≤ _ := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hh)

theorem unique (p u P R Q S h j : ℕ) (hp : 2 ≤ p) (hu : 0 < u)
    (hp1 : 0 < P) (hq : 0 < Q) (hx : P < R) (hy : S ≤ 2*Q)
    (hx' : Q < S) (hy' : R ≤ 2*P)
    (he : P*u*p^h*S = Q*u*p^j*R) : h=j := by
  rcases lt_trichotomy h j with l|l|l
  · exact False.elim ((separated p u P R Q S h j hp hu hx hy hq l).ne he)
  · exact l
  · exact False.elim ((separated p u Q S P R j h hp hu hx' hy' hp1 l).ne he.symm)

#print axioms interval_step
#print axioms unique
end EndpointInterval1052
