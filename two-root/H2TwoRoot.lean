import Mathlib

/-! A collision obstruction when the odd binary seed is three times two primes. -/
namespace TwoRoot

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

lemma child {q : ℕ} (h8 : q%8 = 3) (h3 : q%3 = 1) :
    ∃ r : ℕ, r.Prime ∧ r ≠ 2 ∧ r%3 = 2 ∧ r ∣ q+1 := by
  obtain ⟨r,hr,hd,hm⟩ := negative_factor ((q+1)/4) (by omega)
  refine ⟨r,hr,?_,hm,hd.trans (Nat.div_dvd_of_dvd (by omega))⟩
  rintro rfl
  omega

lemma collision {p q r A : ℕ} (hr : r.Prime) (h3 : r%3 = 2)
    (hs : 3*p*q = 2^A+1) (hq : r ∣ q+1)
    (ht : (2 : ZMod r)^A = 2) : r ∣ p+1 := by
  let _ : Fact r.Prime := ⟨hr⟩
  have he : (3 : ZMod r)*p*q = 2^A+1 := by simpa using congrArg (fun x : ℕ => (x : ZMod r)) hs
  have hz : (q : ZMod r)+1 = 0 := by
    simpa using (ZMod.natCast_eq_zero_iff (q+1) r).mpr hq
  have hn : (3 : ZMod r) ≠ 0 := by
    have h : ¬r ∣ 3 := fun hd => by
      have := (Nat.prime_dvd_prime_iff_eq hr (by decide : Nat.Prime 3)).mp hd
      omega
    simpa using mt (ZMod.natCast_eq_zero_iff 3 r).mp h
  rw [ht, eq_neg_of_add_eq_zero_left hz] at he
  apply (ZMod.natCast_eq_zero_iff (p+1) r).mp
  push_cast
  apply (mul_eq_zero.mp (show (3 : ZMod r)*(p+1) = 0 by linear_combination -he)).resolve_left hn

end TwoRoot

namespace TwoRoot

theorem obstruction {p q A B : ℕ} (ha : Odd A) (ha3 : 3 ≤ A)
    (hp : p.Prime) (hq : q.Prime) (hp3 : p%3 = 1) (hq3 : q%3 = 1)
    (hs : 3*p*q = 2^A+1)
    (small : ∀ r : ℕ, r.Prime → r ≠ 2 → r%3 = 2 → r ∣ p+1 ∨ r ∣ q+1 → r ≤ B)
    (unique : ∀ r : ℕ, r.Prime → r ≠ 2 → r%3 = 2 → r ∣ p+1 → ¬ r ∣ q+1) :
    ∃ r : ℕ, r.Prime ∧ r ≠ 2 ∧ r%3 = 2 ∧ r ≤ B ∧
      (r ∣ p+1 ∨ r ∣ q+1) ∧ ¬(r-1) ∣ (A-1) := by
  have hp8 := root_mod_eight hp (by omega) ha (by rw [← hs]; exact dvd_mul_of_dvd_left (dvd_mul_left _ _) _)
  have hq8 := root_mod_eight hq (by omega) ha (by rw [← hs]; exact dvd_mul_left _ _)
  have h8 : p%8 = 3 ∨ q%8 = 3 := by
    by_contra! h
    have hp1 := hp8.resolve_right h.1
    have hq1 := hq8.resolve_right h.2
    have hd : 8 ∣ 2^A := pow_dvd_pow 2 ha3
    have ht := congrArg (fun x : ℕ => x%8) hs
    change 3*p*q%8 = (2^A+1)%8 at ht
    rw [Nat.mul_mod, Nat.mul_mod 3 p, hp1, hq1, Nat.add_mod, Nat.mod_eq_zero_of_dvd hd] at ht
    norm_num at ht
  have hc : ∃ r : ℕ, r.Prime ∧ r ≠ 2 ∧ r%3 = 2 ∧ (r ∣ p+1 ∨ r ∣ q+1) := by
    rcases h8 with h | h
    · obtain ⟨r,hr,h2,h3,hc⟩ := child h hp3
      exact ⟨r,hr,h2,h3,Or.inl hc⟩
    · obtain ⟨r,hr,h2,h3,hc⟩ := child h hq3
      exact ⟨r,hr,h2,h3,Or.inr hc⟩
  obtain ⟨r,hr,h2,h3,hc⟩ := hc
  refine ⟨r,hr,h2,h3,small r hr h2 h3 hc,hc,?_⟩
  rintro ⟨k,hk⟩
  let _ : Fact r.Prime := ⟨hr⟩
  have hn : (2 : ZMod r) ≠ 0 := by
    have h : ¬r ∣ 2 := fun hd => h2 ((Nat.prime_dvd_prime_iff_eq hr Nat.prime_two).mp hd)
    simpa using mt (ZMod.natCast_eq_zero_iff 2 r).mp h
  have ht : (2 : ZMod r)^A = 2 := by
    rw [show A = (r-1)*k+1 by omega, pow_succ, pow_mul,
        ZMod.pow_card_sub_one_eq_one hn, one_pow, one_mul]
  rcases hc with h | h
  · exact unique r hr h2 h3 h (collision (p := q) hr h3 (by rw [mul_right_comm]; exact hs) h ht)
  · exact unique r hr h2 h3 (collision hr h3 hs h ht) h

#print axioms obstruction
end TwoRoot

namespace TwoRoot

/-- A common progression for all possible negative children through B. -/
theorem exclude_progression {p q A B : ℕ} (ha : Odd A) (ha3 : 3 ≤ A)
    (hp : p.Prime) (hq : q.Prime) (hp3 : p%3 = 1) (hq3 : q%3 = 1)
    (hs : 3*p*q = 2^A+1)
    (small : ∀ r : ℕ, r.Prime → r ≠ 2 → r%3 = 2 → r ∣ p+1 ∨ r ∣ q+1 → r ≤ B)
    (unique : ∀ r : ℕ, r.Prime → r ≠ 2 → r%3 = 2 → r ∣ p+1 → ¬ r ∣ q+1) :
    ¬ B.factorial ∣ A-1 := by
  obtain ⟨r,hr,_,_,hle,_,hnd⟩ := obstruction ha ha3 hp hq hp3 hq3 hs small unique
  intro hd
  have := hr.two_le
  exact hnd ((Nat.dvd_factorial (by omega : 0 < r-1) (by omega : r-1 ≤ B)).trans hd)

#print axioms exclude_progression
end TwoRoot

namespace TwoRoot

/-- Beyond the entire possible product of negative children, a cost-two
root must have another child. R holds all the negative factors. -/
theorem branch {A q R D : ℕ} (ha : 2^741 ≤ A) (hq : 6*A+1 ≤ q)
    (he : q+1 = 4*R*D)
    (hr : R ≤ 17 * (2^38)^6 * 2^50 * 2^64 * 2^96 * 2^128 * 2^170) :
    1 < D := by
  by_contra! h
  have ht := Nat.mul_le_mul_left (4*R) h
  rw [mul_one, ← he] at ht
  norm_num at hr ha
  omega

/-- The order bound and the residue of the root give the factor six. -/
lemma root_floor {A q : ℕ} (ha : A%3 = 1) (hq : q%3 = 1)
    (h : 1 < q) (ho : 2*A ∣ q-1) : 6*A+1 ≤ q := by
  obtain ⟨k,hk⟩ := ho
  have h3 := congrArg (fun x : ℕ => x%3) hk
  change (q-1)%3 = 2*A*k%3 at h3
  rw [Nat.mul_mod, Nat.mul_mod 2 A, ha] at h3
  have hlow : 3 ≤ k := by
    by_contra! hl
    interval_cases k <;> norm_num at h3 hk <;> omega
  have := Nat.mul_le_mul_left (2*A) hlow
  omega

#print axioms branch
#print axioms root_floor
end TwoRoot
