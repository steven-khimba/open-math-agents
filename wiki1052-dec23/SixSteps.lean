import Mathlib.Tactic
import Mathlib.NumberTheory.Multiplicity

namespace SixSteps1052

theorem growth (w : ℕ) (hw : 3 ≤ w) :
    ∀ m : ℕ, 3 ≤ m → (w+1)*m < w^m+1 := by
  intro m hm
  induction m, hm using Nat.le_induction with
  | base =>
    have h2 : 9 ≤ w*w := by nlinarith
    nlinarith [Nat.mul_le_mul_right w h2]
  | succ m hm ih =>
    rw [pow_succ]
    have h : (w+1)*m ≤ w^m := by omega
    nlinarith [Nat.mul_le_mul_right w h, Nat.mul_le_mul_left ((w+1)*m) hw]

-- When the odd part has just one prime and that prime divides w+1,
-- the whole quotient would be a power of this same prime.
theorem impossible_quotient {w p m k : ℕ} (hw : 3 ≤ w)
    (hp : Nat.Prime p) (ho : Odd p) (hdiv : p ∣ w+1)
    (hm : 3 ≤ m) (hodd : Odd m) (eq : w^m+1 = (w+1)*p^k) : False := by
  have hn : ¬p ∣ w := by
    intro h
    exact hp.not_dvd_one ((Nat.dvd_add_right h).mp hdiv)
  have he := Nat.emultiplicity_pow_add_pow hp ho hdiv hn hodd
  rw [one_pow, eq, emultiplicity_mul (Nat.prime_iff.mp hp),
      emultiplicity_pow_self_of_prime (Nat.prime_iff.mp hp)] at he
  have hf : emultiplicity p (w+1) ≠ ⊤ :=
    finiteMultiplicity_iff_emultiplicity_ne_top.mp
      (Nat.finiteMultiplicity_iff.mpr ⟨hp.ne_one, by omega⟩)
  have hd : p^k ∣ m := by
    rw [pow_dvd_iff_le_emultiplicity]
    exact (ENat.add_right_injective_of_ne_top hf he).le
  have hx : w^m+1 ∣ (w+1)*m := eq ▸ Nat.mul_dvd_mul_left _ hd
  exact (not_le_of_gt (growth w hw m hm)) (Nat.le_of_dvd (by positivity) hx)

theorem exact_residue {p : ℕ} (h : p % 32 = 31) (h' : p % 15 = 1) :
    p % 480 = 31 ∧ (2*p-1)%8 = 5 := by omega

theorem exception {e : ℕ} (h₁ : e%4 = 1) (h₂ : e%52 = 3) : False := by omega

#print axioms growth
#print axioms impossible_quotient
#print axioms exact_residue
#print axioms exception
end SixSteps1052
