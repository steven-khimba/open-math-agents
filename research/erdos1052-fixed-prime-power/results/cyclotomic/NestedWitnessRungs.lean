import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Erdos1052

/-- The j-th root on a unit-gap path beginning at the Mersenne leaf of exponent a+1. -/
def unitRung (a j : ℕ) : ℕ := 1 + 2^(j+1) * (2^a-1)

private theorem rung_cast (a j m : ℕ) : (unitRung a j : ZMod m) =
    1 + 2^(j+1) * (2^a-1) := by
  have hp : 1 ≤ (2 : ℕ)^a := Nat.one_le_of_lt (by positivity)
  simp [unitRung, Nat.cast_sub hp]

private theorem divisible_rung {a j m : ℕ}
    (ha : (2 : ZMod m)^a = -1) (hj : (2 : ZMod m)^(j+2) = 1) :
    m ∣ unitRung a j := by
  apply (ZMod.natCast_eq_zero_iff _ _).mp
  rw [rung_cast, ha]
  rw [pow_succ (2 : ZMod m) (j+1)] at hj
  calc
    _ = 1 - (2 : ZMod m)^(j+1) * 2 := by ring
    _ = 0 := by rw [hj, sub_self]

private theorem composite_of_proper_dvd {m n : ℕ}
    (hm : 1 < m) (hmn : m < n) (hdvd : m ∣ n) : ¬ n.Prime := by
  intro hp
  rcases hp.eq_one_or_self_of_dvd _ hdvd with h | h <;> omega

private theorem rung_zero (a : ℕ) : unitRung a 0 = 2^(a+1)-1 := by
  have hp : 1 ≤ (2 : ℕ)^a := Nat.one_le_of_lt (by positivity)
  unfold unitRung
  rw [pow_succ]
  norm_num only [zero_add, pow_one]
  omega

/-- A nontrivial initial Mersenne unit-gap path of length a-1 contains a composite rung. -/
theorem exists_composite_unitRung {a : ℕ} (ha : 6 ≤ a) :
    ∃ j < a, ¬ (unitRung a j).Prime := by
  obtain ⟨t,k,hk,hak⟩ := Nat.exists_eq_two_pow_mul_odd (by omega : a ≠ 0)
  by_cases hk1 : k = 1
  · have hat : a = 2^t := by simpa [hk1] using hak
    rcases Nat.even_or_odd t with ht | ht
    · obtain ⟨n,hn⟩ := ht
      have hn' : 1 ≤ n := by
        by_contra! h
        have : n = 0 := by omega
        subst n
        norm_num at hn
        simp [hn] at hat
        omega
      have hfour : ∀ i : ℕ, (4 : ZMod 12)^(i+1) = 4 := by
        intro i
        induction i with
        | zero => norm_num
        | succ i ih => rw [show i+1+1 = (i+1)+1 by omega, pow_succ, ih]; decide
      have hmod : (a : ZMod 12) = 4 := by
        rw [hat, Nat.cast_pow, show t = 2 * ((n-1)+1) by omega, pow_mul]
        change ((2 : ZMod 12)^2)^((n-1)+1) = 4
        rw [show (2 : ZMod 12)^2 = 4 by decide]
        exact hfour (n-1)
      have hm : a % 12 = 4 := (ZMod.natCast_eq_natCast_iff' a 4 12).mp hmod
      have hp : (2 : ZMod 13)^a = 3 := by
        conv_lhs => rw [show a = 12*(a/12)+4 by omega, pow_add, pow_mul]
        rw [show (2 : ZMod 13)^12 = 1 by decide, one_pow, one_mul]
        decide
      refine ⟨4, by omega, composite_of_proper_dvd (m:=13) (by decide) ?_ ?_⟩
      · have : 2^6 ≤ 2^a := Nat.pow_le_pow_right (by decide) ha
        norm_num [unitRung] at *
        omega
      · apply (ZMod.natCast_eq_zero_iff _ _).mp
        rw [rung_cast, hp]
        decide
    · have hmod : (a : ZMod 3) = -1 := by
        rw [hat, Nat.cast_pow]
        change (2 : ZMod 3)^t = -1
        rw [show (2 : ZMod 3) = -1 by decide, ht.neg_one_pow]
      have h3 : 3 ∣ a+1 := by
        apply (ZMod.natCast_eq_zero_iff _ _).mp
        rw [Nat.cast_add, hmod, Nat.cast_one, neg_add_cancel]
      obtain ⟨u,hu⟩ := h3
      have hpow : (2 : ZMod 7)^(a+1) = 1 := by
        rw [hu, pow_mul, show (2 : ZMod 7)^3 = 1 by decide, one_pow]
      refine ⟨0, by omega, composite_of_proper_dvd (m:=7) (by decide) ?_ ?_⟩
      · rw [rung_zero]
        have : 2^6 ≤ 2^(a+1) := Nat.pow_le_pow_right (by decide) (by omega)
        omega
      · apply (ZMod.natCast_eq_zero_iff _ _).mp
        have hb : 1 ≤ (2 : ℕ)^(a+1) := Nat.one_le_of_lt (by positivity)
        rw [rung_zero, Nat.cast_sub hb, Nat.cast_pow]
        change (2 : ZMod 7)^(a+1) - 1 = 0
        rw [hpow, sub_self]
  · let d := 2^t
    have hd : 1 ≤ d := Nat.one_le_of_lt (by dsimp [d]; positivity)
    have hk3 : 3 ≤ k := by obtain ⟨u,hu⟩ := hk; omega
    have ha' : a = d*k := hak
    have hda : 3*d ≤ a := by rw [ha', mul_comm 3 d]; exact Nat.mul_le_mul_left d hk3
    have hlt : d < a := by omega
    let m := 2^d+1
    have hm : 1 < m := by
      have hp : 0 < (2 : ℕ)^d := by positivity
      dsimp [m]; omega
    have hpow : (2 : ZMod m)^d = -1 := by
      have hz := ZMod.natCast_self m
      change ((2^d+1 : ℕ) : ZMod m) = 0 at hz
      rw [Nat.cast_add, Nat.cast_pow, Nat.cast_one] at hz
      change (2 : ZMod m)^d + 1 = 0 at hz
      calc
        _ = ((2 : ZMod m)^d + 1) - 1 := by ring
        _ = -1 := by rw [hz]; ring
    have hpa : (2 : ZMod m)^a = -1 := by rw [ha', pow_mul, hpow, hk.neg_one_pow]
    let j := 2*d-2
    have hj : (2 : ZMod m)^(j+2) = 1 := by
      rw [show j+2 = d*2 by dsimp [j]; omega, pow_mul, hpow]
      ring
    refine ⟨j, by dsimp [j]; omega, composite_of_proper_dvd hm ?_ (divisible_rung hpa hj)⟩
    have hp : 2^d < 2^a := Nat.pow_lt_pow_right (by decide) hlt
    have htwo : 2 ≤ 2^(j+1) := by
      simpa using Nat.pow_le_pow_right (n:=2) (by decide) (show 1 ≤ j+1 by omega)
    have hda₂ : 2 ≤ 2^d := by
      simpa using Nat.pow_le_pow_right (n:=2) (by decide) hd
    unfold unitRung m
    have hmono : 2*(2^a-1) ≤ 2^(j+1)*(2^a-1) := Nat.mul_le_mul_right _ htwo
    omega


/-- Center the labels of a neutral unary path by subtracting one. -/
def centeredChain : List ℕ → ℕ → ℕ
  | [], z => z
  | b :: rest, z => centeredChain rest (2^b*z + (2^b-2))

private theorem centeredChain_decompose (gaps : List ℕ) (z : ℕ) :
    centeredChain gaps z = 2^gaps.sum * z + centeredChain gaps 0 := by
  induction gaps generalizing z with
  | nil => simp [centeredChain]
  | cons b rest ih =>
    simp only [centeredChain, List.sum_cons]
    rw [ih (2^b*z + (2^b-2)), ih (2^b*0 + (2^b-2)), pow_add]
    ring

private theorem centeredChain_zero_of_units {gaps : List ℕ}
    (h : ∀ b ∈ gaps, b = 1) : centeredChain gaps 0 = 0 := by
  induction gaps with
  | nil => rfl
  | cons b rest ih =>
    have hb : b = 1 := h b (by simp)
    have hr : ∀ k ∈ rest, k = 1 := fun k hk => h k (by simp [hk])
    simp [centeredChain, hb, ih hr]

private theorem units_of_centeredChain_zero {gaps : List ℕ}
    (hpos : ∀ b ∈ gaps, 1 ≤ b) (hzero : centeredChain gaps 0 = 0) :
    ∀ b ∈ gaps, b = 1 := by
  induction gaps with
  | nil => simp
  | cons b rest ih =>
    have hb : 1 ≤ b := hpos b (by simp)
    have hrest : ∀ k ∈ rest, 1 ≤ k := fun k hk => hpos k (by simp [hk])
    have hz : 2^rest.sum * (2^b-2) + centeredChain rest 0 = 0 := by
      simpa only [centeredChain, mul_zero, zero_add, centeredChain_decompose rest (2^b-2)] using hzero
    have htail : centeredChain rest 0 = 0 := by omega
    have htwo : 2^b ≤ 2 := by
      have hp : 2^rest.sum * (2^b-2) = 0 := by omega
      have hpow : 2^rest.sum ≠ 0 := by positivity
      rcases Nat.mul_eq_zero.mp hp with hf | hd
      · exact (hpow hf).elim
      · omega
    have hb1 : b = 1 := by
      by_contra hb1
      have hlt : 1 < b := by omega
      have hpow : 2^1 < 2^b := Nat.pow_lt_pow_right (by decide) hlt
      omega
    intro k hk
    rcases List.mem_cons.mp hk with rfl | hk
    · exact hb1
    · exact ih hrest htail k hk

private theorem sum_of_units {gaps : List ℕ} (h : ∀ b ∈ gaps, b = 1) : gaps.sum = gaps.length := by
  induction gaps with
  | nil => simp
  | cons b rest ih =>
    have hb : b = 1 := h b (by simp)
    have hr : ∀ k ∈ rest, k = 1 := fun k hk => h k (by simp [hk])
    simp [hb, ih hr, Nat.add_comm]

/-- The neutral unary path forced by the exact tripling quotient cannot consist of primes. -/
theorem no_prime_unitary_tripling_path {a : ℕ} (ha : 6 ≤ a) {gaps : List ℕ}
    (hpos : ∀ b ∈ gaps, 1 ≤ b) (hs : gaps.sum = a-1)
    (hterminal : centeredChain gaps (2^(a+1)-2) = 2^(2*a)-2^a)
    (hprime : ∀ j ≤ gaps.length, (1 + centeredChain (gaps.take j) (2^(a+1)-2)).Prime) :
    False := by
  have hbase : 2^(a-1) * (2^(a+1)-2) = 2^(2*a)-2^a := by
    rw [Nat.mul_sub_left_distrib, ← pow_add, show a-1 + (a+1) = 2*a by omega]
    rw [show (2 : ℕ)^(a-1) * 2 = 2^a by
      rw [← pow_succ, show a-1+1 = a by omega]]
  have hz : centeredChain gaps 0 = 0 := by
    rw [centeredChain_decompose, hs, hbase] at hterminal
    omega
  have hunits := units_of_centeredChain_zero hpos hz
  have hlength : gaps.length = a-1 := (sum_of_units hunits).symm.trans hs
  obtain ⟨j,hj,hcomposite⟩ := exists_composite_unitRung ha
  have hj' : j ≤ gaps.length := by omega
  have htake : ∀ b ∈ gaps.take j, b = 1 := fun b hb => hunits b (List.mem_of_mem_take hb)
  have hsum : (gaps.take j).sum = j := by simpa [List.length_take, min_eq_left hj'] using sum_of_units htake
  have hcenter : centeredChain (gaps.take j) (2^(a+1)-2) = 2^j*(2^(a+1)-2) := by
    rw [centeredChain_decompose, centeredChain_zero_of_units htake, hsum, add_zero]
  have hre : 2^j*(2^(a+1)-2) = 2^(j+1)*(2^a-1) := by
    rw [pow_succ 2 a, pow_succ 2 j]
    rw [show (2 : ℕ)^a * 2 - 2 = (2^a-1)*2 by omega]
    ac_rfl
  have hp := hprime j hj'
  rw [hcenter, hre] at hp
  exact hcomposite hp

end Erdos1052

#print axioms Erdos1052.exists_composite_unitRung

#print axioms Erdos1052.no_prime_unitary_tripling_path
