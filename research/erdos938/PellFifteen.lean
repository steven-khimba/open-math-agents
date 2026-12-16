import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace E938
def p15 (t : ℤ) := 128*t^15 - 960*t^13 + 2880*t^11 - 4400*t^9 + 3600*t^7 - 1512*t^5 + 280*t^3 - 15*t
def a15 (t : ℤ) := 1024*t^12 - 6144*t^10 + 13440*t^8 - 12800*t^6 + 4920*t^4 - 624*t^2 + 9

set_option maxHeartbeats 4000000 in
theorem scaled15 (t : ℤ) (ht : 3 ≤ t) :
    64*(p15 t-1)^2 < (a15 t)^2*(t^2-1)^3 ∧
    (a15 t)^2*(t^2-1)^3 < 64*((p15 t)^2-2) := by
  let u := t-3
  have hu : 0 ≤ u := sub_nonneg.mpr ht
  have h : t = u+3 := by dsimp [u]; ring
  unfold p15 a15
  constructor <;> apply sub_pos.mp <;> ring_nf <;> rw [h] <;> ring_nf <;> positivity

theorem extra15 (t : ℤ) (ht : 3 ≤ t) (ho : Odd t) :
    ∃ a b : ℤ, (p15 t-1)^2 < a^2*b^3 ∧ a^2*b^3 < (p15 t)^2-2 := by
  obtain ⟨z,hz⟩ : ∃ z : ℤ, t^2-1 = 8*z := by
    obtain ⟨r, hr⟩ := ho
    rcases (show ∃ s : ℤ, r = 2*s ∨ r = 2*s+1 from ⟨r/2, by omega⟩) with ⟨s,hs⟩
    rcases hs with hs | hs
    · exact ⟨s*(2*s+1), by rw [hr,hs]; ring⟩
    · exact ⟨(s+1)*(2*s+1), by rw [hr,hs]; ring⟩
  have hh := scaled15 t ht
  rw [hz] at hh
  refine ⟨a15 t, 2*z, ?_⟩
  constructor <;> linarith only [hh.1, hh.2]
#print axioms extra15
end E938
