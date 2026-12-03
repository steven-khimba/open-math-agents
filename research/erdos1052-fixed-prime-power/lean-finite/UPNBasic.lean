import Mathlib.NumberTheory.Divisors
import Mathlib.Data.Nat.Factorization.Basic
import ThmAGrahamStatement

/-!
# Basic facts about the unitary divisor sum, for general `n`

`UPN.sigmaStar n = ∑ {d ∣ n, gcd(d, n/d) = 1} d`.  For a unitary perfect `n` (definition
`ThmA.IsUnitaryPerfect`, copied from formal-conjectures) `sigmaStar n = 2 n`; `sigmaStar` is
multiplicative on coprime arguments and `sigmaStar (p^e) = p^e + 1`.  Consequently for every
prime `p ∣ n` the "component" `p^(v_p n)` satisfies `p^(v_p n) + 1 ∣ sigmaStar n`, and two distinct
components give `(p^(v_p n) + 1) (q^(v_q n) + 1) ∣ sigmaStar n`.

(The first two lemmas repeat `ThmA.sigmaStar_of_perfect` and `ThmA.sigmaStar_mul` from
`ThmAGraham.lean`, so that this file does not need the whole of Mathlib.)
-/

namespace UPN

open ThmA (IsUnitaryPerfect properUnitaryDivisors)

def sigmaStar (n : ℕ) : ℕ := ∑ d ∈ n.divisors.filter (fun d => d.Coprime (n / d)), d

theorem sigmaStar_of_perfect {n : ℕ} (h : IsUnitaryPerfect n) : sigmaStar n = 2 * n := by
  obtain ⟨hs, hn⟩ := h
  have hset : n.divisors.filter (fun d => d.Coprime (n / d))
      = insert n (properUnitaryDivisors n) := by
    ext d
    simp only [properUnitaryDivisors, Finset.mem_filter, Nat.mem_divisors, Finset.mem_insert,
      Finset.mem_Ico]
    constructor
    · rintro ⟨⟨hd, _⟩, hc⟩
      have hle := Nat.le_of_dvd hn hd
      have hpos := Nat.pos_of_dvd_of_pos hd hn
      by_cases hdn : d = n
      · exact Or.inl hdn
      · exact Or.inr ⟨⟨hpos, by omega⟩, hd, hc⟩
    · rintro (hdn | ⟨⟨_, _⟩, hd, hc⟩)
      · rw [hdn]
        refine ⟨⟨dvd_refl _, by omega⟩, ?_⟩
        rw [Nat.div_self hn]
        exact Nat.coprime_one_right _
      · exact ⟨⟨hd, by omega⟩, hc⟩
  have hnot : n ∉ properUnitaryDivisors n := by
    simp [properUnitaryDivisors]
  unfold sigmaStar
  rw [hset, Finset.sum_insert hnot, hs]
  ring

theorem sigmaStar_mul {u v : ℕ} (huv : Nat.Coprime u v) (hu : 0 < u) (hv : 0 < v) :
    sigmaStar (u * v) = sigmaStar u * sigmaStar v := by
  unfold sigmaStar
  rw [Finset.sum_mul_sum, ← Finset.sum_product']
  symm
  apply Finset.sum_bij (fun p _ => p.1 * p.2)
  · rintro ⟨d1, d2⟩ hp
    simp only [Finset.mem_product, Finset.mem_filter, Nat.mem_divisors] at hp ⊢
    obtain ⟨⟨⟨h1, _⟩, c1⟩, ⟨⟨h2, _⟩, c2⟩⟩ := hp
    refine ⟨⟨mul_dvd_mul h1 h2, by positivity⟩, ?_⟩
    rw [Nat.mul_div_mul_comm h1 h2]
    have c12 : Nat.Coprime d1 (v / d2) :=
      Nat.Coprime.coprime_dvd_left h1 (Nat.Coprime.coprime_dvd_right (Nat.div_dvd_of_dvd h2) huv)
    have c21 : Nat.Coprime d2 (u / d1) :=
      Nat.Coprime.coprime_dvd_left h2
        (Nat.Coprime.coprime_dvd_right (Nat.div_dvd_of_dvd h1) huv.symm)
    exact Nat.coprime_mul_iff_left.2
      ⟨Nat.coprime_mul_iff_right.2 ⟨c1, c12⟩, Nat.coprime_mul_iff_right.2 ⟨c21, c2⟩⟩
  · rintro ⟨d1, d2⟩ hp ⟨e1, e2⟩ hq heq
    simp only [Finset.mem_product, Finset.mem_filter, Nat.mem_divisors] at hp hq
    obtain ⟨⟨⟨hd1, _⟩, _⟩, ⟨⟨hd2, _⟩, _⟩⟩ := hp
    obtain ⟨⟨⟨he1, _⟩, _⟩, ⟨⟨he2, _⟩, _⟩⟩ := hq
    have heq' : d1 * d2 = e1 * e2 := heq
    have cde : Nat.Coprime d1 e2 :=
      Nat.Coprime.coprime_dvd_left hd1 (Nat.Coprime.coprime_dvd_right he2 huv)
    have ced : Nat.Coprime e1 d2 :=
      Nat.Coprime.coprime_dvd_left he1 (Nat.Coprime.coprime_dvd_right hd2 huv)
    have h1 : d1 ∣ e1 := cde.dvd_of_dvd_mul_right (heq' ▸ dvd_mul_right d1 d2)
    have h2 : e1 ∣ d1 := ced.dvd_of_dvd_mul_right (heq'.symm ▸ dvd_mul_right e1 e2)
    have h3 : d1 = e1 := Nat.dvd_antisymm h1 h2
    have hd1pos : 0 < d1 := Nat.pos_of_dvd_of_pos hd1 hu
    rw [h3] at heq' hd1pos
    have h4 : d2 = e2 := Nat.eq_of_mul_eq_mul_left hd1pos heq'
    rw [h3, h4]
  · intro d hd
    simp only [Finset.mem_filter, Nat.mem_divisors] at hd
    obtain ⟨⟨hd, _⟩, hc⟩ := hd
    obtain ⟨d1, d2, h1, h2, rfl⟩ := (Nat.dvd_mul).1 hd
    rw [Nat.mul_div_mul_comm h1 h2] at hc
    obtain ⟨ca, cb⟩ := Nat.coprime_mul_iff_left.1 hc
    refine ⟨(d1, d2), ?_, rfl⟩
    simp only [Finset.mem_product, Finset.mem_filter, Nat.mem_divisors]
    exact ⟨⟨⟨h1, hu.ne'⟩, (Nat.coprime_mul_iff_right.1 ca).1⟩,
      ⟨⟨h2, hv.ne'⟩, (Nat.coprime_mul_iff_right.1 cb).2⟩⟩
  · intro p _
    rfl

theorem sigmaStar_prime_pow {p a : ℕ} (hp : p.Prime) (ha : 1 ≤ a) :
    sigmaStar (p ^ a) = p ^ a + 1 := by
  have hp2 := hp.two_le
  have h2a : p ≤ p ^ a := by
    calc p = p ^ 1 := (pow_one p).symm
      _ ≤ p ^ a := Nat.pow_le_pow_right hp.pos ha
  have hpa0 : p ^ a ≠ 0 := (pow_pos hp.pos a).ne'
  have hset : (p ^ a).divisors.filter (fun d : ℕ => Nat.Coprime d (p ^ a / d)) = {1, p ^ a} := by
    ext d
    simp only [Finset.mem_filter, Nat.mem_divisors, Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨⟨hd, _⟩, hc⟩
      obtain ⟨i, hi, hdi⟩ := (Nat.dvd_prime_pow hp).1 hd
      rw [hdi, Nat.pow_div hi hp.pos] at hc
      by_cases h0 : i = 0
      · left; rw [hdi, h0]; rfl
      · by_cases hia : i = a
        · right; rw [hdi, hia]
        · exfalso
          have hx : p ∣ p ^ i := dvd_pow_self p h0
          have hy : p ∣ p ^ (a - i) := dvd_pow_self p (by omega)
          have hg := Nat.dvd_gcd hx hy
          have hc' : Nat.gcd (p ^ i) (p ^ (a - i)) = 1 := hc
          rw [hc'] at hg
          exact hp.one_lt.ne' (Nat.dvd_one.1 hg)
    · rintro (hd | hd)
      · rw [hd]
        exact ⟨⟨one_dvd _, hpa0⟩, Nat.coprime_one_left _⟩
      · rw [hd]
        refine ⟨⟨dvd_refl _, hpa0⟩, ?_⟩
        rw [Nat.div_self (Nat.pos_of_ne_zero hpa0)]
        exact Nat.coprime_one_right _
  unfold sigmaStar
  rw [hset, Finset.sum_pair (by omega)]
  ring

/-- the component `p^(v_p n)` of `n` contributes the factor `p^(v_p n) + 1` to `σ*(n)` -/
theorem comp_dvd {n p : ℕ} (hn : 0 < n) (hp : p.Prime) (hpn : p ∣ n) :
    p ^ n.factorization p + 1 ∣ sigmaStar n := by
  have hk : 1 ≤ n.factorization p := hp.factorization_pos_of_dvd hn.ne' hpn
  have hcop : Nat.Coprime (p ^ n.factorization p) (n / p ^ n.factorization p) :=
    Nat.Coprime.pow_left _ (Nat.coprime_ordCompl hp hn.ne')
  have hm : 0 < n / p ^ n.factorization p := Nat.ordCompl_pos p hn.ne'
  have he : p ^ n.factorization p * (n / p ^ n.factorization p) = n :=
    Nat.ordProj_mul_ordCompl_eq_self n p
  have hs := sigmaStar_mul hcop (pow_pos hp.pos _) hm
  rw [he, sigmaStar_prime_pow hp hk] at hs
  rw [hs]
  exact dvd_mul_right _ _

/-- two distinct components -/
theorem comp2_dvd {n p q : ℕ} (hn : 0 < n) (hp : p.Prime) (hq : q.Prime) (hpn : p ∣ n)
    (hqn : q ∣ n) (hpq : p ≠ q) :
    (p ^ n.factorization p + 1) * (q ^ n.factorization q + 1) ∣ sigmaStar n := by
  have hk : 1 ≤ n.factorization p := hp.factorization_pos_of_dvd hn.ne' hpn
  have hcop : Nat.Coprime (p ^ n.factorization p) (n / p ^ n.factorization p) :=
    Nat.Coprime.pow_left _ (Nat.coprime_ordCompl hp hn.ne')
  have hm : 0 < n / p ^ n.factorization p := Nat.ordCompl_pos p hn.ne'
  have he : p ^ n.factorization p * (n / p ^ n.factorization p) = n :=
    Nat.ordProj_mul_ordCompl_eq_self n p
  have hs := sigmaStar_mul hcop (pow_pos hp.pos _) hm
  rw [he, sigmaStar_prime_pow hp hk] at hs
  have hqm : q ∣ n / p ^ n.factorization p := by
    have hc : Nat.Coprime q (p ^ n.factorization p) :=
      Nat.Coprime.pow_right _ ((Nat.coprime_primes hq hp).2 hpq.symm)
    have hqn' : q ∣ p ^ n.factorization p * (n / p ^ n.factorization p) := by rw [he]; exact hqn
    exact hc.dvd_of_dvd_mul_left hqn'
  have hfq : (n / p ^ n.factorization p).factorization q = n.factorization q := by
    rw [Nat.factorization_ordCompl n p]
    exact Finsupp.erase_ne hpq.symm
  have h2 := comp_dvd hm hq hqm
  rw [hfq] at h2
  rw [hs]
  exact mul_dvd_mul_left _ h2

end UPN
