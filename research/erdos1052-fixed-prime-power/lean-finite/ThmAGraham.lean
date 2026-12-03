import Mathlib
import ThmAStatement
import ThmAGrahamStatement
import ThmASound

/-!
# Graham's theorem from Theorem A

`graham_of_theoremA : TheoremA → GrahamTheorem`.

Steps: (1) the unitary divisor sum of `2^a * m` (`m` odd squarefree) is `(2^a+1) * ∏ (p+1)`;
(2) Theorem A bounds `a ≤ 35`; (3) a kernel-checked closure chase settles each `a ≤ 35`.
-/

set_option maxRecDepth 100000

namespace ThmA

open Finset

/-! ## The unitary divisor sum -/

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

theorem sigmaStar_prime {p : ℕ} (hp : p.Prime) : sigmaStar p = p + 1 := by
  unfold sigmaStar
  rw [hp.divisors, Finset.filter_true_of_mem, Finset.sum_pair hp.one_lt.ne]
  · ring
  · intro d hd
    simp only [Finset.mem_insert, Finset.mem_singleton] at hd
    rcases hd with hd | hd
    · rw [hd]; exact Nat.coprime_one_left _
    · rw [hd, Nat.div_self hp.pos]; exact Nat.coprime_one_right _

theorem sigmaStar_two_pow {a : ℕ} (ha : 1 ≤ a) : sigmaStar (2 ^ a) = 2 ^ a + 1 := by
  have h2a : 2 ≤ 2 ^ a := by
    calc 2 = 2 ^ 1 := rfl
      _ ≤ 2 ^ a := Nat.pow_le_pow_right (by norm_num) ha
  have hset : (2 ^ a).divisors.filter (fun d : ℕ => Nat.Coprime d (2 ^ a / d)) = {1, 2 ^ a} := by
    ext d
    simp only [Finset.mem_filter, Nat.mem_divisors, Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨⟨hd, _⟩, hc⟩
      obtain ⟨i, hi, hdi⟩ := (Nat.dvd_prime_pow Nat.prime_two).1 hd
      rw [hdi, Nat.pow_div hi (by norm_num)] at hc
      by_cases h0 : i = 0
      · left; rw [hdi, h0]; rfl
      · by_cases hia : i = a
        · right; rw [hdi, hia]
        · exfalso
          have hx : 2 ∣ 2 ^ i := dvd_pow_self 2 h0
          have hy : 2 ∣ 2 ^ (a - i) := dvd_pow_self 2 (by omega)
          have hg := Nat.dvd_gcd hx hy
          have hc' : Nat.gcd (2 ^ i) (2 ^ (a - i)) = 1 := hc
          rw [hc'] at hg
          omega
    · rintro (hd | hd)
      · rw [hd]
        exact ⟨⟨one_dvd _, by omega⟩, Nat.coprime_one_left _⟩
      · rw [hd]
        refine ⟨⟨dvd_refl _, by omega⟩, ?_⟩
        rw [Nat.div_self (by omega)]
        exact Nat.coprime_one_right _
  unfold sigmaStar
  rw [hset, Finset.sum_pair (by omega)]
  ring

theorem sigmaStar_one : sigmaStar 1 = 1 := by
  decide

theorem sigmaStar_prod (Q : Finset ℕ) (hQ : ∀ p ∈ Q, p.Prime) :
    sigmaStar (∏ p ∈ Q, p) = ∏ p ∈ Q, (p + 1) := by
  induction Q using Finset.induction_on with
  | empty =>
    rw [Finset.prod_empty, Finset.prod_empty]
    exact sigmaStar_one
  | insert a s ha ih =>
    rw [Finset.prod_insert ha, Finset.prod_insert ha]
    have hs : ∀ p ∈ s, p.Prime := fun p hp => hQ p (Finset.mem_insert_of_mem hp)
    have hap := hQ a (Finset.mem_insert_self a s)
    have hcop : Nat.Coprime a (∏ p ∈ s, p) := by
      apply Nat.Coprime.prod_right
      intro p hp
      exact (Nat.coprime_primes hap (hs p hp)).2 (fun he => ha (he ▸ hp))
    rw [sigmaStar_mul hcop hap.pos (Finset.prod_pos (fun p hp => (hs p hp).pos)),
      sigmaStar_prime hap, ih hs]

/-! ## rho as a quotient -/

theorem rho_eq_div (Q : Finset ℕ) (hpos : ∀ p ∈ Q, 0 < p) :
    rho Q = ((∏ p ∈ Q, (p + 1) : ℕ) : ℚ) / ((∏ p ∈ Q, p : ℕ) : ℚ) := by
  push_cast
  unfold rho
  rw [← Finset.prod_div_distrib]
  apply Finset.prod_congr rfl
  intro p hp
  have h1 : (p : ℚ) ≠ 0 := by exact_mod_cast (hpos p hp).ne'
  rw [eq_div_iff h1, add_mul, one_mul, one_div, inv_mul_cancel₀ h1]

/-! ## The closure chase for a fixed exponent `a` -/

def rbound (q : ℕ) : ℕ := 2 ^ (Nat.log2 q / 2 + 1)

def isPrimeB (q : ℕ) : Bool :=
  decide (2 ≤ q) && (List.range (rbound q)).all (fun d => decide (d < 2) || (q % d != 0))

theorem isPrimeB_sound {q : ℕ} (h : isPrimeB q = true) : q.Prime := by
  simp only [isPrimeB, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, List.mem_range,
    Bool.or_eq_true, bne_iff_ne, ne_eq] at h
  obtain ⟨h2, hall⟩ := h
  by_contra hnp
  have hf2 := Nat.minFac_prime (by omega : q ≠ 1)
  have hfd := Nat.minFac_dvd q
  have hsq := Nat.minFac_sq_le_self (by omega : 0 < q) hnp
  have hlt : Nat.minFac q < rbound q := by
    unfold rbound
    by_contra hc
    have h1 : 2 ^ (Nat.log2 q / 2 + 1) ≤ Nat.minFac q := not_lt.1 hc
    have h2' : (2 ^ (Nat.log2 q / 2 + 1)) ^ 2 ≤ (Nat.minFac q) ^ 2 := Nat.pow_le_pow_left h1 2
    have h3 : q < 2 ^ (Nat.log2 q + 1) := Nat.lt_log2_self
    have h4 : 2 ^ (Nat.log2 q + 1) ≤ (2 ^ (Nat.log2 q / 2 + 1)) ^ 2 := by
      rw [← pow_mul]
      apply Nat.pow_le_pow_right (by norm_num)
      omega
    omega
  rcases hall _ hlt with h5 | h5
  · have := hf2.two_le
    omega
  · exact h5 (Nat.mod_eq_zero_of_dvd hfd)

def chase : ℕ → List ℕ → List ℕ → Bool
  | _, _, [] => true
  | acc, P, q :: rest =>
      isPrimeB q && (q != 2) && (acc % q == 0) && !P.contains q &&
      chase (acc * (q + 1)) (q :: P) rest

def entryOk (a : ℕ) (F : List ℕ) (k : Option ℕ) : Bool :=
  chase (2 ^ a + 1) [] F &&
  match k with
  | some q => isPrimeB q && (q != 2) &&
      (((2 ^ a + 1) * (F.map (· + 1)).prod) % (q * q) == 0)
  | none => ((2 ^ a + 1) * (F.map (· + 1)).prod == 2 ^ (a + 1) * F.prod)

section chase
variable {a : ℕ} {Q : Finset ℕ} (hQ : ∀ p ∈ Q, p.Prime ∧ p ≠ 2)
  (hE : (2 ^ a + 1) * ∏ p ∈ Q, (p + 1) = 2 ^ (a + 1) * ∏ p ∈ Q, p)
include hQ hE

theorem g_mem {q : ℕ} (hq : q.Prime) (hq2 : q ≠ 2)
    (hd : q ∣ (2 ^ a + 1) * ∏ p ∈ Q, (p + 1)) : q ∈ Q := by
  rw [hE] at hd
  rcases (Nat.Prime.dvd_mul hq).1 hd with h3 | h3
  · have h4 := (Nat.prime_dvd_prime_iff_eq hq Nat.prime_two).1 (hq.dvd_of_dvd_pow h3)
    exact absurd h4 hq2
  · obtain ⟨r, hr, hqr⟩ := (Prime.dvd_finsetProd_iff hq.prime _).1 h3
    have h4 : q = r := (Nat.prime_dvd_prime_iff_eq hq (hQ r hr).1).1 hqr
    exact h4 ▸ hr

theorem g_not_sq {q : ℕ} (hq : q.Prime) (hq2 : q ≠ 2) :
    ¬ q ^ 2 ∣ (2 ^ a + 1) * ∏ p ∈ Q, (p + 1) := by
  rw [hE]
  intro hd
  have hc : Nat.Coprime (q ^ 2) (2 ^ (a + 1)) :=
    Nat.Coprime.pow 2 (a + 1) ((Nat.coprime_primes hq Nat.prime_two).2 hq2)
  exact not_sq_dvd_prod_primes hq Q (fun p hp => (hQ p hp).1) (hc.dvd_of_dvd_mul_left hd)

omit hQ hE in
theorem list_prod_dvd (f : ℕ → ℕ) (P : List ℕ) (hP : P.Nodup) (hPQ : ∀ p ∈ P, p ∈ Q) :
    (P.map f).prod ∣ ∏ p ∈ Q, f p := by
  rw [← List.prod_toFinset f hP]
  apply Finset.prod_dvd_prod_of_subset
  intro p hp
  exact hPQ p (List.mem_toFinset.1 hp)

theorem chase_sound : ∀ (F P : List ℕ) (acc : ℕ), chase acc P F = true → P.Nodup →
    (∀ p ∈ P, p ∈ Q) → acc = (2 ^ a + 1) * (P.map (· + 1)).prod →
    (F.reverse ++ P).Nodup ∧ ∀ p ∈ F.reverse ++ P, p ∈ Q := by
  intro F
  induction F with
  | nil =>
    intro P acc _ hP hPQ _
    simpa using ⟨hP, hPQ⟩
  | cons q rest ih =>
    intro P acc hc hP hPQ hacc
    simp only [chase, Bool.and_eq_true, bne_iff_ne, ne_eq, beq_iff_eq, Bool.not_eq_true',
      List.contains_eq_mem, decide_eq_false_iff_not] at hc
    obtain ⟨⟨⟨⟨hpr, hq2⟩, hmod⟩, hnotin⟩, hrec⟩ := hc
    have hq := isPrimeB_sound hpr
    have hqQ : q ∈ Q := by
      apply g_mem hQ hE hq hq2
      have h1 : q ∣ acc := Nat.dvd_of_mod_eq_zero hmod
      rw [hacc] at h1
      exact h1.trans (mul_dvd_mul_left _ (list_prod_dvd (· + 1) P hP hPQ))
    have hres := ih (q :: P) (acc * (q + 1)) hrec (List.nodup_cons.2 ⟨hnotin, hP⟩)
      (by
        intro p hp
        rcases List.mem_cons.1 hp with hp | hp
        · rw [hp]; exact hqQ
        · exact hPQ p hp)
      (by
        rw [hacc, List.map_cons, List.prod_cons]
        ring)
    simpa using hres

theorem entry_sound {F : List ℕ} {k : Option ℕ} (h : entryOk a F k = true) :
    k = none ∧ ∏ p ∈ Q, p = F.prod := by
  unfold entryOk at h
  rw [Bool.and_eq_true] at h
  obtain ⟨hch, hk⟩ := h
  have hcs := chase_sound hQ hE F [] (2 ^ a + 1) hch List.nodup_nil (by simp) (by simp)
  rw [List.append_nil] at hcs
  have hFn : F.Nodup := List.nodup_reverse.1 hcs.1
  have hFQ : ∀ p ∈ F, p ∈ Q := fun p hp => hcs.2 p (List.mem_reverse.2 hp)
  cases k with
  | some q =>
    exfalso
    simp only [Bool.and_eq_true, bne_iff_ne, ne_eq, beq_iff_eq] at hk
    obtain ⟨⟨hpr, hq2⟩, hmod⟩ := hk
    have hq := isPrimeB_sound hpr
    apply g_not_sq hQ hE hq hq2
    rw [pow_two]
    exact (Nat.dvd_of_mod_eq_zero hmod).trans
      (mul_dvd_mul_left _ (list_prod_dvd (· + 1) F hFn hFQ))
  | none =>
    refine ⟨rfl, ?_⟩
    simp only [beq_iff_eq] at hk
    have hsub : F.toFinset ⊆ Q := fun p hp => hFQ p (List.mem_toFinset.1 hp)
    have e1 : ∏ p ∈ F.toFinset, (p + 1) = (F.map (· + 1)).prod := List.prod_toFinset _ hFn
    have e0 : ∏ p ∈ F.toFinset, p = F.prod := by
      rw [List.prod_toFinset _ hFn]
      simp
    have s1 := Finset.prod_sdiff (f := fun p => p + 1) hsub
    have s0 := Finset.prod_sdiff (f := fun p => p) hsub
    have hpos0 : 0 < ∏ p ∈ F.toFinset, p :=
      Finset.prod_pos (fun p hp => (hQ p (hsub hp)).1.pos)
    have hG : ∏ p ∈ Q \ F.toFinset, (p + 1) = ∏ p ∈ Q \ F.toFinset, p := by
      have hE' := hE
      rw [← s1, ← s0] at hE'
      have hk' : (2 ^ a + 1) * ∏ p ∈ F.toFinset, (p + 1) = 2 ^ (a + 1) * ∏ p ∈ F.toFinset, p := by
        rw [e1, e0]
        exact hk
      have h3 : 2 ^ (a + 1) * (∏ p ∈ F.toFinset, p) * ∏ p ∈ Q \ F.toFinset, (p + 1)
          = 2 ^ (a + 1) * (∏ p ∈ F.toFinset, p) * ∏ p ∈ Q \ F.toFinset, p := by
        calc 2 ^ (a + 1) * (∏ p ∈ F.toFinset, p) * ∏ p ∈ Q \ F.toFinset, (p + 1)
            = (2 ^ a + 1) * (∏ p ∈ F.toFinset, (p + 1)) * ∏ p ∈ Q \ F.toFinset, (p + 1) := by
              rw [hk']
          _ = (2 ^ a + 1) * ((∏ p ∈ Q \ F.toFinset, (p + 1)) * ∏ p ∈ F.toFinset, (p + 1)) := by
              ring
          _ = 2 ^ (a + 1) * ((∏ p ∈ Q \ F.toFinset, p) * ∏ p ∈ F.toFinset, p) := hE'
          _ = 2 ^ (a + 1) * (∏ p ∈ F.toFinset, p) * ∏ p ∈ Q \ F.toFinset, p := by
              ring
      exact Nat.eq_of_mul_eq_mul_left (Nat.mul_pos (by positivity) hpos0) h3
    have hempty : Q \ F.toFinset = ∅ := by
      by_contra hne
      have hne' : (Q \ F.toFinset).Nonempty := Finset.nonempty_iff_ne_empty.2 hne
      have hlt : ∏ p ∈ Q \ F.toFinset, p < ∏ p ∈ Q \ F.toFinset, (p + 1) :=
        Finset.prod_lt_prod_of_nonempty
          (fun p hp => (hQ p (Finset.mem_sdiff.1 hp).1).1.pos) (fun p _ => Nat.lt_succ_self p) hne'
      omega
    have hQF : Q = F.toFinset :=
      Finset.Subset.antisymm (Finset.sdiff_eq_empty_iff_subset.1 hempty) hsub
    rw [← e0, ← hQF]

end chase

def gcert : List (ℕ × List ℕ × Option ℕ) :=
  [(1, [3], none),
   (2, [5, 3], none),
   (3, [], some 3),
   (4, [17], some 3),
   (5, [3, 11], some 3),
   (6, [5, 3, 13, 7], none),
   (7, [3, 43, 11], some 3),
   (8, [257, 3, 43, 11], some 3),
   (9, [], some 3),
   (10, [], some 5),
   (11, [3, 683], some 3),
   (12, [17], some 3),
   (13, [3, 2731, 683], some 3),
   (14, [5, 3, 29], some 3),
   (15, [], some 3),
   (16, [65537], some 3),
   (17, [3, 43691], some 3),
   (18, [5, 3, 13, 7, 37, 19], some 5),
   (19, [3, 174763, 43691], some 3),
   (20, [17], some 3),
   (21, [], some 3),
   (22, [5, 3, 397, 199], some 5),
   (23, [3, 2796203], some 3),
   (24, [97], some 7),
   (25, [3, 11], some 3),
   (26, [5, 3, 53], some 3),
   (27, [], some 3),
   (28, [17], some 3),
   (29, [3, 59], some 3),
   (30, [], some 5),
   (31, [3, 715827883, 59], some 3),
   (32, [641, 3, 107], some 3),
   (33, [], some 3),
   (34, [5, 3, 137], some 3),
   (35, [3, 11], some 3)]

def gsol (n : ℕ) : Bool := n == 6 || n == 60 || n == 87360

def gOk (a : ℕ) : Bool :=
  match gcert.lookup a with
  | some (F, k) => entryOk a F k && (k.isSome || gsol (2 ^ a * F.prod))
  | none => false

theorem gcert_ok : (List.range 36).all (fun a => a == 0 || gOk a) = true := by
  decide +kernel

theorem graham_finite {a : ℕ} (h1 : 1 ≤ a) (h35 : a ≤ 35) {Q : Finset ℕ}
    (hQ : ∀ p ∈ Q, p.Prime ∧ p ≠ 2)
    (hE : (2 ^ a + 1) * ∏ p ∈ Q, (p + 1) = 2 ^ (a + 1) * ∏ p ∈ Q, p) :
    2 ^ a * ∏ p ∈ Q, p = 6 ∨ 2 ^ a * ∏ p ∈ Q, p = 60 ∨ 2 ^ a * ∏ p ∈ Q, p = 87360 := by
  have hall := List.all_eq_true.1 gcert_ok a (List.mem_range.2 (by omega))
  have hok : gOk a = true := by
    rcases Bool.or_eq_true_iff.1 hall with h0 | h0
    · rw [beq_iff_eq] at h0
      omega
    · exact h0
  unfold gOk at hok
  cases hl : gcert.lookup a with
  | none =>
    rw [hl] at hok
    exact absurd hok (by simp)
  | some Fk =>
    obtain ⟨F, k⟩ := Fk
    rw [hl] at hok
    simp only [Bool.and_eq_true] at hok
    obtain ⟨he, hs⟩ := hok
    obtain ⟨hk, hprod⟩ := entry_sound hQ hE he
    rw [hk] at hs
    rw [hprod]
    simpa [gsol, or_assoc] using hs

/-! ## Graham's theorem -/

theorem graham_of_theoremA (hA : TheoremA) : GrahamTheorem := by
  intro n a m hperf hn hodd hsq
  have hsig := sigmaStar_of_perfect hperf
  have hm : ∏ p ∈ m.primeFactors, p = m := Nat.prod_primeFactors_of_squarefree hsq
  have hQ : ∀ p ∈ m.primeFactors, p.Prime ∧ p ≠ 2 := by
    intro p hp
    refine ⟨Nat.prime_of_mem_primeFactors hp, ?_⟩
    intro h2
    have hd := Nat.dvd_of_mem_primeFactors hp
    rw [h2] at hd
    exact (Nat.not_even_iff_odd.2 hodd) (even_iff_two_dvd.2 hd)
  have hpos : ∀ p ∈ m.primeFactors, 0 < p := fun p hp => (hQ p hp).1.pos
  have hprodpos : 0 < ∏ p ∈ m.primeFactors, p := Finset.prod_pos hpos
  have hsm : sigmaStar m = ∏ p ∈ m.primeFactors, (p + 1) := by
    have := sigmaStar_prod m.primeFactors (fun p hp => (hQ p hp).1)
    rw [hm] at this
    exact this
  have hre := rho_eq_div m.primeFactors hpos
  have hDq : (0 : ℚ) < ((∏ p ∈ m.primeFactors, p : ℕ) : ℚ) := by exact_mod_cast hprodpos
  by_cases ha : a = 0
  · exfalso
    rw [ha, pow_zero, one_mul] at hn
    rw [hn, hsm] at hsig
    have hcl : Closed m.primeFactors := ⟨hQ, 1, by rw [hm, hsig]; norm_num⟩
    apply (hA _ hcl).1
    rw [hre, hsig, hm]
    have hmq : (m : ℚ) ≠ 0 := by
      rw [hm] at hDq
      exact hDq.ne'
    push_cast
    field_simp
  · have ha1 : 1 ≤ a := by omega
    have hcop : Nat.Coprime (2 ^ a) m := by
      apply Nat.Coprime.pow_left
      rw [Nat.coprime_two_left]
      exact hodd
    have hmpos : 0 < m := by
      rw [← hm]
      exact hprodpos
    have hE : (2 ^ a + 1) * ∏ p ∈ m.primeFactors, (p + 1)
        = 2 ^ (a + 1) * ∏ p ∈ m.primeFactors, p := by
      rw [hn, sigmaStar_mul hcop (by positivity) hmpos, sigmaStar_two_pow ha1, hsm] at hsig
      rw [hsig, hm]
      ring
    have hcl : Closed m.primeFactors := ⟨hQ, a + 1, Dvd.intro_left _ hE⟩
    have hEq : ((2 : ℚ) ^ a + 1) * ((∏ p ∈ m.primeFactors, (p + 1) : ℕ) : ℚ)
        = (2 : ℚ) ^ (a + 1) * ((∏ p ∈ m.primeFactors, p : ℕ) : ℚ) := by
      exact_mod_cast hE
    have hpa : (0 : ℚ) < (2 : ℚ) ^ a := by positivity
    have hrho : rho m.primeFactors = (2 : ℚ) ^ (a + 1) / ((2 : ℚ) ^ a + 1) := by
      rw [hre, div_eq_div_iff hDq.ne' (by positivity)]
      linarith
    have hlt : rho m.primeFactors < 2 := by
      rw [hrho, div_lt_iff₀ (by positivity), pow_succ]
      linarith
    have hgap := (hA _ hcl).2.1 hlt
    have hgap2 : (2 : ℚ) - rho m.primeFactors = 2 / ((2 : ℚ) ^ a + 1) := by
      rw [hrho, eq_div_iff (by positivity), sub_mul, div_mul_cancel₀ _ (by positivity), pow_succ]
      ring
    rw [hgap2, gt_iff_lt, div_lt_div_iff₀ (by norm_num) (by positivity)] at hgap
    have ha35 : a ≤ 35 := by
      by_contra hcon
      have h36 : (2 : ℚ) ^ 36 ≤ (2 : ℚ) ^ a :=
        pow_le_pow_right₀ (by norm_num) (by omega)
      norm_num at h36
      linarith
    rw [hn, ← hm]
    exact graham_finite ha1 ha35 hQ hE

end ThmA
