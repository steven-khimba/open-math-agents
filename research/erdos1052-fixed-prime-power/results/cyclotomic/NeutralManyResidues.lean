import Mathlib

namespace Erdos1052

def laterMersenneMass : ℚ := 1 / 192 - 1 / 1024

theorem neutral_many_ray_caps :
    (61 / 64 : ℚ) + 1 / 48 < 1 - 2 / 2 ^ 16 ∧
    5 / 8 + 1 / 4 + laterMersenneMass < 1 - 2 / 2 ^ 16 ∧
    13 / 16 + 17 / 128 + laterMersenneMass < 1 - 2 / 2 ^ 16 ∧
    49 / 64 + 3 / 16 + 1 / 112 + laterMersenneMass < 1 - 2 / 2 ^ 16 ∧
    401 / 512 + 3 / 16 + 1 / 112 + laterMersenneMass < 1 - 2 / 2 ^ 16 ∧
    63 / 64 + 1 / 448 + 1 / 1792 + laterMersenneMass < 1 - 2 / 2 ^ 16 ∧
    127 / 128 + 1 / 448 + 1 / 896 + laterMersenneMass = 21499 / 21504 ∧
    (21499 / 21504 : ℚ) < 1 - 2 / 2 ^ 16 := by
  norm_num [laterMersenneMass]

theorem aurifeuillean_positive_quotient_cap :
    (1 + 1 / 64 + 1 / (2 * 64 ^ 2) : ℚ) / (7 / 8) < 6 / 5 := by
  norm_num

end Erdos1052

#print axioms Erdos1052.neutral_many_ray_caps
#print axioms Erdos1052.aurifeuillean_positive_quotient_cap
