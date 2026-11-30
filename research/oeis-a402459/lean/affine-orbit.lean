import Mathlib.Data.ZMod.Basic
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.Tactic.Ring

namespace TernaryDenominatorOrbit

/-- An additive orbit of prime order cannot fit in the lower half of the
residues, unless its residue modulo the spacing is zero. -/
theorem affine_orbit_escapes_half {p m a c : ℕ} [Fact p.Prime]
    (hm : 0 < m) (ha : 0 < a % m) (hc : ¬ p ∣ c) :
    ∃ h : ℕ, p*m < 2*((a+h*c*m) % (p*m)) := by
  have hp : p.Prime := Fact.out
  have hc0 : (c : ZMod p) ≠ 0 := fun hz => hc ((ZMod.natCast_eq_zero_iff c p).mp hz)
  let h := (((-1 : ZMod p) - ((a / m : ℕ) : ZMod p)) / c).val
  have hh : ((h : ℕ) : ZMod p) * c = -1 - ((a/m : ℕ) : ZMod p) := by
    dsimp [h]
    rw [ZMod.natCast_zmod_val, div_mul_cancel₀ _ hc0]
  let k := a/m + h*c
  have hq : k ≡ p-1 [MOD p] := by
    apply (ZMod.natCast_eq_natCast_iff k (p-1) p).mp
    dsimp [k]
    push_cast [show 1 ≤ p from hp.one_lt.le]
    rw [hh, ZMod.natCast_self]
    ring
  have hr : a%m < m := Nat.mod_lt _ hm
  have hqrem : k%p = p-1 := by
    change k%p = (p-1)%p at hq
    simpa [Nat.mod_eq_of_lt (show p-1<p by have := hp.two_le; omega)] using hq
  have hadd : (p-1)*m+m = p*m := by
    calc
      _ = ((p-1)+1)*m := by ring
      _ = p*m := by rw [show p-1+1=p by have := hp.two_le; omega]
  have hlt : a%m+(p-1)*m < p*m := by omega
  have he : a+h*c*m = a%m+m*k := by
    calc
      _ = (a%m+m*(a/m))+h*c*m := by rw [Nat.mod_add_div]
      _ = _ := by dsimp [k]; ring
  have hk : k = (p-1)+p*(k/p) := by rw [← hqrem, Nat.mod_add_div]
  have hres : a+h*c*m ≡ a%m+(p-1)*m [MOD p*m] := by
    rw [he, hk, show a%m+m*((p-1)+p*(k/p)) = a%m+(p-1)*m+(p*m)*(k/p) by ring]
    have hz : (p*m)*(k/p) ≡ 0 [MOD p*m] := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right _ _)
    exact hz.add_left (a%m+(p-1)*m)
  change (a+h*c*m)%(p*m) = (a%m+(p-1)*m)%(p*m) at hres
  rw [Nat.mod_eq_of_lt hlt] at hres
  refine ⟨h, ?_⟩
  rw [hres]
  have hpm := Nat.mul_le_mul_right m (show 1 ≤ p-1 by have := hp.two_le; omega)
  simp only [one_mul] at hpm
  omega

end TernaryDenominatorOrbit

#print axioms TernaryDenominatorOrbit.affine_orbit_escapes_half
