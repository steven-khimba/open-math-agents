import RunData

namespace Erdos939.FastPairs

/-- Slices share immutable modular filters. -/
@[inline] def sliced (xs : Array Entry) (p : Entry → Bool) : Bool :=
  let work := (List.range (xs.size/2048+1)).map fun i =>
    Task.spawn (fun _ => xs.all p (i*2048) ((i+1)*2048))
  work.all Task.get

theorem all_of_sliced {xs : Array Entry} {p : Entry → Bool}
    (h : sliced xs p = true) : xs.all p = true := by
  apply Array.all_eq_true.mpr
  intro i hi
  have hm := List.mem_range.mpr (show i / 2048 < xs.size/2048+1 by omega)
  have he := List.all_eq_true.mp h _ (List.mem_map_of_mem hm)
  exact Array.all_iff_forall.mp (show xs.all p (i/2048*2048) ((i/2048+1)*2048) = true from he)
    i hi (by omega)

def parallelRow (idx : Index) (odds : Array Nat) (r : Nat) : Bool :=
  let xs := bucket odds r
  let ys := bucket odds (16-r)
  sliced xs fun a =>
    xs.all (fun b => clean idx false a b) &&
    (r >= 8 || ys.all fun b => clean idx true a b)

def parallel (xs : List Nat) : Bool :=
  let all := (Std.HashSet.ofList xs).toArray
  let ev := all.filter fun x => x%2 == 0
  let odds := all.filter fun x => x%2 == 1
  let idx := mkIndex ev
  ev.all (covers idx) && (List.range 16).all (parallelRow idx odds)

theorem run_of_parallel (xs : List Nat) (h : parallel xs = true) : run xs = true := by
  unfold parallel at h
  unfold run
  simp only [Bool.and_eq_true, List.all_eq_true] at h ⊢
  exact ⟨h.1, fun i hi => all_of_sliced (h.2 i hi)⟩

#print axioms run_of_parallel
end Erdos939.FastPairs
