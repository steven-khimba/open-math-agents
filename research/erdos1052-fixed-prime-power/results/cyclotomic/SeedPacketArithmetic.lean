import Mathlib

/-! Exact rational inequalities used in the cyclotomic factor bounds. -/
namespace SeedPacketArithmetic

def largeMersenneTail : ℚ := 12285 / 12281

def ordinaryMersenneCap : ℚ := 2147483648 / 1602229005

theorem oddExponentMersenneCap :
    (8 / 7 : ℚ) * (14 / 13) * (104 / 102) = 64 / 51 ∧
    (8 / 7 : ℚ) * (56 / 54) < 64 / 51 ∧
    (32 / 31 : ℚ) * (62 / 61) * (488 / 486) = 256 / 243 ∧
    (32 / 31 : ℚ) * (248 / 246) < 256 / 243 ∧
    (128 / 127 : ℚ) * (1016 / 1014) = 512 / 507 ∧
    (64 / 51 : ℚ) * (256 / 243) * (512 / 507) * (256 / 255) =
      ordinaryMersenneCap := by
  norm_num [ordinaryMersenneCap]

theorem exclusionThresholds :
    (129 / 128 : ℚ) * (1 + 1 / 23 ^ 2) * ordinaryMersenneCap * (11 / 10) < 3 / 2 ∧
    (4 / 3 : ℚ) * (66 / 65) * ordinaryMersenneCap * (11 / 10) *
      (1 + 1 / 2 ^ 32) * (1 + 1 / 23 ^ 2) < 2 := by
  norm_num [ordinaryMersenneCap]

theorem modElevenChainCap :
    (64 / 127 : ℚ) + (64 / 507) + (256 / 765) < 31 / 32 := by
  norm_num

theorem negativeFactorAtFour :
    (32 / 31 : ℚ) * (62 / 61) * (488 / 487) * (3896 / 3894) = 2048 / 1947 ∧
    (32 / 31 : ℚ) * (248 / 246) < 2048 / 1947 ∧
    (32 / 31 : ℚ) * (62 / 61) * (1952 / 1950) < 2048 / 1947 ∧
    (128 / 127 : ℚ) * (4064 / 4062) = 2048 / 2031 ∧
    (2048 / 1947 : ℚ) * (2048 / 2031) * largeMersenneTail < 256 / 241 := by
  norm_num [largeMersenneTail]

theorem primePowerFactorAtTwo :
    (8 / 7 : ℚ) * (98 / 96) * (256 / 243) * (512 / 507) * largeMersenneTail <
      1280 / 1025 ∧
    (16 / 13 : ℚ) * (32 / 31) > 5 / 4 ∧
    (16 / 13 : ℚ) * (494 / 492) * (512 / 507) * largeMersenneTail < 1280 / 1025 ∧
    (16 / 13 : ℚ) * (104 / 103) * (128 / 127) > 5 / 4 ∧
    (16 / 13 : ℚ) * (104 / 103) * (824 / 822) * largeMersenneTail < 1280 / 1025 := by
  norm_num [largeMersenneTail]

theorem refinedEvenThreshold :
    (16 / 13 : ℚ) * (182 / 180) < (16 / 13) * (104 / 103) * (824 / 822) ∧
    (8 / 7 : ℚ) * (56 / 54) < (16 / 13) * (104 / 103) * (824 / 822) ∧
    (16 / 13 : ℚ) * (104 / 103) * (824 / 822) * (256 / 243) *
      (512 / 507) * largeMersenneTail = 2348810240 / 1771669341 ∧
    (4 / 3 : ℚ) * (34 / 33) * (2348810240 / 1771669341) * (241 / 220) *
      (1 + 1 / 2 ^ 16) * (1 + 1 / 23 ^ 2) < 2 := by
  norm_num [largeMersenneTail]

theorem oddExponentPaidLeafThresholds :
    (129 / 128 : ℚ) * (1 + 1 / 17 ^ 2) * ordinaryMersenneCap /
      (1 - 4 * 17 / (3 * 16 ^ 2)) < 3 / 2 ∧
    (129 / 128 : ℚ) * (1 + 1 / 13 ^ 2) * ordinaryMersenneCap /
      (1 - 1 / 27) < 3 / 2 ∧
    (33 / 32 : ℚ) * (1 + 1 / 11 ^ 2) * ordinaryMersenneCap /
      (1 - 3547 / 52200) < 3 / 2 ∧
    (129 / 128 : ℚ) * (1 + 1 / 7 ^ 2) * ordinaryMersenneCap * (51 / 64) /
      (1 - 7 / 27) < 3 / 2 := by
  norm_num [ordinaryMersenneCap]

def evenMersenneCap : ℚ := 2348810240 / 1771669341

def evenPrefactor : ℚ := (4 / 3) * (66 / 65) * (257 / 256)

theorem fermatOrderThresholds :
    evenPrefactor * (1 + 1 / 19 ^ 2) * evenMersenneCap / (1 - 4 * 19 / (3 * 18 ^ 2)) < 2 ∧
    evenPrefactor * (1 + 1 / 17 ^ 2) * evenMersenneCap / (1 - (34 / 16) * (19 / (3 * 288))) < 2 ∧
    evenPrefactor * (1 + 1 / 13 ^ 2) * evenMersenneCap / (1 - 1 / 27) < 2 ∧
    evenPrefactor * (1 + 1 / 11 ^ 2) * evenMersenneCap / (1 - 3547 / 52200) < 2 ∧
    evenPrefactor * (1 + 1 / 7 ^ 2) * evenMersenneCap /
      ((16 / 13) * (104 / 103) * (824 / 822)) / (1 - 7 / 27) < 2 := by
  norm_num [evenPrefactor, evenMersenneCap]

#print axioms oddExponentMersenneCap
#print axioms exclusionThresholds
#print axioms modElevenChainCap
#print axioms negativeFactorAtFour
#print axioms primePowerFactorAtTwo
#print axioms refinedEvenThreshold
#print axioms oddExponentPaidLeafThresholds
#print axioms fermatOrderThresholds

end SeedPacketArithmetic
