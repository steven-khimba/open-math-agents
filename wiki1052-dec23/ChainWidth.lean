import Mathlib.Tactic
namespace ChainWidth1052

-- A normalised unary step subtracts a positive monomial.
theorem normalise (x a b c : ℚ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hx : x+1=a*c) : x/(a*b) = c/b - 1/(a*b) := by
  field_simp
  linarith

-- The gap separating two clusters of signed base-p terms.
theorem cluster (s tail : ℝ) (u : ℝ) (ht : |tail| < u)
    (hs : s = 0 ∨ u ≤ |s|) (eq : s + tail = 0) : s = 0 := by
  rcases hs with h | h
  · exact h
  · rw [show s = -tail by linarith, abs_neg] at h
    linarith

-- Two decodings with different first choice stay separated.
theorem separate (x y y' x' L H : ℝ) (hs : y-x ≥ L-H)
    (hx : x'-x ≤ L/4) (hy : y ≤ y') (h : 4*H ≤ L) :
    y'-x' ≥ L/2 := by linarith

-- A separated list of centres doubles when a choice to move is available.
theorem double_centres (s : Finset ℝ) (f : ℝ → ℝ) (l u : ℝ)
    (hl : 0 < l) (hu : l ≤ u)
    (gap : ∀ x ∈ s, ∀ y ∈ s, x < y → 2*u ≤ y-x)
    (moves : ∀ x ∈ s, x+l ≤ f x ∧ f x ≤ x+u) :
    (s ∪ s.image f).card = 2*s.card ∧
    ∀ x ∈ s ∪ s.image f, ∀ y ∈ s ∪ s.image f, x < y → l ≤ y-x := by
  classical
  have far : ∀ x ∈ s, ∀ y ∈ s, x < y → f x + l ≤ y := by
    intro x hx y hy h
    linarith [gap x hx y hy h, (moves x hx).2]
  have hi : Set.InjOn f s := by
    intro x hx y hy he
    rcases lt_trichotomy x y with h|h|h
    · linarith [far x hx y hy h, (moves y hy).1]
    · exact h
    · linarith [far y hy x hx h, (moves x hx).1]
  have hd : Disjoint s (s.image f) := by
    rw [Finset.disjoint_left]
    intro x hx h
    obtain ⟨y,hy,rfl⟩ := Finset.mem_image.mp h
    have yl : y < f y := by linarith [(moves y hy).1]
    linarith [far y hy (f y) hx yl]
  constructor
  · rw [Finset.card_union_of_disjoint hd, Finset.card_image_of_injOn hi, two_mul]
  · intro x hx y hy hxy
    rcases Finset.mem_union.mp hx with hx|hx <;>
      rcases Finset.mem_union.mp hy with hy|hy
    · linarith [gap x hx y hy hxy]
    · obtain ⟨b,hb,rfl⟩ := Finset.mem_image.mp hy
      rcases le_or_gt x b with h|h
      · linarith [(moves b hb).1]
      · linarith [far b hb x hx h]
    · obtain ⟨b,hb,rfl⟩ := Finset.mem_image.mp hx
      have hb' : b < y := by linarith [(moves b hb).1]
      linarith [far b hb y hy hb']
    · obtain ⟨a,ha,rfl⟩ := Finset.mem_image.mp hx
      obtain ⟨b,hb,rfl⟩ := Finset.mem_image.mp hy
      rcases lt_trichotomy a b with h|h|h
      · linarith [far a ha b hb h, (moves b hb).1]
      · subst b; exact (lt_irrefl _ hxy).elim
      · linarith [far b hb a ha h, (moves a ha).1]
#print axioms normalise
#print axioms cluster
#print axioms separate
#print axioms double_centres
end ChainWidth1052
