import Mathlib

namespace Erdos1052

/-- Every vertex in a root component is at least the root divided by the
gain deficit. A collection with product at most the root bounds its width. -/
theorem antichain_deficit_bound {ι : Type*} (s : Finset ι) (v : ι → ℝ)
    {p delta : ℝ} (hp : 0 < p) (hdelta : 0 < delta)
    (hsize : ∀ i ∈ s, p / delta ≤ v i)
    (hprod : ∏ i ∈ s, v i ≤ p) :
    p ^ s.card ≤ p * delta ^ s.card := by
  have hnonneg : 0 ≤ p / delta := by positivity
  have h : (p / delta) ^ s.card ≤ p := by
    calc
      _ = ∏ _i ∈ s, (p / delta) := by simp [div_pow]
      _ ≤ ∏ i ∈ s, v i := Finset.prod_le_prod (fun _ _ => hnonneg) hsize
      _ ≤ p := hprod
  rw [div_pow] at h
  exact (div_le_iff₀ (pow_pos hdelta _)).mp h

end Erdos1052

#print axioms Erdos1052.antichain_deficit_bound
