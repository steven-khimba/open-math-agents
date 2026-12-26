import Mathlib.Tactic
namespace ReverseColumns1052

-- A set closed under reflection about zero and minus one contains
-- all translates by two. In odd prime characteristic it hits -1.
theorem hit (p : ℕ) [Fact p.Prime] (hp : p ≠ 2)
    (A : Set (ZMod p)) (h : A.Nonempty)
    (sym : ∀ x ∈ A, -x ∈ A)
    (other : ∀ x ∈ A, -(x+1)-1 ∈ A) : (-1 : ZMod p) ∈ A := by
  obtain ⟨x,hx⟩ := h
  have step (y : ZMod p) (hy : y ∈ A) : y+2 ∈ A := by
    convert sym _ (other y hy) using 1
    ring
  have iter (n : ℕ) : x+(n : ZMod p)*2 ∈ A := by
    induction n with
    | zero => simpa
    | succ n ih =>
      rw [Nat.cast_succ,add_mul,one_mul,←add_assoc]
      exact step _ ih
  have nz : (2 : ZMod p) ≠ 0 := by
    have hh := (Fact.out : Nat.Prime p).two_le
    have hh' : ¬ p ∣ 2 := fun hd => by
      have := Nat.le_of_dvd (by decide : 0 < 2) hd
      omega
    simpa using mt (ZMod.natCast_eq_zero_iff 2 p).mp hh'
  have hi := iter (((-1-x)/2 : ZMod p).val)
  rw [ZMod.natCast_zmod_val,div_mul_cancel₀ _ nz,add_sub_cancel] at hi
  exact hi

theorem grow (p : ℕ) [Fact p.Prime] (hp : p ≠ 2)
    (A B : Finset (ZMod p)) (a : ZMod p) (ha : a ≠ 0)
    (ne : A.Nonempty) (avoid : (-1 : ZMod p) ∉ A)
    (sym : ∀ x ∈ A, -x ∈ A)
    (plus : ∀ x ∈ A, a*(x+1) ∈ B)
    (minus : ∀ x ∈ A, -(a*(x+1)) ∈ B) : A.card < B.card := by
  let f := fun x : ZMod p => a*(x+1)
  have incl : A.image f ⊆ B := Finset.image_subset_iff.mpr plus
  have inj : Function.Injective f := by
    intro x y he
    exact add_right_cancel (mul_left_cancel₀ ha he)
  rw [← Finset.card_image_of_injective A inj]
  apply Finset.card_lt_card
  refine ⟨incl, fun rev => ?_⟩
  apply avoid
  apply hit p hp (A : Set (ZMod p)) ne sym
  intro x hx
  obtain ⟨y,hy,he⟩ := Finset.mem_image.mp (rev (minus x hx))
  have eq : y= -(x+1)-1 := by
    apply inj
    dsimp [f] at *
    rw [he]
    ring
  exact eq ▸ hy

#print axioms hit
#print axioms grow
end ReverseColumns1052
