import Poly935
import Divide935
import Glue935
import Shift935
import Finish935
import Pell935
import AllFive

/-! Erdős 935, all three statements. Part (i) uses a polynomial covering
and the classical abc theorem. The other parts reuse credited proofs. -/
open Filter
namespace Erdos935.erdos_935.parts

theorem i : ∀ ε : ℝ, 0 < ε → ∀ ℓ : ℕ, 1 ≤ ℓ → ∀ᶠ n : ℕ in atTop,
    ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) < (n : ℝ) ^ (2 + ε) := by
  intro ε he l hl
  obtain ⟨P,T,k,m,ht,hk,hp,hd,hdeg,hdiv⟩ :=
    E935.extract_certificate E935.covering l
  exact E935.finish l P.natDegree T.natDegree hl hdeg (fun δ hδ =>
    E935.transfer l P T k m ht hp hd hdiv δ hδ
      (E935.shift Results.abcBound k hk δ hδ)) ε he
#print axioms i

theorem ii : ∀ ℓ : ℕ, 2 ≤ ℓ → ∀ C : ℝ, ∃ᶠ n : ℕ in atTop,
    C * (n : ℝ) ^ 2 < ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) :=
  Erdos935Proof.parts_ii
#print axioms ii

theorem iii : ∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto
    (fun n : ℕ => ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) /
      (n : ℝ) ^ (ℓ + 1)) atTop (nhds 0) :=
  Results.consecutivePowerfulPart
#print axioms iii

end Erdos935.erdos_935.parts
