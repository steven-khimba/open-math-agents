import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1
import Mathlib

/-!
# Odd `a` is impossible in the `¬3 ∣ n` branch

If `a = padicValNat 2 n` is odd, `3 ∣ 2 ^ a + 1 ∣ n / 2 ^ a ∣ n`, contradicting `¬3 ∣ n`.
The helper lemma is copied from the merged Erdős 1052 development.
-/

private lemma three_dvd_two_pow_odd_add_one {a : ℕ} (ha : Odd a) : 3 ∣ 2 ^ a + 1 := by
  obtain ⟨m, rfl⟩ := ha
  have hmod : ∀ n : ℕ, (2 ^ (2 * n + 1) + 1) % 3 = 0 := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih =>
      rw [show 2 * (n + 1) + 1 = (2 * n + 1) + 2 by omega, pow_add]
      omega
  exact Nat.dvd_of_mod_eq_zero (hmod m)

theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1.H1 := by
  refine ⟨0, fun n hn ha hd _hrep _hcard _hge _hcond hn3 hodd => ?_⟩
  have h3pow : 3 ∣ 2 ^ padicValNat 2 n + 1 := three_dvd_two_pow_odd_add_one hodd
  have h3div : 3 ∣ n / 2 ^ padicValNat 2 n := dvd_trans h3pow hd
  have hpowdvd : 2 ^ padicValNat 2 n ∣ n := pow_padicValNat_dvd
  obtain ⟨k, hk⟩ := hpowdvd
  have hkdiv : n / 2 ^ padicValNat 2 n = k := by
    nth_rewrite 1 [hk]
    exact Nat.mul_div_cancel_left k (by positivity)
  rw [hkdiv] at h3div
  exact (hn3 (by rw [hk]; exact dvd_mul_of_dvd_right h3div _)).elim
