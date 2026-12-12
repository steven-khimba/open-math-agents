import Pell935
/-!
Steven Kearney with OpenAI Codex. The product of the powerful parts
divides the original product and is powerful, even when factors overlap.
Uses Daniel Veljjanoski's lemmas in Pell935, adapted from FcProofs.
-/
open Filter
namespace Erdos367

private lemma powerful_product {s : Finset ℕ} (f : ℕ → ℕ)
    (h0 : ∀ i ∈ s, f i ≠ 0) (h : ∀ i ∈ s, ∀ p, (f i).factorization p ≠ 1) :
    ∀ p, (∏ i ∈ s, f i).factorization p ≠ 1 := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [Finset.prod_insert ha]
    have nz : ∀ i ∈ s, f i ≠ 0 := fun i hi => h0 i (Finset.mem_insert_of_mem hi)
    exact Erdos935Proof.factorization_mul_ne_one (h0 a (by simp))
      (Finset.prod_ne_zero_iff.mpr nz) (h a (by simp))
      (ih nz (fun i hi => h i (Finset.mem_insert_of_mem hi)))

private lemma part_properties (m : ℕ) (hm : m ≠ 0) :
    B 2 m ∣ m ∧ ∀ p, (B 2 m).factorization p ≠ 1 := by
  unfold B
  constructor
  · exact (Finset.prod_dvd_prod_of_subset _ _ (fun i : ℕ => i ^ m.factorization i)
      (Finset.filter_subset (fun i => 2 ≤ m.factorization i) m.factorization.support)).trans
        (dvd_of_eq (Nat.prod_factorization_pow_eq_self hm))
  · apply powerful_product
    · intro i hi
      have hp := Nat.prime_of_mem_primeFactors
        (show i ∈ m.primeFactors by simpa using (Finset.mem_filter.mp hi).1)
      exact pow_ne_zero _ hp.ne_zero
    · intro i hi
      exact Erdos935Proof.factorization_pow_ne_one i (Finset.mem_filter.mp hi).2

theorem product_bound (s : Finset ℕ) (hs : ∀ m ∈ s, m ≠ 0) :
    ∏ m ∈ s, B 2 m ≤ B 2 (∏ m ∈ s, m) := by
  have hn : (∏ m ∈ s, m) ≠ 0 := Finset.prod_ne_zero_iff.mpr hs
  have hd : (∏ m ∈ s, B 2 m) ∣ ∏ m ∈ s, m :=
    Finset.prod_dvd_prod_of_dvd _ _ fun m hm => (part_properties m (hs m hm)).1
  apply Erdos935Proof.le_B_two hn hd
  exact powerful_product (B 2)
    (fun m hm => ne_zero_of_dvd_ne_zero (hs m hm) (part_properties m (hs m hm)).1)
    (fun m hm => (part_properties m (hs m hm)).2)

theorem power_bound
    (upper : ∀ ε : ℝ, 0 < ε → ∀ l : ℕ, 1 ≤ l → ∀ᶠ n : ℕ in atTop,
      ((B 2 (∏ m ∈ Finset.Icc n (n + l), m) : ℕ) : ℝ) < (n : ℝ) ^ (2 + ε))
    (k : ℕ) (hk : 3 ≤ k) (r : ℕ) (hr : 1 ≤ r) :
    ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
      (∏ m ∈ Finset.Ico n (n + k), B 2 m) ^ r ≤ n ^ (2 * r + 1) := by
  have hr0 : (0 : ℝ) < r := by exact_mod_cast (show 0 < r by omega)
  apply eventually_atTop.1
  filter_upwards [eventually_ge_atTop 1,
    upper (1 / (r : ℝ)) (by positivity) (k-1) (by omega)] with n hn hu
  have he : Finset.Icc n (n + (k-1)) = Finset.Ico n (n+k) := by
    ext i
    simp only [Finset.mem_Icc, Finset.mem_Ico]
    omega
  rw [he] at hu
  have hb := product_bound (Finset.Ico n (n+k)) (fun m hm => by
    have := (Finset.mem_Ico.mp hm).1
    omega)
  have hc := (Nat.cast_le (α := ℝ)).mpr hb
  have h := pow_le_pow_left₀ (Nat.cast_nonneg _) (hc.trans hu.le) r
  have eq : ((n : ℝ) ^ (2 + 1 / (r : ℝ))) ^ r = (n : ℝ) ^ (2*r+1) := by
    have hexp : (2 + 1 / (r : ℝ)) * r = ((2*r+1 : ℕ) : ℝ) := by
      push_cast
      rw [add_mul, div_mul_cancel₀ _ hr0.ne']
    rw [← Real.rpow_mul_natCast (Nat.cast_nonneg _), hexp, Real.rpow_natCast]
  rw [eq] at h
  exact_mod_cast h
end Erdos367
