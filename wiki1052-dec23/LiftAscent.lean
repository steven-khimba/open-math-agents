import Mathlib.Tactic
import Mathlib.NumberTheory.Multiplicity
namespace LiftAscent1052

theorem witness (n : ℕ) (hn : n % 3 = 2) :
    ∃ p : ℕ, p.Prime ∧ p % 3 = 2 ∧ padicValNat p n % 2 = 1 := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    obtain ⟨p,hp,m,hm⟩ := Nat.exists_prime_and_dvd (show n ≠ 1 by omega)
    have hpos : 0 < m := Nat.pos_of_ne_zero (by intro h; simp [h] at hm; omega)
    have hlt : m < n := hm.symm ▸ (show m < p*m by nlinarith [hp.one_lt])
    have hmod := hn
    rw [hm, Nat.mul_mod] at hmod
    by_cases h : p % 3 = 1
    · obtain ⟨q,hq,hq3,hv⟩ := ih m hlt (by simpa [h] using hmod)
      have : Fact q.Prime := ⟨hq⟩
      have nd : ¬ q ∣ p := by
        intro hd
        have := (Nat.prime_dvd_prime_iff_eq hq hp).mp hd
        omega
      exact ⟨q,hq,hq3, by rw [hm,padicValNat.mul hp.ne_zero hpos.ne',
        padicValNat.eq_zero_of_not_dvd nd,zero_add]; exact hv⟩
    have hp3 : p % 3 = 2 := by
      by_contra hh
      rw [show p % 3 = 0 by omega] at hmod
      simp at hmod
    have : Fact p.Prime := ⟨hp⟩
    by_cases hd : p ∣ m
    · obtain ⟨k,hk⟩ := hd
      have hkpos : 0 < k := Nat.pos_of_ne_zero (by intro h0; simp [h0] at hk; omega)
      have hklt : k < m := by rw [hk]; nlinarith [hp.one_lt]
      rw [hp3,hk,Nat.mul_mod p k,hp3] at hmod
      obtain ⟨q,hq,hq3,hv⟩ := ih k (hklt.trans hlt) (by omega)
      have : Fact q.Prime := ⟨hq⟩
      refine ⟨q,hq,hq3,?_⟩
      rw [hm,padicValNat.mul hp.ne_zero hpos.ne',hk,padicValNat.mul hp.ne_zero hkpos.ne']
      omega
    · exact ⟨p,hp,hp3,by rw [hm,padicValNat.mul hp.ne_zero hpos.ne',
        padicValNat.self hp.one_lt,padicValNat.eq_zero_of_not_dvd hd]⟩

theorem layer (x r Q : ℕ) (pr : r.Prime) (hr : Odd r) (hr3 : r % 3 = 2)
    (hx : x % 3 = 1) (hd : r ∣ x+1) (h : x^r+1 = (x+1)*Q) :
    ∃ s : ℕ, s.Prime ∧ s % 3 = 2 ∧ s ≠ r ∧ padicValNat s Q % 2 = 1 := by
  have : Fact r.Prime := ⟨pr⟩
  have hn : ¬r ∣ x := fun d => pr.not_dvd_one ((Nat.dvd_add_right d).mp hd)
  have he := padicValNat.pow_add_pow hr hd hn hr
  have hQ : Q ≠ 0 := by intro hz; simp [hz] at h
  rw [one_pow,h,padicValNat.mul (by omega) hQ,padicValNat.self pr.one_lt] at he
  have hv : padicValNat r Q = 1 := by omega
  have h3 := congrArg (· % 3) h
  rw [Nat.add_mod,Nat.pow_mod,hx,one_pow,Nat.mul_mod,Nat.add_mod x 1,hx] at h3
  change 2 = 2 * (Q % 3) % 3 at h3
  have q3 : Q % 3 = 1 := by omega
  have dq : r ∣ Q := by
    by_contra hd'
    rw [padicValNat.eq_zero_of_not_dvd hd'] at hv
    contradiction
  obtain ⟨k,hk⟩ := dq
  have kp : k ≠ 0 := by intro hz; simp [hz] at hk; contradiction
  rw [hk,padicValNat.mul pr.ne_zero kp,padicValNat.self pr.one_lt] at hv
  rw [hk,Nat.mul_mod,hr3] at q3
  obtain ⟨s,ps,hs3,hs⟩ := witness k (by omega)
  have ne : s ≠ r := by intro eq; subst s; omega
  have : Fact s.Prime := ⟨ps⟩
  have nd : ¬s ∣ r := fun d => ne ((Nat.prime_dvd_prime_iff_eq ps pr).mp d)
  exact ⟨s,ps,hs3,ne,by rw [hk,padicValNat.mul pr.ne_zero kp,
    padicValNat.eq_zero_of_not_dvd nd,zero_add]; exact hs⟩
#print axioms witness
#print axioms layer
end LiftAscent1052
