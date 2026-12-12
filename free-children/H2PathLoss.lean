import Mathlib

/-! Rational bounds used for path-cover pruning in the 3^19 searches. -/
namespace PathLoss

/-- A nonempty path, from the least row upwards, indexed by its start
and its reciprocal abundance. Parent q satisfies q+1 ≥ 2p. -/
inductive Chain : ℚ → ℚ → Prop
  | leaf {p : ℚ} (hp : 1 ≤ p) : Chain p (p/(p+1))
  | grow {p q r : ℚ} (hp : 1 ≤ p) (h : 2*p ≤ q+1)
      (tail : Chain q r) : Chain p (p/(p+1)*r)

lemma step {p r : ℚ} (hp : 1 ≤ p) :
    (1-p/(p+1)*r)*(p+1) = 1+p*(1-r) := by
  have h : p+1 ≠ 0 := by linarith
  field_simp
  ring

theorem basic {p r : ℚ} (h : Chain p r) :
    1 ≤ p ∧ 0 ≤ r ∧ r ≤ 1 ∧ (1-r)*(p+1) ≤ 2 := by
  induction h with
  | @leaf p hp =>
    have h0 : 0 < p := by linarith
    have hu : p/(p+1) ≤ 1 := (div_le_one (by positivity)).mpr (by linarith)
    exact ⟨hp,by positivity,hu,by simpa using
      (show (1-p/(p+1)*1)*(p+1) ≤ 2 by rw [step hp]; norm_num)⟩
  | @grow p q r hp he _ ih =>
    obtain ⟨_,hr,hu,hb⟩ := ih
    have h0 : 0 < p := by linarith
    have hv : p/(p+1) ≤ 1 := (div_le_one (by positivity)).mpr (by linarith)
    refine ⟨hp,by positivity,mul_le_one₀ hv hr hu,?_⟩
    rw [step hp]
    have := mul_le_mul_of_nonneg_left he (sub_nonneg.mpr hu)
    linarith

/-- The factor 1+2/k for a lower bound k on the parent multiplier. -/
theorem first {p q r k : ℚ} (hp : 1 ≤ p) (he : k*p ≤ q+1)
    (tail : Chain q r) :
    (1-p/(p+1)*r)*(p+1)*k ≤ k+2 := by
  obtain ⟨_,_,hu,hb⟩ := basic tail
  have := mul_le_mul_of_nonneg_left he (sub_nonneg.mpr hu)
  rw [step hp]
  linarith

/-- The two-step factor (km+m+2)/(km) when the first multiplier
is exact and m bounds the next one from below. -/
theorem second {p q s r k m : ℚ} (hp : 1 ≤ p) (hq : 1 ≤ q)
    (he : k*p = q+1) (hm : m*q ≤ s+1) (tail : Chain s r) :
    (1-p/(p+1)*(q/(q+1)*r))*(p+1)*(k*m) ≤ k*m+m+2 := by
  rw [step hp]
  have h := first hq hm tail
  rw [← he] at h ⊢
  linarith

/-- The implementation takes the larger of the exact-first and
larger-first alternatives. -/
theorem split_bound {p q s r k m : ℚ} (hp : 1 ≤ p) (hq : 1 ≤ q)
    (hk : 2 ≤ k) (hm : 2 ≤ m)
    (he : (k*p = q+1 ∧ m*q ≤ s+1) ∨ (k+2)*p ≤ q+1)
    (hs : 2*q ≤ s+1) (tail : Chain s r) :
    (1-p/(p+1)*(q/(q+1)*r))*(p+1) ≤
      max ((k*m+m+2)/(k*m)) ((k+4)/(k+2)) := by
  have hk0 : 0 < k := by linarith
  have hm0 : 0 < m := by linarith
  rcases he with ⟨h1,h2⟩ | h
  · exact le_max_of_le_left ((le_div_iff₀ (by positivity)).mpr (second hp hq h1 h2 tail))
  · apply le_max_of_le_right
    apply (le_div_iff₀ (by positivity)).mpr
    linarith [first hp h (Chain.grow hq hs tail)]

/-- Combining the individual paths never costs more than the sum
of their reciprocal losses. -/
theorem aggregate {ι : Type*} (P : Finset ι) (r : ι → ℚ)
    (h : ∀ i ∈ P, 0 ≤ r i ∧ r i ≤ 1) :
    1 - ∏ i ∈ P, r i ≤ ∑ i ∈ P, (1-r i) := by
  classical
  induction P using Finset.induction_on with
  | empty => simp
  | @insert i P hi ih =>
    have hr := h i (Finset.mem_insert_self _ _)
    have ht : ∀ j ∈ P, 0 ≤ r j ∧ r j ≤ 1 :=
      fun j hj => h j (Finset.mem_insert_of_mem hj)
    have hp : (∏ j ∈ P, r j) ≤ 1 :=
      Finset.prod_le_one (fun j hj => (ht j hj).1) (fun j hj => (ht j hj).2)
    rw [Finset.prod_insert hi, Finset.sum_insert hi]
    linarith [ih ht, mul_nonneg (sub_nonneg.mpr hr.2) (sub_nonneg.mpr hp)]

#print axioms basic
#print axioms split_bound
#print axioms aggregate
end PathLoss

namespace PathLoss

/-- A fractional path cover cannot underestimate total loss if its prices
pay each path and the summed use of each resource fits its capacity. -/
theorem cover {ι κ : Type*} (P : Finset ι) (S : Finset κ)
    (r : ι → ℚ) (cost : ι → κ → ℚ) (budget : κ → ℚ)
    (h : ∀ i ∈ P, 0 ≤ r i ∧ r i ≤ 1)
    (paid : ∀ i ∈ P, 1-r i ≤ ∑ j ∈ S, cost i j)
    (capacity : ∀ j ∈ S, ∑ i ∈ P, cost i j ≤ budget j) :
    1 - ∏ i ∈ P, r i ≤ ∑ j ∈ S, budget j := by
  apply (aggregate P r h).trans
  apply (Finset.sum_le_sum paid).trans
  rw [Finset.sum_comm]
  exact Finset.sum_le_sum capacity

/-- If the sum of prices is strictly below the required loss, then the
current abundance is too small to reach the lower target. -/
theorem prune {ι κ : Type*} (P : Finset ι) (S : Finset κ)
    (r : ι → ℚ) (cost : ι → κ → ℚ) (budget : κ → ℚ)
    (h : ∀ i ∈ P, 0 ≤ r i ∧ r i ≤ 1)
    (paid : ∀ i ∈ P, 1-r i ≤ ∑ j ∈ S, cost i j)
    (capacity : ∀ j ∈ S, ∑ i ∈ P, cost i j ≤ budget j)
    {a L : ℚ} (hl : 0 < L) (small : ∑ j ∈ S, budget j < 1-a/L) :
    a < L * ∏ i ∈ P, r i := by
  have ht := (cover P S r cost budget h paid capacity).trans_lt small
  rw [mul_comm L, ← div_lt_iff₀ hl]
  linarith

#print axioms prune
end PathLoss

namespace PathLoss

/-- The two ceiling divisions in loss. D is the required reciprocal loss.
A capped demand below the unit necessarily equals the uncapped price. -/
theorem round_loss {U : ℕ} {D n b r : ℚ}
    (hd : 0 < D) (hb : 0 < b) (hn : 0 ≤ n) (loss : (1-r)*b ≤ n)
    (small : min U ⌈n * (⌈(U : ℚ)/D⌉₊ : ℚ) / b⌉₊ < U) :
    (1-r)*(U : ℚ) ≤ (min U ⌈n * (⌈(U : ℚ)/D⌉₊ : ℚ) / b⌉₊ : ℕ) * D := by
  have hc := Nat.le_ceil ((U : ℚ)/D)
  have he := Nat.le_ceil (n * (⌈(U : ℚ)/D⌉₊ : ℚ) / b)
  rw [min_eq_right (by omega : ⌈n * (⌈(U : ℚ)/D⌉₊ : ℚ) / b⌉₊ ≤ U)]
  apply (div_le_iff₀ hd).mp
  apply le_trans _ he
  rw [mul_div_assoc, ← div_mul_eq_mul_div]
  exact mul_le_mul ((le_div_iff₀ hb).mpr loss) hc (by positivity) (by positivity)

/-- Raising every participating price by the rounded share covers demand.
Repeated uses of the same price (charges) count with multiplicity. -/
theorem raise_price {paid demand count : ℕ} (h : paid < demand) (hc : 0 < count) :
    demand ≤ paid + ((demand-paid+count-1)/count)*count := by
  have ht := Nat.mod_add_div (demand-paid+count-1) count
  have hm := Nat.mod_lt (demand-paid+count-1) hc
  rw [Nat.mul_comm count] at ht
  omega

#print axioms round_loss
#print axioms raise_price
end PathLoss
