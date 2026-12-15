import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.Linarith

namespace Spacing

inductive Walk (R : ℕ) : ℕ → ℕ → ℕ → Prop where
  | start (d : ℕ) : Walk R d d 0
  | append {d f g v t : ℕ} : Walk R d f v → R + g = 2^t * f →
      Walk R d g (t+v)

theorem transport {R d f v q : ℕ} (h : Walk R d f v) (hq : q ∣ R) :
    f ≡ 2^v*d [MOD q] := by
  induction h with
  | start => simp; exact Nat.ModEq.rfl
  | @append f g v t _ he ih =>
    have hz : R ≡ 0 [MOD q] := Nat.modEq_zero_iff_dvd.mpr hq
    have hh := hz.add (Nat.ModEq.refl g)
    rw [zero_add,he] at hh
    rw [pow_add,mul_assoc]
    exact hh.symm.trans (ih.mul_left _)

theorem spaced {R d f v q t : ℕ} (h : Walk R d f v) (hq : q ∣ R)
    (ht : 2^t ≡ 1 [MOD q]) (hv : t ∣ v) (hd : d < f) :
    d+q ≤ f := by
  have hh := transport h hq
  obtain ⟨i,rfl⟩ := hv
  have hp := ht.pow i
  rw [← pow_mul,one_pow] at hp
  have hs := hh.trans (hp.mul_right d)
  rw [one_mul] at hs
  have hdv := (Nat.modEq_iff_dvd' hd.le).mp hs.symm
  have := Nat.le_of_dvd (show 0 < f-d by omega) hdv
  omega

#print axioms transport
#print axioms spaced
end Spacing
