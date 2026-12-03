import Mathlib

namespace UnitaryBalance

/-- The suffix at position \(n\) agrees through the first \(k\) letters. -/
def matchesPrefix {α : Type*} (w : ℕ → α) (n k : ℕ) : Prop :=
  ∀ j < k, w (n + j) = w j

/-- Successive letters act on the left. -/
def prefixAction {α G : Type*} [Group G] (act : α → G) (w : ℕ → α) : ℕ → G
  | 0 => 1
  | n + 1 => act (w n) * prefixAction act w n

private theorem prefixAction_add_of_matches {α G : Type*} [Group G]
    (act : α → G) (w : ℕ → α) {n m : ℕ} (h : matchesPrefix w n m) :
    prefixAction act w (n + m) = prefixAction act w m * prefixAction act w n := by
  induction m with
  | zero => simp [prefixAction]
  | succ m ih =>
    rw [Nat.add_succ, prefixAction, prefixAction, h m (Nat.lt_succ_self m),
      ih (fun j hj => h j (Nat.lt_succ_of_lt hj)), mul_assoc]

/-- Every recurrent word has arbitrarily late prefix returns whose prefix action is
the identity in a prescribed finite group. -/
theorem recurrent_word_identity_returns {α G : Type*} [Group G] [Finite G]
    (act : α → G) (w : ℕ → α)
    (hrecur : ∀ k, ∃ n ≥ k, matchesPrefix w n k) :
    ∀ k, ∃ n ≥ k, matchesPrefix w n k ∧ prefixAction act w n = 1 := by
  classical
  let Return (g : G) : Prop :=
    ∀ k, ∃ n ≥ k, matchesPrefix w n k ∧ prefixAction act w n = g
  have someReturn : ∃ g, Return g := by
    by_contra! h
    let := Fintype.ofFinite G
    have findBad : ∀ g, ∃ k, ∀ n ≥ k,
        ¬ (matchesPrefix w n k ∧ prefixAction act w n = g) := by
      intro g
      simpa only [Return, not_forall, not_exists, not_and] using h g
    choose cut hcut using findBad
    let bound := Finset.univ.sup cut
    obtain ⟨n, hn, hm⟩ := hrecur bound
    let g := prefixAction act w n
    have hle : cut g ≤ bound := Finset.le_sup (Finset.mem_univ _)
    exact hcut g n (hle.trans hn) ⟨fun j hj => hm j (hj.trans_le hle), rfl⟩
  have mulReturn {u v : G} (hu : Return u) (hv : Return v) : Return (v * u) := by
    intro k
    obtain ⟨m, hm, hmm, hmv⟩ := hv k
    obtain ⟨n, hn, hnn, hnu⟩ := hu (m + k)
    refine ⟨n + m, by omega, ?_, ?_⟩
    · intro j hj
      rw [Nat.add_assoc, hnn (m + j) (by omega), hmm j hj]
    · rw [prefixAction_add_of_matches act w (n := n) (m := m)
        (fun j hj => hnn j (by omega)), hmv, hnu]
  obtain ⟨g, hg⟩ := someReturn
  have powers : ∀ n, Return (g ^ (n + 1)) := by
    intro n
    induction n with
    | zero => simpa using hg
    | succ n ih =>
      rw [pow_succ]
      exact mulReturn hg ih
  obtain ⟨m, hm⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt (orderOf_pos g))
  have hpow := pow_orderOf_eq_one g
  rw [hm] at hpow
  exact hpow ▸ powers m

/-- An increasingly large prime path cannot have recurring multiplier residues modulo
its starting prime, provided those multipliers are units modulo the starting prime. -/
theorem prime_path_not_recurrent_mod_start (p : ℕ → ℕ)
    (hp : ∀ i, (p i).Prime) (hinc : StrictMono p)
    (a : ℕ → (ZMod (p 0))ˣ)
    (hstep : ∀ i, (p (i + 1) : ZMod (p 0)) = (a i : ZMod (p 0)) * p i - 1) :
    ¬ (∀ k, ∃ n ≥ k, matchesPrefix a n k) := by
  intro hrecur
  let := (⟨(hp 0).ne_zero⟩ : NeZero (p 0))
  let act (x : (ZMod (p 0))ˣ) : Equiv.Perm (ZMod (p 0)) :=
    (Units.mulLeft x).trans (Equiv.subRight 1)
  have heval (i : ℕ) :
      prefixAction act a i (p 0 : ZMod (p 0)) = p i := by
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [prefixAction, Equiv.Perm.mul_apply, ih, hstep i]
      rfl
  obtain ⟨i, hi, _, hid⟩ := recurrent_word_identity_returns act a hrecur 1
  have heq : (p i : ZMod (p 0)) = (p 0 : ZMod (p 0)) := by
    rw [← heval i, hid]
    rfl
  have hdiv : p 0 ∣ p i :=
    (ZMod.natCast_eq_zero_iff _ _).mp (heq.trans (ZMod.natCast_self _))
  rcases (Nat.dvd_prime (hp i)).mp hdiv with h | h
  · exact (hp 0).ne_one h
  · exact (hinc (show 0 < i by omega)).ne h

/-- For a pure prime ray, even the word of actual gaps fails to recur. -/
theorem pure_prime_ray_gap_word_not_recurrent (p gap : ℕ → ℕ)
    (hp : ∀ i, (p i).Prime) (hinc : StrictMono p) (hodd : Odd (p 0))
    (hstep : ∀ i, p (i + 1) + 1 = 2 ^ gap i * p i) :
    ¬ (∀ k, ∃ n ≥ k, matchesPrefix gap n k) := by
  let a (i : ℕ) : (ZMod (p 0))ˣ :=
    ZMod.unitOfCoprime 2 (Nat.coprime_two_right.mpr hodd).symm ^ gap i
  have ha (i : ℕ) : (p (i + 1) : ZMod (p 0)) = (a i : ZMod (p 0)) * p i - 1 := by
    apply (eq_sub_iff_add_eq).2
    have hc := congrArg (fun n : ℕ => (n : ZMod (p 0))) (hstep i)
    push_cast at hc
    simpa [a] using hc
  intro hrecur
  apply prime_path_not_recurrent_mod_start p hp hinc a ha
  intro k
  obtain ⟨n, hn, hm⟩ := hrecur k
  exact ⟨n, hn, fun j hj => by simp only [a, hm j hj]⟩

/-- At every position of an odd prime ray, its suffix has a nonrecurring prefix. -/
theorem pure_prime_ray_no_recurrent_suffix (p gap : ℕ → ℕ)
    (hp : ∀ i, (p i).Prime) (hinc : StrictMono p) (hodd : ∀ i, Odd (p i))
    (hstep : ∀ i, p (i + 1) + 1 = 2 ^ gap i * p i) (r : ℕ) :
    ¬ (∀ k, ∃ n ≥ k, matchesPrefix (fun i => gap (r + i)) n k) := by
  apply pure_prime_ray_gap_word_not_recurrent (fun i => p (r + i)) _
  · intro i
    exact hp (r + i)
  · intro i j hij
    exact hinc (Nat.add_lt_add_left hij r)
  · simpa using hodd r
  · intro i
    simpa [Nat.add_assoc] using hstep (r + i)

end UnitaryBalance

#print axioms UnitaryBalance.recurrent_word_identity_returns
#print axioms UnitaryBalance.prime_path_not_recurrent_mod_start
#print axioms UnitaryBalance.pure_prime_ray_gap_word_not_recurrent
#print axioms UnitaryBalance.pure_prime_ray_no_recurrent_suffix
