import Mathlib

/-! Bounds on even successor valuations throughout the high forest. -/
namespace HighForest

lemma root_mod_eight {q A : ℕ} (hq : q.Prime) (hne : q ≠ 2)
    (ha : Odd A) (hd : q ∣ 2^A+1) : q%8 = 1 ∨ q%8 = 3 := by
  let _ : Fact q.Prime := ⟨hq⟩
  have h : (2 : ZMod q)^A + 1 = 0 := by
    simpa using (ZMod.natCast_eq_zero_iff (2^A+1) q).mpr hd
  have h1 : (-2 : ZMod q)^A = 1 := by rw [ha.neg_pow]; linear_combination -h
  apply (ZMod.exists_sq_eq_neg_two_iff hne).mp
  obtain ⟨k,hk⟩ := ha
  refine ⟨(-2 : ZMod q)^(k+1), ?_⟩
  rw [← pow_add, show k+1+(k+1) = A+1 by omega, pow_succ, h1, one_mul]

lemma negative_factor (n : ℕ) (h : n%3 = 2) :
    ∃ r : ℕ, r.Prime ∧ r ∣ n ∧ r%3 = 2 := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hn : n.Prime
    · exact ⟨n,hn,dvd_rfl,h⟩
    obtain ⟨a,⟨b,hab⟩,ha,hb⟩ := Nat.exists_dvd_of_not_prime2 (by omega : 2 ≤ n) hn
    have hlt : b < n := by nlinarith
    have hv : a%3 = 2 ∨ b%3 = 2 := by
      rw [hab, Nat.mul_mod] at h
      by_contra! hbad
      have haa : a%3 = 0 ∨ a%3 = 1 := by omega
      have hbb : b%3 = 0 ∨ b%3 = 1 := by omega
      rcases haa with h1 | h1 <;> rcases hbb with h2 | h2 <;> simp [h1,h2] at h
    rcases hv with hv | hv
    · obtain ⟨r,hr,hd,hm⟩ := ih a (by omega) hv
      exact ⟨r,hr,hd.trans (by rw [hab]; exact dvd_mul_right _ _),hm⟩
    · obtain ⟨r,hr,hd,hm⟩ := ih b (by omega) hv
      exact ⟨r,hr,hd.trans (by rw [hab]; exact dvd_mul_left _ _),hm⟩

/-- A row of even dyadic cost needs an odd child of residue two. -/
lemma even_child {q k u : ℕ} (h3 : q%3 = 1) (he : q+1 = 2^k*u)
    (hu : Odd u) (hk : Even k) :
    ∃ r : ℕ, r.Prime ∧ r ≠ 2 ∧ r%3 = 2 ∧ r ∣ q+1 := by
  obtain ⟨j,hj⟩ := hk
  have hp : 2^k % 3 = 1 := by
    rw [hj, ← two_mul, pow_mul, Nat.pow_mod]
    norm_num
  have hm := congrArg (fun x : ℕ => x%3) he
  change (q+1)%3 = 2^k*u%3 at hm
  rw [Nat.mul_mod, hp, one_mul, Nat.mod_mod] at hm
  obtain ⟨r,hr,hd,hr3⟩ := negative_factor u (by omega)
  refine ⟨r,hr,?_,hr3,hd.trans (by rw [he]; exact dvd_mul_left _ _)⟩
  rintro rfl
  obtain ⟨i,hi⟩ := hu
  omega

/-- All rows paying an even number of twos together inject into the free
negative endpoints. No assumption on depth, number of roots or branching. -/
theorem high_count {S F : Finset ℕ} {k u : ℕ → ℕ}
    (rows : ∀ q ∈ S, q%3 = 1 ∧ q+1 = 2^(k q)*u q ∧ Odd (u q))
    (available : ∀ q ∈ S, ∀ r : ℕ, r.Prime → r ≠ 2 → r%3 = 2 → r ∣ q+1 → r ∈ F)
    (unique : ∀ r ∈ F, ∀ p ∈ S, ∀ q ∈ S, r ∣ p+1 → r ∣ q+1 → p = q) :
    (S.filter fun q => Even (k q)).card ≤ F.card := by
  classical
  let E := S.filter fun q => Even (k q)
  have pick : ∀ q ∈ E, ∃ r ∈ F, r ∣ q+1 := by
    intro q hq
    obtain ⟨hs,hk⟩ := Finset.mem_filter.mp hq
    obtain ⟨h3,he,hu⟩ := rows q hs
    obtain ⟨r,hr,h2,hm,hd⟩ := even_child h3 he hu hk
    exact ⟨r,available q hs r hr h2 hm hd,hd⟩
  choose! f hf hd using pick
  refine Finset.card_le_card_of_injOn f (fun q hq => hf q hq) ?_
  intro p hp q hq h
  apply unique (f p) (hf p hp) p (Finset.mem_filter.mp hp).1 q
    (Finset.mem_filter.mp hq).1 (hd p hp)
  rw [h]
  exact hd q hq

lemma residue_parity (R : Finset ℕ) (h : ∀ q ∈ R, q%8 = 1 ∨ q%8 = 3) :
    (∏ q ∈ R, q)%8 = if (R.filter fun q => q%8 = 3).card%2 = 0 then 1 else 3 := by
  induction R using Finset.induction_on with
  | empty => simp
  | @insert q R hn ih =>
    rw [Finset.prod_insert hn, Nat.mul_mod, ih (fun p hp => h p (Finset.mem_insert_of_mem hp))]
    rcases h q (Finset.mem_insert_self _ _) with hq | hq
    · rw [hq, Finset.filter_insert, if_neg (by omega : ¬q%8 = 3)]
      split <;> decide
    · rw [hq, Finset.filter_insert, if_pos hq, Finset.card_insert_of_notMem
        (by simp [hn] : q ∉ R.filter fun p => p%8 = 3)]
      split_ifs <;> omega

/-- Count residue-three roots for any odd seed with a single direct 3. -/
theorem odd_roots {A : ℕ} {R : Finset ℕ} (ha : Odd A) (ha3 : 3 ≤ A)
    (roots : ∀ q ∈ R, q.Prime ∧ q ≠ 2)
    (seed : 3*(∏ q ∈ R, q) = 2^A+1) :
    (R.filter fun q => q%8 = 3).card%2 = 1 := by
  have hr := residue_parity R (by
    intro q hq
    exact root_mod_eight (roots q hq).1 (roots q hq).2 ha (by
      rw [← seed]
      exact dvd_mul_of_dvd_right (Finset.dvd_prod_of_mem id hq) _))
  have hd : 8 ∣ 2^A := pow_dvd_pow 2 ha3
  have hh := Nat.mod_eq_zero_of_dvd hd
  split at hr <;> omega

#print axioms high_count
#print axioms odd_roots
end HighForest

namespace HighForest

lemma cost_two {q k u : ℕ} (h : q%8 = 3) (he : q+1 = 2^k*u)
    (hu : Odd u) : k = 2 := by
  obtain ⟨i,hi⟩ := hu
  by_cases hk : 3 ≤ k
  · have hd : 8 ∣ q+1 := by rw [he]; exact dvd_mul_of_dvd_left (pow_dvd_pow 2 hk) _
    omega
  interval_cases k <;> norm_num at he <;> omega

/-- Separate the finite endpoint bound from the deduction for all roots. -/
theorem one_or_three {A : ℕ} {R S F : Finset ℕ} {k u : ℕ → ℕ}
    (ha : Odd A) (ha3 : 3 ≤ A) (roots : ∀ q ∈ R, q.Prime ∧ q ≠ 2)
    (seed : 3*(∏ q ∈ R, q) = 2^A+1) (sub : R ⊆ S)
    (rows : ∀ q ∈ S, q%3 = 1 ∧ q+1 = 2^(k q)*u q ∧ Odd (u q))
    (available : ∀ q ∈ S, ∀ r : ℕ, r.Prime → r ≠ 2 → r%3 = 2 → r ∣ q+1 → r ∈ F)
    (unique : ∀ r ∈ F, ∀ p ∈ S, ∀ q ∈ S, r ∣ p+1 → r ∣ q+1 → p = q)
    (cap : F.card ≤ 4) :
    let n := (R.filter fun q => q%8 = 3).card
    n = 1 ∨ n = 3 := by
  have hc := (high_count rows available unique).trans cap
  have hs : (R.filter fun q => q%8 = 3) ⊆ (S.filter fun q => Even (k q)) := by
    intro q hq
    obtain ⟨hr,hm⟩ := Finset.mem_filter.mp hq
    obtain ⟨_,he,hu⟩ := rows q (sub hr)
    refine Finset.mem_filter.mpr ⟨sub hr, ?_⟩
    rw [cost_two hm he hu]
    exact even_two
  have hl := (Finset.card_le_card hs).trans hc
  have hh := odd_roots ha ha3 roots seed
  dsimp only
  omega

#print axioms one_or_three
end HighForest

namespace HighForest

/-- A negative root pays for itself. A positive root of residue three
uses a negative child. Thus the bound survives without a separate
hypothesis that every root is positive modulo three. -/
theorem mixed_roots {A : ℕ} {R F : Finset ℕ}
    (ha : Odd A) (ha3 : 3 ≤ A) (roots : ∀ q ∈ R, q.Prime ∧ q ≠ 2 ∧ q ≠ 3)
    (seed : 3*(∏ q ∈ R, q) = 2^A+1)
    (available : ∀ q ∈ R, ∀ r : ℕ, r.Prime → r ≠ 2 → r%3 = 2 →
      r = q ∨ r ∣ q+1 → r ∈ F)
    (unique : ∀ r ∈ F, ∀ p ∈ R, ∀ q ∈ R,
      r = p ∨ r ∣ p+1 → r = q ∨ r ∣ q+1 → p = q)
    (cap : F.card ≤ 4) :
    let n := (R.filter fun q => q%8 = 3).card
    n = 1 ∨ n = 3 := by
  classical
  let E := R.filter fun q => q%8 = 3
  have pick : ∀ q ∈ E, ∃ r ∈ F, r = q ∨ r ∣ q+1 := by
    intro q hq
    obtain ⟨hs,h8⟩ := Finset.mem_filter.mp hq
    obtain ⟨hp,h2,h3⟩ := roots q hs
    by_cases hn : q%3 = 2
    · exact ⟨q,available q hs q hp h2 hn (Or.inl rfl),Or.inl rfl⟩
    have hpos : q%3 = 1 := by
      have hnd : ¬3 ∣ q := fun hd => h3 ((Nat.prime_dvd_prime_iff_eq
        (by decide : Nat.Prime 3) hp).mp hd).symm
      omega
    have he : q+1 = 2^2*((q+1)/4) := by omega
    have hu : Odd ((q+1)/4) := by rw [Nat.odd_iff]; omega
    obtain ⟨r,hr,hr2,hm,hd⟩ := even_child hpos he hu even_two
    exact ⟨r,available q hs r hr hr2 hm (Or.inr hd),Or.inr hd⟩
  choose! f hf hd using pick
  have hcard : E.card ≤ F.card := by
    refine Finset.card_le_card_of_injOn f (fun q hq => hf q hq) ?_
    intro p hp q hq h
    apply unique (f p) (hf p hp) p (Finset.mem_filter.mp hp).1 q
      (Finset.mem_filter.mp hq).1 (hd p hp)
    rw [h]
    exact hd q hq
  have hh : E.card%2 = 1 := odd_roots ha ha3
    (fun q hq => ⟨(roots q hq).1,(roots q hq).2.1⟩) seed
  change E.card = 1 ∨ E.card = 3
  omega

#print axioms mixed_roots
end HighForest

namespace HighForest

/-- At the threshold every old negative endpoint is protected. The
subsets before and after the step contain only negative endpoints.
The new row may contribute at most one, and doing so costs a charge. -/
theorem reserve_step {before kept after : Finset ℕ} {c c' j p : ℕ}
    (hs : kept ⊆ before) (hc : c = c'+j)
    (hstep : after = kept ∨ (after = insert p kept ∧ 0 < j)) :
    after.card + c' ≤ before.card + c ∧
    (before.card + c ≤ after.card + c' → kept = before) := by
  have hh : after.card ≤ kept.card + j := by
    rcases hstep with h | ⟨h,hj⟩
    · rw [h]; omega
    · rw [h]
      have := Finset.card_insert_le p kept
      omega
  have ht := Finset.card_le_card hs
  refine ⟨by omega, fun h => Finset.eq_of_subset_of_card_le hs (by omega)⟩

#print axioms reserve_step
end HighForest
