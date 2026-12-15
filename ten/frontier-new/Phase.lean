import Mathlib.FieldTheory.Finite.Basic
import Mathlib.Tactic.Linarith

namespace Phase
theorem crossing (R B : ℕ) (hR : 0 < R) (u : ℕ → ℕ)
    (hz : u 0 = 0) (hg : ∀ i, u (i+1) ≤ u i + B)
    (hu : ∃ i, R < 2 ^ u i) :
    ∃ i, R < 2 ^ u i ∧ 2 ^ u i ≤ R * 2 ^ B := by
  let i := Nat.find hu
  have hi : R < 2 ^ u i := Nat.find_spec hu
  refine ⟨i, hi, ?_⟩
  have hn : i ≠ 0 := by
    intro he
    rw [he, hz, pow_zero] at hi
    omega
  have hp := Nat.find_min hu (show i - 1 < i by omega)
  have he := hg (i-1)
  rw [Nat.sub_add_cancel (by omega : 1 ≤ i)] at he
  calc
    _ ≤ 2 ^ (u (i-1) + B) := Nat.pow_le_pow_right (by decide) he
    _ = _ := pow_add _ _ _
    _ ≤ _ := Nat.mul_le_mul_right _ (le_of_not_gt hp)

theorem obstruction (R Y r f T k : ℕ) (hR : 0 < R) (hy : 1 < Y)
    (ho : Odd (R*Y)) (he : 2^r + f = R*Y) (ht : 0 < T) (hk : 0 < k) :
    ∃ j < R*Y, ∀ p : ℕ, 2^(r + T*(k+j)) + f = R*p → ¬ p.Prime := by
  let m := (R*Y).totient
  have hm : 0 < m := Nat.totient_pos.mpr (by positivity)
  let j := m - 1 - ((k-1) % m)
  have hl := Nat.mod_lt (k-1) hm
  have hj : j < m := by unfold j; omega
  refine ⟨j, lt_of_lt_of_le hj (Nat.totient_le _), ?_⟩
  intro p hp hprime
  have ha : k+j = m*((k-1)/m + 1) := by
    rw [Nat.mul_add, Nat.mul_one]
    have := Nat.mod_add_div (k-1) m
    unfold j
    omega
  have hb : 2^(r + T*(k+j)) + f ≡ 2^r + f [MOD R*Y] := by
    have hc := (Nat.ModEq.pow_totient (Nat.coprime_two_left.mpr ho)).pow (T*((k-1)/m+1))
    rw [one_pow, ← pow_mul] at hc
    rw [ha, mul_left_comm T m, pow_add]
    simpa only [mul_one] using (hc.mul_left (2^r)).add_right f
  rw [hp, he] at hb
  have hd := Nat.dvd_of_mul_dvd_mul_left hR ((hb.dvd_iff (dvd_refl _)).mpr (dvd_refl _))
  have hy' := (hprime.eq_one_or_self_of_dvd Y hd).resolve_left (by omega)
  have hs : 2^r < (2:ℕ)^(r + T*(k+j)) :=
    Nat.pow_lt_pow_right (by decide) (Nat.lt_add_of_pos_right (by positivity))
  rw [hy'] at he
  omega

#print axioms crossing
#print axioms obstruction
end Phase

namespace Phase
theorem return_time {Y : ℕ} (x : ℕ → Fin Y)
    (forward : ∀ i j, x i = x j → x (i+1) = x (j+1))
    (cancel : ∀ i j, x (i+1) = x (j+1) → x i = x j) :
    ∃ m, 0 < m ∧ m ≤ Y ∧ ∀ n, x (n+m) = x n := by
  obtain ⟨i,j,hne,he⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun z : Fin (Y+1) => x z.val) (by simp)
  have aux : ∀ a b, a < b → b ≤ Y → x a = x b →
      ∃ m, 0 < m ∧ m ≤ Y ∧ x m = x 0 := by
    intro a
    induction a with
    | zero =>
      intro b h hb eq
      exact ⟨b,h,hb,eq.symm⟩
    | succ a ih =>
      rintro (_|b) h hb eq
      · omega
      exact ih b (by omega) (by omega) (cancel a b eq)
  have ex : ∃ m, 0 < m ∧ m ≤ Y ∧ x m = x 0 := by
    rcases lt_or_gt_of_ne hne with h|h
    · exact aux i j h (by omega) he
    · exact aux j i h (by omega) he.symm
  obtain ⟨m,hm,hl,eq⟩ := ex
  exact ⟨m,hm,hl,by
    intro n
    induction n with
    | zero => simpa using eq
    | succ n ih =>
      rw [Nat.succ_add]
      exact forward n (n+m) ih.symm |>.symm⟩
#print axioms return_time
end Phase

namespace Phase
theorem cyclic_cap (R M f h : ℕ) (hr : 0 < R) (hf : f ≤ M)
    (oddF : Odd f) (hh : 0 < h)
    (hin : 2^h ∣ R+f) (hout : R ∣ 2^h+f) : R ≤ M+2 := by
  by_contra! hbig
  have hp := Nat.le_of_dvd (show 0 < R+f by omega) hin
  obtain ⟨k,hk⟩ := hout
  have hk3 : k < 3 := by
    by_contra! he
    have := Nat.mul_le_mul_left R he
    omega
  have hk1 : k = 1 := by
    obtain ⟨z,hz⟩ := oddF
    have hd := pow_dvd_pow (2:ℕ) (show 1 ≤ h by omega)
    rw [pow_one] at hd
    rcases (show k=0 ∨ k=1 ∨ k=2 by omega) with e|e|e
    · rw [e,mul_zero] at hk
      omega
    · exact e
    · rw [e] at hk
      omega
  rw [hk1,mul_one] at hk
  have hs : 2^h ∣ 2*f := by
    rw [← hk] at hin
    rw [show 2^h+f+f=2^h+2*f by omega] at hin
    exact (Nat.dvd_add_iff_right (dvd_refl _)).mpr hin
  have hh2 : h < 2 := by
    by_contra! hge
    have hd : 4 ∣ 2*f := dvd_trans (pow_dvd_pow (2:ℕ) hge) hs
    obtain ⟨z,hz⟩ := oddF
    omega
  rw [show h=1 by omega,pow_one] at hk
  omega
#print axioms cyclic_cap
end Phase

namespace Phase
theorem mod_three (p q b : ℕ) (hp : p%3 ≠ 0) (hq : q%3 ≠ 0)
    (hb : b%3=1 ∨ b%3=2) (he : q+1=b*p) :
    q%3=1 ∧ (p%3=1 → b%3=2) := by
  have hh : (q+1)%3 = (b%3*(p%3))%3 := by rw [he,Nat.mul_mod]
  rcases hb with h|h <;> rw [h] at hh <;> omega

def rank5 (p : ℕ) : ℕ := if p%5=4 then 0 else p%5

theorem mod_five (p q b : ℕ) (hp : p%5 ≠ 0) (hq : q%5 ≠ 0)
    (hb : b%5=2 ∨ b%5=3) (he : q+1=b*p) :
    rank5 p ≤ rank5 q ∧ (rank5 p = rank5 q →
      (p%5=1 ∧ b%5=2) ∨ (p%5=3 ∧ b%5=3)) := by
  have hh : (q+1)%5 = (b%5*(p%5))%5 := by rw [he,Nat.mul_mod]
  unfold rank5
  have hc : p%5=1 ∨ p%5=2 ∨ p%5=3 ∨ p%5=4 := by omega
  rcases hb with h|h <;> rcases hc with e|e|e|e <;> rw [h,e] at hh <;> split_ifs <;> omega
#print axioms mod_three
#print axioms mod_five
end Phase

namespace Phase
theorem shared_mersenne (m d u t : ℕ) (hm : 0 < m) (hd : d ≤ 2*m)
    (ht : 3 ≤ t) (he : 2^u + (m+d) = m*2^t) :
    (2^t-1)^2 ≤ 3*(m*(2^t-1)) := by
  have hp : 8 ≤ 2^t := Nat.pow_le_pow_right (by decide : 0 < 2) ht
  have hu : t ≤ u := by
    by_contra! h
    have h1 := Nat.pow_le_pow_right (by decide : 0 < 2) h
    rw [pow_succ] at h1
    have h2 := Nat.mul_le_mul_right (2^t-3) (show 1 ≤ m from hm)
    rw [one_mul, Nat.mul_sub] at h2
    omega
  have hv : 2^t ∣ m+d := by
    apply (Nat.dvd_add_iff_right (pow_dvd_pow (2:ℕ) hu)).mpr
    rw [he]
    exact dvd_mul_left _ _
  have hx := Nat.le_of_dvd (show 0 < m+d by omega) hv
  rw [sq, ← mul_assoc]
  exact Nat.mul_le_mul_right _ (by omega)

theorem virtual_quotient (R u t d f : ℕ) (ha : 2^u+d=R)
    (hb : R+f=2^t*d) :
    2^(u+t)+f=R*(2^t-1) := by
  rw [Nat.mul_sub, mul_one, pow_add]
  have hc := congrArg (fun x : ℕ => 2^t*x) ha
  rw [mul_add,mul_comm (2^t) (2^u),mul_comm (2^t) R] at hc
  omega
#print axioms shared_mersenne
#print axioms virtual_quotient
end Phase
