"""Generate the Lean 4.34 project using a pinned OpenAI checkout."""
import sys,shutil,re,subprocess
from pathlib import Path
src=Path(sys.argv[1]).resolve()
rev='0a7d702ba75db81ba09de7600adeefcd637588c1'
assert subprocess.check_output(['git','-C',src,'rev-parse','HEAD'],text=True).strip()==rev
for f in Path("modules.txt").read_text().splitlines():
    p=Path(f).relative_to('lean')
    p.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(src/f,p)
s=Path('../FiveConsequences.lean').read_text()
s=s[s.index('-- Source:'):].replace('/-!', '/-').replace('Finsupp.finset_sum_apply','Finsupp.finsetSum_apply')
s='''import Mathlib.NumberTheory.Primorial
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Order.Filter.AtTopBot.Finite
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Push
import Mathlib.Tactic.Conv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr

/-!
Definitions and target types adapted from Formal Conjectures (Apache 2.0),
copyright 2025-2026 The Formal Conjectures Authors, pin 9097e2f90e66d2f6244209cb1c07f7120d17ec53.
The merged Left to Solve arguments below are adapted for standalone use.
-/
open Filter
namespace Hall
def HallIneq (C : ℝ) (e : ℝ) : Prop :=
  ∀ x y : ℤ, y ^ 2 ≠ x ^ 3 → |y ^ 2 - x ^ 3| > C * (|x| : ℝ) ^ e
def HallConjectureExp (e : ℝ) : Prop := ∃ C : ℝ, C > 0 ∧ HallIneq C e
end Hall
def Nat.Full (k n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p^k ∣ n
abbrev Nat.Powerful : ℕ → Prop := (2).Full
def Erdos936.EventuallyNotPowerful (a : ℕ → ℕ) : Prop :=
  atTop.Eventually (fun n => ¬ (a n).Powerful)
noncomputable def Erdos367.B (r n : ℕ) : ℕ :=
  ∏ i ∈ n.factorization.support with r ≤ n.factorization i, i ^ n.factorization i

def ConstantABC : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < K * ((∏ p ∈ (a * b * c).primeFactors, p : ℕ) : ℝ) ^ (1 + ε)

'''+s
types={'ABC.abc.variants.lt_constant_mul':'ConstantABC','Hall.weak_hall_conjecture':'(∀ ε : ℝ, ε > 0 → Hall.HallConjectureExp (2⁻¹ - ε))','Erdos935.erdos_935.parts.iii':'(∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto (fun n : ℕ => ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1)) atTop (nhds 0))'}
for k,term in [('two_pow_add_one','2 ^ n + 1'),('factorial_add_one','n.factorial + 1'),('factorial_sub_one','n.factorial - 1')]:
    types['Erdos936.erdos_936.variants.'+k]='Erdos936.EventuallyNotPowerful (fun n => '+term+')'
for k,v in types.items():s=s.replace('type_of% @'+k,v)
s=s.replace("Finset.prod_le_prod (fun _ _ => Nat.zero_le _) fun p hp", "Finset.prod_le_prod fun p hp")
s=s.replace("Finset.prod_le_prod_of_subset_of_one_le'", "Finset.prod_le_prod_of_subset_of_one_le").replace("Finset.prod_le_prod'", "Finset.prod_le_prod").replace("[if_pos (Finset.", "[ite_eq_left (Finset.")
assert 'type_of%' not in s
Path('Consequences.lean').write_text(s)
a='''import Consequences
import OAI.NumberTheory.ABC.Main

-- OpenAI, The abc conjecture, 11 December 2026
-- https://github.com/openai/math/blob/'''+rev+'''/lean/OAI/NumberTheory/ABC/Main.lean
open Filter
namespace Results
theorem abcBound : ConstantABC := OAI.NumberTheory.ABC.abc.variants.lt_constant_mul
#print axioms abcBound
'''
for name,typ in re.findall(r'theorem (\w+) \(abcBound : ConstantABC\) :\n    (.+?) :=',s):
    a+=f'\ntheorem {name} : {typ} := ABCConsequences.{name} abcBound\n#print axioms {name}\n'
assert a.count('#print')==6
Path('AllFive.lean').write_text(a+'end Results\n')
