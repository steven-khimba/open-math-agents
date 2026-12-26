import Mathlib.Tactic
namespace KummerOrder1052

-- In the additive exponent of the character, a Galois automorphism
-- acts as multiplication by the odd residue t.
theorem flip (m b z : ℕ)
    (h : 2^m ∣ (2+4*b)*z) : 2^m ∣ 2*z := by
  have hc : Nat.Coprime (2^m) (1+2*b) := by
    apply Nat.Coprime.pow_left
    exact Nat.coprime_two_left.mpr (by rw [Nat.odd_iff]; omega)
  apply hc.dvd_of_dvd_mul_left
  convert h using 1
  ring

theorem flip_i (m z : ℕ) (h : 2^m ∣ (3+1)*z) : 2^m ∣ 4*z := h

theorem sign_pair {G : Type*} [Group G] (u : G) (hu : u^2=1) (j : ℕ) (hj : Odd j) :
    u*u^j=1 := by
  obtain ⟨k,hk⟩ := hj
  rw [hk,pow_succ,pow_mul,hu,one_pow,one_mul,← pow_two,hu]

-- The character on the one exceptional basis direction is determined by 17.
theorem exceptional {G : Type*} [CommGroup G] (x y z : G)
    (hx : x^2 = 1) (hz : z^2 = 1) (h : z = y*x^2) : y^2 = 1 := by
  rw [hx,mul_one] at h
  exact h ▸ hz

-- Descent for the two cyclotomic denominators.
theorem denominator {K : Type*} [Field K] (z : K)
    (h : 1-z ≠ 0) (h' : 1-z^2 ≠ 0) :
    8/(1-z)-8/(1-z^2)=8*z/(1-z^2) := by
  field_simp
  ring

theorem residue (x : ℕ) (ho : Odd x) (h : x % 16 ≠ 1) (h' : x % 16 ≠ 15) :
    x % 16 = 7 ∨ x % 16 = 9 ∨ x^2 % 16 = 9 := by
  rw [Nat.odd_iff] at ho
  rw [pow_two,Nat.mul_mod]
  have hx : x % 16 < 16 := Nat.mod_lt _ (by decide)
  interval_cases a : x % 16 <;> omega

theorem base41 : ((-2:ℤ)^10) % 41 = 40 := by decide
theorem base17 : ((-2:ℤ)^4) % 17 = 16 := by decide

#print axioms flip
#print axioms flip_i
#print axioms sign_pair
#print axioms exceptional
#print axioms denominator
#print axioms residue
#print axioms base41
#print axioms base17
end KummerOrder1052
