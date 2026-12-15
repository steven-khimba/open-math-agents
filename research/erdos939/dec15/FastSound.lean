import FastPairs
import OddPair
import Mathlib.Data.Nat.ModEq

namespace Erdos939.FastSound

open Erdos939.FastPairs
open Erdos939.OddPair

private theorem mem_hash_array {x : Nat} {xs : List Nat} (hx : x ∈ xs) :
    x ∈ (Std.HashSet.ofList xs).toArray := by
  rw [Std.HashSet.mem_toArray, Std.HashSet.mem_ofList]
  exact List.contains_iff_mem.mpr hx

private theorem mem_even_array {x : Nat} {xs : List Nat} (hx : x ∈ xs)
    (he : x % 2 = 0) :
    x ∈ (Std.HashSet.ofList xs).toArray.filter (fun x => x % 2 == 0) := by
  rw [Array.mem_filter]
  exact ⟨mem_hash_array hx, by simpa using he⟩

private theorem mem_odd_array {x : Nat} {xs : List Nat} (hx : x ∈ xs)
    (ho : Odd x) :
    x ∈ (Std.HashSet.ofList xs).toArray.filter (fun x => x % 2 == 1) := by
  rw [Array.mem_filter]
  refine ⟨mem_hash_array hx, ?_⟩
  rcases ho with ⟨k, rfl⟩
  simp

private theorem odd_mod_two {x : Nat} (hx : Odd x) : x % 2 = 1 := by
  rcases hx with ⟨k, rfl⟩
  simp

private theorem array_all_mem {α : Type} {p : α → Bool} {as : Array α}
    (h : as.all p = true) {x : α} (hx : x ∈ as) : p x = true := by
  rw [Array.all_eq_true] at h
  obtain ⟨i, hi, rfl⟩ := Array.mem_iff_getElem.mp hx
  exact h i hi

private theorem list_all_mem {α : Type} {p : α → Bool} {as : List α}
    (h : as.all p = true) {x : α} (hx : x ∈ as) : p x = true :=
  List.all_eq_true.mp h x hx

private theorem mem_bucket {x r : Nat} {odds : Array Nat}
    (hx : x ∈ odds) (hr : x % 16 = r) : entry x ∈ bucket odds r := by
  rw [bucket, Array.mem_map]
  refine ⟨x, ?_, rfl⟩
  rw [Array.mem_filter]
  exact ⟨hx, by simpa using hr⟩

private theorem covers_of_run {xs : List Nat} (hrun : run xs = true)
    {z : Nat} (hz : z ∈ xs) (he : z % 2 = 0) :
    let all := (Std.HashSet.ofList xs).toArray
    let ev := all.filter fun x => x % 2 == 0
    covers (mkIndex ev) z = true := by
  simp only [run, Bool.and_eq_true] at hrun
  exact array_all_mem hrun.1 (mem_even_array hz he)

private theorem row_of_run {xs : List Nat} (hrun : run xs = true) {r : Nat}
    (hr : r < 16) :
    let all := (Std.HashSet.ofList xs).toArray
    let ev := all.filter fun x => x % 2 == 0
    let odds := all.filter fun x => x % 2 == 1
    row (mkIndex ev) odds r = true := by
  simp only [run, Bool.and_eq_true] at hrun
  exact list_all_mem hrun.2 (List.mem_range.mpr hr)

private theorem clean_false_of_add {ev : Array Nat} {a b z : Nat}
    (hc : covers (mkIndex ev) z = true)
    (hz : a + b = z)
    (hg : Nat.gcd a b = 1) :
    clean (mkIndex ev) true (entry a) (entry b) = false := by
  simp only [covers, Bool.and_eq_true] at hc
  rcases hc with ⟨⟨hfirst, hsecond⟩, hexact⟩
  have hq : (a % q + b % q) % q = z % q := by
    rw [← Nat.add_mod, hz]
  have ht : (a % t + b % t) % t = z % t := by
    rw [← Nat.add_mod, hz]
  unfold clean entry key
  simp only [ite_true, hq, ht, hfirst, hsecond, Bool.not_true,
    Bool.false_or, hz, hexact]
  simpa using hg

private theorem clean_false_of_sub {ev : Array Nat} {a b z : Nat}
    (hc : covers (mkIndex ev) z = true)
    (hba : b ≤ a) (hz : a - b = z)
    (hg : Nat.gcd a b = 1) :
    clean (mkIndex ev) false (entry a) (entry b) = false := by
  simp only [covers, Bool.and_eq_true] at hc
  rcases hc with ⟨⟨hfirst, hsecond⟩, hexact⟩
  have hqpos : 0 < q := by norm_num [q]
  have htpos : 0 < t := by norm_num [t]
  have hq : (a % q + q - b % q) % q = z % q := by
    have hbq : b % q ≤ a % q + q := by
      have := Nat.mod_lt b hqpos
      omega
    have hadd : a % q + q ≡ a [MOD q] := by
      simpa using (Nat.mod_modEq a q).add ((dvd_refl q).modEq_zero_nat)
    have hmod := hadd.sub hbq hba (Nat.mod_modEq b q)
    unfold Nat.ModEq at hmod
    simpa [hz] using hmod
  have ht : (a % t + t - b % t) % t = z % t := by
    have hbt : b % t ≤ a % t + t := by
      have := Nat.mod_lt b htpos
      omega
    have hadd : a % t + t ≡ a [MOD t] := by
      simpa using (Nat.mod_modEq a t).add ((dvd_refl t).modEq_zero_nat)
    have hmod := hadd.sub hbt hba (Nat.mod_modEq b t)
    unfold Nat.ModEq at hmod
    simpa [hz] using hmod
  unfold clean entry key
  simp only [Bool.false_eq_true, ↓reduceIte]
  rw [hq, ht, hfirst, hsecond]
  simp only [Bool.not_true, Bool.false_or]
  rw [hz, hexact]
  simpa using hg

private theorem clean_of_row_same {idx : Index} {odds : Array Nat} {r : Nat}
    (hrow : row idx odds r = true) {x y : Nat}
    (hx : entry x ∈ bucket odds r) (hy : entry y ∈ bucket odds r) :
    clean idx false (entry x) (entry y) = true := by
  simp only [row] at hrow
  have ha := array_all_mem hrow hx
  simp only [Bool.and_eq_true] at ha
  exact array_all_mem ha.1 hy

private theorem clean_of_row_add {idx : Index} {odds : Array Nat} {r : Nat}
    (hrow : row idx odds r = true) (hr : r < 8) {x y : Nat}
    (hx : entry x ∈ bucket odds r) (hy : entry y ∈ bucket odds (16-r)) :
    clean idx true (entry x) (entry y) = true := by
  simp only [row] at hrow
  have ha := array_all_mem hrow hx
  simp only [Bool.and_eq_true] at ha
  have hnot : ¬ 8 ≤ r := by omega
  simp only [hnot, decide_false, Bool.false_or] at ha
  exact array_all_mem ha.2 hy

/-- Soundness of the fast exact checker against the mathematical interface
used by the primitive-sum reduction. -/
theorem no_oddPairWitness_of_run {xs : List Nat} (hrun : run xs = true) :
    ¬ OddPairWitness xs := by
  rintro ⟨x, hx, y, hy, z, hz, hxo, hyo, h16, hcop, hshape⟩
  let all := (Std.HashSet.ofList xs).toArray
  let ev := all.filter fun x => x % 2 == 0
  let odds := all.filter fun x => x % 2 == 1
  let idx := mkIndex ev
  have hze : z % 2 = 0 := Nat.dvd_iff_mod_eq_zero.mp
    (dvd_trans (by norm_num : 2 ∣ 16) h16)
  have hcov : covers idx z = true := covers_of_run hrun hz hze
  have hxm : x ∈ odds := mem_odd_array hx hxo
  have hym : y ∈ odds := mem_odd_array hy hyo
  have hg : Nat.gcd x y = 1 := hcop.gcd_eq_one
  rcases hshape with ⟨hres, heq⟩ | ⟨hres, heq⟩
  · have hrlt : x % 16 < 16 := Nat.mod_lt _ (by norm_num)
    have hrow : row idx odds (x%16) = true := row_of_run hrun hrlt
    have hx' := mem_bucket hxm rfl
    have hy' := mem_bucket hym hres.symm
    have htrue := clean_of_row_same hrow hx' hy'
    have hle : y ≤ x := by omega
    have hdiff : x - y = z := by omega
    have hfalse := clean_false_of_sub (ev := ev) (a := x) (b := y) (z := z)
      hcov hle hdiff hg
    rw [htrue] at hfalse
    contradiction
  · have xr : x % 16 < 16 := Nat.mod_lt _ (by norm_num)
    have yr : y % 16 < 16 := Nat.mod_lt _ (by norm_num)
    by_cases hsmall : x % 16 < 8
    · have hrow : row idx odds (x%16) = true := row_of_run hrun xr
      have hx' := mem_bucket hxm rfl
      have hy' := mem_bucket hym (by omega : y%16 = 16-x%16)
      have htrue := clean_of_row_add hrow hsmall hx' hy'
      have hfalse := clean_false_of_add (ev := ev) (a := x) (b := y) (z := z)
        hcov heq hg
      rw [htrue] at hfalse
      contradiction
    · have hymod2 : y % 2 = 1 := odd_mod_two hyo
      have hyresmod2 : (y % 16) % 2 = 1 := by
        rw [Nat.mod_mod_of_dvd y (by norm_num : 2 ∣ 16)]
        exact hymod2
      have hysmall : y % 16 < 8 := by omega
      have hrow : row idx odds (y%16) = true := row_of_run hrun yr
      have hy' := mem_bucket hym rfl
      have hxres : x % 16 = 16 - y % 16 := by omega
      have hx' := mem_bucket hxm hxres
      have htrue := clean_of_row_add hrow hysmall hy' hx'
      have heq' : y + x = z := by omega
      have hg' : Nat.gcd y x = 1 := by simpa [Nat.gcd_comm] using hg
      have hfalse := clean_false_of_add (ev := ev) (a := y) (b := x) (z := z)
        hcov heq' hg'
      rw [htrue] at hfalse
      contradiction

#print axioms no_oddPairWitness_of_run

end Erdos939.FastSound
