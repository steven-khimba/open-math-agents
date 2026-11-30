import OMAStatements.S_oeis_a402459
import Mathlib.Data.Int.ModEq
import Mathlib.Data.Nat.Digits.Lemmas
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! An exact restatement of the ternary square conjecture in an integral norm orbit. -/

set_option maxRecDepth 8192
set_option maxHeartbeats 8000000

namespace TernaryQuadraticDescent

private def step (p : ℤ × ℤ) : ℤ × ℤ := (-p.1 - 4*p.2, 2*p.1 - p.2)

/-- Multiplication by a power of `-1 + 2√(-2)` in integer coordinates. -/
def walk : ℕ → (ℤ × ℤ) → (ℤ × ℤ)
  | 0, p => p
  | a+1, p => step (walk a p)

private theorem oriented_residue (x y : ℤ) (h₁ : (x^2 + 2*y^2)%9 = 0)
    (h₂ : (x+y)%3 ≠ 0) : (x-4*y)%9 = 0 := by
  have xs := Int.mod_modEq x 9
  have ys := Int.mod_modEq y 9
  have hq := (xs.pow 2).add ((ys.pow 2).mul_left 2)
  have hr := xs.add ys
  have hq' : (((x%9)^2 + 2*(y%9)^2)%9) = 0 := hq.trans (show x^2+2*y^2 ≡ 0 [ZMOD 9] by simpa [Int.ModEq] using h₁)
  have hr' : ((x%9)+(y%9))%3 ≠ 0 := by
    have he : ((x%9)+(y%9))%3 = (x+y)%3 := hr.of_dvd (by decide : (3:ℤ)∣9)
    rw [he]
    exact h₂
  have he : (x%9 - 4*(y%9))%9 = (x-4*y)%9 := xs.sub (ys.mul_left 4)
  rw [← he]
  have xl := Int.emod_nonneg x (by decide : (9:ℤ) ≠ 0)
  have xu := Int.emod_lt_of_pos x (by decide : (0:ℤ) < 9)
  have yl := Int.emod_nonneg y (by decide : (9:ℤ) ≠ 0)
  have yu := Int.emod_lt_of_pos y (by decide : (0:ℤ) < 9)
  interval_cases hx : x%9 <;> interval_cases hy : y%9
  all_goals first | (norm_num [hx,hy] at hq'; done) |
    (norm_num [hx,hy] at hr'; done) | norm_num [hx,hy]

private theorem descend (c : ℤ) (a : ℕ) (x y : ℤ)
    (h : x^2 + 2*y^2 = c*9^a) (hor : (x+y)%3 ≠ 0) :
    ∃ u v : ℤ, u^2+2*v^2=c ∧ walk a (u,v)=(x,y) := by
  induction a generalizing x y with
  | zero => exact ⟨x,y,by simpa using h,rfl⟩
  | succ a ih =>
    have hz : (x^2+2*y^2)%9=0 := by rw [h,pow_succ,← mul_assoc]; simp
    have ht := oriented_residue x y hz hor
    let u := (4*y-x)/9
    let v := (-2*x-y)/9
    have hu : u * 9 = 4*y-x := by
      exact Int.ediv_mul_cancel_of_emod_eq_zero (by omega)
    have hv : v * 9 = -2*x-y := by
      exact Int.ediv_mul_cancel_of_emod_eq_zero (by omega)
    have hx : x = -u-4*v := by omega
    have hy : y = 2*u-v := by omega
    have hn : u^2+2*v^2 = c*9^a := by
      rw [pow_succ (9:ℤ) a,hx,hy] at h
      have hmul : 9 * (u^2+2*v^2) = 9 * (c*9^a) := by linear_combination h
      exact mul_left_cancel₀ (by decide : (9:ℤ) ≠ 0) hmul
    have hp : (u+v)%3 ≠ 0 := by omega
    obtain ⟨u₀,v₀,hn₀,hw⟩ := ih u v hn hp
    refine ⟨u₀,v₀,hn₀,?_⟩
    rw [walk,hw,step,Prod.mk.injEq]
    exact ⟨hx.symm,hy.symm⟩

private theorem shift_add_repunits (ds : List ℕ) :
    2 * Nat.ofDigits 3 (ds.map (·+1)) + 1 = 2 * Nat.ofDigits 3 ds + 3^ds.length := by
  induction ds with
  | nil => decide
  | cons d ds ih =>
    simp only [List.map_cons,Nat.ofDigits_cons,List.length_cons,pow_succ]
    omega

end TernaryQuadraticDescent

namespace TernaryQuadraticDescent

private def norm (p : ℤ × ℤ) : ℤ := p.1^2+2*p.2^2

private theorem walk_norm (a : ℕ) (p : ℤ × ℤ) : norm (walk a p) = norm p * 9^a := by
  induction a with
  | zero => simp [walk]
  | succ a ih =>
    calc
      norm (walk (a+1) p) = 9 * norm (walk a p) := by simp only [walk,step,norm]; ring
      _ = norm p * 9^(a+1) := by rw [ih,pow_succ]; ring

private theorem scaled_digits {b a : ℕ} (hb : 0<b) :
    Nat.digits 3 (b^2*9^a) = List.replicate (2*a) 0 ++ Nat.digits 3 (b^2) := by
  have ha : (3:ℕ)^(2*a) = 9^a := pow_mul 3 2 a
  rw [← ha, Nat.mul_comm (b^2)]
  exact Nat.digits_base_pow_mul (by decide) (pow_pos hb 2)

private theorem scaled_shift {b a : ℕ} (hb : 0<b) :
    2*Nat.ofDigits 3 ((Nat.digits 3 (b^2*9^a)).map (·+1))+1 =
      (2*b^2+3^(Nat.digits 3 (b^2)).length)*9^a := by
  have hd : (Nat.digits 3 (b^2*9^a)).length = 2*a+(Nat.digits 3 (b^2)).length := by
    rw [scaled_digits hb,List.length_append,List.length_replicate]
  have h := shift_add_repunits (Nat.digits 3 (b^2*9^a))
  rw [Nat.ofDigits_digits,hd,pow_add,pow_mul] at h
  exact h.trans (by ring)

private theorem coe_scaled_norm {b a : ℕ} {u v : ℤ}
    (hn : u^2+2*v^2 = ((2*b^2+3^(Nat.digits 3 (b^2)).length : ℕ):ℤ))
    (h1 : (walk a (u,v)).1 = 1) :
    1+2*(walk a (u,v)).2.natAbs^2 = (2*b^2+3^(Nat.digits 3 (b^2)).length)*9^a := by
  have h := walk_norm a (u,v)
  simp only [norm] at h
  rw [h1,one_pow,hn,← Int.natAbs_pow_two (walk a (u,v)).2] at h
  exact_mod_cast h

/-- The conjecture is equivalent to excluding first coordinate one in a definite norm orbit. -/
theorem conjecture_iff_norm_orbit :
    (type_of% @OMA.S_oeis_a402459.main) ↔
    ∀ b a : ℕ, 0<b → ¬3∣b → 2 ∉ Nat.digits 3 (b^2) → ∀ u v : ℤ,
      u^2+2*v^2 = ((2*b^2+3^(Nat.digits 3 (b^2)).length : ℕ):ℤ) → (walk a (u,v)).1 ≠ 1 := by
  constructor
  · intro h b a hb _ hd u v hn hfirst
    have hnorm := coe_scaled_norm hn hfirst
    have he := scaled_shift (a := a) hb
    let y := (walk a (u,v)).2.natAbs
    apply h
    refine ⟨b^2*9^a,by positivity,⟨b*3^a,?_⟩,?_,⟨y,?_⟩⟩
    · rw [← pow_two,mul_pow,← pow_mul (3:ℕ) a 2,Nat.mul_comm a 2,pow_mul]
      rfl
    · simpa [scaled_digits hb] using hd
    · rw [← pow_two]
      change _ = (walk a (u,v)).2.natAbs^2
      omega
  · intro hcontra h
    obtain ⟨m,hm,⟨x,hx⟩,h2,⟨y,hy⟩⟩ := h
    have hx0 : x≠0 := by rintro rfl; simp at hx; omega
    let a := x.factorization 3
    let b := ordCompl[3] x
    have hb : 0<b := Nat.ordCompl_pos 3 hx0
    have hb3 : ¬3∣b := Nat.not_dvd_ordCompl Nat.prime_three hx0
    have hsplit : 3^a*b=x := by
      simpa [a,b,Nat.prime_three] using Nat.ordProj_mul_ordCompl_eq_self x 3
    have hdiv : m=b^2*9^a := by
      rw [hx,← hsplit,← pow_two,mul_pow,← pow_mul (3:ℕ) a 2,Nat.mul_comm a 2,pow_mul,mul_comm]
      rfl
    rw [hdiv] at h2 hy
    have hd : 2 ∉ Nat.digits 3 (b^2) := by simpa [scaled_digits hb] using h2
    let c : ℕ := 2*b^2+3^(Nat.digits 3 (b^2)).length
    have he := scaled_shift (a := a) hb
    change 2*Nat.ofDigits 3 ((Nat.digits 3 (b^2*9^a)).map (·+1))+1=c*9^a at he
    rw [hy] at he
    have hyNat : 1+2*y^2=c*9^a := by
      rw [pow_two y, Nat.add_comm (1:ℕ)]
      exact he
    have hyz : (1:ℤ)+2*(y:ℤ)^2 = (c:ℤ)*9^a := by exact_mod_cast hyNat
    have hor : ∃ z : ℤ, 1^2+2*z^2=(c:ℤ)*9^a ∧ (1+z)%3 ≠ 0 := by
      by_cases hh : (1+(y:ℤ))%3=0
      · exact ⟨-(y:ℤ),by nlinarith [hyz],by omega⟩
      · exact ⟨y,by nlinarith [hyz],hh⟩
    obtain ⟨z,hz,hor⟩ := hor
    obtain ⟨u,v,hn,hw⟩ := descend (c:ℤ) a 1 z hz hor
    exact hcontra b a hb hb3 hd u v hn (congrArg Prod.fst hw)

end TernaryQuadraticDescent

#print axioms TernaryQuadraticDescent.conjecture_iff_norm_orbit
