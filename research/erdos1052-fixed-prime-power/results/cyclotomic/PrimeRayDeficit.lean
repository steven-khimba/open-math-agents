import Mathlib

namespace Erdos1052

private theorem eq_of_dyadic_window {N E a b : ℕ}
    (ha : N < 2 ^ a * E) (ha' : 2 ^ a * E ≤ 2 * N)
    (hb : N < 2 ^ b * E) (hb' : 2 ^ b * E ≤ 2 * N) : a = b := by
  apply le_antisymm
  · by_contra hn
    have hh : b + 1 ≤ a := by omega
    have hh' : 2 ^ (b + 1) ≤ 2 ^ a := Nat.pow_le_pow_right (by decide) hh
    have hh'' := Nat.mul_le_mul_right E hh'
    rw [pow_succ, show (2 ^ b * 2) * E = 2 * (2 ^ b * E) by ac_rfl] at hh''
    omega
  · by_contra hn
    have hh : a + 1 ≤ b := by omega
    have hh' : 2 ^ (a + 1) ≤ 2 ^ b := Nat.pow_le_pow_right (by decide) hh
    have hh'' := Nat.mul_le_mul_right E hh'
    rw [pow_succ, show (2 ^ a * 2) * E = 2 * (2 ^ a * E) by ac_rfl] at hh''
    omega

/-- An increasing pure prime ray cannot have a positive, bounded rational
deficit. The exact prefix equation is obtained by telescoping the ray. -/
theorem no_bounded_prime_ray_deficit (p B b E : ℕ → ℕ) (N D : ℕ)
    (hprime : ∀ n, (p n).Prime) (hodd : ∀ n, p n ≠ 2) (hp : StrictMono p)
    (hB : ∀ n, B (n + 1) = B n + b n)
    (hE : ∀ n, 0 < E n ∧ E n ≤ N)
    (hstep : ∀ n, E (n + 1) + N = 2 ^ b n * E n)
    (hprefix : ∀ n, N * p n = D * 2 ^ B n + E n) : False := by
  have he_step {i j : ℕ} (h : E i = E j) :
      b i = b j ∧ E (i + 1) = E (j + 1) := by
    have hi := hstep i
    have hj := hstep j
    rw [← h] at hj
    have hab := eq_of_dyadic_window
      (N := N) (E := E i) (a := b i) (b := b j)
      (by have := (hE (i + 1)).1; omega) (by have := (hE (i + 1)).2; omega)
      (by have := (hE (j + 1)).1; omega) (by have := (hE (j + 1)).2; omega)
    rw [hab] at hi
    exact ⟨hab, by omega⟩
  let f (n : ℕ) : Fin (N + 1) := ⟨E (n + N + 1), by have := (hE (n + N + 1)).2; omega⟩
  obtain ⟨i0, j0, hij0, heq⟩ := Finite.exists_ne_map_eq_of_infinite f
  let i := min i0 j0 + N + 1
  let j := max i0 j0 + N + 1
  have hij : i < j := by
    dsimp [i, j]
    omega
  have hinit : E i = E j := by
    have h := Fin.ext_iff.mp heq
    change E (i0 + N + 1) = E (j0 + N + 1) at h
    rcases le_total i0 j0 with hle | hle
    · simpa [i, j, min_eq_left hle, max_eq_right hle] using h
    · simpa [i, j, min_eq_right hle, max_eq_left hle] using h.symm
  have hperiod : ∀ n, E (i + n) = E (j + n) := by
    intro n
    induction n with
    | zero => simpa using hinit
    | succ n ih => simpa [Nat.add_assoc] using (he_step ih).2
  have hdiff : ∀ n, B (j + n) = B (i + n) + (B j - B i) := by
    have hmono : Monotone B := monotone_nat_of_le_succ (by
      intro n
      rw [hB]
      omega)
    intro n
    induction n with
    | zero =>
      have := hmono hij.le
      simp only [Nat.add_zero]
      omega
    | succ n ih =>
      rw [show i + (n + 1) = (i + n) + 1 by omega,
        show j + (n + 1) = (j + n) + 1 by omega, hB, hB, ih,
        ← (he_step (hperiod n)).1]
      omega
  let L := j - i
  let H := B j - B i
  have hindex (n : ℕ) : i + n + L = j + n := by dsimp [L]; omega
  have hiterate : ∀ k, E (i + k * L) = E i ∧ B (i + k * L) = B i + k * H := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Nat.succ_mul, ← Nat.add_assoc, hindex]
      refine ⟨(hperiod (k * L)).symm.trans ih.1, ?_⟩
      rw [hdiff, ih.2, Nat.succ_mul, Nat.add_assoc]
  have hp_id (n : ℕ) : n ≤ p n := by
    induction n with
    | zero => omega
    | succ n ih =>
      have hh : p n < p (n + 1) := hp (Nat.lt_succ_self n)
      exact Nat.succ_le_of_lt (ih.trans_lt hh)
  have hiN : N < i := by dsimp [i]; omega
  have hpN := hiN.trans_le (hp_id i)
  have hNpos := (hE i).1.trans_le (hE i).2
  let : Fact (p i).Prime := ⟨hprime i⟩
  let k := p i - 1
  let j' := i + k * L
  have hpi : 2 < p i := lt_of_le_of_ne (hprime i).two_le (Ne.symm (hodd i))
  have hk : 0 < k := by dsimp [k]; omega
  have hL : 0 < L := by dsimp [L]; omega
  have hij' : i < j' := by
    have := Nat.mul_pos hk hL
    dsimp [j']
    omega
  have hcast2 : (2 : ZMod (p i)) ≠ 0 := by
    have hn : ¬ p i ∣ 2 := fun hd => (not_le_of_gt hpi) (Nat.le_of_dvd (by decide) hd)
    change ((2 : ℕ) : ZMod (p i)) ≠ 0
    exact fun h => hn ((ZMod.natCast_eq_zero_iff 2 (p i)).mp h)
  have hc := ZMod.pow_card_sub_one_eq_one (pow_ne_zero H hcast2)
  have hcN : (N : ZMod (p i)) ≠ 0 := by
    rw [ne_eq, ZMod.natCast_eq_zero_iff]
    exact fun hd => (not_le_of_gt hpN) (Nat.le_of_dvd hNpos hd)
  have hiEq := congrArg (fun x : ℕ => (x : ZMod (p i))) (hprefix i)
  have hjEq := congrArg (fun x : ℕ => (x : ZMod (p i))) (hprefix j')
  push_cast at hiEq hjEq
  have hper := hiterate k
  change E j' = E i ∧ B j' = B i + k * H at hper
  rw [hper.1, hper.2, pow_add, Nat.mul_comm k H, pow_mul,
    show k = p i - 1 by rfl, hc, mul_one] at hjEq
  have hzero : (p j' : ZMod (p i)) = 0 := by
    have hsame : (N : ZMod (p i)) * (p j' : ZMod (p i)) = 0 := by
      rw [hjEq, ← hiEq, ZMod.natCast_self, mul_zero]
    exact (mul_eq_zero.mp hsame).resolve_left hcN
  have hdvd := (ZMod.natCast_eq_zero_iff (p j') (p i)).mp hzero
  rcases (Nat.dvd_prime (hprime j')).mp hdvd with h1 | h2
  · omega
  · exact (ne_of_lt (hp hij')) h2

open Filter

/-- After clearing a putative rational denominator, the abundance along
one pure prime ray cannot converge to an integer. -/
theorem prime_ray_no_rational_abundance (p B b : ℕ → ℕ) {N D : ℕ}
    (hD : 0 < D) (hprime : ∀ n, (p n).Prime) (hodd : ∀ n, p n ≠ 2)
    (hb : ∀ n, 0 < b n) (hB : ∀ n, B (n + 1) = B n + b n)
    (hshift : ∀ n, p (n + 1) + 1 = 2 ^ b n * p n) :
    ¬ Tendsto (fun n => (D : ℝ) * 2 ^ B n / p n) atTop (nhds (N : ℝ)) := by
  intro hlim
  have hp0 (n : ℕ) : 0 < (p n : ℝ) := by exact_mod_cast (hprime n).pos
  have hp1 (n : ℕ) : 0 < (p n : ℝ) - 1 := by
    have hh : (2 : ℝ) ≤ p n := by exact_mod_cast (hprime n).two_le
    linarith
  have hD' : 0 < (D : ℝ) := by exact_mod_cast hD
  have hshift' (n : ℕ) : (p (n + 1) : ℝ) + 1 = 2 ^ b n * p n := by
    exact_mod_cast hshift n
  have htwo (n : ℕ) : (2 : ℝ) ≤ 2 ^ b n := by
    simpa using (pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 2) (hb n))
  have hgrow (n : ℕ) : (p n : ℝ) < p (n + 1) := by
    have hs := hshift' n
    have hc := mul_le_mul_of_nonneg_right (htwo n) (hp0 n).le
    linarith [hp1 n]
  have hp : StrictMono p :=
    strictMono_nat_of_lt_succ fun n => by exact_mod_cast hgrow n
  let R (n : ℕ) : ℝ := (D : ℝ) * 2 ^ B n / p n
  let U (n : ℕ) : ℝ := (D : ℝ) * 2 ^ B n / ((p n : ℝ) - 1)
  have hpos (n : ℕ) : 0 < (D : ℝ) * 2 ^ B n := by positivity
  have hinc (n : ℕ) : R n < R (n + 1) := by
    unfold R
    rw [div_lt_div_iff₀ (hp0 n) (hp0 (n + 1)), hB, pow_add]
    nlinarith [mul_lt_mul_of_pos_left (show (p (n + 1) : ℝ) < 2 ^ b n * p n by
      linarith [hshift' n]) (hpos n)]
  have hdec (n : ℕ) : U (n + 1) ≤ U n := by
    unfold U
    rw [div_le_div_iff₀ (hp1 (n + 1)) (hp1 n), hB, pow_add]
    have hdiff : (2 : ℝ) ^ b n * ((p n : ℝ) - 1) ≤ (p (n + 1) : ℝ) - 1 := by
      nlinarith [hshift' n, htwo n]
    nlinarith [mul_le_mul_of_nonneg_left hdiff (hpos n).le]
  have hru (n : ℕ) : R n ≤ U n := by
    unfold R U
    exact div_le_div_of_nonneg_left (hpos n).le (hp1 n) (by linarith)
  have hR : StrictMono R := strictMono_nat_of_lt_succ hinc
  have hU : Antitone U := antitone_nat_of_succ_le hdec
  have hRlimit (n : ℕ) : R n ≤ (N : ℝ) := by
    apply ge_of_tendsto hlim
    filter_upwards [eventually_ge_atTop n] with k hk
    exact hR.monotone hk
  have hUlimit (n : ℕ) : (N : ℝ) ≤ U n := by
    apply le_of_tendsto hlim
    filter_upwards [eventually_ge_atTop n] with k hk
    exact (hru k).trans (hU hk)
  have hlower (n : ℕ) : D * 2 ^ B n < N * p n := by
    have hh := (hinc n).trans_le (hRlimit (n + 1))
    have hh' := (div_lt_iff₀ (hp0 n)).mp hh
    exact_mod_cast hh'
  have hupper (n : ℕ) : N * (p n - 1) ≤ D * 2 ^ B n := by
    have hh := (le_div_iff₀ (hp1 n)).mp (hUlimit n)
    have hcast : ((p n - 1 : ℕ) : ℝ) = (p n : ℝ) - 1 := by
      rw [Nat.cast_sub (hprime n).one_lt.le, Nat.cast_one]
    rw [← hcast] at hh
    exact_mod_cast hh
  let E (n : ℕ) := N * p n - D * 2 ^ B n
  have hprefix (n : ℕ) : N * p n = D * 2 ^ B n + E n := by
    dsimp [E]
    have hhLower := hlower n
    omega
  have hE (n : ℕ) : 0 < E n ∧ E n ≤ N := by
    have hh := hupper n
    rw [Nat.mul_sub_left_distrib, mul_one] at hh
    dsimp [E]
    have hhLower := hlower n
    omega
  have hstep (n : ℕ) : E (n + 1) + N = 2 ^ b n * E n := by
    have hcalc := calc
      D * 2 ^ B (n + 1) + (E (n + 1) + N) = N * (p (n + 1) + 1) := by
        rw [mul_add, mul_one, hprefix (n + 1), Nat.add_assoc]
      _ = 2 ^ b n * (D * 2 ^ B n + E n) := by
        rw [hshift, ← hprefix]
        ac_rfl
      _ = D * 2 ^ B (n + 1) + 2 ^ b n * E n := by
        rw [mul_add, hB, pow_add]
        ac_rfl
    omega
  exact no_bounded_prime_ray_deficit p B b E N D hprime hodd hp hB hE hstep hprefix

#print axioms no_bounded_prime_ray_deficit
#print axioms prime_ray_no_rational_abundance

end Erdos1052
