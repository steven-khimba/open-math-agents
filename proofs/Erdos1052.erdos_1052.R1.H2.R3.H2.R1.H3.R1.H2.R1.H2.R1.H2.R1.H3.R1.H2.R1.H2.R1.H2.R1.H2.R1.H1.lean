import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1
import Mathlib

/-!
# Mod-6 rigidity holds automatically on the surviving Frei branch
-/

theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1.H1 := by
  refine ⟨0, fun n hn ha hd hrep hcard hge hcond hn3 heven h50 hprop hnot => ?_⟩
  have hprop6 : (∀ q ∈ n.primeFactors.erase 2, 7 ≤ q ^ n.factorization q ∧ q ^ n.factorization q % 6 = 1) := by
    intro q hq
    have hqpf : q ∈ n.primeFactors := Finset.mem_of_mem_erase hq
    have hqne2 : q ≠ 2 := Finset.ne_of_mem_erase hq
    have hqp : q.Prime := Nat.prime_of_mem_primeFactors hqpf
    have hqpos : 0 < n.factorization q :=
      hqp.factorization_pos_of_dvd hn.2.ne' (Nat.dvd_of_mem_primeFactors hqpf)
    have hm3 : q ^ n.factorization q % 3 = 1 := hprop q hqpf hqne2
    have hqodd : Odd q := hqp.odd_of_ne_two hqne2
    have hm2 : q ^ n.factorization q % 2 = 1 := Nat.odd_iff.mp (hqodd.pow)
    have hm6 : q ^ n.factorization q % 6 = 1 := by omega
    have hq3 : 3 ≤ q := by have := hqp.two_le; omega
    have hge3 : 3 ≤ q ^ n.factorization q := le_trans hq3 (Nat.le_self_pow hqpos.ne' q)
    have hge7 : 7 ≤ q ^ n.factorization q := by omega
    exact ⟨hge7, hm6⟩
  exact (hnot hprop6).elim
