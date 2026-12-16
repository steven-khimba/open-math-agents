import Std

/-! A total Boolean verifier for the finite van Doorn example.
    No native_decide. The proved implication and the executed check are separate. -/
namespace E938.Exact
def x : Nat := 15191131279719638885
def first := (x-2)^2
def middle := (x-1)^2
def last := x^2-2
def cutoff : Nat := 47058279

/-- Only the integer comparisons in row determine acceptance. -/
def guess (n e : Nat) : Nat :=
  let f := (n >>> 64).toUInt64.toFloat * 18446744073709551616.0 + n.toUInt64.toFloat
  let r := (if e == 2 then f.sqrt else f.cbrt).toUInt64.toNat
  let s := if e == 2 then (r + n/r)/2 else (2*r + n/(r*r))/3
  if s^e > n then s-1 else if (s+1)^e ≤ n then s+1 else s

def row (d e : Nat) : Bool :=
  let r := guess (first / d) e
  decide (r^e*d ≤ first ∧
    (last ≤ (r+1)^e*d ∨ ((r+1)^e*d = middle ∧ last ≤ (r+2)^e*d)))

theorem row_sound {d e : Nat} (ok : row d e = true)
    (u : Nat) (lo : first < u^e*d) (hi : u^e*d < last) : u^e*d = middle := by
  let r := guess (first / d) e
  have hh : r^e*d ≤ first ∧
      (last ≤ (r+1)^e*d ∨ ((r+1)^e*d = middle ∧ last ≤ (r+2)^e*d)) :=
    of_decide_eq_true ok
  have step : r+1 ≤ u := by
    apply Classical.byContradiction
    intro h
    exact (Nat.not_lt_of_le (Nat.le_trans (Nat.mul_le_mul_right d (Nat.pow_le_pow_left
      (show u ≤ r by omega) e)) hh.1)) lo
  rcases hh.2 with small | ⟨eq,big⟩
  · exact False.elim ((Nat.not_lt_of_le (Nat.le_trans small (Nat.mul_le_mul_right d
      (Nat.pow_le_pow_left step e)))) hi)
  · have hnot : ¬r+2 ≤ u := fun h =>
      (Nat.not_lt_of_le (Nat.le_trans big (Nat.mul_le_mul_right d (Nat.pow_le_pow_left h e)))) hi
    rw [show u = r+1 by omega,eq]

def chunk (base : Nat) : Nat → Bool
  | 0 => true
  | i+1 => if row ((base+i+1)^3) 2 && row ((base+i+1)^2) 3 then chunk base i else false

theorem chunk_sound {base N i : Nat} (ok : chunk base N = true)
    (pos : base < i) (le : i ≤ base+N) :
    row (i^3) 2 = true ∧ row (i^2) 3 = true := by
  induction N with
  | zero => omega
  | succ n ih =>
    rw [chunk] at ok
    split at ok
    · rename_i h
      by_cases he : i = base+n+1
      · rw [he]; exact Bool.and_eq_true_iff.mp h
      · exact ih ok (by omega)
    · contradiction

def check (N : Nat) : Bool :=
  let w := N / 4
  chunk 0 w && chunk w w && chunk (2*w) w && chunk (3*w) (N-3*w)

theorem checked_rows {N i : Nat} (ok : check N = true) (pos : 0 < i) (le : i ≤ N) :
    row (i^3) 2 = true ∧ row (i^2) 3 = true := by
  simp only [check, Bool.and_eq_true_iff] at ok
  rcases ok with ⟨⟨⟨a,b⟩,c⟩,d⟩
  by_cases h : i ≤ N/4
  · exact chunk_sound a pos (by omega)
  by_cases h2 : i ≤ 2*(N/4)
  · exact chunk_sound b (by omega) (by omega)
  by_cases h3 : i ≤ 3*(N/4)
  · exact chunk_sound c (by omega) (by omega)
  exact chunk_sound d (by omega) (by omega)

theorem constants : first < middle ∧ middle < last ∧ first+last = 2*middle ∧
    last = 137720427724123513^2*23^3 ∧ last ≤ (cutoff+1)^2*(cutoff+1)^3 := by
  decide

theorem clean_of_check (ok : check cutoff = true) :
    ∀ m : Nat, first < m → m < last → m ≠ middle → ∀ u v : Nat, u^2*v^3 ≠ m := by
  intro m lo hi ne u v eq
  subst m
  have hu : 0 < u := by
    apply Classical.byContradiction
    intro h
    simp [show u = 0 by omega] at lo
  have hv : 0 < v := by
    apply Classical.byContradiction
    intro h
    simp [show v = 0 by omega] at lo
  by_cases sv : v ≤ cutoff
  · exact ne (row_sound (checked_rows ok hv sv).1 u lo hi)
  have su : u ≤ cutoff := by
    apply Classical.byContradiction
    intro h
    have low := Nat.mul_le_mul
      (Nat.pow_le_pow_left (show cutoff+1 ≤ u by omega) 2)
      (Nat.pow_le_pow_left (show cutoff+1 ≤ v by omega) 3)
    exact (Nat.not_lt_of_le (Nat.le_trans constants.2.2.2.2 low)) hi
  rw [Nat.mul_comm] at lo hi ne
  exact ne (row_sound (checked_rows ok hu su).2 v lo hi)

/-- The universal predicate at a particular B inside the wiki's H2. -/
def Bounds (B : Nat) : Prop :=
  ∀ a b c : Nat, a < b → b < c → a+c = 2*b →
    (∃ u v : Nat, u^2*v^3 = a) → (∃ u v : Nat, u^2*v^3 = b) →
    (∃ u v : Nat, u^2*v^3 = c) →
    (∀ m : Nat, a < m → m < c → m ≠ b → ∀ u v : Nat, u^2*v^3 ≠ m) →
    c ≤ B

theorem lower_bound (ok : check cutoff = true) {B : Nat} (h : Bounds B) :
    230770469557676433392534247954804043223 ≤ B := by
  obtain ⟨ab,bc,ap,lc,_⟩ := constants
  exact h first middle last ab bc ap ⟨x-2,1,by decide⟩ ⟨x-1,1,by decide⟩
    ⟨137720427724123513,23,lc.symm⟩ (clean_of_check ok)

#print axioms lower_bound
#print axioms constants
#print axioms clean_of_check
end E938.Exact

@[noinline] def runChunk (base len : Nat) : IO Bool := do
  let result := E938.Exact.chunk base len
  IO.println s!"rows {base+1} to {base+len}: {result}"
  return result

open E938.Exact in
def main : IO Unit := do
  let w := cutoff / 4
  let jobs := [(0,w),(w,w),(2*w,w),(3*w,cutoff-3*w)]
  let tasks ← jobs.mapM fun (base,len) =>
    IO.asTask (prio := .dedicated) (runChunk base len)
  for t in tasks do
    match t.get with
    | .ok true => pure ()
    | _ => throw (IO.userError "row certificate failed")
  IO.println "PASS: 47058279 pairs of exact row tests"
