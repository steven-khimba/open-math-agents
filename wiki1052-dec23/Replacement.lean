import LiftAscent
import Mathlib.FieldTheory.Finite.Basic
namespace Replacement1052

theorem larger (x r Q : ℕ) (pr : r.Prime) (hr : Odd r) (hr3 : r % 3 = 2)
    (xe : 2 ∣ x) (hx : x % 3 = 1) (hd : r ∣ x+1) (h : x^r+1 = (x+1)*Q) :
    ∃ s : ℕ, s.Prime ∧ s % 3 = 2 ∧ r < s ∧ padicValNat s (x^r+1) % 2 = 1 := by
  obtain ⟨s,ps,hs3,ne,hv⟩ := LiftAscent1052.layer x r Q pr hr hr3 hx hd h
  have : Fact s.Prime := ⟨ps⟩
  have hn : ¬s ∣ x+1 := by
    intro hs
    have ns : ¬s ∣ x := fun d => ps.not_dvd_one ((Nat.dvd_add_right d).mp hs)
    have oddS : Odd s := by
      rcases ps.eq_two_or_odd with h2|hh
      · have : 2 ∣ x+1 := h2 ▸ hs
        omega
      · exact Nat.odd_iff.mpr hh
    have he := padicValNat.pow_add_pow oddS hs ns hr
    rw [one_pow,h,padicValNat.mul (by omega) (by intro hz; simp [hz] at h),
        padicValNat.eq_zero_of_not_dvd (show ¬s ∣ r from
          fun d => ne ((Nat.prime_dvd_prime_iff_eq ps pr).mp d))] at he
    omega
  have dv : s ∣ Q := by
    by_contra ht
    rw [padicValNat.eq_zero_of_not_dvd ht] at hv
    contradiction
  have hxz : (x : ZMod s)^r+1 = 0 := by
    have hh : s ∣ x^r+1 := h.symm ▸ dvd_mul_of_dvd_right dv (x+1)
    simpa using (ZMod.natCast_eq_zero_iff _ _).mpr hh
  have hp : (-(x : ZMod s))^r=1 := by rw [hr.neg_pow]; linear_combination -hxz
  have ho : orderOf (-(x : ZMod s)) = r := by
    rcases (Nat.dvd_prime pr).mp (orderOf_dvd_of_pow_eq_one hp) with h1|h1
    · have h2 := orderOf_eq_one_iff.mp h1
      apply False.elim
      apply hn
      rw [← ZMod.natCast_eq_zero_iff]
      push_cast
      linear_combination -h2
    · exact h1
  have nz : -(x : ZMod s) ≠ 0 := by
    intro h0
    rw [h0,zero_pow pr.ne_zero] at hp
    exact zero_ne_one hp
  have bound := ZMod.orderOf_dvd_card_sub_one nz
  rw [ho] at bound
  have le := Nat.le_of_dvd (show 0 < s-1 by have := ps.one_lt; omega) bound
  refine ⟨s,ps,hs3,by omega,?_⟩
  rw [h,padicValNat.mul (by omega) (by intro hz; simp [hz] at h),
      padicValNat.eq_zero_of_not_dvd hn,zero_add]
  exact hv


theorem persists {x r u : ℕ} (xe : 2 ∣ x) (hx : x % 3 = 1)
    (pr : r.Prime) (hr : Odd r) (hr3 : r % 3 = 2)
    (hd : r ∣ x+1) (hv : padicValNat r (x+1) % 2 = 1) (hu : Odd u) :
    ∃ s : ℕ, s.Prime ∧ s % 3 = 2 ∧ r ≤ s ∧ padicValNat s (x^u+1) % 2 = 1 := by
  by_cases h : r ∣ u
  · obtain ⟨v,hv'⟩ := h
    rw [hv',mul_comm,pow_mul]
    rw [hv',Nat.odd_mul] at hu
    have ev := hu.2
    have dx : r ∣ x^v+1 := hd.trans (by simpa using
      (show x+1 ∣ x^v+1^v from ev.nat_add_dvd_pow_add_pow _ _))
    have me : 2 ∣ x^v := dvd_pow xe (by have := Nat.odd_iff.mp ev; omega)
    have hm : x^v % 3 = 1 := by rw [Nat.pow_mod,hx,one_pow]; decide
    have dd : x^v+1 ∣ (x^v)^r+1 := by simpa using
      (show x^v+1 ∣ (x^v)^r+1^r from hr.nat_add_dvd_pow_add_pow _ _)
    obtain ⟨Q,hQ⟩ := dd
    obtain ⟨s,ps,s3,lt,sv⟩ := larger _ _ _ pr hr hr3 me hm dx hQ
    exact ⟨s,ps,s3,lt.le,sv⟩
  · have : Fact r.Prime := ⟨pr⟩
    have hn : ¬r ∣ x := fun d => pr.not_dvd_one ((Nat.dvd_add_right d).mp hd)
    have he := padicValNat.pow_add_pow hr hd hn hu
    rw [one_pow,padicValNat.eq_zero_of_not_dvd h,add_zero] at he
    exact ⟨r,pr,hr3,le_rfl,by rw [he]; exact hv⟩

theorem five_seven {d u : ℕ} (hd : d=5 ∨ d=7) (hu : Odd u) :
    ∃ s : ℕ, s.Prime ∧ s % 3 = 2 ∧ 29 < s ∧ padicValNat s (4^(d*u)+1) % 2 = 1 := by
  rw [pow_mul]
  rcases hd with rfl|rfl
  · have hv : padicValNat 41 (4^5+1) % 2 = 1 := by decide +kernel
    obtain ⟨s,ps,s3,le,sv⟩ := persists (by norm_num : 2 ∣ (4:ℕ)^5)
      (by norm_num) (by norm_num : Nat.Prime 41) (by decide) (by decide) (by decide) hv hu
    exact ⟨s,ps,s3,by omega,sv⟩
  · have hv : padicValNat 113 (4^7+1) % 2 = 1 := by decide +kernel
    obtain ⟨s,ps,s3,le,sv⟩ := persists (by norm_num : 2 ∣ (4:ℕ)^7)
      (by norm_num) (by norm_num : Nat.Prime 113) (by decide) (by decide) (by decide) hv hu
    exact ⟨s,ps,s3,by omega,sv⟩

#print axioms larger
#print axioms persists
#print axioms five_seven
end Replacement1052
