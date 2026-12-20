import Mathlib

/-!
# The `8/5` complement bound for at most two odd primes

Arithmetic core of the complement bound in bridge item 3 of
`erdos1052-followup/README.md` (`../erdos1052-dec19-three-primes.md`, §"Where
the large prime is forced"): if `T` consists of at most two distinct odd primes
and `X_p ≥ p`, then `∏_{p∈T}(1 + 1/X_p) ≤ (4/3)(6/5) = 8/5`.  Combined with
the single large prime's factor `1 + 1/B` this gives the paper's
`(8/5)(1+1/B)` bound used by
`Erdos1052AbundanceBridge.seed_abundance_of_complement_with_large`.
-/

open scoped BigOperators

namespace Erdos1052ComplementBound

/-- Pointwise: `X ≥ p` and `p ≥ 3` give `1 + 1/X ≤ 1 + 1/3`. -/
private theorem one_add_inv_le_four_thirds (p : ℕ) (X : ℝ)
    (hXpos : 0 < X) (hp3 : (3 : ℝ) ≤ p) (hXp : (p : ℝ) ≤ X) :
    1 + X⁻¹ ≤ (4 / 3 : ℝ) := by
  have h3X : (3 : ℝ) ≤ X := hp3.trans hXp
  have hinv := inv_anti₀ (by norm_num : (0 : ℝ) < 3) h3X
  norm_num at hinv ⊢
  linarith

/-- Pointwise variant with `p ≥ 5`: `1 + 1/X ≤ 1 + 1/5`. -/
private theorem one_add_inv_le_six_fifths (p : ℕ) (X : ℝ)
    (hXpos : 0 < X) (hp5 : (5 : ℝ) ≤ p) (hXp : (p : ℝ) ≤ X) :
    1 + X⁻¹ ≤ (6 / 5 : ℝ) := by
  have h5X : (5 : ℝ) ≤ X := hp5.trans hXp
  have hinv := inv_anti₀ (by norm_num : (0 : ℝ) < 5) h5X
  norm_num at hinv ⊢
  linarith

/-- At most two distinct odd primes contribute at most `8/5` to the
    unitary abundancy ratio. -/
theorem two_odd_primes_product_le (T : Finset ℕ) (X : ℕ → ℝ)
    (hcard : T.card ≤ 2)
    (hprime : ∀ p ∈ T, p.Prime ∧ p ≠ 2)
    (hXge : ∀ p ∈ T, (p : ℝ) ≤ X p)
    (hXpos : ∀ p ∈ T, 0 < X p) :
    ∏ p ∈ T, (1 + (X p)⁻¹) ≤ 8 / 5 := by
  classical
  interval_cases hc : T.card
  · have hT : T = ∅ := Finset.card_eq_zero.mp hc
    simp [hT]
    norm_num
  · rcases Finset.card_eq_one.mp hc with ⟨a, rfl⟩
    simp only [Finset.prod_singleton]
    have ha : a.Prime ∧ a ≠ 2 := hprime a (by simp)
    have hage : (a : ℝ) ≤ X a := hXge a (by simp)
    have hapos : 0 < X a := hXpos a (by simp)
    have ha3n : 3 ≤ a := by
      have h2 := ha.1.two_le
      omega
    have ha3 : (3 : ℝ) ≤ a := by exact_mod_cast ha3n
    have h := one_add_inv_le_four_thirds a (X a) hapos ha3 hage
    linarith
  · rcases Finset.card_eq_two.mp hc with ⟨a, b, hab, rfl⟩
    have ha : a.Prime ∧ a ≠ 2 := hprime a (by simp [hab])
    have hb : b.Prime ∧ b ≠ 2 := hprime b (by simp [hab])
    have hage : (a : ℝ) ≤ X a := hXge a (by simp [hab])
    have hbge : (b : ℝ) ≤ X b := hXge b (by simp [hab])
    have hapos : 0 < X a := hXpos a (by simp [hab])
    have hbpos : 0 < X b := hXpos b (by simp [hab])
    have ha3n : 3 ≤ a := by have := ha.1.two_le; omega
    have hb3n : 3 ≤ b := by have := hb.1.two_le; omega
    have ha3 : (3 : ℝ) ≤ a := by exact_mod_cast ha3n
    have hb3 : (3 : ℝ) ≤ b := by exact_mod_cast hb3n
    have hfa := one_add_inv_le_four_thirds a (X a) hapos ha3 hage
    have hfb := one_add_inv_le_four_thirds b (X b) hbpos hb3 hbge
    have hposfa : (1 : ℝ) ≤ 1 + (X a)⁻¹ := by have := inv_pos.mpr hapos; linarith
    have hposfb : (1 : ℝ) ≤ 1 + (X b)⁻¹ := by have := inv_pos.mpr hbpos; linarith
    have hlarge : (5 : ℕ) ≤ a ∨ 5 ≤ b := by
      by_contra h
      push_neg at h
      rcases ha.1.odd_of_ne_two ha.2 with ⟨ka, hka⟩
      rcases hb.1.odd_of_ne_two hb.2 with ⟨kb, hkb⟩
      omega
    rw [Finset.prod_insert (by simp [hab]), Finset.prod_singleton]
    rcases hlarge with hla | hlb
    · have ha5 : (5 : ℝ) ≤ a := by exact_mod_cast hla
      have hfa5 := one_add_inv_le_six_fifths a (X a) hapos ha5 hage
      nlinarith
    · have hb5 : (5 : ℝ) ≤ b := by exact_mod_cast hlb
      have hfb5 := one_add_inv_le_six_fifths b (X b) hbpos hb5 hbge
      nlinarith

/-- With one large prime (`X_q ≥ B`) and at most two others, the complement
    product is at most `(8/5)*(1 + 1/B)`: the paper's complement bound. -/
theorem three_odd_primes_complement_le (T : Finset ℕ) (X : ℕ → ℝ) (B : ℕ)
    (hcard : T.card ≤ 3)
    (hprime : ∀ p ∈ T, p.Prime ∧ p ≠ 2)
    (hXge : ∀ p ∈ T, (p : ℝ) ≤ X p)
    (hXpos : ∀ p ∈ T, 0 < X p)
    (hlarge : ∃ q ∈ T, (B : ℝ) ≤ X q)
    (hB0 : 0 < B) :
    ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹) := by
  classical
  rcases hlarge with ⟨q, hqT, hqB⟩
  let T' := T.erase q
  have hT'card : T'.card ≤ 2 := by
    dsimp [T']
    rw [Finset.card_erase_of_mem hqT]
    omega
  have hpT' : ∀ p ∈ T', p.Prime ∧ p ≠ 2 := fun p hp =>
    hprime p (Finset.mem_of_mem_erase hp)
  have hgeT' : ∀ p ∈ T', (p : ℝ) ≤ X p := fun p hp =>
    hXge p (Finset.mem_of_mem_erase hp)
  have hposT' : ∀ p ∈ T', 0 < X p := fun p hp =>
    hXpos p (Finset.mem_of_mem_erase hp)
  have hprodT' : ∏ p ∈ T', (1 + (X p)⁻¹) ≤ 8 / 5 :=
    two_odd_primes_product_le T' X hT'card hpT' hgeT' hposT'
  have hfq : 1 + (X q)⁻¹ ≤ 1 + (B : ℝ)⁻¹ := by
    have hBpos : (0 : ℝ) < B := by exact_mod_cast hB0
    have hinv := inv_anti₀ hBpos hqB
    linarith
  have hfq1 : (1 : ℝ) ≤ 1 + (X q)⁻¹ := by
    have := inv_pos.mpr (hXpos q hqT)
    linarith
  have hprodT'1 : (1 : ℝ) ≤ ∏ p ∈ T', (1 + (X p)⁻¹) := by
    apply Finset.one_le_prod
    intro p hp
    have hx := hposT' p hp
    have := inv_pos.mpr hx
    linarith
  rw [← Finset.mul_prod_erase T (fun p => 1 + (X p)⁻¹) hqT]
  change (1 + (X q)⁻¹) * (∏ p ∈ T', (1 + (X p)⁻¹)) ≤
    (8 / 5) * (1 + (B : ℝ)⁻¹)
  nlinarith

end Erdos1052ComplementBound

#print axioms Erdos1052ComplementBound.two_odd_primes_product_le
#print axioms Erdos1052ComplementBound.three_odd_primes_complement_le
