import Mathlib.Tactic
namespace PowerPaths1052

-- A first copy large enough to put its reduced base below the recipient.
theorem first_copy (h d b ε w : ℝ) (hh : 0 < h) (hd : 0 < d)
    (hb : 0 < b) (hε : 0 < ε) (hD : 4*b ≤ ε*d)
    (hw : ε*h ≤ 2*b*w) : h/d < w := by
  rw [div_lt_iff₀ hd]
  apply lt_of_mul_lt_mul_left _ (show 0 ≤ 2*b by positivity)
  have he : 0 < ε*d*h := by positivity
  nlinarith only [he, mul_le_mul_of_nonneg_right hD hh.le,
    mul_le_mul_of_nonneg_right hw hd.le]

-- A tail payment to a previously selected set also charges the full power.
theorem charge (inside outside height ε : ℝ) (h : height ≤ inside + outside)
    (ho : outside < (1-ε)*height) : ε*height < inside := by linarith

-- The grid z^i w^j of short products fits below the shared prime power.
theorem grid_size (e : ℕ) :
    2*e < (Nat.sqrt (2*e)+1)*(Nat.sqrt (2*e)+1) := by
  exact Nat.lt_succ_sqrt (2*e)

-- Pigeonhole: distinct products below the modulus cannot all fit in
-- a set of at most 2e allowed residues.
theorem grid_collision (e : ℕ) (s : Finset ℕ) (hs : s.card ≤ 2*e)
    (f : Fin (Nat.sqrt (2*e)+1) × Fin (Nat.sqrt (2*e)+1) → ℕ)
    (hf : ∀ i, f i ∈ s) : ¬ Function.Injective f := by
  intro hi
  have hc := Finset.card_le_card
    (show Finset.univ.image f ⊆ s from by
      intro x hx
      obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hx
      exact hf i)
  rw [Finset.card_image_of_injective _ hi] at hc
  simp only [Finset.card_univ, Fintype.card_prod, Fintype.card_fin] at hc
  exact (not_le_of_gt (grid_size e)) (le_trans hc hs)

theorem grid_sign {A : Type*} [CommRing A] (x y : A) (e i j : ℕ)
    (hx : x^e = -1) (hy : y^e = -1) :
    (x^i * y^j)^(2*e) = 1 := by
  have one (u : A) (hu : u^e = -1) : u^(2*e) = 1 := by
    rw [Nat.mul_comm, pow_mul, hu]
    simp
  rw [mul_pow, pow_right_comm x i, pow_right_comm y j, one x hx, one y hy]
  simp

theorem grid_bound (i j m x y t L : ℝ)
    (hi : i ≤ m) (hj : j ≤ m) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h1 : x ≤ t) (h2 : y ≤ t) (hm : 0 ≤ m) (h : 2*m*t < L) :
    i*x+j*y < L := by
  nlinarith only [h, mul_le_mul_of_nonneg_right hi hx, mul_le_mul_of_nonneg_right hj hy,
    mul_le_mul_of_nonneg_left h1 hm, mul_le_mul_of_nonneg_left h2 hm]

-- Normalised bound after spacing k' and k in a common height band.
theorem spacing (u b ε : ℝ) (hu : 0 < u) (hb : 0 < b)
    (h : 16*b ≤ ε*u) : 8*b*u^3 < ε*u^4 := by
  nlinarith only [mul_le_mul_of_nonneg_right h (show 0 ≤ u^3 by positivity),
    show 0 < b*u^3 by positivity]

-- Removing signed dyadic roots across lifts.
theorem dyadic_lift {A : Type*} [CommRing A] (x : A) (k f : ℕ)
    (h : x^k = -1) (ho : Odd f) : x^(k*f) = -1 := by
  rw [pow_mul, h, ho.neg_one_pow]

-- Sums of squared loads bound the weight of all same-destination pairs.
theorem load_pairs {ι : Type*} (s : Finset ι) (w : ι → ℝ) (M H : ℝ)
    (hm : 0 < M) (hw : ∀ i ∈ s, 0 ≤ w i ∧ w i ≤ 2/M)
    (hs : ∑ i ∈ s, w i ≤ H) : ∑ i ∈ s, (w i)^2 ≤ (2/M)*H := by
  calc
    _ ≤ ∑ i ∈ s, (2/M)*w i := by
      apply Finset.sum_le_sum
      intro i hi
      rw [pow_two]
      exact mul_le_mul_of_nonneg_right (hw i hi).2 (hw i hi).1
    _ = (2/M)*(∑ i ∈ s, w i) := by rw [Finset.mul_sum]
    _ ≤ (2/M)*H := mul_le_mul_of_nonneg_left hs (by positivity)

theorem saturated {ι : Type*} (s : Finset ι) (w : ι → ℝ) (M H : ℝ)
    (hm : 0 < M) (hw : ∀ i ∈ s, 1/M ≤ w i)
    (hs : ∑ i ∈ s, w i ≤ H) : (s.card:ℝ) ≤ M*H := by
  have h := le_trans (Finset.sum_le_sum hw) hs
  rw [Finset.sum_const, nsmul_eq_mul, ← mul_div_assoc, mul_one, div_le_iff₀ hm] at h
  rwa [mul_comm M H]

#print axioms saturated
#print axioms load_pairs
#print axioms grid_collision
#print axioms first_copy
#print axioms charge
#print axioms grid_size
#print axioms grid_sign
#print axioms grid_bound
#print axioms spacing
#print axioms dyadic_lift
end PowerPaths1052
