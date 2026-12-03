import ThmAGraham
import UPNBasic
import ClassifyChecker
import ClassifyCert

/-!
# Finite classification step: soundness

* `powMod_eq` : the kernel-friendly modular power is `b^e % m`;
* `prattOk_sound` : Pratt certificates prove primality (via Mathlib's `lucas_primality`);
* `entry_sound` : a checked chase entry for exponent `a` proves that `2^a z^e ∏ Q` is in `sols`;
* `classified_of_ok` : a checked case gives `Classified z e A sols`.
-/

namespace Classify

open ThmA (lprod lprod_eq list_prod_dvd not_sq_dvd_prod_primes IsUnitaryPerfect)

/-- Statement of a finite classification step: every unitary perfect `n = 2^a z^e m` with `m` odd,
squarefree, not divisible by `z`, and `a ≤ A`, is in the list `sols`. -/
def Classified (z e A : ℕ) (sols : List ℕ) : Prop :=
  ∀ n a m : ℕ, IsUnitaryPerfect n → n = 2 ^ a * z ^ e * m → Odd m → Squarefree m → ¬ z ∣ m →
    a ≤ A → n ∈ sols

/-! ## Primality -/

theorem isPrimeT_sound {q : ℕ} (h : isPrimeT q = true) : q.Prime := ThmA.isPrimeB_sound h

theorem pmAux_eq : ∀ (k b e m : ℕ), e < 2 ^ k → pmAux k b e m = b ^ e % m := by
  intro k
  induction k with
  | zero =>
    intro b e m he
    have h0 : e = 0 := by simpa using he
    subst h0
    simp [pmAux]
  | succ k ih =>
    intro b e m he
    by_cases h0 : e = 0
    · subst h0
      simp [pmAux]
    · have he2 : e / 2 < 2 ^ k := by
        rw [pow_succ] at he
        omega
      have hr := ih (b * b % m) (e / 2) m he2
      by_cases h1 : e % 2 = 1
      · simp only [pmAux, h0, h1, ↓reduceIte]
        rw [hr, ← Nat.pow_mod, Nat.mod_mul_mod]
        have hb : b ^ e = (b * b) ^ (e / 2) * b := by
          rw [← sq, ← pow_mul, ← pow_succ]
          congr 1
          omega
        rw [hb]
      · simp only [pmAux, h0, h1, ↓reduceIte]
        rw [hr, ← Nat.pow_mod]
        have hb : b ^ e = (b * b) ^ (e / 2) := by
          rw [← sq, ← pow_mul]
          congr 1
          omega
        rw [hb]

theorem powMod_eq (b e m : ℕ) : powMod b e m = b ^ e % m :=
  pmAux_eq _ _ _ _ Nat.lt_log2_self

theorem lucas_nat {p a : ℕ} (fs : List (ℕ × ℕ)) (hp : 2 ≤ p)
    (hprod : p - 1 = lprod (fs.map fun x => x.1 ^ x.2))
    (hpr : ∀ x ∈ fs, x.1.Prime)
    (h1 : powMod a (p - 1) p = 1)
    (h2 : ∀ x ∈ fs, powMod a ((p - 1) / x.1) p ≠ 1) : p.Prime := by
  apply lucas_primality p (a : ZMod p)
  · rw [powMod_eq] at h1
    have h3 : ((a ^ (p - 1) : ℕ) : ZMod p) = ((1 : ℕ) : ZMod p) := by
      rw [ZMod.natCast_eq_natCast_iff', h1, Nat.mod_eq_of_lt (by omega)]
    simpa using h3
  · intro q hq hqd heq
    have hmem : ∃ x ∈ fs, x.1 = q := by
      rw [hprod, lprod_eq] at hqd
      obtain ⟨y, hy, hqy⟩ := (Prime.dvd_prod_iff hq.prime).1 hqd
      obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hy
      exact ⟨x, hx, ((Nat.prime_dvd_prime_iff_eq hq (hpr x hx)).1 (hq.dvd_of_dvd_pow hqy)).symm⟩
    obtain ⟨x, hx, rfl⟩ := hmem
    apply h2 x hx
    rw [powMod_eq]
    have h3 : ((a ^ ((p - 1) / x.1) : ℕ) : ZMod p) = ((1 : ℕ) : ZMod p) := by simpa using heq
    rw [ZMod.natCast_eq_natCast_iff'] at h3
    rw [h3, Nat.mod_eq_of_lt (by omega)]

theorem prattOk_sound : ∀ (cert : List (ℕ × ℕ × List (ℕ × ℕ))) (known : List ℕ),
    prattOk known cert = true → (∀ q ∈ known, q.Prime) → ∀ x ∈ cert, x.1.Prime := by
  intro cert
  induction cert with
  | nil =>
    intro _ _ _ x hx
    simp at hx
  | cons ent rest ih =>
    obtain ⟨p, a, fs⟩ := ent
    intro known hc hk
    simp only [prattOk, Bool.and_eq_true] at hc
    obtain ⟨⟨⟨⟨⟨h2p, hprod⟩, hfs⟩, h1⟩, h2⟩, hrest⟩ := hc
    have hpr : ∀ x ∈ fs, x.1.Prime := by
      intro x hx
      have h := List.all_eq_true.1 hfs x hx
      rw [Bool.or_eq_true] at h
      rcases h with h | h
      · exact hk _ (by simpa using h)
      · rw [Bool.and_eq_true] at h
        exact isPrimeT_sound h.2
    have hp : p.Prime := lucas_nat fs (of_decide_eq_true h2p) (beq_iff_eq.1 hprod) hpr
      (beq_iff_eq.1 h1) (fun x hx => bne_iff_ne.1 (List.all_eq_true.1 h2 x hx))
    have hrest' := ih (p :: known) hrest (by
      intro q hq
      rcases List.mem_cons.1 hq with hq | hq
      · rw [hq]; exact hp
      · exact hk q hq)
    intro x hx
    rcases List.mem_cons.1 hx with hx | hx
    · rw [hx]; exact hp
    · exact hrest' x hx

theorem bigList_prime {q : ℕ} (hq : q ∈ bigList) : q.Prime := by
  unfold bigList at hq
  obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hq
  exact prattOk_sound bigPrimes [] bigPrimes_ok (by simp) x hx

theorem primeOk_sound {q : ℕ} (h : primeOk bigList q = true) : q.Prime := by
  unfold primeOk at h
  rw [Bool.or_eq_true] at h
  rcases h with h | h
  · exact bigList_prime (by simpa using h)
  · rw [Bool.and_eq_true] at h
    exact isPrimeT_sound h.2

/-! ## The maximum argument: a nonempty set of odd primes cannot be "closed with ρ a power of two times z-power" -/

theorem max_lemma {z u v w e : ℕ} (hz : z.Prime) {G : Finset ℕ} (hG : ∀ p ∈ G, p.Prime ∧ p ≠ 2)
    (hzG : z ∉ G)
    (hE : 2 ^ u * z ^ v * ∏ p ∈ G, (p + 1) = 2 ^ w * z ^ e * ∏ p ∈ G, p) : G = ∅ := by
  by_contra hne
  have hne' := Finset.nonempty_iff_ne_empty.2 hne
  have hx : G.max' hne' ∈ G := G.max'_mem hne'
  have hxp := (hG _ hx).1
  have hx2 := (hG _ hx).2
  have hxz : G.max' hne' ≠ z := fun h => hzG (h ▸ hx)
  have hd : G.max' hne' ∣ 2 ^ u * z ^ v * ∏ p ∈ G, (p + 1) := by
    rw [hE]
    exact dvd_mul_of_dvd_right (Finset.dvd_prod_of_mem _ hx) _
  have hc : Nat.Coprime (G.max' hne') (2 ^ u * z ^ v) :=
    Nat.Coprime.mul_right (Nat.Coprime.pow_right _ ((Nat.coprime_primes hxp Nat.prime_two).2 hx2))
      (Nat.Coprime.pow_right _ ((Nat.coprime_primes hxp hz).2 hxz))
  have h3 := hc.dvd_of_dvd_mul_left hd
  obtain ⟨p, hp, hxp1⟩ := (Prime.dvd_finsetProd_iff hxp.prime _).1 h3
  have hpx : p ≤ G.max' hne' := G.le_max' p hp
  obtain ⟨i, hi⟩ := (hG p hp).1.odd_of_ne_two (hG p hp).2
  obtain ⟨j, hj⟩ := hxp.odd_of_ne_two hx2
  obtain ⟨k, hk⟩ := hxp1
  have hx3 := hxp.two_le
  rcases k with _ | _ | k
  · omega
  · omega
  · have h4 : G.max' hne' * 2 ≤ G.max' hne' * (k + 1 + 1) := Nat.mul_le_mul_left _ (by omega)
    omega

/-! ## Chase soundness -/

section chase

variable {z e a : ℕ} {Q : Finset ℕ} (hz : z.Prime) (hz2 : z ≠ 2) (hQ : ∀ p ∈ Q, p.Prime ∧ p ≠ 2)
  (hzQ : z ∉ Q)
  (hE : cA a * (z ^ e + 1) * ∏ p ∈ Q, (p + 1) = 2 ^ (a + 1) * z ^ e * ∏ p ∈ Q, p)
include hz hz2 hQ hzQ hE

theorem coprime_rhs {q : ℕ} (hq : q.Prime) (hq2 : q ≠ 2) (hqz : q ≠ z) (k : ℕ) :
    Nat.Coprime (q ^ k) (2 ^ (a + 1) * z ^ e) := by
  apply Nat.Coprime.pow_left
  exact Nat.Coprime.mul_right (Nat.Coprime.pow_right _ ((Nat.coprime_primes hq Nat.prime_two).2 hq2))
    (Nat.Coprime.pow_right _ ((Nat.coprime_primes hq hz).2 hqz))

theorem z_mem {q : ℕ} (hq : q.Prime) (hq2 : q ≠ 2) (hqz : q ≠ z)
    (hd : q ∣ cA a * (z ^ e + 1) * ∏ p ∈ Q, (p + 1)) : q ∈ Q := by
  rw [hE] at hd
  have hc := coprime_rhs hz hz2 hQ hzQ hE hq hq2 hqz 1
  rw [pow_one] at hc
  have h3 := hc.dvd_of_dvd_mul_left hd
  obtain ⟨r, hr, hqr⟩ := (Prime.dvd_finsetProd_iff hq.prime _).1 h3
  exact ((Nat.prime_dvd_prime_iff_eq hq (hQ r hr).1).1 hqr) ▸ hr

theorem chaseZ_sound : ∀ (F P : List ℕ) (acc : ℕ), chaseZ bigList z acc P F = true → P.Nodup →
    (∀ p ∈ P, p ∈ Q) → acc = cA a * (z ^ e + 1) * (P.map (· + 1)).prod →
    (F.reverse ++ P).Nodup ∧ ∀ p ∈ F.reverse ++ P, p ∈ Q := by
  intro F
  induction F with
  | nil =>
    intro P acc _ hP hPQ _
    simpa using ⟨hP, hPQ⟩
  | cons q rest ih =>
    intro P acc hc hP hPQ hacc
    simp only [chaseZ, Bool.and_eq_true, bne_iff_ne, ne_eq, beq_iff_eq, Bool.not_eq_true',
      List.contains_eq_mem, decide_eq_false_iff_not] at hc
    obtain ⟨⟨⟨⟨⟨hpr, hq2⟩, hqz⟩, hmod⟩, hnotin⟩, hrec⟩ := hc
    have hq := primeOk_sound hpr
    have hqQ : q ∈ Q := by
      apply z_mem hz hz2 hQ hzQ hE hq hq2 hqz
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

theorem chase0 {F : List ℕ} (h : chaseZ bigList z (cA a * (z ^ e + 1)) [] F = true) :
    F.Nodup ∧ ∀ p ∈ F, p ∈ Q := by
  have hcs := chaseZ_sound hz hz2 hQ hzQ hE F [] _ h List.nodup_nil (by simp) (by simp)
  rw [List.append_nil] at hcs
  exact ⟨List.nodup_reverse.1 hcs.1, fun p hp => hcs.2 p (List.mem_reverse.2 hp)⟩

theorem entry_sound {F : List ℕ} {k : Kind} {sols : List ℕ}
    (h : entryOk bigList z e a sols F k = true) :
    2 ^ a * z ^ e * ∏ p ∈ Q, p ∈ sols := by
  have hpos : 0 < ∏ p ∈ Q, p := Finset.prod_pos (fun p hp => (hQ p hp).1.pos)
  cases k with
  | X q =>
    exfalso
    simp only [entryOk, Bool.and_eq_true, bne_iff_ne, ne_eq, beq_iff_eq] at h
    obtain ⟨⟨⟨⟨hch, hpr⟩, hq2⟩, hqz⟩, hmod⟩ := h
    obtain ⟨hFn, hFQ⟩ := chase0 hz hz2 hQ hzQ hE hch
    have hq := primeOk_sound hpr
    have h1 : q ^ 2 ∣ cA a * (z ^ e + 1) * ∏ p ∈ Q, (p + 1) := by
      have h0 : q * q ∣ cA a * (z ^ e + 1) * lprod (F.map (· + 1)) := Nat.dvd_of_mod_eq_zero hmod
      rw [lprod_eq] at h0
      rw [pow_two]
      exact h0.trans (mul_dvd_mul_left _ (list_prod_dvd (· + 1) F hFn hFQ))
    rw [hE] at h1
    exact not_sq_dvd_prod_primes hq Q (fun p hp => (hQ p hp).1)
      ((coprime_rhs hz hz2 hQ hzQ hE hq hq2 hqz 2).dvd_of_dvd_mul_left h1)
  | Z =>
    exfalso
    simp only [entryOk, Bool.and_eq_true, beq_iff_eq] at h
    obtain ⟨hch, hmod⟩ := h
    obtain ⟨hFn, hFQ⟩ := chase0 hz hz2 hQ hzQ hE hch
    have h1 : z ^ e * z ∣ z ^ e * (2 ^ (a + 1) * ∏ p ∈ Q, p) := by
      have h0 : z ^ (e + 1) ∣ cA a * (z ^ e + 1) * lprod (F.map (· + 1)) :=
        Nat.dvd_of_mod_eq_zero hmod
      rw [lprod_eq] at h0
      have h2 := h0.trans (mul_dvd_mul_left _ (list_prod_dvd (· + 1) F hFn hFQ))
      rw [hE, pow_succ] at h2
      have e1 : 2 ^ (a + 1) * z ^ e * ∏ p ∈ Q, p = z ^ e * (2 ^ (a + 1) * ∏ p ∈ Q, p) := by ring
      rw [e1] at h2
      exact h2
    have h3 := Nat.dvd_of_mul_dvd_mul_left (pow_pos hz.pos e) h1
    have hc : Nat.Coprime z (2 ^ (a + 1)) :=
      Nat.Coprime.pow_right _ ((Nat.coprime_primes hz Nat.prime_two).2 hz2)
    have h4 := hc.dvd_of_dvd_mul_left h3
    obtain ⟨r, hr, hzr⟩ := (Prime.dvd_finsetProd_iff hz.prime _).1 h4
    exact hzQ (((Nat.prime_dvd_prime_iff_eq hz (hQ r hr).1).1 hzr) ▸ hr)
  | C u v =>
    simp only [entryOk, Bool.and_eq_true, beq_iff_eq, Bool.or_eq_true, bne_iff_ne, ne_eq] at h
    obtain ⟨⟨hch, hacc⟩, hfin⟩ := h
    obtain ⟨hFn, hFQ⟩ := chase0 hz hz2 hQ hzQ hE hch
    rw [lprod_eq, lprod_eq] at hacc
    have hsub : F.toFinset ⊆ Q := fun p hp => hFQ p (List.mem_toFinset.1 hp)
    have e1 : ∏ p ∈ F.toFinset, (p + 1) = (F.map (· + 1)).prod := List.prod_toFinset _ hFn
    have e0 : ∏ p ∈ F.toFinset, p = F.prod := by
      rw [List.prod_toFinset _ hFn]
      simp
    have s1 := Finset.prod_sdiff (f := fun p => p + 1) hsub
    have s0 := Finset.prod_sdiff (f := fun p => p) hsub
    have hpos0 : 0 < ∏ p ∈ F.toFinset, p :=
      Finset.prod_pos (fun p hp => (hQ p (hsub hp)).1.pos)
    have hG : 2 ^ u * z ^ v * ∏ p ∈ Q \ F.toFinset, (p + 1)
        = 2 ^ (a + 1) * z ^ e * ∏ p ∈ Q \ F.toFinset, p := by
      have hE' := hE
      rw [← s1, ← s0] at hE'
      have h3 : (∏ p ∈ F.toFinset, p) * (2 ^ u * z ^ v * ∏ p ∈ Q \ F.toFinset, (p + 1))
          = (∏ p ∈ F.toFinset, p) * (2 ^ (a + 1) * z ^ e * ∏ p ∈ Q \ F.toFinset, p) := by
        calc (∏ p ∈ F.toFinset, p) * (2 ^ u * z ^ v * ∏ p ∈ Q \ F.toFinset, (p + 1))
            = cA a * (z ^ e + 1) * (∏ p ∈ F.toFinset, (p + 1)) * ∏ p ∈ Q \ F.toFinset, (p + 1) := by
              rw [e1, hacc, e0]
              ring
          _ = cA a * (z ^ e + 1) * ((∏ p ∈ Q \ F.toFinset, (p + 1)) * ∏ p ∈ F.toFinset, (p + 1)) := by
              ring
          _ = 2 ^ (a + 1) * z ^ e * ((∏ p ∈ Q \ F.toFinset, p) * ∏ p ∈ F.toFinset, p) := hE'
          _ = (∏ p ∈ F.toFinset, p) * (2 ^ (a + 1) * z ^ e * ∏ p ∈ Q \ F.toFinset, p) := by
              ring
      exact Nat.eq_of_mul_eq_mul_left hpos0 h3
    have hGe := max_lemma hz (fun p hp => hQ p (Finset.mem_sdiff.1 hp).1)
      (fun hm => hzQ (Finset.mem_sdiff.1 hm).1) hG
    rw [hGe, Finset.prod_empty, Finset.prod_empty, mul_one, mul_one] at hG
    have hQF : Q = F.toFinset :=
      Finset.Subset.antisymm (Finset.sdiff_eq_empty_iff_subset.1 hGe) hsub
    rw [hQF, e0]
    rcases hfin with hne | hmem
    · exact absurd hG hne
    · rw [lprod_eq] at hmem
      simpa using hmem

end chase

/-! ## From the certificate to the classification statement -/

theorem classified_of_ok {z e A : ℕ} {sols : List ℕ} {cert : List (ℕ × List ℕ × Kind)}
    (hz : z.Prime) (hz2 : z ≠ 2) (he : 1 ≤ e)
    (hok : caseOk bigList z e A sols cert = true) : Classified z e A sols := by
  intro n a m hperf hn hodd hsq hzm haA
  have hsig := ThmA.sigmaStar_of_perfect hperf
  have hm : ∏ p ∈ m.primeFactors, p = m := Nat.prod_primeFactors_of_squarefree hsq
  have hQ : ∀ p ∈ m.primeFactors, p.Prime ∧ p ≠ 2 := by
    intro p hp
    refine ⟨Nat.prime_of_mem_primeFactors hp, ?_⟩
    intro h2
    have hd := Nat.dvd_of_mem_primeFactors hp
    rw [h2] at hd
    exact (Nat.not_even_iff_odd.2 hodd) (even_iff_two_dvd.2 hd)
  have hzQ : z ∉ m.primeFactors := fun h => hzm (Nat.dvd_of_mem_primeFactors h)
  have hmpos : 0 < m := hodd.pos
  have hsm : ThmA.sigmaStar m = ∏ p ∈ m.primeFactors, (p + 1) := by
    have := ThmA.sigmaStar_prod m.primeFactors (fun p hp => (hQ p hp).1)
    rw [hm] at this
    exact this
  have hsz : ThmA.sigmaStar (z ^ e) = z ^ e + 1 := UPN.sigmaStar_prime_pow hz he
  have hs2 : ThmA.sigmaStar (2 ^ a) = cA a := by
    unfold cA
    split_ifs with ha
    · rw [ha, pow_zero]
      exact ThmA.sigmaStar_one
    · exact ThmA.sigmaStar_two_pow (by omega)
  have hzpos : 0 < z ^ e := pow_pos hz.pos e
  have hzm' : Nat.Coprime (z ^ e) m :=
    Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd hz).2 hzm)
  have hoddzm : Odd (z ^ e * m) := ((hz.odd_of_ne_two hz2).pow).mul hodd
  have h2c : Nat.Coprime (2 ^ a) (z ^ e * m) :=
    Nat.Coprime.pow_left _ (Nat.coprime_two_left.2 hoddzm)
  have hn' : n = 2 ^ a * (z ^ e * m) := by rw [hn, mul_assoc]
  rw [hn', ThmA.sigmaStar_mul h2c (by positivity) (Nat.mul_pos hzpos hmpos),
    ThmA.sigmaStar_mul hzm' hzpos hmpos, hs2, hsz, hsm] at hsig
  have hE : cA a * (z ^ e + 1) * ∏ p ∈ m.primeFactors, (p + 1)
      = 2 ^ (a + 1) * z ^ e * ∏ p ∈ m.primeFactors, p := by
    rw [hm, mul_assoc, hsig, pow_succ]
    ring
  have hall := List.all_eq_true.1 hok a (List.mem_range.2 (by omega))
  cases hl : cert.lookup a with
  | none =>
    rw [hl] at hall
    exact absurd hall (by simp)
  | some Fk =>
    obtain ⟨F, k⟩ := Fk
    rw [hl] at hall
    have h := entry_sound hz hz2 hQ hzQ hE hall
    rw [hn, ← hm]
    exact h

end Classify
