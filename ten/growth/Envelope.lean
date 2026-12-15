import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Envelope
-- Heights divided by A*(153/100)^i, including three initial terms.
def Ordinary (a b c d : ℝ) : Prop :=
  306*d ≤ 300*c ∨ 23409*d ≤ 20000*b ∨ 3581577*d ≤ 3000000*a

def Stable (a b c d : ℝ) : Prop :=
  d ≤ 116/100 ∧ (Ordinary a b c d → d ≤ 1)

theorem step (a b c d w : ℝ) (hb : b ≤ 116/100) (hc : c ≤ 116/100)
    (last : Stable a b c d)
    (small : ¬ Ordinary a b c d → 3581577*w ≤ 3000000*b)
    (jump : ¬ Ordinary b c d w → 23409*w ≤ 15300*d + 10000*c) :
    Stable b c d w := by
  by_cases h : Ordinary a b c d
  · have hd := last.2 h
    have regular : Ordinary b c d w → w ≤ 1 := by
      intro hw
      rcases hw with e | e | e <;> linarith
    refine ⟨?_,regular⟩
    by_cases hw : Ordinary b c d w
    · linarith [regular hw]
    · linarith [jump hw]
  · have hs := small h
    exact ⟨by linarith, fun _ => by linarith⟩

theorem bound (f : ℕ → ℝ)
    (init : ∀ i ≤ 3, f i ≤ 1)
    (small : ∀ i, ¬ Ordinary (f i) (f (i+1)) (f (i+2)) (f (i+3)) →
      3581577*f (i+4) ≤ 3000000*f (i+1))
    (jump : ∀ i, ¬ Ordinary (f (i+1)) (f (i+2)) (f (i+3)) (f (i+4)) →
      23409*f (i+4) ≤ 15300*f (i+3) + 10000*f (i+2)) :
    ∀ i, f (i+3) ≤ 116/100 := by
  have inv : ∀ i, f (i+1) ≤ 116/100 ∧ f (i+2) ≤ 116/100 ∧
      Stable (f i) (f (i+1)) (f (i+2)) (f (i+3)) := by
    intro i
    induction i with
    | zero =>
      have h1 := init 1 (by decide)
      have h2 := init 2 (by decide)
      have h3 := init 3 (by decide)
      exact ⟨by linarith, by linarith, by linarith, fun _ => h3⟩
    | succ i ih =>
      exact ⟨ih.2.1, ih.2.2.1, step _ _ _ _ _ ih.1 ih.2.1 ih.2.2 (small i) (jump i)⟩
  exact fun i => (inv i).2.2.1

#print axioms step
#print axioms bound
end Envelope
