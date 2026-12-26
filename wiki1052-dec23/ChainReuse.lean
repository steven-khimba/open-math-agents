import Mathlib.Tactic
namespace ChainReuse1052

-- The cost of expressing a link relative to the preceding vertex.
theorem extend (a b x y : ℚ) (hb : b ≠ 0)
    (link : x+1 = a*y) :
    x / b = a*y/b - 1/b := by
  field_simp
  linarith

-- Choosing the missing coordinates in the same interval raises the height
-- even after the bounded displacement needed to change sign.
theorem advance (x y z H D : ℝ) (hH : 0 < H)
    (lo : x+2*H ≤ y) (hi : y ≤ x+D) (near : |z-y| ≤ H) :
    x < z ∧ z ≤ x+D+H := by
  rw [abs_le] at near
  constructor <;> linarith

-- A bounded-step ascent on a finite set must reach the upper barrier.
theorem reach (S : Finset ℝ) (T D : ℝ) (hd : 0 < D) (hz : 0 ∈ S)
    (step : ∀ x ∈ S, x+D < T → ∃ y ∈ S, x < y ∧ y ≤ x+D) :
    T ≤ (S.card : ℝ)*D := by
  classical
  by_contra! h
  have build : ∀ n : ℕ, n ≤ S.card → ∃ x ∈ S, x ≤ n*D ∧
      n < (S.filter (fun t => t ≤ x)).card := by
    intro n
    induction n with
    | zero =>
      intro _
      refine ⟨0,hz,by simp,Finset.card_pos.mpr ?_⟩
      exact ⟨0, Finset.mem_filter.mpr ⟨hz, le_rfl⟩⟩
    | succ n ih =>
      intro hn
      obtain ⟨x,hx,hb,hc⟩ := ih (by omega)
      have hn' : (n:ℝ)+1 ≤ S.card := by exact_mod_cast hn
      have htest : x+D < T := by nlinarith
      obtain ⟨y,hy,hxy,hyb⟩ := step x hx htest
      refine ⟨y,hy,by push_cast; linarith,?_⟩
      have ss : S.filter (fun t => t ≤ x) ⊂ S.filter (fun t => t ≤ y) := by
        refine ⟨?_, ?_⟩
        · intro t ht
          obtain ⟨ht1,ht2⟩ := Finset.mem_filter.mp ht
          exact Finset.mem_filter.mpr ⟨ht1,le_trans ht2 hxy.le⟩
        intro back
        exact (not_le.mpr hxy) (Finset.mem_filter.mp (back (Finset.mem_filter.mpr ⟨hy,le_rfl⟩))).2
      have lt := Finset.card_lt_card ss
      omega
  obtain ⟨x,_,_,hc⟩ := build S.card (le_refl _)
  exact (not_le.mpr hc) (Finset.card_le_card (Finset.filter_subset _ _))

-- One level removed without multiplying the previous loss.
theorem strip_level (U L b a : ℝ) (hl : 0 < L) (hb : 1 ≤ b) (ha : 1 ≤ a)
    (reduce : b * L < U / b → U / b ≤ a * (b * L)) :
    U ≤ a * b^2 * L := by
  have h : 0 < b := by linarith
  have t : U / b ≤ a * (b * L) := by
    by_cases c : b * L < U / b
    · exact reduce c
    · nlinarith [mul_pos h hl]
  calc
    U ≤ a * (b * L) * b := (div_le_iff₀ h).mp t
    _ = _ := by ring

#print axioms extend
#print axioms advance
#print axioms reach
#print axioms strip_level
end ChainReuse1052
