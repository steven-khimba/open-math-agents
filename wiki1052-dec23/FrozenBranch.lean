import Mathlib.Tactic
namespace FrozenBranch1052

-- A prime power in a frozen component cannot disappear after any base shift.
theorem survives {p X I O : ℕ} (cop : X.Coprime p)
    (pos : 0 < I*O) (size : I*O < X) (s : ℕ) :
    ¬ X ∣ I*O*p^s := by
  intro h
  have hh : X ∣ I*O := (cop.pow_right s).dvd_of_dvd_mul_right h
  exact (not_le_of_gt size) (Nat.le_of_dvd pos hh)

theorem large {L B I O X : ℝ} (hi : 1 ≤ I) (ho : 1 ≤ O)
    (hl : 4*I*O ≤ L) (hb : L^2 ≤ B) (hx : B ≤ 2*X*I) :
    I*O < X := by
  have hio : 1 ≤ I*O := one_le_mul_of_one_le_of_one_le hi ho
  have hs : (4*I*O)^2 ≤ L^2 := by gcongr
  have ha : I ≤ I*O := by nlinarith
  by_contra! h
  have hc : X*I ≤ I*O*(I*O) :=
    mul_le_mul h ha (by linarith) (by linarith)
  nlinarith

-- Gap estimate in multiplicative coordinates, with K = 2^D.
theorem gap {K x y : ℝ} (hk : 0 < K) (hx : 0 < x) (hy : 0 < y)
    (h : 1/(K*x) ≤ 2*K/y) : y ≤ 2*K^2*x := by
  rw [div_le_div_iff₀ (by positivity) hy] at h
  nlinarith

#print axioms survives
#print axioms large
#print axioms gap
end FrozenBranch1052
