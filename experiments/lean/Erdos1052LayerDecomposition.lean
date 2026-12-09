import Mathlib

/-!
Erdős 1052: the cyclotomic layer decomposition of `2^a + 1`.

For `a ≠ 0`,

    2^a + 1 = ∏ d ∈ divisors (2a), d ∤ a, Φ_d(2),

which is the factorisation behind `erdos1052-layer-count-of-a-new.md`
(the index set has `tau (oddpart a)` elements).  The elementary proof:
`∏_{d | n} Φ_d = X^n - 1` at `X = 2` gives `2^(2a) - 1` and `2^a - 1`; the
quotient is `2^a + 1`.
-/

open Polynomial

namespace OMA

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/da526503d3f38c6235460633ca3602316c2babba/proofs/Erdos977.erdos_977.variants.stewart.R1.H2.lean#L9-L31 (via LTS Wiki)
private lemma eval_cyclotomic_two_pos : ∀ n : ℕ, 0 < n → 0 < eval (2 : ℤ) (cyclotomic n ℤ) := by
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro hn
    have hprod : ∏ d ∈ n.divisors, eval (2 : ℤ) (cyclotomic d ℤ) = (2 : ℤ) ^ n - 1 := by
      have h := congr_arg (eval (2 : ℤ)) (prod_cyclotomic_eq_X_pow_sub_one hn ℤ)
      simpa [eval_prod] using h
    have hsplit : ∏ d ∈ n.divisors, eval (2 : ℤ) (cyclotomic d ℤ) =
        eval (2 : ℤ) (cyclotomic n ℤ) *
          ∏ d ∈ n.properDivisors, eval (2 : ℤ) (cyclotomic d ℤ) := by
      rw [← Nat.insert_self_properDivisors hn.ne', Finset.prod_insert (by simp)]
    have hprop_pos : 0 < ∏ d ∈ n.properDivisors, eval (2 : ℤ) (cyclotomic d ℤ) := by
      apply Finset.prod_pos
      intro d hd
      exact ih d (Nat.mem_properDivisors.mp hd).2 (Nat.pos_of_dvd_of_pos (Nat.mem_properDivisors.mp hd).1 hn)
    have hrhs_pos : (0 : ℤ) < (2 : ℤ) ^ n - 1 := by
      have : (2 : ℤ) ≤ (2 : ℤ) ^ n := by
        calc (2 : ℤ) = (2 : ℤ) ^ 1 := by ring
          _ ≤ (2 : ℤ) ^ n := pow_le_pow_right₀ (by norm_num) hn
      omega
    rw [hsplit] at hprod
    nlinarith

/-- Each cyclotomic layer factor of `2^a + 1` is a positive integer. -/
theorem layer_factor_pos {a d : ℕ} (ha : a ≠ 0) (hd : d ∈ Nat.divisors (2 * a))
    (hnd : ¬ d ∣ a) : 0 < eval (2 : ℤ) (cyclotomic d ℤ) := by
  apply eval_cyclotomic_two_pos
  exact Nat.pos_of_dvd_of_pos (Nat.dvd_of_mem_divisors hd) (by positivity)

/-- The layer decomposition: `2^a + 1` is the product of `Φ_d(2)` over the
divisors `d` of `2a` that do not divide `a`. -/
theorem two_pow_add_one_eq_prod_layer_cyclotomic (a : ℕ) (ha : a ≠ 0) :
    (2 : ℤ) ^ a + 1
      = ∏ d ∈ (Nat.divisors (2 * a)).filter (fun d => ¬ d ∣ a),
          eval (2 : ℤ) (cyclotomic d ℤ) := by
  have h2a : 2 * a ≠ 0 := by positivity
  have hprod2a : ∏ d ∈ Nat.divisors (2 * a), eval (2 : ℤ) (cyclotomic d ℤ)
      = (2 : ℤ) ^ (2 * a) - 1 := by
    have h := congr_arg (eval (2 : ℤ)) (prod_cyclotomic_eq_X_pow_sub_one (n := 2 * a) (by positivity) ℤ)
    simpa [eval_prod] using h
  have hproda : ∏ d ∈ Nat.divisors a, eval (2 : ℤ) (cyclotomic d ℤ)
      = (2 : ℤ) ^ a - 1 := by
    have h := congr_arg (eval (2 : ℤ)) (prod_cyclotomic_eq_X_pow_sub_one (Nat.pos_of_ne_zero ha) ℤ)
    simpa [eval_prod] using h
  have hfilter : (Nat.divisors (2 * a)).filter (fun d => d ∣ a) = Nat.divisors a := by
    ext d
    simp only [Finset.mem_filter, Nat.mem_divisors]
    constructor
    · rintro ⟨-, hda⟩
      exact ⟨hda, ha⟩
    · rintro ⟨hda, -⟩
      exact ⟨⟨by rw [Nat.mul_comm]; exact dvd_mul_of_dvd_left hda 2, h2a⟩, hda⟩
  have hsplit := Finset.prod_filter_mul_prod_filter_not (Nat.divisors (2 * a))
    (fun d => d ∣ a) (fun d => eval (2 : ℤ) (cyclotomic d ℤ))
  rw [hfilter, hproda, hprod2a] at hsplit
  have hpos : (0 : ℤ) < 2 ^ a - 1 := by
    have h2le : (2 : ℤ) ≤ 2 ^ a := by
      calc (2 : ℤ) = 2 ^ 1 := by ring
        _ ≤ 2 ^ a := pow_le_pow_right₀ (by norm_num) (Nat.one_le_iff_ne_zero.mpr ha)
    omega
  have hpow : (2 : ℤ) ^ (2 * a) = (2 ^ a) ^ 2 := by
    rw [mul_comm 2 a, pow_mul, pow_two]
  rw [hpow] at hsplit
  have hcancel : (2 : ℤ) ^ a - 1 ≠ 0 := by omega
  have hkey : ((2 : ℤ) ^ a - 1)
        * (∏ d ∈ (Nat.divisors (2 * a)).filter (fun d => ¬ d ∣ a),
            eval (2 : ℤ) (cyclotomic d ℤ))
      = ((2 : ℤ) ^ a - 1) * (2 ^ a + 1) := by
    rw [hsplit]
    ring
  exact (mul_left_cancel₀ hcancel hkey).symm

end OMA
