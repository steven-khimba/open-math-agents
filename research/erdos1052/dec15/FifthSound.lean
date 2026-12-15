import FifthData
import OAI.NumberTheory.Beal.Cyclic.RationalBounds
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.IntervalCases

namespace Erdos939.Fifth
open OAI.NumberTheory.Beal
set_option maxHeartbeats 0

theorem trial_eq (n k : ℕ) : trial n k = Nat.minFacAux n k := by
  rw [trial, Nat.minFacAux]
  split
  · rfl
  split
  · rfl
  exact trial_eq n (k+2)
termination_by Nat.sqrt n + 2 - k
decreasing_by simp_wf; apply Nat.minFac_lemma n k; assumption

theorem least_eq (n : ℕ) : least n = n.minFac := by
  simp only [least, Nat.minFac, trial_eq]

theorem scan_sound {n k d : ℕ} (h : scan n k d = true) :
    ∃ q : ℕ, q.Prime ∧ low n q = true := by
  induction k generalizing d with
  | zero => simp [scan] at h
  | succ k ih =>
    rw [scan] at h
    split at h
    · contradiction
    · rename_i hd
      rcases Bool.or_eq_true_iff.mp h with hl | hr
      · exact ⟨least d, by rw [least_eq]; exact Nat.minFac_prime (by omega), hl⟩
      · exact ih hr

theorem smallPrime : small.all (fun q => decide q.Prime) = true := by native_decide

theorem fifth_low (checked : sweep = true) (cert : ∀ q ∈ large, Nat.Prime q)
    {p : ℕ} (hp : p.Prime) (hb : p < 2^27) (hr : p % 8 = 7) :
    ∃ q : ℕ, q.Prime ∧ low (p^5+1) q = true := by
  let k := p / 8
  have hk : k < 4096 * 4096 := by dsimp [k]; omega
  have row := List.all_eq_true.mp checked (k/4096) (List.mem_range.mpr (by omega))
  have cell := List.all_eq_true.mp row (k%4096) (List.mem_range.mpr (by omega))
  have hi : 4096 * (k/4096) + k%4096 = k := by omega
  have he : 8*k+7 = p := by dsimp [k]; omega
  simp only [hi, test, he, least_eq, hp.minFac_eq, bne_self_eq_false, Bool.or_false,
    Bool.or_eq_true, List.any_eq_true] at cell
  rcases cell with h | ⟨q,hq,hl⟩
  · exact scan_sound h
  refine ⟨q, ?_, hl⟩
  rcases List.mem_append.mp hq with mem | mem
  · exact of_decide_eq_true (List.all_eq_true.mp smallPrime q mem)
  · exact cert q mem

theorem contradict_low {n q : ℕ} (hn : 0 < n) (hf : Full 3 n) (hq : q.Prime)
    (hl : low n q = true) : False := by
  simp only [low, Bool.and_eq_true, decide_eq_true_eq, Bool.not_eq_true',
    decide_eq_false_iff_not] at hl
  exact hl.2 ((hq.pow_dvd_iff_le_factorization hn.ne').mpr (hf q hq hl.1))

theorem smallExponent {p e : ℕ} (hp : p.Prime) (ha : 4 ≤ e) (hb : e ≤ 6)
    (hf : Full 3 (p^e+1)) : e = 5 ∧ p % 8 = 7 := by
  by_cases h : p = 2
  · subst p
    exfalso
    interval_cases e
    · exact contradict_low (Nat.succ_pos _) hf (by decide : Nat.Prime 17) (by decide)
    · exact contradict_low (Nat.succ_pos _) hf (by decide : Nat.Prime 3) (by decide)
    · exact contradict_low (Nat.succ_pos _) hf (by decide : Nat.Prime 5) (by decide)
  have ho := hp.mod_two_eq_one_iff_ne_two.mpr h
  have hd : 2 ∣ p^e+1 := by
    rw [Nat.dvd_iff_mod_eq_zero, Nat.add_mod, Nat.pow_mod, ho, one_pow]
    decide
  have h8 : 8 ∣ p^e+1 :=
    (Nat.prime_two.pow_dvd_iff_le_factorization (Nat.succ_ne_zero _)).mpr
      (hf 2 Nat.prime_two hd)
  rw [Nat.dvd_iff_mod_eq_zero, Nat.add_mod, Nat.pow_mod] at h8
  have hr : p % 8 < 8 := Nat.mod_lt p (by decide)
  interval_cases e <;> interval_cases p % 8 <;> first | exact ⟨rfl,rfl⟩ | contradiction

#print axioms fifth_low
#print axioms smallExponent
end Erdos939.Fifth
