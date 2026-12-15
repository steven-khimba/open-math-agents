import Mathlib

namespace UniformBound

/-- If `r ∣ 2*a` but `r ∤ a`, then `r = 2*d` with `d ∣ a` and `a/d` odd. -/
lemma nat_order_split {r a : ℕ} (hr : r ∣ 2 * a) (hnot : ¬ r ∣ a) :
    ∃ d : ℕ, d ∣ a ∧ Odd (a / d) ∧ r = 2 * d := by
  have hrpos : 0 < r := by
    by_contra h
    have hr0 : r = 0 := by omega
    subst r
    obtain ⟨z, hz⟩ := hr
    have ha0 : a = 0 := by omega
    apply hnot
    rw [ha0]
  let s := a % r
  have hspos : 0 < s := by
    by_contra h
    have hs0 : s = 0 := by omega
    apply hnot
    exact Nat.dvd_of_mod_eq_zero (by simpa [s] using hs0)
  have hslt : s < r := Nat.mod_lt a hrpos
  have hdecomp : a = a / r * r + s := by rw [Nat.mul_comm, Nat.div_add_mod]
  have hle : 2 * (a / r) * r ≤ 2 * a := by
    nlinarith [Nat.div_mul_le_self a r]
  obtain ⟨k, hk⟩ := hr
  have hk_le : 2 * (a / r) ≤ k := by
    have hmul : r * (2 * (a / r)) ≤ r * k := by
      rw [← hk]
      nlinarith [hle]
    exact Nat.le_of_mul_le_mul_left hmul hrpos
  have hrdvd2s : r ∣ 2 * s := by
    refine ⟨k - 2 * (a / r), ?_⟩
    rw [Nat.mul_sub_left_distrib, ← hk]
    have hm : r * (2 * (a / r)) = 2 * ((a / r) * r) := by ring
    rw [hm]
    omega
  obtain ⟨t, ht⟩ := hrdvd2s
  have htpos : 0 < t := by
    by_contra h
    have : t = 0 := by omega
    subst t
    simp at ht
    omega
  have htlt : t < 2 := by
    have hlt : 2 * s < r * 2 := by nlinarith [hslt]
    rw [ht] at hlt
    exact Nat.lt_of_mul_lt_mul_left hlt
  have ht_eq : t = 1 := by omega
  have hrs : r = 2 * s := by rw [ht_eq] at ht; simpa using ht.symm
  have ha_eq : a = (2 * (a / r) + 1) * s := by
    calc a = (a / r) * r + s := hdecomp
      _ = (a / r) * (2 * s) + s := by rw [hrs]
      _ = (2 * (a / r) + 1) * s := by ring
  refine ⟨s, ?_, ?_, ?_⟩
  · rw [ha_eq]
    exact dvd_mul_left _ _
  · have hquot : a / s = 2 * (a / r) + 1 := by
      conv_lhs => rw [ha_eq]
      exact Nat.mul_div_left _ hspos
    rw [hquot]
    exact ⟨a / r, by ring⟩
  · exact hrs



/-- The order of `2` modulo an odd prime divisor of `2^a+1` is `2*d` with
`d ∣ a` and `a/d` odd. -/
lemma order_two_of_dvd_add_one {p a : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hpdvd : p ∣ 2 ^ a + 1) :
    ∃ d : ℕ, d ∣ a ∧ Odd (a / d) ∧ orderOf (2 : ZMod p) = 2 * d := by
  let r := orderOf (2 : ZMod p)
  have hneg : ((2 : ZMod p) ^ a) = -1 := by
    have hcast : ((2 ^ a + 1 : ℕ) : ZMod p) = 0 := by
      exact (ZMod.natCast_eq_zero_iff (2 ^ a + 1) p).2 hpdvd
    push_cast at hcast
    linear_combination hcast
  have hsq : ((2 : ZMod p) ^ (2 * a)) = 1 := by
    rw [Nat.mul_comm, pow_mul, hneg, neg_sq]
    norm_num
  have hrdiv : r ∣ 2 * a := by
    exact orderOf_dvd_of_pow_eq_one hsq
  have hrnotdiv : ¬ r ∣ a := by
    intro h
    have hone : ((2 : ZMod p) ^ a) = 1 := (orderOf_dvd_iff_pow_eq_one).1 h
    rw [hneg] at hone
    have htwozero : (2 : ZMod p) = 0 := by
      calc (2 : ZMod p) = 1 + 1 := by norm_num
        _ = 1 + (-1 : ZMod p) := by rw [hone]
        _ = 0 := by ring
    have hpdiv2 : p ∣ 2 := (ZMod.natCast_eq_zero_iff 2 p).1 htwozero
    have hple2 : p ≤ 2 := Nat.le_of_dvd (by norm_num) hpdiv2
    have hpge2 : 2 ≤ p := hp.two_le
    omega
  obtain ⟨d, hd, hodd, hrs⟩ := nat_order_split hrdiv hrnotdiv
  exact ⟨d, hd, hodd, hrs⟩

/-- Away from the initial factor 17, a phase-two seed divisor has order `8 * l`. -/
theorem phase_two_seed_order {p l : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp17 : p ≠ 17)
    (hl : l.Prime) (hl2 : l ≠ 2) (hdiv : p ∣ 2 ^ (4 * l) + 1) :
    orderOf (2 : ZMod p) = 8 * l := by
  have : Fact p.Prime := ⟨hp⟩
  let r := orderOf (2 : ZMod p)
  have hneg : (2 : ZMod p) ^ (4 * l) = -1 := by
    have h := (ZMod.natCast_eq_zero_iff (2 ^ (4 * l) + 1) p).2 hdiv
    push_cast at h
    linear_combination h
  have hn2 : (2 : ZMod p) ≠ 0 := by
    intro h
    have hd := (ZMod.natCast_eq_zero_iff 2 p).1 (by simpa using h)
    have := Nat.le_of_dvd (by decide : 0 < 2) hd
    have := hp.two_le
    omega
  have hrdiv : r ∣ 8 * l := by
    apply orderOf_dvd_of_pow_eq_one
    rw [show 8 * l = (4 * l) * 2 by omega, pow_mul, hneg, neg_sq]
    norm_num
  have hrnot : ¬ r ∣ 4 * l := by
    intro h
    have he := (orderOf_dvd_iff_pow_eq_one).1 h
    rw [hneg] at he
    apply hn2
    linear_combination -he
  obtain ⟨x, y, hx, hy, hxy⟩ := dvd_mul.mp hrdiv
  have hx8 : x = 8 := by
    by_contra hn
    obtain ⟨k, hk, rfl⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp
      (show x ∣ (2 : ℕ) ^ 3 from hx)
    have hx4 : 2 ^ k ∣ (4 : ℕ) := by
      interval_cases k <;> first | decide | exact False.elim (hn (by decide))
    apply hrnot
    rw [hxy]
    exact Nat.mul_dvd_mul hx4 hy
  have hyL : y = l := by
    rcases (Nat.dvd_prime hl).mp hy with hy1 | hyL
    · have h8 : (2 : ZMod p) ^ 8 = 1 := by
        apply (orderOf_dvd_iff_pow_eq_one).1
        change r ∣ 8
        rw [hxy, hx8, hy1, mul_one]
      obtain ⟨k, hk⟩ := hl.odd_of_ne_two hl2
      rw [show 4 * l = 8 * k + 4 by omega, pow_add, pow_mul, h8, one_pow, one_mul] at hneg
      have h17 : (17 : ZMod p) = 0 := by
        calc
          (17 : ZMod p) = 2 ^ 4 + 1 := by norm_num
          _ = 0 := by rw [hneg]; simp
      have hpd : p ∣ 17 := (ZMod.natCast_eq_zero_iff 17 p).1 (by simpa using h17)
      rcases (Nat.dvd_prime (by decide : Nat.Prime 17)).mp hpd with he | he
      · exact False.elim (hp.ne_one he)
      · exact False.elim (hp17 he)
    · exact hyL
  change r = 8 * l
  rw [hxy, hx8, hyL]

/-- The phase-two seed stride includes the extra factor from the character of 2. -/
theorem phase_two_seed_stride {p l : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hp17 : p ≠ 17)
    (hl : l.Prime) (hl2 : l ≠ 2) (hdiv : p ∣ 2 ^ (4 * l) + 1) :
    16 * l ∣ p - 1 := by
  have : Fact p.Prime := ⟨hp⟩
  have horder := phase_two_seed_order hp hp2 hp17 hl hl2 hdiv
  have hne : (2 : ZMod p) ≠ 0 := by
    intro h
    have hd := (ZMod.natCast_eq_zero_iff 2 p).1 (by simpa using h)
    have := Nat.le_of_dvd (by decide : 0 < 2) hd
    have := hp.two_le
    omega
  have h8l : 8 * l ∣ p - 1 := horder ▸ ZMod.orderOf_dvd_card_sub_one hne
  have h8 : 8 ∣ p - 1 := (dvd_mul_right 8 l).trans h8l
  have hmod : p % 8 = 1 := by
    obtain ⟨k, hk⟩ := h8
    have := hp.two_le
    omega
  have hleg : legendreSym p 2 = 1 := by
    rw [legendreSym.at_two hp2, ZMod.χ₈_nat_eq_if_mod_eight, hmod]
    have hodd : p % 2 = 1 := by omega
    simp [hodd]
  have hhalf : (2 : ZMod p) ^ (p / 2) = 1 := by
    simpa [hleg] using (legendreSym.eq_pow p 2).symm
  have hd : 8 * l ∣ p / 2 := horder ▸ orderOf_dvd_of_pow_eq_one hhalf
  obtain ⟨k, hk⟩ := hd
  have hpodd : p - 1 = 2 * (p / 2) := by omega
  refine ⟨k, ?_⟩
  rw [hpodd, hk]
  ring

/-- The quotient used in the phase-two search omits the unique factor 17. -/
theorem phase_two_quotient_order_stride {p l : ℕ} (hp : p.Prime) (hl : l.Prime)
    (hl2 : l ≠ 2) (hl17 : l ≠ 17) (hdiv : p ∣ (2 ^ (4 * l) + 1) / 17) :
    orderOf (2 : ZMod p) = 8 * l ∧ 16 * l ∣ p - 1 := by
  have hlodd := hl.odd_of_ne_two hl2
  have hdiv17 : 17 ∣ (2 : ℕ) ^ (4 * l) + 1 := by
    rw [pow_mul]
    simpa using hlodd.nat_add_dvd_pow_add_pow 16 1
  have hnum := Nat.div_mul_cancel hdiv17
  have hseed : p ∣ (2 : ℕ) ^ (4 * l) + 1 := hnum ▸ dvd_mul_of_dvd_left hdiv 17
  have hp2 : p ≠ 2 := by
    rintro rfl
    have heven : 2 ∣ (2 : ℕ) ^ (4 * l) :=
      dvd_pow_self 2 (by have := hl.pos; omega)
    omega
  have hp17 : p ≠ 17 := by
    rintro rfl
    have : Fact (Nat.Prime 17) := ⟨by decide⟩
    have hlndvd : ¬ 17 ∣ l := by
      intro hd
      rcases (Nat.dvd_prime hl).mp hd with he | he
      · contradiction
      · exact hl17 he.symm
    have hlval : padicValNat 17 l = 0 := padicValNat.eq_zero_of_not_dvd hlndvd
    have hval := padicValNat.pow_add_pow (p := 17) (x := 16) (y := 1)
      (by decide : Odd 17) (by decide) (by decide) hlodd
    rw [one_pow, show 16 + 1 = 17 by decide, padicValNat.self (by decide : 1 < 17),
      hlval, add_zero] at hval
    have h17sq : (17 : ℕ) ^ 2 ∣ (2 : ℕ) ^ (4 * l) + 1 := by
      rw [← hnum, pow_two]
      exact Nat.mul_dvd_mul hdiv dvd_rfl
    have hn0 : (2 : ℕ) ^ (4 * l) + 1 ≠ 0 := by positivity
    have hge := (show Nat.Prime 17 by decide).pow_dvd_iff_le_factorization hn0 |>.mp h17sq
    rw [pow_mul, show (2 : ℕ) ^ 4 = 16 by decide, Nat.factorization_def _ (by decide : Nat.Prime 17),
      hval] at hge
    omega
  exact ⟨phase_two_seed_order hp hp2 hp17 hl hl2 hseed,
    phase_two_seed_stride hp hp2 hp17 hl hl2 hseed⟩

/-- The seed residue tested by the arithmetic replay. -/
theorem phase_two_quotient_mod {p l : ℕ} (hp : p.Prime) (hl : l.Prime)
    (hl2 : l ≠ 2) (hl17 : l ≠ 17) (hdiv : p ∣ (2 ^ (4 * l) + 1) / 17) :
    p % (16 * l) = 1 := by
  obtain ⟨k, hk⟩ := (phase_two_quotient_order_stride hp hl hl2 hl17 hdiv).2
  have he : p = 16 * l * k + 1 := by have := hp.pos; omega
  have hone : 1 < 16 * l := by have := hl.pos; omega
  rw [he, Nat.mul_add_mod, Nat.mod_eq_of_lt hone]

/-- The phase-two quotient is 17 modulo 32. -/
theorem phase_two_quotient_mod_32 {l : ℕ} (hlodd : Odd l) (hlge : 2 ≤ l) :
    ((2 ^ (4 * l) + 1) / 17) % 32 = 17 := by
  have hdiv17 : 17 ∣ (2 : ℕ) ^ (4 * l) + 1 := by
    rw [pow_mul]
    simpa using hlodd.nat_add_dvd_pow_add_pow 16 1
  have hdiv32 : 32 ∣ (2 : ℕ) ^ (4 * l) :=
    pow_dvd_pow 2 (show 5 ≤ 4 * l by omega)
  have hn := Nat.div_mul_cancel hdiv17
  have hrem : (((2 ^ (4 * l) + 1) / 17) * 17) % 32 = 1 := by
    rw [hn, Nat.add_mod, Nat.mod_eq_zero_of_dvd hdiv32]
  omega

/-- At least one phase-two root has exactly four factors of 2 in its predecessor. -/
theorem phase_two_has_root_seventeen_mod_32 {l : ℕ} {S : Finset ℕ}
    (hl : l.Prime) (hl2 : l ≠ 2) (hl17 : l ≠ 17)
    (hprime : ∀ p ∈ S, p.Prime) (hprod : ∏ p ∈ S, p = (2 ^ (4 * l) + 1) / 17) :
    ∃ p ∈ S, p % 32 = 17 := by
  by_contra! h
  have hone (p : ℕ) (hp : p ∈ S) : p ≡ 1 [MOD 32] := by
    have hd : p ∣ (2 ^ (4 * l) + 1) / 17 := hprod ▸ Finset.dvd_prod_of_mem id hp
    have hstride := (phase_two_quotient_order_stride (hprime p hp) hl hl2 hl17 hd).2
    obtain ⟨k, hk⟩ := (dvd_mul_right 16 l).trans hstride
    have hpos := (hprime p hp).pos
    have hother := h p hp
    change p % 32 = 1
    omega
  have hmod := Nat.ModEq.prod_one hone
  rw [hprod] at hmod
  have hc := phase_two_quotient_mod_32 (hl.odd_of_ne_two hl2) hl.two_le
  change ((2 ^ (4 * l) + 1) / 17) % 32 = 1 at hmod
  omega

#print axioms phase_two_seed_order
#print axioms phase_two_seed_stride
#print axioms phase_two_quotient_order_stride
#print axioms phase_two_quotient_mod
#print axioms phase_two_has_root_seventeen_mod_32

end UniformBound
