import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1

-- Step Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2.R1.H2.R1.H1:
-- the low binary exponent branch of the residual core. The hypothesis
-- `padicValNat 2 n <= 4` is already the required uniform bound, so A = 4 works.
-- Credit: @steven-khimba

theorem OMA.solution :
    OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1.H1 := by
  refine ⟨4, fun n hn ha hd hrep hcard hlow => ?_⟩
  exact hlow
