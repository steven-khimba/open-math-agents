import Mathlib

namespace Erdos1052

/-- Position and residue modulo five of the last marked prime in a chain. -/
abbrev MarkState := ℕ × ℕ

/-- A new mark must have odd gap, and a zero residue is forbidden. -/
def appendMark (position : ℕ) (previous : MarkState) : Option MarkState :=
  let gap := position - previous.1
  let residue := (2 ^ gap * previous.2 + 4) % 5
  if gap % 2 = 1 ∧ residue ≠ 0 then some (position, residue) else none

def appendEither (position : ℕ) (state : MarkState × MarkState) :
    List (MarkState × MarkState) :=
  (appendMark position state.1).toList.map (fun one => (one, state.2)) ++
    (appendMark position state.2).toList.map (fun two => (state.1, two))

/-- The neutral five-power case forces one mark at each position. The
first ray is at residue 1 at position 2, the second is at residue 2
at position 3. Already position 8 cannot be occupied. -/
theorem neutral_five_two_ray_mod_five :
    ([4, 5, 6, 7, 8] : List ℕ).foldl
      (fun states position => states.flatMap (appendEither position))
      [((2, 1), (3, 2))] = [] := by decide

end Erdos1052

#print axioms Erdos1052.neutral_five_two_ray_mod_five
