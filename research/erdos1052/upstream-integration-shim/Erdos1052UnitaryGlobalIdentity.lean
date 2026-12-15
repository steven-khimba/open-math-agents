import Erdos1052UpstreamGlobalIdentityAdapter

/-!
Compatibility surface for checking the existing unitary forest bridge and
actual-simple-forest sources unchanged against the genuine upstream
`Erdos1052.IsUnitaryPerfect` declaration.

This module deliberately has the import name expected by those existing
research files. Unlike the default research module with that name, it defines
no number-theoretic object and repeats no upstream definition. Every theorem
is a wrapper around either the genuine upstream R1 reduction or the exact
upstream adapter. The reproducible check compiles it only into an isolated
temporary `LEAN_PATH`.
-/

open scoped BigOperators

namespace Erdos1052.GlobalOddIdentity

open OMA.R_Erdos1052_erdos_1052_R1

theorem ppart_ne_zero {n : ℕ} {S : Finset ℕ}
    (hS : S ⊆ n.primeFactors) :
    ∏ p ∈ S, p ^ n.factorization p ≠ 0 :=
  OMA.R_Erdos1052_erdos_1052_R1.ppart_ne_zero hS

theorem factorization_ppart {n : ℕ} {S : Finset ℕ}
    (hS : S ⊆ n.primeFactors) (q : ℕ) :
    (∏ p ∈ S, p ^ n.factorization p).factorization q =
      if q ∈ S then n.factorization q else 0 :=
  OMA.R_Erdos1052_erdos_1052_R1.factorization_ppart hS q

theorem prod_eq_two_mul {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) :
    ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) = 2 * n :=
  OMA.R_Erdos1052_erdos_1052_R1.prod_eq_two_mul h

theorem two_dvd_of_isUnitaryPerfect {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : 2 ∣ n :=
  Erdos1052UpstreamGlobalIdentity.two_dvd_of_isUnitaryPerfect h

theorem global_odd_row_product_identity {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    (2 ^ padicValNat 2 n + 1) *
        (∏ p ∈ n.primeFactors.erase 2, (p ^ n.factorization p + 1)) =
      2 ^ (padicValNat 2 n + 1) *
        ∏ p ∈ n.primeFactors.erase 2, p ^ n.factorization p :=
  Erdos1052UpstreamGlobalIdentity.global_odd_row_product_identity h

end Erdos1052.GlobalOddIdentity

#print axioms Erdos1052.GlobalOddIdentity.global_odd_row_product_identity
