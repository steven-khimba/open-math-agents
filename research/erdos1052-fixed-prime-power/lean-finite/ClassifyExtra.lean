import ClassifySound

set_option maxRecDepth 100000
set_option maxHeartbeats 0

open scoped BigOperators

namespace Classify

theorem no_balance_of_case {e a : ℕ} {S : Finset ℕ}
    {cert : List (ℕ × List ℕ × Kind)}
    (hok : caseOk bigList 3 e 90 [] cert = true)
    (ha : 5 ≤ a) (hmax : a ≤ 90)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2) (h3 : 3 ∉ S)
    (h : (2 ^ a + 1) * (3 ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (a + 1) * 3 ^ e * ∏ p ∈ S, p) : False := by
  have ha0 : a ≠ 0 := by omega
  have hE : cA a * (3 ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (a + 1) * 3 ^ e * ∏ p ∈ S, p := by simpa [cA, ha0] using h
  have hall := List.all_eq_true.1 hok a (List.mem_range.2 (by omega))
  cases hl : cert.lookup a with
  | none => simpa [hl] using hall
  | some entry =>
    obtain ⟨F, k⟩ := entry
    rw [hl] at hall
    have result := entry_sound Nat.prime_three (by decide) hS h3 hE hall
    simpa using result

theorem c3e5_bounded_certificate : caseOk bigList 3 5 90 [] entries5 = true := by
  decide +kernel

theorem c3e7_bounded_certificate : caseOk bigList 3 7 90 [] entries7 = true := by
  decide +kernel

theorem c3e11_bounded_certificate : caseOk bigList 3 11 90 [] entries11 = true := by
  decide +kernel

theorem c3e13_bounded_certificate : caseOk bigList 3 13 90 [] entries13 = true := by
  decide +kernel

theorem c3e19_bounded_certificate : caseOk bigList 3 19 90 [] entries19 = true := by
  decide +kernel

end Classify

#print axioms Classify.no_balance_of_case
#print axioms Classify.c3e5_bounded_certificate
#print axioms Classify.c3e7_bounded_certificate
