
namespace SuccessorPower

/-- Cancel the power shared with the source. If the remaining product is
M*w, no exact-shift test has Q ≥ M*w. -/
lemma transfer_ceiling {X g M w b Q : ℕ} (hg : g ∣ X)
    (hb : 0 < b) (he : g * M * w = X+b) (hq : b*Q ≤ X) :
    Q < M*w := by
  have hgb : g ∣ b := (Nat.dvd_add_right hg).mp
    (by rw [← he, mul_assoc]; exact dvd_mul_right _ _)
  have hle := Nat.le_of_dvd hb hgb
  by_contra! h
  have h' := Nat.mul_le_mul hle h
  rw [← mul_assoc, he] at h'
  omega

/-- For either source, the exact shift criterion already implies a
bound in terms of just the cross-transfer M. No abc input is used. -/
theorem transfer_bound {X g M w b Q d : ℕ} (hg : g ∣ X)
    (hb : 0 < b) (he : g * M * w = X+b) (hq : b*Q ≤ X)
    (hd : 0 < d) (hgap : X*w^d ≤ Q^d) :
    X < M^d := by
  have h := Nat.pow_lt_pow_left (transfer_ceiling hg hb he hq) hd.ne'
  rw [mul_pow] at h
  exact lt_of_not_ge fun hge =>
    (not_lt_of_ge ((Nat.mul_le_mul_right _ hge).trans hgap)) h

/-- A source power exceeding one cannot pass with g larger than the
source, because both source and output would then be divisible by X. -/
theorem power_transfer_bound {a n i M w b Q d : ℕ}
    (hx : 1 < a^n) (hb : 0 < b) (he : a^i * M * w = a^n+b)
    (hq : b*Q ≤ a^n) (hd : 0 < d) (hgap : a^n*w^d ≤ Q^d) :
    a^n < M^d := by
  rcases le_total i n with hi | hi
  · exact transfer_bound (pow_dvd_pow a hi) hb he hq hd hgap
  obtain ⟨k,hk⟩ := pow_dvd_pow a hi
  have he' : a^n * 1 * (k*M*w) = a^n+b := by rw [← he, hk]; ring
  have hdiv : a^n ∣ b := (Nat.dvd_add_right (dvd_refl (a^n))).mp
    (by rw [← he', mul_one]; exact dvd_mul_right _ _)
  have hQ : Q ≤ 1 := by
    apply Nat.le_of_mul_le_mul_left _ hb
    rw [mul_one]
    exact hq.trans (Nat.le_of_dvd hb hdiv)
  have hw : 0 < w := Nat.pos_of_ne_zero (by intro h; rw [h, mul_zero] at he; omega)
  have h1 := (Nat.mul_le_mul_left (a^n) (show 1 ≤ w^d from pow_pos hw d)).trans hgap
  have h2 := Nat.pow_le_pow_left hQ d
  rw [mul_one] at h1
  rw [one_pow] at h2
  omega

/-- In the 3^19 binary forest the fixed odd closure has spent five
copies, so the seed and any processed simple rows together use ≤ 14. -/
theorem nineteen_ceiling {A i j w b Q d : ℕ}
    (ha : 0 < A) (hj : j ≤ 14) (hb : 0 < b)
    (he : 2^i * 3^j * w = 2^A+b) (hq : b*Q ≤ 2^A)
    (hd : 0 < d) (hgap : 2^A*w^d ≤ Q^d) : A < 23*d := by
  have ht := power_transfer_bound (by exact one_lt_pow₀ (by decide : (1:ℕ) < 2) ha.ne')
    hb he hq hd hgap
  have hle : (3:ℕ)^j ≤ 2^23 :=
    (Nat.pow_le_pow_right (by decide : 0 < 3) hj).trans (by decide)
  by_contra! h
  have h' := Nat.pow_le_pow_left hle d
  rw [← pow_mul 2 23 d] at h'
  exact (not_lt_of_ge (h'.trans (Nat.pow_le_pow_right (by decide) h))) ht

#print axioms power_transfer_bound
#print axioms nineteen_ceiling
end SuccessorPower

namespace SuccessorPower
open OAI.NumberTheory.ABC

/-- After cancellation a squarefree boundary already occurs in the
radical. The cofactor M alone bounds the ratio of output to radical. -/
theorem boundary_radical {a b c M w : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hc : a+b = c) (he : c = M*w) (hw : Squarefree w) :
    c ≤ M * radical (a*b*c) := by
  have hc0 : 0 < c := by omega
  have ht : w ∣ a*b*c := dvd_mul_of_dvd_right (by rw [he]; exact dvd_mul_left _ _) _
  have hs := Nat.primeFactors_mono ht (by positivity : a*b*c ≠ 0)
  have hl : w ∣ radical (a*b*c) := by
    conv => lhs; rw [← Nat.prod_primeFactors_of_squarefree hw]
    exact Finset.prod_dvd_prod_of_subset _ _ _ hs
  have hr : 0 < radical (a*b*c) := by
    unfold radical
    exact Finset.prod_pos fun p h => (Nat.mem_primeFactors.mp h).1.pos
  exact he.le.trans (Nat.mul_le_mul_left _ (Nat.le_of_dvd hr hl))

/-- Even using the true radical for a binary cut after cancelling 2^i,
any fixed power saving bounds the reduced output in terms of M alone. -/
theorem radical_ceiling {a b c M w d : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hc : a+b = c) (he : c = M*w) (hw : Squarefree w)
    (hgap : c * radical (a*b*c)^d ≤ c^d) : c ≤ M^d := by
  have h := Nat.pow_le_pow_left (boundary_radical ha hb hc he hw) d
  rw [mul_pow] at h
  have hr : 0 < radical (a*b*c) := by
    unfold radical
    exact Finset.prod_pos fun p hp => (Nat.mem_primeFactors.mp hp).1.pos
  exact Nat.le_of_mul_le_mul_right (hgap.trans h) (pow_pos hr d)

#print axioms radical_ceiling
end SuccessorPower
