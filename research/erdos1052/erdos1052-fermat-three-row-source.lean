import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Kernel-checked exclusion for width-three sources in the Fermat `(13,37)`
residual at input `641²`, with a central row at least `641⁴`.
The exterior outputs, candidate first rows and second-row intervals each
have a separate finite check with an arithmetic coverage argument.
-/

namespace OMA.Erdos1052ThreeRowSource

def seedSquare : ℕ := 641 ^ 2
def centralFloor : ℕ := 641 ^ 4
def allowedRow (x : ℕ) : Prop := x % 4 = 1 ∧ Nat.gcd ((x + 1) / 2) 105 = 1

private instance (x : ℕ) : Decidable (allowedRow x) := by
  unfold allowedRow
  infer_instance

private def lowerSlope (o x : ℕ) : ℕ := (8 * o - seedSquare) * x - seedSquare

private def upperSlope (o x : ℕ) : ℕ :=
  (8 * o * centralFloor - seedSquare * (centralFloor + 1)) * x - seedSquare * (centralFloor + 1)

private def low (o x : ℕ) : ℕ := max x (seedSquare * (x + 1) / lowerSlope o x + 1)

private def high (o x : ℕ) : ℕ := seedSquare * (centralFloor + 1) * (x + 1) / upperSlope o x

private def headOK (o p e : ℕ) : Bool :=
  let x := p ^ e
  if 2 ≤ p ∧ 2 ≤ e ∧ p.gcd 105 = 1 ∧ x ≤ 117395 ∧ allowedRow x ∧ 0 < lowerSlope o x then
    decide (0 < upperSlope o x) &&
      (List.range (high o x + 1 - low o x)).all fun i => !(decide (allowedRow (low o x + i)))
  else true

def outputs : List ℕ :=
  [51361, 51367, 51371, 51377, 51379, 51383, 51389, 51391,
   51397, 51403, 51407, 51409, 51413, 51419, 51421]

private theorem output_table : ∀ i : Fin 61,
    (51361 + i.val) % 2 = 1 → (51361 + i.val).gcd 105 = 1 → 51361 + i.val ∈ outputs := by
  decide +kernel

theorem covers_exterior_outputs {o : ℕ} (hodd : o % 2 = 1) (hcop : o.gcd 105 = 1)
    (hlo : (1 : ℚ) < 8 * o / seedSquare)
    (hhi : (8 : ℚ) * o / seedSquare ≤ 476782592 / 476211079) : o ∈ outputs := by
  have hloQ : (51360 : ℚ) < o := by norm_num [seedSquare] at hlo; linarith
  have hhiQ : (o : ℚ) < 51422 := by norm_num [seedSquare] at hhi; linarith
  have hloN : 51360 < o := by exact_mod_cast hloQ
  have hhiN : o < 51422 := by exact_mod_cast hhiQ
  let i : Fin 61 := ⟨o - 51361, by omega⟩
  have hi : 51361 + i.val = o := by dsimp [i]; omega
  have ht := output_table i
  rw [hi] at ht
  exact ht hodd hcop

set_option maxHeartbeats 0 in
set_option maxRecDepth 65536 in
private theorem all_heads_checked :
    (outputs.all fun o => (List.range 343).all fun p => (List.range 17).all fun e => headOK o p e) = true := by
  decide +kernel

private theorem output_range (o : ℕ) (ho : o ∈ outputs) : 51361 ≤ o := by
  simp [outputs] at ho
  omega

def abundance (x : ℕ) : ℚ := 1 + 1 / (x : ℚ)

private theorem abundance_antitone {x y : ℕ} (hx : 0 < x) (hxy : x ≤ y) :
    abundance y ≤ abundance x := by
  unfold abundance
  have hxq : (0 : ℚ) < x := by exact_mod_cast hx
  have hxyq : (x : ℚ) ≤ y := by exact_mod_cast hxy
  linarith [one_div_le_one_div_of_le hxq hxyq]

private theorem positive_abundance (x : ℕ) (hx : 0 < x) : 1 < abundance x := by
  unfold abundance
  have hxq : (0 : ℚ) < x := by exact_mod_cast hx
  linarith [one_div_pos.mpr hxq]

private theorem head_bound {o x y z : ℕ} (ho : 51361 ≤ o) (hx : 0 < x) (hxy : x ≤ y)
    (hz : centralFloor ≤ z)
    (hproduct : abundance x * abundance y * abundance z = (8 : ℚ) * o / seedSquare) : x ≤ 117395 := by
  by_contra hn
  have hmin : 117396 ≤ x := by omega
  have hle1 := abundance_antitone (by decide : 0 < 117396) hmin
  have hle2 := abundance_antitone (by decide : 0 < 117396) (hmin.trans hxy)
  have hle3 := abundance_antitone (by decide : 0 < centralFloor) hz
  have hmax := mul_le_mul (mul_le_mul hle1 hle2
    (le_trans (by norm_num) (positive_abundance y (hx.trans_le hxy)).le)
    (le_trans (by norm_num) (positive_abundance 117396 (by decide)).le)) hle3
    (le_trans (by norm_num) (positive_abundance z ((by decide : 0 < centralFloor).trans_le hz)).le)
    (mul_nonneg (le_trans (by norm_num) (positive_abundance 117396 (by decide)).le)
      (le_trans (by norm_num) (positive_abundance 117396 (by decide)).le))
  rw [hproduct] at hmax
  have hu : abundance 117396 * abundance 117396 * abundance centralFloor <
      (8 : ℚ) * 51361 / seedSquare := by norm_num [abundance, centralFloor, seedSquare]
  have hoq : (51361 : ℚ) ≤ o := by exact_mod_cast ho
  norm_num [seedSquare] at hmax hu
  linarith

private theorem fraction_bounds {o x y z : ℕ} (hx : 0 < x) (hxy : x ≤ y)
    (hz : centralFloor ≤ z)
    (hproduct : abundance x * abundance y * abundance z = (8 : ℚ) * o / seedSquare) :
    (8 * o : ℕ) * x * y > seedSquare * (x + 1) * (y + 1) ∧
    (8 * o : ℕ) * centralFloor * x * y ≤ seedSquare * (centralFloor + 1) * (x + 1) * (y + 1) := by
  have hp := mul_pos
    ((positive_abundance x hx).trans' (by norm_num))
    ((positive_abundance y (hx.trans_le hxy)).trans' (by norm_num))
  have hzne : 0 < z := (by decide : 0 < centralFloor).trans_le hz
  have hlt : abundance x * abundance y < (8 : ℚ) * o / seedSquare := by
    rw [← hproduct]
    simpa using mul_lt_mul_of_pos_left (positive_abundance z hzne) hp
  have hle : (8 : ℚ) * o / seedSquare ≤ abundance x * abundance y * abundance centralFloor := by
    rw [← hproduct]
    exact mul_le_mul_of_nonneg_left (abundance_antitone (by decide) hz) hp.le
  have hxq : (0 : ℚ) < x := by exact_mod_cast hx
  have hyq : (0 : ℚ) < y := by exact_mod_cast (hx.trans_le hxy)
  norm_num [abundance, centralFloor, seedSquare] at hlt hle
  field_simp [hxq.ne', hyq.ne'] at hlt hle
  constructor
  · exact_mod_cast (show (8 : ℚ) * o * x * y > (seedSquare : ℚ) *
      ((x : ℚ) + 1) * ((y : ℚ) + 1) by
        norm_num [seedSquare]
        nlinarith only [hlt])
  · exact_mod_cast (show (8 : ℚ) * o * centralFloor * x * y ≤
      ((seedSquare : ℚ) * (centralFloor + 1)) * ((x : ℚ) + 1) * ((y : ℚ) + 1) by
        norm_num [seedSquare, centralFloor]
        nlinarith only [hle])

private theorem slope_identity {N D x y : ℕ} (hND : D ≤ N) (hx : D ≤ (N - D) * x) :
    ((N - D) * x - D) * y + D * (x + 1) * (y + 1) = N * x * y + D * (x + 1) := by
  have hh1 : (N - D) * x * y + D * x * y = N * x * y := by
    calc
      _ = (N - D + D) * x * y := by ring
      _ = _ := by rw [Nat.sub_add_cancel hND]
  have hh2 : ((N - D) * x - D) * y + D * y = (N - D) * x * y := by
    calc
      _ = ((N - D) * x - D + D) * y := by ring
      _ = _ := by rw [Nat.sub_add_cancel hx]
  nlinarith only [hh1, hh2]

private theorem lower_pos {N D x y : ℕ} (hND : D ≤ N)
    (hprod : D * (x + 1) * (y + 1) < N * x * y) : 0 < (N - D) * x - D := by
  by_contra hn
  have hsmall : (N - D) * x ≤ D := by omega
  have hscaled := Nat.mul_le_mul_right y hsmall
  have h1 : (N - D) * x * y + D * x * y = N * x * y := by
    calc
      _ = (N - D + D) * x * y := by ring
      _ = _ := by rw [Nat.sub_add_cancel hND]
  nlinarith only [hprod, hscaled, h1, Nat.zero_le (D * x), Nat.zero_le D]

/-- No three-row source with the specified exterior output exists if the
central row is at least `641⁴`. The last noncentral row need only satisfy
the successor's saturation congruence, not the prime-power restriction. -/
theorem three_row_source_excluded {o p e y z : ℕ} (ho : o ∈ outputs)
    (hp : 2 ≤ p) (he : 2 ≤ e) (hcop : p.gcd 105 = 1)
    (hxy : p ^ e ≤ y) (hz : centralFloor ≤ z)
    (hx_row : allowedRow (p ^ e)) (hy_row : allowedRow y) :
    abundance (p ^ e) * abundance y * abundance z ≠ (8 : ℚ) * o / seedSquare := by
  intro hproduct
  have hoMin := output_range o ho
  let x := p ^ e
  have hxpos : 0 < x := pow_pos (by omega) _
  have hxMax := head_bound hoMin hxpos hxy hz hproduct
  have hpSq : p ^ 2 ≤ p ^ e := Nat.pow_le_pow_right (by omega) he
  have hpMax : p < 343 := by
    by_contra hn
    have h : 343 ^ 2 ≤ p ^ 2 := by gcongr; omega
    have := h.trans (hpSq.trans hxMax)
    norm_num at this
  have heMax : e < 17 := by
    by_contra hn
    have h1 : (2 : ℕ) ^ 17 ≤ 2 ^ e := Nat.pow_le_pow_right (by decide) (by omega)
    have h2 : (2 : ℕ) ^ e ≤ p ^ e := by gcongr
    have := h1.trans (h2.trans hxMax)
    norm_num at this
  have hfrac := fraction_bounds hxpos hxy hz hproduct
  have hND : seedSquare ≤ 8 * o := by norm_num [seedSquare] at *; omega
  have hNQ : seedSquare * (centralFloor + 1) ≤ 8 * o * centralFloor := by
    norm_num [seedSquare, centralFloor] at *
    omega
  have hlpos : 0 < lowerSlope o x := lower_pos hND hfrac.1
  have hO := List.all_eq_true.mp all_heads_checked o ho
  have hpTable := List.all_eq_true.mp hO p (List.mem_range.mpr hpMax)
  have heTable := List.all_eq_true.mp hpTable e (List.mem_range.mpr heMax)
  change p ^ e ≤ 117395 at hxMax
  have hcond : 2 ≤ p ∧ 2 ≤ e ∧ p.gcd 105 = 1 ∧ p ^ e ≤ 117395 ∧
      allowedRow (p ^ e) ∧ 0 < lowerSlope o (p ^ e) := ⟨hp, he, hcop, hxMax, hx_row, hlpos⟩
  simp only [headOK, if_pos hcond, Bool.and_eq_true, decide_eq_true_eq] at heTable
  have hupos : 0 < upperSlope o x := heTable.1
  have hlEq := slope_identity (x := x) (y := y) hND (by
    dsimp [lowerSlope] at hlpos
    omega)
  have huEq := slope_identity (x := x) (y := y) hNQ (by
    dsimp [upperSlope] at hupos
    omega)
  have hL : seedSquare * (x + 1) < lowerSlope o x * y := by
    unfold lowerSlope
    omega
  have hU : upperSlope o x * y ≤ seedSquare * (centralFloor + 1) * (x + 1) := by
    unfold upperSlope
    omega
  have hly : low o x ≤ y := by
    unfold low
    apply max_le hxy
    exact Nat.succ_le_of_lt ((Nat.div_lt_iff_lt_mul hlpos).2 (by simpa [mul_comm] using hL))
  have hyh : y ≤ high o x := (Nat.le_div_iff_mul_le hupos).2 (by simpa [mul_comm] using hU)
  have hi : y - low o x ∈ List.range (high o x + 1 - low o x) := List.mem_range.mpr (by omega)
  have hreject := List.all_eq_true.mp heTable.2 _ hi
  have heq : low o x + (y - low o x) = y := by omega
  change (!(decide (allowedRow (low o x + (y - low o x))))) = true at hreject
  simp [heq, hy_row] at hreject

/-- Source balance and the frozen-residual abundance cap alone give an
exterior output in the finite table, so callers need no enumeration premise. -/
theorem three_row_source_excluded_of_cap {o p e y z : ℕ}
    (hodd : o % 2 = 1) (hout : o.gcd 105 = 1)
    (hcap : (8 : ℚ) * o / seedSquare ≤ 476782592 / 476211079)
    (hp : 2 ≤ p) (he : 2 ≤ e) (hcop : p.gcd 105 = 1)
    (hxy : p ^ e ≤ y) (hz : centralFloor ≤ z)
    (hx_row : allowedRow (p ^ e)) (hy_row : allowedRow y) :
    abundance (p ^ e) * abundance y * abundance z ≠ (8 : ℚ) * o / seedSquare := by
  intro hprod
  have hxpos : 0 < p ^ e := pow_pos (by omega) _
  have hx := positive_abundance (p ^ e) hxpos
  have hy := positive_abundance y (hxpos.trans_le hxy)
  have hzA := positive_abundance z ((by decide : 0 < centralFloor).trans_le hz)
  have hxyA : (1 : ℚ) < abundance (p ^ e) * abundance y := by nlinarith
  have hxyz : (1 : ℚ) < abundance (p ^ e) * abundance y * abundance z := by
    calc
      _ < abundance (p ^ e) * abundance y := hxyA
      _ < _ := by
        simpa using mul_lt_mul_of_pos_left hzA (by linarith : 0 < abundance (p ^ e) * abundance y)
  exact three_row_source_excluded (covers_exterior_outputs (hlo := hprod ▸ hxyz) hodd hout hcap)
    hp he hcop hxy hz hx_row hy_row hprod

end OMA.Erdos1052ThreeRowSource

#print axioms OMA.Erdos1052ThreeRowSource.three_row_source_excluded_of_cap
