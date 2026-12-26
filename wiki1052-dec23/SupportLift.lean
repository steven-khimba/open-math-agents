import Mathlib.Tactic
import Mathlib.NumberTheory.Multiplicity

namespace SupportLift1052

theorem detect (m : ℕ) (l : List ℕ) (h : 1 < l.prod)
    (ht : padicValNat 2 (l.prod - 1) ≤ m) :
    ∃ r ∈ l, padicValNat 2 (r - 1) ≤ m ∨ r ≤ 1 := by
  by_contra! hn
  have aux : ∀ L : List ℕ, (∀ r ∈ L, m < padicValNat 2 (r - 1) ∧ 1 < r) →
      (L.prod : ZMod (2^(m+1))) = 1 := by
    intro L
    induction L with
    | nil => simp
    | cons r rs ih =>
      intro hall
      obtain ⟨hr,hr'⟩ := hall r (by simp)
      have hd : 2^(m+1) ∣ r - 1 := (padicValNat_dvd_iff_le (by omega)).mpr hr
      have hz := (ZMod.natCast_eq_zero_iff _ _).mpr hd
      rw [Nat.cast_sub (by omega), Nat.cast_one, sub_eq_zero] at hz
      rw [List.prod_cons,Nat.cast_mul,hz,one_mul]
      exact ih (fun x hx => hall x (by simp [hx]))
  have hz := aux l hn
  have hd : 2^(m+1) ∣ l.prod - 1 := by
    apply (ZMod.natCast_eq_zero_iff _ _).mp
    rw [Nat.cast_sub (by omega),Nat.cast_one,hz,sub_self]
  have := (padicValNat_dvd_iff_le (by omega)).mp hd
  omega

theorem witness (q s u : ℕ) (hq : 1 < q) (ho : ¬2 ∣ q)
    (hs : 0 < s) (hu : q^(2^s)+1 = 2*u) :
    ∃ r ∈ u.primeFactorsList, padicValNat 2 (r-1) + 2 ≤
        padicValNat 2 (q+1) + padicValNat 2 (q-1) + s := by
  have hp : 1 < q^(2^s) := one_lt_pow₀ hq (by positivity)
  have he : Even (2^s : ℕ) := Even.pow_of_ne_zero (by decide : Even (2:ℕ)) hs.ne'
  have ht := padicValNat.pow_two_sub_one hq ho (by positivity) he
  rw [padicValNat.prime_pow, show q^(2^s)-1 = 2*(u-1) by omega,
      padicValNat.mul (by decide) (by omega), padicValNat.self (by decide)] at ht
  have hl := Nat.prod_primeFactorsList (n:=u) (by omega)
  obtain ⟨r, hr, h⟩ := detect (padicValNat 2 (u-1)) u.primeFactorsList
    (by omega) (by rw [hl])
  have := (Nat.prime_of_mem_primeFactorsList hr).one_lt
  exact ⟨r,hr,by omega⟩

#print axioms witness
end SupportLift1052
