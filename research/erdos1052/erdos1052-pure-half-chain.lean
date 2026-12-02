import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The modular and algebraic obstruction for the chain forced by a pure split half. -/

namespace OMA.Erdos1052PureHalf

-- Adapted from the private `pow_period` lemma in the A214791 proof (PR #119795).
private theorem pow_period (base modulus step start : ℕ)
    (anchor : base ^ (start + step) % modulus = base ^ start % modulus) (k : ℕ) :
    base ^ (start + step + k) % modulus = base ^ (start + k) % modulus := by
  rw [Nat.pow_add base (start + step) k, Nat.pow_add base start k, Nat.mul_mod, anchor,
    ← Nat.mul_mod]

private theorem pow_two_mod_eleven (n : ℕ) : 2 ^ n % 11 = 2 ^ (n % 10) % 11 := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hn : n < 10
    · rw [Nat.mod_eq_of_lt hn]
    · obtain ⟨k, rfl⟩ : ∃ k, n = 10 + k := ⟨n - 10, by omega⟩
      have hperiod := pow_period 2 11 10 0 (by decide) k
      simp only [zero_add] at hperiod
      rw [hperiod, show (10 + k) % 10 = k % 10 by omega]
      exact ih k (by omega)

def vertex (B i : ℕ) : ℕ := (2 ^ B - 1) * 2 ^ (i + 1) + 1

private theorem small_residue_table :
    ∀ r : Fin 10, r.val ≠ 0 → ∃ j : Fin 10, vertex r.val j.val % 11 = 0 := by
  decide +kernel

private theorem vertex_mod_eleven (B i : ℕ) :
    (vertex B i : ZMod 11) = (vertex (B % 10) i : ZMod 11) := by
  have hpow : ((2 ^ B : ℕ) : ZMod 11) = ((2 ^ (B % 10) : ℕ) : ZMod 11) :=
    (ZMod.natCast_eq_natCast_iff' _ _ _).mpr (pow_two_mod_eleven B)
  simp only [vertex, Nat.cast_add, Nat.cast_mul, Nat.cast_one,
    Nat.cast_sub (one_le_pow₀ (by decide : 1 ≤ (2 : ℕ)))]
  rw [hpow]

theorem ten_dvd_of_prime_prefix {B : ℕ} (hB : 9 ≤ B)
    (hprime : ∀ i ≤ B, (vertex B i).Prime) : 10 ∣ B := by
  by_contra hn
  let r : Fin 10 := ⟨B % 10, Nat.mod_lt _ (by decide)⟩
  have hr : r.val ≠ 0 := by
    intro h
    exact hn (Nat.dvd_of_mod_eq_zero h)
  obtain ⟨i, hi⟩ := small_residue_table r hr
  have hcast : (vertex B i : ZMod 11) = 0 := by
    rw [vertex_mod_eleven]
    exact (ZMod.natCast_eq_zero_iff _ _).mpr (Nat.dvd_of_mod_eq_zero hi)
  have hdvd : 11 ∣ vertex B i := (ZMod.natCast_eq_zero_iff _ _).mp hcast
  have hiB : i.val ≤ B := by omega
  have hp := hprime i hiB
  have hbpow : 2 ^ 9 ≤ (2 : ℕ) ^ B := Nat.pow_le_pow_right (by decide) hB
  have hv : 11 < vertex B i := by
    have htwo : 1 ≤ (2 : ℕ) ^ (i.val + 1) := one_le_pow₀ (by decide)
    unfold vertex
    nlinarith [Nat.sub_add_cancel (one_le_pow₀ (by decide : 1 ≤ (2 : ℕ)) : 1 ≤ 2 ^ B)]
  exact (ne_of_lt hv) ((Nat.prime_dvd_prime_iff_eq (by decide) hp).mp hdvd)

private theorem fifth_power_factor (y : ℤ) :
    y ^ 2 - y + 1 ∣ (y ^ 5 - 1) * y ^ 5 + 1 := by
  refine ⟨y ^ 8 + y ^ 7 - y ^ 5 - y ^ 4 - y ^ 3 + y + 1, ?_⟩
  ring

theorem penultimate_not_prime {B : ℕ} (hB : 5 ≤ B) (hfive : 5 ∣ B) :
    ¬ (vertex B (B - 1)).Prime := by
  obtain ⟨k, hBk⟩ := hfive
  have hk : 1 ≤ k := by omega
  let y : ℕ := 2 ^ k
  have hy : 2 ≤ y := by simpa [y] using (Nat.pow_le_pow_right (by decide : 0 < 2) hk)
  have hpow : 2 ^ B = y ^ 5 := by rw [hBk, Nat.mul_comm, pow_mul]
  have hexp : B - 1 + 1 = B := by omega
  have hvertex : vertex B (B - 1) = (y ^ 5 - 1) * y ^ 5 + 1 := by
    rw [vertex, hexp, hpow]
  have htwo : y ≤ y ^ 2 := by nlinarith
  have hone : 1 ≤ y ^ 5 := one_le_pow₀ (by omega)
  let d : ℕ := y ^ 2 - y + 1
  have hdvdZ : (d : ℤ) ∣ ((vertex B (B - 1) : ℕ) : ℤ) := by
    rw [hvertex]
    push_cast [d, Nat.cast_sub htwo, Nat.cast_sub hone]
    exact fifth_power_factor y
  have hdvd : d ∣ vertex B (B - 1) := Int.natCast_dvd_natCast.mp hdvdZ
  have hd : 1 < d := by
    have : y < y ^ 2 := by nlinarith
    dsimp [d]
    omega
  have hlt : d < vertex B (B - 1) := by
    have hsmall : y ^ 2 ≤ y ^ 5 := Nat.pow_le_pow_right (by omega) (by decide)
    have hyfive : 2 ≤ y ^ 5 := by nlinarith
    have hprod : y ^ 5 - 1 ≤ (y ^ 5 - 1) * y ^ 5 := by nlinarith
    rw [hvertex]
    dsimp [d]
    omega
  intro hp
  have h := (Nat.dvd_prime hp).mp hdvd
  omega

private theorem no_long_prime_chain {B : ℕ} (hB : 9 ≤ B) :
    ¬ ∀ i ≤ B, (vertex B i).Prime := by
  intro hprime
  have hten := ten_dvd_of_prime_prefix hB hprime
  exact penultimate_not_prime (by omega) (dvd_trans (by decide : 5 ∣ 10) hten)
    (hprime (B - 1) (by omega))

private theorem small_chain_table :
    ∀ B : Fin 9, 2 ≤ B.val → ∃ i : Fin 9, i.val ≤ B.val ∧ ¬ (vertex B.val i.val).Prime := by
  decide +kernel

theorem no_prime_chain {B : ℕ} (hB : 2 ≤ B) :
    ¬ ∀ i ≤ B, (vertex B i).Prime := by
  intro hprime
  by_cases h : 9 ≤ B
  · exact no_long_prime_chain h hprime
  · obtain ⟨i, hi, hcomp⟩ := small_chain_table ⟨B, by omega⟩ hB
    exact hcomp (hprime i hi)

end OMA.Erdos1052PureHalf

#print axioms OMA.Erdos1052PureHalf.no_prime_chain
