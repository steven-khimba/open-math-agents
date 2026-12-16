import Mathlib.Data.Nat.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace E938.Rays

/-- Consecutiveness excludes every square between adjacent terms. -/
theorem square_bound {a b d : ℕ} (hap : a+d=b) (hd : 0 < d)
    (clean : ∀ m : ℕ, a < m → m < b+d → m ≠ b → ∀ u v : ℕ, u^2*v^3 ≠ m) :
    d^2 < 4*b ∧ ((¬ ∃ j : ℕ, j^2=b) → d^2 < b) := by
  let k := b.sqrt
  have lo : k^2 ≤ b := Nat.sqrt_le' b
  have hi : b < (k+1)^2 := Nat.lt_succ_sqrt' b
  have left (j : ℕ) (h : j^2 < b) : j^2 ≤ a := by
    by_contra! h'
    exact clean _ h' (by omega) h.ne j 1 (by simp)
  have right : b+d ≤ (k+1)^2 := by
    by_contra! h'
    exact clean _ (by omega) h' hi.ne' (k+1) 1 (by simp)
  by_cases eq : k^2=b
  · have kp : 0 < k := by
      by_contra! hk
      simp [show k=0 by omega] at eq
      omega
    obtain ⟨j,hj⟩ := Nat.exists_eq_succ_of_ne_zero kp.ne'
    have h : j^2 < b := eq ▸ Nat.pow_lt_pow_left (by omega : j<k) (by decide)
    have hl := left j h
    have bd : d < 2*k := by nlinarith
    exact ⟨by nlinarith [Nat.pow_lt_pow_left bd (by decide : 2 ≠ 0)], fun hn => False.elim (hn ⟨k,eq⟩)⟩
  · have hlt : k^2 < b := by omega
    have hl := left k hlt
    have bd : d ≤ k := by nlinarith
    have strict := (Nat.pow_le_pow_left bd 2).trans_lt hlt
    exact ⟨by omega, fun _ => strict⟩

theorem scale_bound {g u v c : ℕ} (h : (g*v)^2 < c*(g*u)) :
    g*v^2 < c*u := by
  apply lt_of_mul_lt_mul_left _ (Nat.zero_le g)
  calc
    g*(g*v^2) = (g*v)^2 := by ring
    _ < _ := h
    _ = _ := by ring

#print axioms square_bound
#print axioms scale_bound
end E938.Rays

namespace E938.Rays
def Clean (a b c : ℕ) : Prop :=
  ∀ m : ℕ, a < m → m < c → m ≠ b → ∀ u v : ℕ, u^2*v^3 ≠ m

/-- A forbidden intermediate value survives multiplication by a powerful integer. -/
theorem descend {a b c q : ℕ} (hq : 0 < q)
    (form : ∃ x y : ℕ, x^2*y^3=q) (h : Clean (q*a) (q*b) (q*c)) :
    Clean a b c := by
  obtain ⟨x,y,rfl⟩ := form
  intro m lo hi ne u v eq
  apply h _ (Nat.mul_lt_mul_of_pos_left lo hq) (Nat.mul_lt_mul_of_pos_left hi hq)
    (fun e => ne (Nat.eq_of_mul_eq_mul_left hq e)) (x*u) (y*v)
  rw [← eq]
  ring

#print axioms descend
end E938.Rays
