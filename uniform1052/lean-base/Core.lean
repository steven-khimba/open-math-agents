import Base

/-!
# Core identities for the even unitary-perfect trawl

The unitary-divisor product argument below is adapted from
`proofs/oeis-a302993.R1.H1.lean` on `open-math-agents/origin/main`.
That proof credits the root statement to @Interne52105110, the reduction to
@Air-crypto, the earlier multiplicative product proof to @JohannesDav, and the
explicit powerset proof adapted here to @lania980.
-/

open scoped BigOperators Classical
open Finset

namespace Even1052

noncomputable section

private def primePowerBlock (m : ℕ) (s : Finset ℕ) : ℕ :=
  ∏ p ∈ s, p ^ m.factorization p

private theorem block_pos {m : ℕ} {s : Finset ℕ} (hs : s ⊆ m.primeFactors) :
    0 < primePowerBlock m s :=
  Finset.prod_pos fun _ hp => pow_pos (Nat.pos_of_mem_primeFactors (hs hp)) _

private theorem primeFactors_primePowerBlock {m : ℕ} (hm : m ≠ 0) {s : Finset ℕ}
    (hs : s ⊆ m.primeFactors) : (primePowerBlock m s).primeFactors = s := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [primePowerBlock]
  | @insert p s hp ih =>
    have hps : p ∈ m.primeFactors := hs (mem_insert_self ..)
    have hsm : s ⊆ m.primeFactors := fun _ h => hs (mem_insert_of_mem h)
    have pp := Nat.prime_of_mem_primeFactors hps
    have he := pp.factorization_pos_of_dvd hm (Nat.dvd_of_mem_primeFactors hps)
    rw [show primePowerBlock m (insert p s) =
      p ^ m.factorization p * primePowerBlock m s by simp [primePowerBlock, hp],
      Nat.primeFactors_mul (pow_ne_zero _ pp.ne_zero) (block_pos hsm).ne',
      Nat.primeFactors_prime_pow he.ne' pp, ih hsm]
    simp

private theorem unitaryDivisors_eq_image (m : ℕ) (hm : m ≠ 0) :
    m.divisors.filter (fun d => Nat.Coprime d (m / d)) =
      m.primeFactors.powerset.image (primePowerBlock m) := by
  classical
  ext d
  constructor
  · intro hd
    obtain ⟨hdiv, hcop⟩ := mem_filter.mp hd
    obtain ⟨hdvd, _⟩ := Nat.mem_divisors.mp hdiv
    have hdz : d ≠ 0 := fun h => hm (by simpa [h] using hdvd)
    refine mem_image.mpr ⟨d.primeFactors, mem_powerset.mpr
      (Nat.primeFactors_mono hdvd hm), ?_⟩
    have hprod : d * (m / d) = m := Nat.mul_div_cancel' hdvd
    calc
      primePowerBlock m d.primeFactors =
          ∏ p ∈ d.primeFactors, p ^ d.factorization p := by
            apply prod_congr rfl
            intro p hp
            have he := Nat.factorization_eq_of_coprime_left hcop
              (Nat.mem_primeFactors_iff_mem_primeFactorsList.mp hp)
            rw [hprod] at he
            rw [he]
      _ = d := (Nat.prod_primeFactors_pow_factorization hdz).symm
  · intro hd
    obtain ⟨s, hs, rfl⟩ := mem_image.mp hd
    have hsm := mem_powerset.mp hs
    let t := m.primeFactors \ s
    have htm : t ⊆ m.primeFactors := sdiff_subset
    have hsplit : primePowerBlock m t * primePowerBlock m s = m := by
      exact (prod_sdiff hsm).trans
        (Nat.prod_primeFactors_pow_factorization hm).symm
    have hdvd : primePowerBlock m s ∣ m :=
      ⟨primePowerBlock m t, by rw [mul_comm]; exact hsplit.symm⟩
    have hquot : m / primePowerBlock m s = primePowerBlock m t :=
      Nat.div_eq_of_eq_mul_left (block_pos hsm) hsplit.symm
    apply mem_filter.mpr
    refine ⟨Nat.mem_divisors.mpr ⟨hdvd, hm⟩, ?_⟩
    rw [hquot, ← Nat.disjoint_primeFactors (block_pos hsm).ne'
      (block_pos htm).ne', primeFactors_primePowerBlock hm hsm,
      primeFactors_primePowerBlock hm htm]
    exact Finset.sdiff_disjoint.symm

private theorem unitary_sum_eq_product {m : ℕ} (hm : m ≠ 0) :
    ∑ d ∈ m.divisors.filter (fun d => Nat.Coprime d (m / d)), d =
      ∏ p ∈ m.primeFactors, (1 + p ^ m.factorization p) := by
  classical
  rw [unitaryDivisors_eq_image m hm, Finset.sum_image, Finset.prod_one_add]
  · apply Finset.sum_congr rfl
    intro s _
    simp [primePowerBlock]
  · intro s hs t ht h
    calc
      s = (primePowerBlock m s).primeFactors :=
        (primeFactors_primePowerBlock hm (mem_powerset.mp hs)).symm
      _ = (primePowerBlock m t).primeFactors := by rw [h]
      _ = t := primeFactors_primePowerBlock hm (mem_powerset.mp ht)

private theorem proper_eq_erase (m : ℕ) :
    Erdos1052.properUnitaryDivisors m =
      (m.divisors.filter (fun d => Nat.Coprime d (m / d))).erase m := by
  ext d
  simp only [Erdos1052.properUnitaryDivisors, Finset.mem_filter, Finset.mem_Ico,
    Finset.mem_erase, Nat.mem_divisors]
  constructor
  · rintro ⟨⟨h1, h2⟩, hd, hc⟩
    exact ⟨h2.ne, ⟨hd, by omega⟩, hc⟩
  · rintro ⟨hne, ⟨hd, hn⟩, hc⟩
    have hd0 : d ≠ 0 := by rintro rfl; exact hn (zero_dvd_iff.mp hd)
    exact ⟨⟨Nat.pos_of_ne_zero hd0,
      lt_of_le_of_ne (Nat.le_of_dvd (Nat.pos_of_ne_zero hn) hd) hne⟩, hd, hc⟩

theorem unitary_product {m : ℕ} (h : Erdos1052.IsUnitaryPerfect m) :
    ∏ p ∈ m.primeFactors, (p ^ m.factorization p + 1) = 2 * m := by
  have hm0 : m ≠ 0 := h.2.ne'
  have hmm : m ∈ m.divisors.filter (fun d => Nat.Coprime d (m / d)) := by
    simp [hm0, Nat.div_self h.2]
  calc
    ∏ p ∈ m.primeFactors, (p ^ m.factorization p + 1) =
        ∏ p ∈ m.primeFactors, (1 + p ^ m.factorization p) := by
          apply Finset.prod_congr rfl
          intro p hp
          omega
    _ = ∑ d ∈ m.divisors.filter (fun d => Nat.Coprime d (m / d)), d :=
      (unitary_sum_eq_product hm0).symm
    _ = (∑ i ∈ Erdos1052.properUnitaryDivisors m, i) + m := by
      rw [proper_eq_erase, Finset.sum_erase_add _ _ hmm]
    _ = 2 * m := by rw [h.1]; omega

private theorem factorization_two {n a : ℕ} (h : Hyp n a) : n.factorization 2 = a := by
  rw [Nat.factorization_def n Nat.prime_two]
  exact h.val

private theorem two_mem {n a : ℕ} (h : Hyp n a) : 2 ∈ n.primeFactors := by
  rw [← Nat.support_factorization, Finsupp.mem_support_iff, factorization_two h]
  exact h.pos.ne'

private theorem two_pow_dvd {n a : ℕ} (h : Hyp n a) : 2 ^ a ∣ n := by
  have hp := Nat.prime_two.pow_dvd_iff_le_factorization (k := a) h.up.2.ne'
  rw [factorization_two h] at hp
  exact hp.mpr le_rfl

private theorem seed_value_dvd {n a : ℕ} (h : Hyp n a) : 2 ^ a + 1 ∣ n := by
  have hfac : 2 ^ a + 1 ∣ 2 * n := by
    rw [← unitary_product h.up]
    have hm := two_mem h
    simpa [factorization_two h] using
      (Finset.dvd_prod_of_mem (fun p => p ^ n.factorization p + 1) hm)
  have hodd : Odd (2 ^ a + 1) := by
    obtain ⟨k, hk⟩ : Even (2 ^ a) := Even.pow_of_ne_zero (by norm_num) h.pos.ne'
    exact ⟨k, by omega⟩
  exact hodd.coprime_two_right.dvd_of_dvd_mul_left hfac

private theorem base_dvd {n a : ℕ} (h : Hyp n a) : 2 ^ a * (2 ^ a + 1) ∣ n := by
  have hcop : Nat.Coprime (2 ^ a) (2 ^ a + 1) := by
    simpa [add_comm] using
      (Nat.coprime_add_self_right.mpr (Nat.coprime_one_right (2 ^ a)))
  exact hcop.mul_dvd_of_dvd_of_dvd (two_pow_dvd h) (seed_value_dvd h)

private theorem n_eq_base_mul_quo {n a : ℕ} (h : Hyp n a) :
    n = 2 ^ a * (2 ^ a + 1) * quo n a := by
  exact (Nat.mul_div_cancel' (base_dvd h)).symm

theorem Hyp.quo_pos {n a : ℕ} (h : Hyp n a) : 0 < quo n a := by
  exact Nat.div_pos (Nat.le_of_dvd h.up.2 (base_dvd h)) (by positivity)

theorem Hyp.quo_dvd {n a : ℕ} (h : Hyp n a) : quo n a ∣ n := by
  refine ⟨2 ^ a * (2 ^ a + 1), ?_⟩
  simpa [mul_comm] using n_eq_base_mul_quo h

theorem Hyp.quo_odd {n a : ℕ} (h : Hyp n a) : Odd (quo n a) := by
  apply Nat.not_even_iff_odd.mp
  intro he
  obtain ⟨k, hk⟩ := he
  have hpow : 2 ^ (a + 1) ∣ n := by
    refine ⟨(2 ^ a + 1) * k, ?_⟩
    rw [n_eq_base_mul_quo h, hk, pow_succ]
    ring
  have hle := (Nat.prime_two.pow_dvd_iff_le_factorization
    (k := a + 1) h.up.2.ne').mp hpow
  rw [factorization_two h] at hle
  omega

theorem Hyp.seed_sub {n a : ℕ} (h : Hyp n a) : seed a ⊆ n.primeFactors := by
  intro p hp
  have hpp : p.Prime := Nat.prime_of_mem_primeFactors hp
  have hpd : p ∣ 2 ^ a + 1 := Nat.dvd_of_mem_primeFactors hp
  exact Nat.mem_primeFactors.mpr
    ⟨hpp, hpd.trans (seed_value_dvd h), h.up.2.ne'⟩

private theorem mod_four_of_dvd_one_add_pow_even {l p e : ℕ} (hl : l.Prime)
    (hl2 : l ≠ 2) (he : Even e) (hd : l ∣ 1 + p ^ e) : l % 4 = 1 := by
  have : Fact l.Prime := ⟨hl⟩
  obtain ⟨j, rfl⟩ := he
  have h3 : l % 4 ≠ 3 := by
    apply ZMod.exists_sq_eq_neg_one_iff.mp
    refine ⟨(p : ZMod l) ^ j, ?_⟩
    have h0 : ((1 + p ^ (j + j) : ℕ) : ZMod l) = 0 :=
      (ZMod.natCast_eq_zero_iff _ _).mpr hd
    push_cast at h0
    linear_combination (-1 : ZMod l) * h0
  have hodd := Nat.odd_iff.mp (hl.odd_of_ne_two hl2)
  omega

theorem Hyp.seed_mod {n a : ℕ} (h : Hyp n a) {p : ℕ} (hp : p ∈ seed a) :
    p % 4 = 1 := by
  have hpp : p.Prime := Nat.prime_of_mem_primeFactors hp
  have hpd : p ∣ 2 ^ a + 1 := Nat.dvd_of_mem_primeFactors hp
  have hodd : Odd (2 ^ a + 1) := by
    obtain ⟨k, hk⟩ : Even (2 ^ a) := Even.pow_of_ne_zero (by norm_num) h.pos.ne'
    exact ⟨k, by omega⟩
  have hp2 : p ≠ 2 := by
    intro heq
    subst p
    exact (Nat.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr hpd)
  exact mod_four_of_dvd_one_add_pow_even (p := 2) hpp hp2 h.even
    (by simpa [add_comm] using hpd)

theorem Hyp.extra_sub {n a : ℕ} (h : Hyp n a) :
    extra n a ⊆ (quo n a).primeFactors := by
  intro p hp
  obtain ⟨hpodd, hpseed⟩ := Finset.mem_sdiff.mp hp
  have hpN : p ∈ n.primeFactors := Finset.mem_of_mem_erase hpodd
  have hp2 : p ≠ 2 := Finset.ne_of_mem_erase hpodd
  have hpp : p.Prime := Nat.prime_of_mem_primeFactors hpN
  have hpbase : ¬ p ∣ 2 ^ a * (2 ^ a + 1) := by
    intro hpbase
    rcases hpp.dvd_mul.mp hpbase with hp_pow | hp_seed
    · have hp_two : p ∣ 2 := hpp.dvd_of_dvd_pow hp_pow
      exact hp2 (Nat.dvd_prime Nat.prime_two |>.mp hp_two |>.resolve_left hpp.ne_one)
    · exact hpseed (Nat.mem_primeFactors.mpr ⟨hpp, hp_seed, by positivity⟩)
  have hpq : p ∣ quo n a := by
    have : p ∣ 2 ^ a * (2 ^ a + 1) * quo n a := by
      rw [← n_eq_base_mul_quo h]
      exact Nat.dvd_of_mem_primeFactors hpN
    exact (hpp.dvd_mul.mp this).resolve_left hpbase
  exact Nat.mem_primeFactors.mpr ⟨hpp, hpq, h.quo_pos.ne'⟩

theorem Hyp.odd_prod {n a : ℕ} (h : Hyp n a) :
    (∏ p ∈ n.primeFactors.erase 2, (X n p + 1)) = 2 ^ (a + 1) * quo n a := by
  have hfull := unitary_product h.up
  have h2 := two_mem h
  rw [← Finset.mul_prod_erase n.primeFactors _ h2, factorization_two h] at hfull
  have hfullX : (2 ^ a + 1) * (∏ p ∈ n.primeFactors.erase 2, (X n p + 1)) =
      2 * n := by simpa [X] using hfull
  have hfull' : (2 ^ a + 1) * (∏ p ∈ n.primeFactors.erase 2, (X n p + 1)) =
      2 * (2 ^ a * (2 ^ a + 1) * quo n a) := by
    exact hfullX.trans (congrArg (fun x => 2 * x) (n_eq_base_mul_quo h))
  have heq : (2 ^ a + 1) * (∏ p ∈ n.primeFactors.erase 2, (X n p + 1)) =
      (2 ^ a + 1) * (2 ^ (a + 1) * quo n a) := by
    rw [pow_succ]
    calc
      (2 ^ a + 1) * (∏ p ∈ n.primeFactors.erase 2, (X n p + 1)) =
          2 * (2 ^ a * (2 ^ a + 1) * quo n a) := hfull'
      _ = (2 ^ a + 1) * (2 ^ a * 2 * quo n a) := by ac_rfl
  exact Nat.eq_of_mul_eq_mul_left (by positivity) heq

end

end Even1052
