import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace E938.OddPell

/-- Coordinates of (t + √(t²−2))^(2k+1) / 2^k. -/
def coords (t : ℤ) : ℕ → ℤ × ℤ
  | 0 => (t,1)
  | k+1 =>
    let z := coords t k
    ((t^2-1)*z.1 + t*(t^2-2)*z.2, t*z.1 + (t^2-1)*z.2)

theorem norm (t : ℤ) (k : ℕ) :
    (coords t k).1^2 - 2 = (t^2-2)*(coords t k).2^2 := by
  induction k with
  | zero => simp [coords]
  | succ k ih =>
    rw [coords]
    dsimp
    calc
      _ = ((coords t k).1^2 - 2 - (t^2-2)*(coords t k).2^2) +
          (t^2-2)*(t*(coords t k).1 + (t^2-1)*(coords t k).2)^2 := by ring
      _ = _ := by rw [ih, sub_self, zero_add]

theorem residues (t : ℤ) (k : ℕ) :
    (t^2-2) ∣ (coords t k).1 - t ∧
    (t^2-2) ∣ (coords t k).2 - (2*(k : ℤ)+1) := by
  induction k with
  | zero => simp [coords]
  | succ k ih =>
    obtain ⟨⟨a,ha⟩,⟨b,hb⟩⟩ := ih
    rw [coords]
    dsimp
    constructor
    · refine ⟨(coords t k).1 + t*(coords t k).2 + a, ?_⟩
      linear_combination ha
    · refine ⟨t*a + 1 + (coords t k).2 + b, ?_⟩
      linear_combination t*ha + hb

theorem index_test {p t : ℤ} (k : ℕ) (hp : p ∣ t^2-2) :
    p ∣ (coords t k).2 ↔ p ∣ 2*(k : ℤ)+1 := by
  have hd := dvd_trans hp (residues t k).2
  obtain ⟨z,hz⟩ := hd
  constructor
  · rintro ⟨a,ha⟩
    refine ⟨a-z, ?_⟩
    linear_combination ha - hz
  · rintro ⟨a,ha⟩
    refine ⟨z+a, ?_⟩
    linear_combination hz + ha

#print axioms norm
#print axioms residues
#print axioms index_test
end E938.OddPell
