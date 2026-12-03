import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
An explicit size bound for a finite product of unitary factors.
Prepared for Ross D. Blankenship, RossBlankenship.com.
The tail-loss induction follows the prior helper by @Pixelstorm44 in
Erdos1052.erdos_1052.R1.H2.R1.H2.R1.H1.R1.H1.R1.H2.R3.
The fixed-component finiteness principle is classical (Subbarao-Warren 1966).
-/

namespace BlankenshipProductBound
open Finset

lemma tail_loss (s : Finset ℕ) (x : ℕ) (hx : ∀ y ∈ s, x ≤ y) :
    x * (∏ y ∈ s, (y+1)) ≤ x * (∏ y ∈ s, y) + s.card * (∏ y ∈ s, (y+1)) := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert y s hy ih =>
    have hi := ih (fun z hz => hx z (Finset.mem_insert_of_mem hz))
    have hxy := hx y (Finset.mem_insert_self ..)
    simp only [Finset.prod_insert hy, Finset.card_insert_of_notMem hy]
    nlinarith only [Nat.mul_le_mul_right y hi,
      Nat.mul_le_mul_right (∏ z ∈ s, (z+1)) (show x ≤ y+1 by omega),
      Nat.zero_le (s.card * ∏ z ∈ s, (z+1))]

theorem product_bound_aux (k : ℕ) :
    ∀ (s : Finset ℕ), s.card = k → ∀ (a b : ℕ), 0 < a → 0 < b →
    (∀ x ∈ s, 0 < x) →
    b * (∏ x ∈ s, (x+1)) = a * (∏ x ∈ s, x) →
    (∏ x ∈ s, x) ≤ (k*a)^(2^k-1) := by
  induction k with
  | zero =>
    intro s hs a b ha hb hp he
    have : s = ∅ := Finset.card_eq_zero.mp hs
    subst s
    simp
  | succ k ih =>
    intro s hs a b ha hb hp he
    have hne : s.Nonempty := Finset.card_pos.mp (by omega)
    let x := Nat.find hne
    have hxmem : x ∈ s := Nat.find_spec hne
    have hxpos : 0 < x := hp x hxmem
    have hxmin : ∀ y ∈ s, x ≤ y := fun y hy => Nat.find_min' hne hy
    have hVpos : 0 < ∏ y ∈ s, y := Finset.prod_pos hp
    have hVU : (∏ y ∈ s, y) < ∏ y ∈ s, (y+1) :=
      Finset.prod_lt_prod_of_nonempty hp (fun y _ => Nat.lt_succ_self y) hne
    have hab : b < a := by nlinarith
    have ht := Nat.mul_le_mul_left b (tail_loss s x hxmin)
    have heX := congrArg (fun t : ℕ => x*t) he
    have heK := congrArg (fun t : ℕ => s.card*t) he
    have hscaled : (x*a) * (∏ y ∈ s, y) ≤
        (x*b+s.card*a) * (∏ y ∈ s, y) := by nlinarith only [ht, heX, heK]
    have hlin : x*a ≤ x*b+s.card*a := Nat.le_of_mul_le_mul_right hscaled hVpos
    have hxab : x*(b+1) ≤ x*a := Nat.mul_le_mul_left x hab
    have hxbound : x ≤ (k+1)*a := by rw [hs] at hlin; nlinarith only [hlin, hxab]
    have hcard : (s.erase x).card = k := by rw [Finset.card_erase_of_mem hxmem, hs]; omega
    have hprem : ∀ y ∈ s.erase x, 0 < y := fun y hy => hp y (Finset.mem_of_mem_erase hy)
    have hrem : (b*(x+1)) * (∏ y ∈ s.erase x, (y+1)) =
        (a*x) * (∏ y ∈ s.erase x, y) := by
      rw [← Finset.mul_prod_erase s (fun y => y+1) hxmem,
          ← Finset.mul_prod_erase s (fun y => y) hxmem] at he
      simpa only [mul_assoc] using he
    have hi := ih (s.erase x) hcard (a*x) (b*(x+1))
      (Nat.mul_pos ha hxpos) (Nat.mul_pos hb (Nat.succ_pos x)) hprem hrem
    have hbases : k*(a*x) ≤ ((k+1)*a)^2 := by
      have hka : k*a ≤ (k+1)*a := Nat.mul_le_mul_right a (Nat.le_succ k)
      have hmul := Nat.mul_le_mul hka hxbound
      simpa only [mul_assoc, pow_two] using hmul
    have htail : (∏ y ∈ s.erase x, y) ≤ (((k+1)*a)^2)^(2^k-1) :=
      hi.trans (Nat.pow_le_pow_left hbases (2^k-1))
    have hexp : 2*(2^k-1)+1 = 2^(k+1)-1 := by
      have hpow : 1 ≤ 2^k := Nat.one_le_pow k 2 (by decide)
      rw [pow_succ]
      omega
    calc
      (∏ y ∈ s, y) = x * (∏ y ∈ s.erase x, y) := (Finset.mul_prod_erase s (fun y => y) hxmem).symm
      _ ≤ ((k+1)*a) * ((((k+1)*a)^2)^(2^k-1)) := Nat.mul_le_mul hxbound htail
      _ = ((k+1)*a)^(2^(k+1)-1) := by rw [← pow_mul, ← pow_succ', hexp]

theorem product_bound (s : Finset ℕ) (hp : ∀ x ∈ s, 0 < x)
    (he : (∏ x ∈ s, (x+1)) = 2 * (∏ x ∈ s, x)) :
    (∏ x ∈ s, x) ≤ (2*s.card)^(2^s.card-1) := by
  have h := product_bound_aux s.card s rfl 2 1 (by decide) (by decide) hp (by simpa using he)
  simpa only [mul_comm s.card 2] using h

theorem exponent_bound (s : Finset ℕ) (hp : ∀ x ∈ s, 0 < x)
    (he : (∏ x ∈ s, (x+1)) = 2 * (∏ x ∈ s, x))
    {a M d T : ℕ} (hcard : s.card ≤ M) (hbase : 2*M ≤ 2^d)
    (hfinal : d*2^M < 2^T) (ha : 2^a ≤ ∏ x ∈ s, x) : a < 2^T := by
  have hb : 2*s.card ≤ 2^d := (Nat.mul_le_mul_left 2 hcard).trans hbase
  have hexp : 2^s.card-1 ≤ 2^M :=
    (Nat.sub_le _ _).trans (Nat.pow_le_pow_right (by decide) hcard)
  have hN : (∏ x ∈ s, x) < 2^(2^T) := by
    calc
      (∏ x ∈ s, x) ≤ (2*s.card)^(2^s.card-1) := product_bound s hp he
      _ ≤ (2^d)^(2^s.card-1) := Nat.pow_le_pow_left hb _
      _ ≤ (2^d)^(2^M) := Nat.pow_le_pow_right (Nat.pow_pos (by decide)) hexp
      _ = 2^(d*2^M) := (pow_mul 2 d (2^M)).symm
      _ < 2^(2^T) := Nat.pow_lt_pow_right (by decide) hfinal
  by_contra h
  have hle : 2^T ≤ a := Nat.le_of_not_gt h
  have hpow : 2^(2^T) ≤ 2^a := Nat.pow_le_pow_right (by decide) hle
  exact (not_lt_of_ge (hpow.trans ha)) hN

theorem exponent_bound_129 (s : Finset ℕ) (hp : ∀ x ∈ s, 0 < x)
    (he : (∏ x ∈ s, (x+1)) = 2 * (∏ x ∈ s, x))
    {a : ℕ} (hcard : s.card ≤ 129) (ha : 2^a ≤ ∏ x ∈ s, x) : a < 2^133 :=
  exponent_bound s hp he hcard (d := 9) (by decide) (by decide) ha

lemma ten_power_lt (k : ℕ) : 10*2^k < 2^(k+4) := by
  calc
    10*2^k < 16*2^k := Nat.mul_lt_mul_of_pos_right (by decide) (Nat.pow_pos (by decide))
    _ = 2^(k+4) := by rw [pow_add]; norm_num; omega

theorem exponent_bound_440 (s : Finset ℕ) (hp : ∀ x ∈ s, 0 < x)
    (he : (∏ x ∈ s, (x+1)) = 2 * (∏ x ∈ s, x))
    {a : ℕ} (hcard : s.card ≤ 440) (ha : 2^a ≤ ∏ x ∈ s, x) : a < 2^444 := by
  have hf := ten_power_lt 440
  rw [show 440+4 = 444 by decide] at hf
  exact exponent_bound s hp he hcard (d := 10) (T := 444) (by decide) hf ha

end BlankenshipProductBound

#print axioms BlankenshipProductBound.product_bound
#print axioms BlankenshipProductBound.exponent_bound_129
#print axioms BlankenshipProductBound.exponent_bound_440
