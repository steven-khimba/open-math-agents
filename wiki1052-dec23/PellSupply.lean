import Mathlib.Tactic
import Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity
namespace PellSupply1052

theorem shrink {D x y z w : ℤ} (hd : 2 < D) (hx : 0 < x)
    (hy : 0 < y) (hw : 0 < w) (hz : x < z)
    (a : x^2+1 = D*y^2) (b : z^2+1 = D*w^2) :
    ∃ r s : ℤ, 0 < r ∧ r < z ∧ 0 < s ∧ r^2+1 = D*s^2 ∧
        ∀ d : ℤ, d ∣ x → d ∣ r → d ∣ z := by
  let R := z + 2*x*(x*z-D*y*w)
  let S := (2*x^2+1)*w - 2*x*y*z
  have hd0 : 0 < D := by omega
  have hz0 : 0 < z := by omega
  have hc : x*w < z*y := by
    have hh : D*(x*w)^2 < D*(z*y)^2 := by
      nlinarith only [congrArg (fun t => t * z^2) a, congrArg (fun t => t * x^2) b,
        pow_lt_pow_left₀ hz hx.le (by decide : (2:ℕ) ≠ 0)]
    by_contra! h
    exact (not_le_of_gt hh) (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (by positivity) h 2) hd0.le)
  have he : x*z < D*y*w := by
    have h : (x*z)^2 < (D*y*w)^2 := by
      nlinarith only [congrArg (fun t => t * (z^2+1)) a,
        congrArg (fun t => D*y^2*t) b, sq_nonneg x, sq_nonneg z]
    by_contra! h'
    exact (not_le_of_gt h) (pow_le_pow_left₀ (by positivity) h' 2)
  have hi : R < z := by
    dsimp [R]
    nlinarith [mul_neg_of_pos_of_neg hx (sub_neg.mpr he)]
  have lo : -z < R := by
    dsimp [R]
    nlinarith only [mul_lt_mul_of_pos_left hc (show 0 < D*y by positivity),
      congrArg (fun t => t*z) a]
  have eq : R^2+1 = D*S^2 := by
    dsimp [R,S]
    linear_combination (4*x^2*z^2 - 4*D*x^2*w^2)*a + b
  have hs : S ≠ 0 := by
    intro h
    rw [h] at eq
    nlinarith [sq_nonneg R]
  have hr : R ≠ 0 := by
    intro h
    rw [h] at eq
    nlinarith [show 1 ≤ S^2 by nlinarith [sq_nonneg (S-1), sq_nonneg (S+1)]]
  refine ⟨|R|, |S|, abs_pos.mpr hr, abs_lt.mpr ⟨lo,hi⟩, abs_pos.mpr hs, ?_, ?_⟩
  · simpa only [sq_abs] using eq
  · intro d dx dr
    have h : d ∣ R := (dvd_abs d R).mp dr
    have hh : d ∣ 2*x*(x*z-D*y*w) := dvd_mul_of_dvd_left (dvd_mul_of_dvd_right dx _) _
    simpa [R] using dvd_sub h hh

theorem common {D x y z w : ℤ} (hd : 2 < D) (hx : 0 < x)
    (hy : 0 < y) (hz : 0 < z) (hw : 0 < w)
    (a : x^2+1 = D*y^2) (b : z^2+1 = D*w^2) :
    ∃ d : ℤ, 1 < d ∧ d ∣ x ∧ d ∣ z := by
  rcases lt_trichotomy x z with lt|eq|gt
  · obtain ⟨r,s,hr,hl,hs,e,h⟩ := shrink hd hx hy hw lt a b
    obtain ⟨d,h1,dx,dr⟩ := common hd hx hy hr hs a e
    exact ⟨d,h1,dx,h d dx dr⟩
  · have hh : 1 < x := by
      by_contra! h
      have h1 : x = 1 := by omega
      rw [h1] at a
      nlinarith [show 1 ≤ y^2 by nlinarith]
    exact ⟨x,hh,dvd_refl x,eq ▸ dvd_refl x⟩
  · obtain ⟨r,s,hr,hl,hs,e,h⟩ := shrink hd hz hw hy gt b a
    obtain ⟨d,h1,dz,dr⟩ := common hd hz hw hr hs b e
    exact ⟨d,h1,h d dz dr,dz⟩
termination_by (x+z).toNat
decreasing_by all_goals omega

theorem distinct {p q i j D y w : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hd : 2 < D) (hy : 0 < y) (hw : 0 < w)
    (a : (p^i)^2+1 = D*y^2) (b : (q^j)^2+1 = D*w^2) : p = q := by
  have hx := pow_pos hp.pos i
  have hz := pow_pos hq.pos j
  obtain ⟨d,h1,dx,dz⟩ := common (D := (D:ℤ)) (x := (↑(p^i) : ℤ))
    (z := (↑(q^j) : ℤ)) (y := y) (w := w) (by exact_mod_cast hd) (by exact_mod_cast hx)
    (by exact_mod_cast hy) (by exact_mod_cast hz) (by exact_mod_cast hw)
    (by exact_mod_cast a) (by exact_mod_cast b)
  by_contra ne
  have hc := Nat.coprime_pow_primes i j hp hq ne
  have he : (d.toNat : ℤ) = d := by omega
  rw [← he] at dx dz
  have hn : d.toNat ∣ 1 := hc.gcd_eq_one ▸ Nat.dvd_gcd (show d.toNat ∣ p^i by exact_mod_cast dx)
    (show d.toNat ∣ q^j by exact_mod_cast dz)
  have := Nat.eq_one_of_dvd_one hn
  omega

theorem no_two {q : ℕ} [Fact q.Prime] (hq : q % 8 = 3 ∨ q % 8 = 5)
    (y : ZMod q) (h : 2*y^2=1) : False := by
  have hs : IsSquare (2 : ZMod q) := ⟨2*y, by linear_combination -2*h⟩
  have := (ZMod.exists_sq_eq_two_iff (p:=q) (by omega)).mp hs
  omega
#print axioms shrink
#print axioms common
#print axioms distinct
#print axioms no_two
end PellSupply1052
