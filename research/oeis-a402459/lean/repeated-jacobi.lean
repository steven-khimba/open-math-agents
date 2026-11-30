import Mathlib.NumberTheory.LegendreSymbol.JacobiSymbol
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TernaryRepeatedJacobi

def geom (s : ℕ) : ℕ → ℕ
  | 0 => 0
  | n + 1 => 1 + s * geom s n

private theorem geom_add (s m n : ℕ) : geom s (m+n) = geom s m + s^m * geom s n := by
  induction m with
  | zero => simp [geom]
  | succ m ih =>
    rw [Nat.succ_add]
    simp only [geom, ih, pow_succ]
    ring

private theorem geom_mod_four {s n : ℕ} (hs : s % 4 = 3) (hn : Odd n) : geom s n % 4 = 1 := by
  obtain ⟨k, hk⟩ := hn
  have he : n = 2*k+1 := by omega
  clear hk
  subst n
  induction k with
  | zero => simp [geom]
  | succ k ih =>
    rw [show 2*(k+1)+1 = 2+(2*k+1) by omega, geom_add]
    have ha : geom s 2 ≡ 0 [MOD 4] := by
      simpa [geom] using ((show s ≡ 3 [MOD 4] from hs).add_left 1).trans
        (show 4 ≡ 0 [MOD 4] by decide)
    have hb : s^2 ≡ 1 [MOD 4] := ((show s ≡ 3 [MOD 4] from hs).pow 2).trans (by decide)
    have hc : geom s (2*k+1) ≡ 1 [MOD 4] := ih
    change geom s 2 + s^2 * geom s (2*k+1) ≡ 1 [MOD 4]
    simpa using ha.add (hb.mul hc)

private theorem geom_at_base {s n : ℕ} (hs : 1 < s) (hn : 0 < n) : geom s n % s = 1 := by
  cases n with
  | zero => omega
  | succ n => simp [geom, Nat.add_mod, Nat.mod_eq_of_lt hs]

private theorem geom_period (s n m k : ℕ) : geom s (m+n*k) ≡ geom s m [MOD geom s n] := by
  induction k with
  | zero => simpa using Nat.ModEq.refl (geom s m)
  | succ k ih =>
    rw [Nat.mul_succ, ← Nat.add_assoc, geom_add]
    have hz : s^(m+n*k) * geom s n ≡ 0 [MOD geom s n] :=
      Nat.modEq_zero_iff_dvd.mpr (dvd_mul_left _ _)
    simpa using ih.add hz

private theorem odd_geom {s n : ℕ} (hs : s % 4 = 3) (hn : Odd n) : Odd (geom s n) :=
  Nat.odd_iff.mpr (by have := geom_mod_four hs hn; omega)

private theorem jacobi_congr {a b n : ℕ} (h : a ≡ b [MOD n]) :
    jacobiSym a n = jacobiSym b n := jacobiSym.mod_left' (Int.natCast_modEq_iff.mpr h)

private theorem reflect {s m u n : ℕ} (hs : s % 4 = 3) (hn : Odd n) (hmu : m+u = 2*n) :
    jacobiSym (geom s m) (geom s n) = jacobiSym (geom s u) (geom s n) := by
  let G := geom s n
  have h0 : geom s (m+u) ≡ 0 [MOD G] := by
    rw [hmu, Nat.mul_comm 2 n]
    simpa [geom] using geom_period s n 0 2
  rw [geom_add] at h0
  have hint := Int.natCast_modEq_iff.mpr h0
  push_cast at hint
  have hr : (geom s m : ℤ) ≡ -(s:ℤ)^m * geom s u [ZMOD G] := by
    apply Int.ModEq.add_right_cancel' ((s:ℤ)^m * geom s u)
    simpa [neg_mul] using hint
  have hsodd : Odd s := Nat.odd_iff.mpr (by omega)
  have hG4 : G % 4 = 1 := geom_mod_four hs hn
  have hsG : jacobiSym s G = 1 := by
    rw [jacobiSym.quadratic_reciprocity_one_mod_four' hsodd hG4,
      jacobiSym.mod_left, ← Int.natCast_mod, geom_at_base (by omega : 1 < s) hn.pos]
    simp
  rw [jacobiSym.mod_left' hr, jacobiSym.mul_left,
    jacobiSym.neg _ (odd_geom hs hn), jacobiSym.pow_left]
  change ZMod.χ₄ (G : ZMod 4) * jacobiSym s G ^ m * jacobiSym (geom s u) G =
    jacobiSym (geom s u) G
  rw [ZMod.χ₄_nat_one_mod_four hG4, hsG, one_pow, one_mul, one_mul]

/-- The Jacobi symbol of the geometric sums at coprime odd indices is one
when the base is three modulo four. -/
theorem odd_jacobi {s : ℕ} (hs : s % 4 = 3) (m n : ℕ)
    (hm : Odd m) (hn : Odd n) (hcop : m.Coprime n) :
    jacobiSym (geom s m) (geom s n) = 1 := by
  induction n using Nat.strong_induction_on generalizing m with
  | h n ih =>
    by_cases hn1 : n = 1
    · simp [hn1, geom]
    let r := m % (2*n)
    have hrlt : r < 2*n := Nat.mod_lt _ (by have := hn.pos; omega)
    have hsum : m = r+(2*n)*(m/(2*n)) := (Nat.mod_add_div _ _).symm
    have hrodd : Odd r := Nat.odd_iff.mpr (by
      rw [Nat.mul_assoc] at hsum
      have := Nat.odd_iff.mp hm
      omega)
    have hcopr : r.Coprime n := by
      let c := r.gcd n
      have hcn : c ∣ n := Nat.gcd_dvd_right _ _
      have hcr : c ∣ r := Nat.gcd_dvd_left _ _
      have hcm : c ∣ m := by
        rw [hsum]
        exact dvd_add hcr (((hcn.trans (dvd_mul_left n 2)).trans (dvd_mul_right _ _)))
      exact Nat.dvd_one.mp (hcop.gcd_eq_one ▸ Nat.dvd_gcd hcm hcn)
    have hp : geom s m ≡ geom s r [MOD geom s n] := by
      rw [hsum]
      simpa [Nat.mul_comm 2 n, Nat.mul_assoc] using geom_period s n r (2*(m/(2*n)))
    rw [jacobi_congr hp]
    have hrne : r ≠ n := by
      intro he
      have hcopn : n.Coprime n := he ▸ hcopr
      exact hn1 (by simpa using hcopn.gcd_eq_one)
    by_cases hlt : r < n
    · rw [jacobiSym.quadratic_reciprocity_one_mod_four (geom_mod_four hs hrodd) (odd_geom hs hn)]
      exact ih r hlt n hn hrodd hcopr.symm
    · let u := 2*n-r
      have hut : u < n := by omega
      have hru : r+u = 2*n := by omega
      have huodd : Odd u := Nat.odd_iff.mpr (by have := Nat.odd_iff.mp hrodd; omega)
      have hc : u.Coprime n := by
        let c := u.gcd n
        have hcn : c ∣ n := Nat.gcd_dvd_right _ _
        have hcu : c ∣ u := Nat.gcd_dvd_left _ _
        have hcr : c ∣ r := by
          have hsub : r = 2*n-u := by omega
          rw [hsub]
          exact Nat.dvd_sub (hcn.trans (dvd_mul_left _ _)) hcu
        exact Nat.dvd_one.mp (hcopr.gcd_eq_one ▸ Nat.dvd_gcd hcr hcn)
      rw [reflect hs hn hru,
        jacobiSym.quadratic_reciprocity_one_mod_four (geom_mod_four hs huodd) (odd_geom hs hn)]
      exact ih u hut n hn huodd hc.symm

/-- An odd-indexed geometric sum at a base congruent to one modulo the index
cannot be that index times a square if it admits an odd Jacobi nonresidue. -/
theorem no_index_times_square {s p m y : ℕ} (hs : s % 4 = 3) (hp : Odd p)
    (hm : Odd m) (hcop : m.Coprime p) (hsp : s ≡ 1 [MOD p])
    (hneg : jacobiSym m p = -1) : geom s p ≠ p*y^2 := by
  intro hpow
  have hpos : 0 < geom s p := by
    obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hp.pos.ne'
    simp [geom]
  have hy : y ≠ 0 := by
    intro hz
    simp [hz] at hpow
    omega
  have hgeom (k : ℕ) : geom s k ≡ k [MOD p] := by
    induction k with
    | zero => exact Nat.ModEq.refl 0
    | succ k ih =>
      simpa [geom, Nat.succ_eq_add_one, Nat.add_comm] using (hsp.mul ih).add_left 1
  have hJ := odd_jacobi hs m p hm hp hcop
  rw [hpow, jacobiSym.mul_right' _ hp.pos.ne' (pow_ne_zero 2 hy),
    jacobiSym.pow_right, jacobi_congr (hgeom m), hneg] at hJ
  nlinarith [sq_nonneg (jacobiSym (geom s m) y)]

/-- At an odd prime index, the choice of an odd nonresidue rules out a
prime times a square. -/
theorem no_prime_times_square {s p y : ℕ} [Fact p.Prime] (hs : s % 4 = 3)
    (hp : Odd p) (hsp : s ≡ 1 [MOD p]) : geom s p ≠ p*y^2 := by
  have hp' : p.Prime := Fact.out
  let : NeZero p := ⟨hp'.ne_zero⟩
  have hchar : ringChar (ZMod p) ≠ 2 := by
    rw [ZMod.ringChar_zmod_n]
    have := Nat.odd_iff.mp hp
    omega
  obtain ⟨a, ha⟩ := quadraticChar_exists_neg_one hchar
  let m := if Odd a.val then a.val else a.val + p
  have hm : Odd m := by
    by_cases h : Odd a.val
    · simp [m, h]
    · have hv : a.val % 2 ≠ 1 := fun he => h (Nat.odd_iff.mpr he)
      have hsum : Odd (a.val+p) := Nat.odd_iff.mpr (by have := Nat.odd_iff.mp hp; omega)
      simpa [m, h] using hsum
  have hmod : m ≡ a.val [MOD p] := by
    by_cases h : Odd a.val <;> simp [m, h, Nat.ModEq]
  have hval : legendreSym p a.val = -1 := by
    rw [legendreSym, Int.cast_natCast, ZMod.natCast_zmod_val]
    exact ha
  have hneg : jacobiSym m p = -1 := by
    rw [jacobi_congr hmod, ← jacobiSym.legendreSym.to_jacobiSym]
    exact hval
  have hc : m.Coprime p := by
    apply Nat.Coprime.symm
    apply hp'.coprime_iff_not_dvd.mpr
    intro hd
    have hz : ((m : ℤ) : ZMod p) = 0 := by
      rw [Int.cast_natCast]
      exact (ZMod.natCast_eq_zero_iff m p).mpr hd
    have hz' := (legendreSym.eq_zero_iff p m).mpr hz
    rw [jacobiSym.legendreSym.to_jacobiSym, hneg] at hz'
    omega
  exact no_index_times_square hs hp hm hc hsp hneg

private theorem geom_mul (s m n : ℕ) : geom s (m*n) = geom s m * geom (s^m) n := by
  induction n with
  | zero => simp [geom]
  | succ n ih =>
    rw [Nat.mul_succ, Nat.add_comm (m*n) m, geom_add, ih]
    simp only [geom]
    ring

private theorem geom_mod_one {s modulus : ℕ} (h : s ≡ 1 [MOD modulus]) (n : ℕ) :
    geom s n ≡ n [MOD modulus] := by
  induction n with
  | zero => exact Nat.ModEq.refl 0
  | succ n ih => simpa [geom, Nat.succ_eq_add_one, Nat.add_comm] using (h.mul ih).add_left 1

private theorem ternary_place (n : ℕ) : (3 : ℕ)^n = 2*geom 3 n+1 := by
  induction n with
  | zero => simp [geom]
  | succ n ih => rw [pow_succ, ih, geom]; ring

private theorem ternary_odd_mod_eight {n : ℕ} (hn : Odd n) : (3 : ℕ)^n ≡ 3 [MOD 8] := by
  obtain ⟨k, hk⟩ := hn
  rw [show n = 2*k+1 by omega, pow_succ, pow_mul]
  simpa using ((show (3 : ℕ)^2 ≡ 1 [MOD 8] by decide).pow k).mul_right 3

private theorem geom_mod_eight {s p : ℕ} (hs : s ≡ 3 [MOD 8]) (hp : p % 4 = 3) :
    geom s p % 8 = 5 := by
  have hform : p = 2*(p/2)+1 := by omega
  nth_rw 1 [hform]
  rw [geom, geom_mul]
  have hs2 : s^2 ≡ 1 [MOD 8] := (hs.pow 2).trans (by decide)
  have ha : s*geom s 2 ≡ 4 [MOD 8] := by
    change s*(1+s*(1+s*0)) ≡ 4 [MOD 8]
    simpa using (hs.mul (hs.add_left 1)).trans (show 3*(1+3) ≡ 4 [MOD 8] by decide)
  have hb := (ha.mul (geom_mod_one hs2 (p/2))).add_left 1
  have hc : 1+4*(p/2) ≡ 5 [MOD 8] := by
    change (1+4*(p/2)) % 8 = 5
    omega
  simpa [Nat.ModEq, Nat.mul_assoc] using hb.trans hc

private theorem any_index_jacobi {s m n : ℕ} (hs : s % 4 = 3) (hn : Odd n)
    (hc : m.Coprime n) : jacobiSym (geom s m) (geom s n) = 1 := by
  by_cases h : Odd m
  · exact odd_jacobi hs m n h hn hc
  · have ha : m % 2 ≠ 1 := fun he => h (Nat.odd_iff.mpr he)
    have ho : Odd (m+n) := Nat.odd_iff.mpr (by have := Nat.odd_iff.mp hn; omega)
    have hj : geom s (m+n) ≡ geom s m [MOD geom s n] := by
      simpa using geom_period s n m 1
    rw [← jacobi_congr hj]
    exact odd_jacobi hs (m+n) n ho hn (Nat.coprime_add_self_left.mpr hc)

/-- A signed exchange of powers cannot be a square modulo the geometric
multiplier under the stated coprimality and residue conditions. -/
theorem no_square_swap_mod_geom {d k l p a B : ℕ} {sign : ℤ}
    (hd : Odd d) (hk : Odd k) (hp : p % 4 = 3) (hc : l.Coprime (k*p))
    (hdp : geom 3 d ≡ 1 [MOD p]) (hsgn : sign = 1 ∨ sign = -1)
    (h : (B:ℤ)^2 ≡ sign * 3^a * ((3:ℤ)^(d*l)-1) [ZMOD geom (3^(d*k)) p]) : False := by
  let S := (3 : ℕ)^d
  let T := S^k
  let G := geom T p
  let D := geom 3 d
  let Q := geom S l
  have hpodd : Odd p := Nat.odd_iff.mpr (by omega)
  have htodd : Odd (d*k) := hd.mul hk
  have hT : T = 3^(d*k) := (pow_mul _ _ _).symm
  have hT8 : T ≡ 3 [MOD 8] := hT ▸ ternary_odd_mod_eight htodd
  have hS4 : S % 4 = 3 := (ternary_odd_mod_eight hd).of_dvd (by decide : 4 ∣ 8)
  have hT4 : T % 4 = 3 := hT8.of_dvd (by decide : 4 ∣ 8)
  have hGodd : Odd G := odd_geom hT4 hpodd
  have hG4 : G % 4 = 1 := geom_mod_four hT4 hpodd
  have h2 : jacobiSym 2 G = -1 := by
    rw [jacobiSym.at_two hGodd, ZMod.χ₈_nat_mod_eight, geom_mod_eight hT8 hp]
    decide
  have h3m : G ≡ 1 [MOD 3] := by
    have hb : (3 : ℕ)^(d*k) ≡ 0 [MOD 3] := by
      simpa [zero_pow htodd.pos.ne'] using (show 3 ≡ 0 [MOD 3] by decide).pow (d*k)
    obtain ⟨j, hj⟩ := Nat.exists_eq_succ_of_ne_zero hpodd.pos.ne'
    rw [show G = geom T (j+1) from congrArg (geom T) hj, geom, hT]
    simpa using (hb.mul_right (geom (3^(d*k)) j)).add_left 1
  have h3 : jacobiSym 3 G = 1 := by
    change jacobiSym ((3 : ℕ) : ℤ) G = 1
    rw [jacobiSym.quadratic_reciprocity_one_mod_four' (show Odd 3 by decide) hG4,
      jacobi_congr h3m]
    simp
  have hsD : S ≡ 1 [MOD D] := by
    change (3 : ℕ)^d ≡ 1 [MOD D]
    rw [ternary_place d]
    exact ((Nat.modEq_zero_iff_dvd.mpr (dvd_mul_left D 2)).add_right 1)
  have hD : jacobiSym D G = 1 := by
    have hgDp : G ≡ p [MOD D] := geom_mod_one (by simpa [T] using hsD.pow k) p
    have hD4 : D % 4 = 1 := geom_mod_four (by decide) hd
    rw [jacobiSym.quadratic_reciprocity_one_mod_four hD4 hGodd, jacobi_congr hgDp,
      jacobiSym.quadratic_reciprocity_one_mod_four' hpodd hD4, jacobi_congr hdp]
    simp
  have hQ : jacobiSym Q G = 1 := by
    have hQtotal := any_index_jacobi hS4 (hk.mul hpodd) hc
    have hQblock := any_index_jacobi hS4 hk (hc.coprime_mul_right_right)
    have hGpos : 0 < G := by
      obtain ⟨j,hj⟩ := Nat.exists_eq_succ_of_ne_zero hpodd.pos.ne'
      rw [show G = geom T (j+1) from congrArg (geom T) hj, geom]
      omega
    have hblock : 0 < geom S k := by
      obtain ⟨j,hj⟩ := Nat.exists_eq_succ_of_ne_zero hk.pos.ne'
      rw [hj, geom]
      omega
    change jacobiSym Q (geom S (k*p)) = 1 at hQtotal
    rw [geom_mul, jacobiSym.mul_right' _ hblock.ne' hGpos.ne', hQblock, one_mul] at hQtotal
    exact hQtotal
  have hsign : jacobiSym sign G = 1 := by
    rcases hsgn with he | he
    · simp [he]
    · rw [he, jacobiSym.at_neg_one hGodd, ZMod.χ₄_nat_one_mod_four hG4]
  have hG : G = geom (3^(d*k)) p := congrArg (fun s => geom s p) hT
  rw [← hG] at h
  have hgap : (3:ℤ)^(d*l)-1 = 2*(D:ℤ)*(Q:ℤ) := by
    have he := ternary_place (d*l)
    rw [geom_mul] at he
    have he' : (3:ℤ)^(d*l) = 2*((D:ℤ)*(Q:ℤ))+1 := by exact_mod_cast he
    rw [he']
    ring
  rw [hgap] at h
  have hj := jacobiSym.mod_left' h
  rw [jacobiSym.pow_left, jacobiSym.mul_left, jacobiSym.mul_left, jacobiSym.pow_left,
    jacobiSym.mul_left, jacobiSym.mul_left, hsign, h2, h3, hD, hQ] at hj
  have hj' : jacobiSym (B:ℤ) G ^ 2 = -1 := by simpa using hj
  nlinarith only [hj', sq_nonneg (jacobiSym (B:ℤ) G)]

/-- At width `p^(g+1)` the coprimality and residue conditions for a swap
follow solely from the width, provided the odd prime `p` is three modulo four. -/
theorem no_square_swap_prime_power {p g b a B : ℕ} {sign : ℤ}
    (hprime : p.Prime) (hp : p % 4 = 3) (hb0 : 0 < b) (hb : b < p^(g+1))
    (hsgn : sign = 1 ∨ sign = -1)
    (h : (B:ℤ)^2 ≡ sign * 3^a * ((3:ℤ)^b-1) [ZMOD geom (3^(p^g)) p]) : False := by
  let d := b.gcd (p^(g+1))
  have hpodd : Odd p := Nat.odd_iff.mpr (by omega)
  have hdiv : d ∣ p^(g+1) := Nat.gcd_dvd_right _ _
  obtain ⟨j, hjle, hj⟩ := (Nat.dvd_prime_pow hprime).mp hdiv
  have hjlt : j ≤ g := by
    by_contra! hn
    have he : j = g+1 := by omega
    have hdvd : d ∣ b := Nat.gcd_dvd_left _ _
    rw [hj, he] at hdvd
    exact (not_lt_of_ge (Nat.le_of_dvd hb0 hdvd)) hb
  have hdpow : 0 < d := by rw [hj]; exact pow_pos hprime.pos j
  have hdt : d ∣ p^g := by rw [hj]; exact pow_dvd_pow p hjlt
  obtain ⟨k, hk⟩ := hdt
  obtain ⟨l, hl⟩ : d ∣ b := Nat.gcd_dvd_left _ _
  have hdodd : Odd d := by rw [hj]; exact hpodd.pow
  have hkodd : Odd k := Nat.odd_iff.mpr (by
    have hh : (d*k) % 2 = 1 := Nat.odd_iff.mp (hk ▸ hpodd.pow)
    simpa [Nat.mul_mod, Nat.odd_iff.mp hdodd] using hh)
  have hN : p^(g+1) = d*(k*p) := by rw [pow_succ, hk, mul_assoc]
  have hc : l.Coprime (k*p) := by
    have hh : (d*l).gcd (d*(k*p)) = d := by rw [← hl, ← hN]
    have hmul : d * l.gcd (k*p) = d*1 := by simpa [Nat.gcd_mul_left] using hh
    exact Nat.eq_of_mul_eq_mul_left hdpow hmul
  let : Fact p.Prime := ⟨hprime⟩
  have h2 : (2 : ZMod p) ≠ 0 := by
    intro hz
    have hp2 := (ZMod.natCast_eq_zero_iff 2 p).mp hz
    rcases (Nat.dvd_prime Nat.prime_two).mp hp2 with he | he <;> omega
  have hpow : (3 : ZMod p)^d = 3 := by rw [hj, ZMod.pow_card_pow]
  have hdp : geom 3 d ≡ 1 [MOD p] := by
    have he := congrArg (fun v : ℕ => (v : ZMod p)) (ternary_place d)
    push_cast at he
    rw [hpow] at he
    have hh : 2*(geom 3 d : ZMod p)+1 = 2*1+1 := he.symm.trans (by ring)
    have h1 := mul_left_cancel₀ h2 (add_right_cancel hh)
    exact (ZMod.natCast_eq_natCast_iff _ _ _).mp (by simpa using h1)
  rw [hk, hl] at h
  exact no_square_swap_mod_geom hdodd hkodd hp hc hdp hsgn h

end TernaryRepeatedJacobi

#print axioms TernaryRepeatedJacobi.odd_jacobi
#print axioms TernaryRepeatedJacobi.no_index_times_square
#print axioms TernaryRepeatedJacobi.no_prime_times_square
#print axioms TernaryRepeatedJacobi.no_square_swap_mod_geom
#print axioms TernaryRepeatedJacobi.no_square_swap_prime_power
