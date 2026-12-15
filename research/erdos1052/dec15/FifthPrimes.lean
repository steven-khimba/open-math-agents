import WitnessPrimes

set_option maxRecDepth 100000

namespace Erdos939

private theorem prime_12318477961 : Nat.Prime 12318477961 := by
  refine LucasCertificate.prime_of_factors (p := 12318477961) (a := 7)
    (qs := [2, 2, 2, 3, 5, 67, 709, 2161]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (7 : ZMod 12318477961) ^ ((12318477961 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12318477960)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (7 : ZMod 12318477961) ^ ((12318477961 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12090143739)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (7 : ZMod 12318477961) ^ ((12318477961 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12308170698)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_67 : (7 : ZMod 12318477961) ^ ((12318477961 - 1) / 67) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 10668442774)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_709 : (7 : ZMod 12318477961) ^ ((12318477961 - 1) / 709) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12173888119)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_2161 : (7 : ZMod 12318477961) ^ ((12318477961 - 1) / 2161) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 8631434234)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_5
    · exact hne_67
    · exact hne_709
    · exact hne_2161

private theorem prime_85124257 : Nat.Prime 85124257 := by
  refine LucasCertificate.prime_of_factors (p := 85124257) (a := 5)
    (qs := [2, 2, 2, 2, 2, 3, 7, 19, 59, 113]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (5 : ZMod 85124257) ^ ((85124257 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 85124256)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (5 : ZMod 85124257) ^ ((85124257 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 44988653)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (5 : ZMod 85124257) ^ ((85124257 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 79780929)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_19 : (5 : ZMod 85124257) ^ ((85124257 - 1) / 19) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 66318315)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_59 : (5 : ZMod 85124257) ^ ((85124257 - 1) / 59) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 28331603)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_113 : (5 : ZMod 85124257) ^ ((85124257 - 1) / 113) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 16096249)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_7
    · exact hne_19
    · exact hne_59
    · exact hne_113

private theorem prime_815490382061 : Nat.Prime 815490382061 := by
  refine LucasCertificate.prime_of_factors (p := 815490382061) (a := 2)
    (qs := [2, 2, 5, 479, 85124257]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_85124257
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 815490382061) ^ ((815490382061 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 815490382060)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (2 : ZMod 815490382061) ^ ((815490382061 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 381609796272)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_479 : (2 : ZMod 815490382061) ^ ((815490382061 - 1) / 479) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 474375474727)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_85124257 : (2 : ZMod 815490382061) ^ ((815490382061 - 1) / 85124257) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 736376557704)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_5
    · exact hne_479
    · exact hne_85124257

private theorem prime_2155423127411 : Nat.Prime 2155423127411 := by
  refine LucasCertificate.prime_of_factors (p := 2155423127411) (a := 2)
    (qs := [2, 5, 7, 7, 17, 4483, 57719]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 2155423127411) ^ ((2155423127411 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2155423127410)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (2 : ZMod 2155423127411) ^ ((2155423127411 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 889817609032)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (2 : ZMod 2155423127411) ^ ((2155423127411 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1063763831062)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17 : (2 : ZMod 2155423127411) ^ ((2155423127411 - 1) / 17) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 363864335850)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_4483 : (2 : ZMod 2155423127411) ^ ((2155423127411 - 1) / 4483) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 226694771990)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_57719 : (2 : ZMod 2155423127411) ^ ((2155423127411 - 1) / 57719) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 905475920151)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_5
    · exact hne_7
    · exact hne_7
    · exact hne_17
    · exact hne_4483
    · exact hne_57719

private theorem prime_1677324871 : Nat.Prime 1677324871 := by
  refine LucasCertificate.prime_of_factors (p := 1677324871) (a := 3)
    (qs := [2, 3, 3, 5, 13, 179, 8009]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (3 : ZMod 1677324871) ^ ((1677324871 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1677324870)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (3 : ZMod 1677324871) ^ ((1677324871 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 595475334)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (3 : ZMod 1677324871) ^ ((1677324871 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1562880437)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_13 : (3 : ZMod 1677324871) ^ ((1677324871 - 1) / 13) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1585495659)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_179 : (3 : ZMod 1677324871) ^ ((1677324871 - 1) / 179) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1369355272)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_8009 : (3 : ZMod 1677324871) ^ ((1677324871 - 1) / 8009) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 182761972)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_3
    · exact hne_3
    · exact hne_5
    · exact hne_13
    · exact hne_179
    · exact hne_8009

private theorem prime_10063949227 : Nat.Prime 10063949227 := by
  refine LucasCertificate.prime_of_factors (p := 10063949227) (a := 2)
    (qs := [2, 3, 1677324871]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl
    · norm_num
    · norm_num
    · exact prime_1677324871
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 10063949227) ^ ((10063949227 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 10063949226)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (2 : ZMod 10063949227) ^ ((10063949227 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 5107941003)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1677324871 : (2 : ZMod 10063949227) ^ ((10063949227 - 1) / 1677324871) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 64)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl
    · exact hne_2
    · exact hne_3
    · exact hne_1677324871

private theorem prime_6440927505281 : Nat.Prime 6440927505281 := by
  refine LucasCertificate.prime_of_factors (p := 6440927505281) (a := 3)
    (qs := [2, 2, 2, 2, 2, 2, 2, 5, 10063949227]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_10063949227
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (3 : ZMod 6440927505281) ^ ((6440927505281 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 6440927505280)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (3 : ZMod 6440927505281) ^ ((6440927505281 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 6440887330378)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_10063949227 : (3 : ZMod 6440927505281) ^ ((6440927505281 - 1) / 10063949227) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2270203735038)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_5
    · exact hne_10063949227

private theorem prime_1259231 : Nat.Prime 1259231 := by
  refine LucasCertificate.prime_of_factors (p := 1259231) (a := 14)
    (qs := [2, 5, 7, 17989]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (14 : ZMod 1259231) ^ ((1259231 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1259230)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (14 : ZMod 1259231) ^ ((1259231 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 501222)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (14 : ZMod 1259231) ^ ((1259231 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 797514)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17989 : (14 : ZMod 1259231) ^ ((1259231 - 1) / 17989) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 565198)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_5
    · exact hne_7
    · exact hne_17989

private theorem prime_9257375211911 : Nat.Prime 9257375211911 := by
  refine LucasCertificate.prime_of_factors (p := 9257375211911) (a := 7)
    (qs := [2, 5, 7, 105023, 1259231]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_1259231
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (7 : ZMod 9257375211911) ^ ((9257375211911 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9257375211910)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (7 : ZMod 9257375211911) ^ ((9257375211911 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9257367907384)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (7 : ZMod 9257375211911) ^ ((9257375211911 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3615782566460)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_105023 : (7 : ZMod 9257375211911) ^ ((9257375211911 - 1) / 105023) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2485057703747)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1259231 : (7 : ZMod 9257375211911) ^ ((9257375211911 - 1) / 1259231) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 5252053736035)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_5
    · exact hne_7
    · exact hne_105023
    · exact hne_1259231

private theorem prime_10889111 : Nat.Prime 10889111 := by
  refine LucasCertificate.prime_of_factors (p := 10889111) (a := 7)
    (qs := [2, 5, 61, 17851]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (7 : ZMod 10889111) ^ ((10889111 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 10889110)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (7 : ZMod 10889111) ^ ((10889111 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 517446)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_61 : (7 : ZMod 10889111) ^ ((10889111 - 1) / 61) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 4517004)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17851 : (7 : ZMod 10889111) ^ ((10889111 - 1) / 17851) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 10748742)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_5
    · exact hne_61
    · exact hne_17851

private theorem prime_27721186338983 : Nat.Prime 27721186338983 := by
  refine LucasCertificate.prime_of_factors (p := 27721186338983) (a := 5)
    (qs := [2, 4703, 10729, 274693]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (5 : ZMod 27721186338983) ^ ((27721186338983 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 27721186338982)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_4703 : (5 : ZMod 27721186338983) ^ ((27721186338983 - 1) / 4703) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 18860509183804)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_10729 : (5 : ZMod 27721186338983) ^ ((27721186338983 - 1) / 10729) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3960022109394)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_274693 : (5 : ZMod 27721186338983) ^ ((27721186338983 - 1) / 274693) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3529037840369)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_4703
    · exact hne_10729
    · exact hne_274693

private theorem prime_3018590750968695141131 : Nat.Prime 3018590750968695141131 := by
  refine LucasCertificate.prime_of_factors (p := 3018590750968695141131) (a := 2)
    (qs := [2, 5, 10889111, 27721186338983]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · exact prime_10889111
    · exact prime_27721186338983
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 3018590750968695141131) ^ ((3018590750968695141131 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3018590750968695141130)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (2 : ZMod 3018590750968695141131) ^ ((3018590750968695141131 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2117587293540497770964)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_10889111 : (2 : ZMod 3018590750968695141131) ^ ((3018590750968695141131 - 1) / 10889111) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 582960623952885599498)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_27721186338983 : (2 : ZMod 3018590750968695141131) ^ ((3018590750968695141131 - 1) / 27721186338983) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 347317566216171989139)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_5
    · exact hne_10889111
    · exact hne_27721186338983

private theorem prime_150929537548434757056551 : Nat.Prime 150929537548434757056551 := by
  refine LucasCertificate.prime_of_factors (p := 150929537548434757056551) (a := 23)
    (qs := [2, 5, 5, 3018590750968695141131]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · exact prime_3018590750968695141131
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (23 : ZMod 150929537548434757056551) ^ ((150929537548434757056551 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 150929537548434757056550)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (23 : ZMod 150929537548434757056551) ^ ((150929537548434757056551 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 150929537548434753291784)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3018590750968695141131 : (23 : ZMod 150929537548434757056551) ^ ((150929537548434757056551 - 1) / 3018590750968695141131) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 120212458432271665795529)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_5
    · exact hne_5
    · exact hne_3018590750968695141131

private theorem prime_73441391 : Nat.Prime 73441391 := by
  refine LucasCertificate.prime_of_factors (p := 73441391) (a := 7)
    (qs := [2, 5, 11, 667649]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (7 : ZMod 73441391) ^ ((73441391 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 73441390)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (7 : ZMod 73441391) ^ ((73441391 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 48688587)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_11 : (7 : ZMod 73441391) ^ ((73441391 - 1) / 11) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 38169089)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_667649 : (7 : ZMod 73441391) ^ ((73441391 - 1) / 667649) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 70807280)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_5
    · exact hne_11
    · exact hne_667649

private theorem prime_1909476167 : Nat.Prime 1909476167 := by
  refine LucasCertificate.prime_of_factors (p := 1909476167) (a := 5)
    (qs := [2, 13, 73441391]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl
    · norm_num
    · norm_num
    · exact prime_73441391
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (5 : ZMod 1909476167) ^ ((1909476167 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1909476166)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_13 : (5 : ZMod 1909476167) ^ ((1909476167 - 1) / 13) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 850475106)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_73441391 : (5 : ZMod 1909476167) ^ ((1909476167 - 1) / 73441391) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1816151781)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl
    · exact hne_2
    · exact hne_13
    · exact hne_73441391

private theorem prime_488279296878124997500001 : Nat.Prime 488279296878124997500001 := by
  refine LucasCertificate.prime_of_factors (p := 488279296878124997500001) (a := 7)
    (qs := [2, 2, 2, 2, 2, 5, 5, 5, 5, 5, 5, 5, 463, 220919, 1909476167]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_1909476167
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (7 : ZMod 488279296878124997500001) ^ ((488279296878124997500001 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 488279296878124997500000)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (7 : ZMod 488279296878124997500001) ^ ((488279296878124997500001 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1953118750007499996)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_463 : (7 : ZMod 488279296878124997500001) ^ ((488279296878124997500001 - 1) / 463) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 290244311125820604604753)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_220919 : (7 : ZMod 488279296878124997500001) ^ ((488279296878124997500001 - 1) / 220919) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 304338102504458180312249)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1909476167 : (7 : ZMod 488279296878124997500001) ^ ((488279296878124997500001 - 1) / 1909476167) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 331454741582965324907177)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_5
    · exact hne_5
    · exact hne_5
    · exact hne_5
    · exact hne_5
    · exact hne_5
    · exact hne_5
    · exact hne_463
    · exact hne_220919
    · exact hne_1909476167

private theorem prime_1333583 : Nat.Prime 1333583 := by
  refine LucasCertificate.prime_of_factors (p := 1333583) (a := 5)
    (qs := [2, 17, 61, 643]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (5 : ZMod 1333583) ^ ((1333583 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1333582)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17 : (5 : ZMod 1333583) ^ ((1333583 - 1) / 17) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1206684)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_61 : (5 : ZMod 1333583) ^ ((1333583 - 1) / 61) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1252689)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_643 : (5 : ZMod 1333583) ^ ((1333583 - 1) / 643) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 289971)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_17
    · exact hne_61
    · exact hne_643

private theorem prime_1465561 : Nat.Prime 1465561 := by
  refine LucasCertificate.prime_of_factors (p := 1465561) (a := 13)
    (qs := [2, 2, 2, 3, 3, 3, 5, 23, 59]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (13 : ZMod 1465561) ^ ((1465561 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1465560)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (13 : ZMod 1465561) ^ ((1465561 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12754)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (13 : ZMod 1465561) ^ ((1465561 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 438992)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_23 : (13 : ZMod 1465561) ^ ((1465561 - 1) / 23) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 66143)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_59 : (13 : ZMod 1465561) ^ ((1465561 - 1) / 59) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1138445)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_3
    · exact hne_3
    · exact hne_5
    · exact hne_23
    · exact hne_59

private theorem prime_3162859330309718607834341 : Nat.Prime 3162859330309718607834341 := by
  refine LucasCertificate.prime_of_factors (p := 3162859330309718607834341) (a := 2)
    (qs := [2, 2, 5, 17, 61, 643, 121349, 1333583, 1465561]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_1333583
    · exact prime_1465561
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 3162859330309718607834341) ^ ((3162859330309718607834341 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3162859330309718607834340)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (2 : ZMod 3162859330309718607834341) ^ ((3162859330309718607834341 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1778443617889)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17 : (2 : ZMod 3162859330309718607834341) ^ ((3162859330309718607834341 - 1) / 17) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3132772376434131751029559)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_61 : (2 : ZMod 3162859330309718607834341) ^ ((3162859330309718607834341 - 1) / 61) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2109611845189437299870800)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_643 : (2 : ZMod 3162859330309718607834341) ^ ((3162859330309718607834341 - 1) / 643) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 685003933477347775550735)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_121349 : (2 : ZMod 3162859330309718607834341) ^ ((3162859330309718607834341 - 1) / 121349) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 393283660971581645776921)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1333583 : (2 : ZMod 3162859330309718607834341) ^ ((3162859330309718607834341 - 1) / 1333583) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2122799536034769940092198)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1465561 : (2 : ZMod 3162859330309718607834341) ^ ((3162859330309718607834341 - 1) / 1465561) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1289902569022237368680040)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_5
    · exact hne_17
    · exact hne_61
    · exact hne_643
    · exact hne_121349
    · exact hne_1333583
    · exact hne_1465561

private theorem prime_9562673 : Nat.Prime 9562673 := by
  refine LucasCertificate.prime_of_factors (p := 9562673) (a := 3)
    (qs := [2, 2, 2, 2, 7, 85381]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (3 : ZMod 9562673) ^ ((9562673 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9562672)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (3 : ZMod 9562673) ^ ((9562673 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 6324826)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_85381 : (3 : ZMod 9562673) ^ ((9562673 - 1) / 85381) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 7894814)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_7
    · exact hne_85381

private theorem prime_8276893 : Nat.Prime 8276893 := by
  refine LucasCertificate.prime_of_factors (p := 8276893) (a := 2)
    (qs := [2, 2, 3, 13, 17, 3121]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 8276893) ^ ((8276893 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 8276892)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (2 : ZMod 8276893) ^ ((8276893 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 7756004)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_13 : (2 : ZMod 8276893) ^ ((8276893 - 1) / 13) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 372704)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17 : (2 : ZMod 8276893) ^ ((8276893 - 1) / 17) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 4094773)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3121 : (2 : ZMod 8276893) ^ ((8276893 - 1) / 3121) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 6932722)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_13
    · exact hne_17
    · exact hne_3121

private theorem prime_33107573 : Nat.Prime 33107573 := by
  refine LucasCertificate.prime_of_factors (p := 33107573) (a := 2)
    (qs := [2, 2, 8276893]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl
    · norm_num
    · norm_num
    · exact prime_8276893
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 33107573) ^ ((33107573 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 33107572)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_8276893 : (2 : ZMod 33107573) ^ ((33107573 - 1) / 8276893) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 16)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_8276893

private theorem prime_6753944893 : Nat.Prime 6753944893 := by
  refine LucasCertificate.prime_of_factors (p := 6753944893) (a := 2)
    (qs := [2, 2, 3, 17, 33107573]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_33107573
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 6753944893) ^ ((6753944893 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 6753944892)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (2 : ZMod 6753944893) ^ ((6753944893 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2341832318)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17 : (2 : ZMod 6753944893) ^ ((6753944893 - 1) / 17) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3840110936)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_33107573 : (2 : ZMod 6753944893) ^ ((6753944893 - 1) / 33107573) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 6147510277)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_17
    · exact hne_33107573

private theorem prime_45701921727694361080224001 : Nat.Prime 45701921727694361080224001 := by
  refine LucasCertificate.prime_of_factors (p := 45701921727694361080224001) (a := 17)
    (qs := [2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 5, 5, 5, 7, 13, 9562673, 6753944893]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_9562673
    · exact prime_6753944893
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (17 : ZMod 45701921727694361080224001) ^ ((45701921727694361080224001 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 45701921727694361080224000)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (17 : ZMod 45701921727694361080224001) ^ ((45701921727694361080224001 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 40261778027747356404662265)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (17 : ZMod 45701921727694361080224001) ^ ((45701921727694361080224001 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 45701862954616638700560002)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (17 : ZMod 45701921727694361080224001) ^ ((45701921727694361080224001 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 20228727843387008536435698)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_13 : (17 : ZMod 45701921727694361080224001) ^ ((45701921727694361080224001 - 1) / 13) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9552092849644445768653989)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_9562673 : (17 : ZMod 45701921727694361080224001) ^ ((45701921727694361080224001 - 1) / 9562673) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 8803882259529986673967794)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_6753944893 : (17 : ZMod 45701921727694361080224001) ^ ((45701921727694361080224001 - 1) / 6753944893) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 24157324119540048734889615)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_3
    · exact hne_3
    · exact hne_3
    · exact hne_3
    · exact hne_5
    · exact hne_5
    · exact hne_5
    · exact hne_7
    · exact hne_13
    · exact hne_9562673
    · exact hne_6753944893

private theorem prime_1163476941790231 : Nat.Prime 1163476941790231 := by
  refine LucasCertificate.prime_of_factors (p := 1163476941790231) (a := 12)
    (qs := [2, 3, 3, 5, 5791, 6269, 356093]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (12 : ZMod 1163476941790231) ^ ((1163476941790231 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1163476941790230)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (12 : ZMod 1163476941790231) ^ ((1163476941790231 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 769503941402420)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (12 : ZMod 1163476941790231) ^ ((1163476941790231 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 410287314025871)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5791 : (12 : ZMod 1163476941790231) ^ ((1163476941790231 - 1) / 5791) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1030464447117757)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_6269 : (12 : ZMod 1163476941790231) ^ ((1163476941790231 - 1) / 6269) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 569388573624666)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_356093 : (12 : ZMod 1163476941790231) ^ ((1163476941790231 - 1) / 356093) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 705753876893247)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_3
    · exact hne_3
    · exact hne_5
    · exact hne_5791
    · exact hne_6269
    · exact hne_356093

private theorem prime_11606845971299344457 : Nat.Prime 11606845971299344457 := by
  refine LucasCertificate.prime_of_factors (p := 11606845971299344457) (a := 3)
    (qs := [2, 2, 2, 29, 43, 1163476941790231]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_1163476941790231
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (3 : ZMod 11606845971299344457) ^ ((11606845971299344457 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 11606845971299344456)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_29 : (3 : ZMod 11606845971299344457) ^ ((11606845971299344457 - 1) / 29) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 667927526590553913)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_43 : (3 : ZMod 11606845971299344457) ^ ((11606845971299344457 - 1) / 43) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 8385747852508249260)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1163476941790231 : (3 : ZMod 11606845971299344457) ^ ((11606845971299344457 - 1) / 1163476941790231) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 7914460688826580161)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_29
    · exact hne_43
    · exact hne_1163476941790231

private theorem prime_1516281215783438201960217601 : Nat.Prime 1516281215783438201960217601 := by
  refine LucasCertificate.prime_of_factors (p := 1516281215783438201960217601) (a := 38)
    (qs := [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 5, 5, 7, 11606845971299344457]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_11606845971299344457
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (38 : ZMod 1516281215783438201960217601) ^ ((1516281215783438201960217601 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1516281215783438201960217600)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (38 : ZMod 1516281215783438201960217601) ^ ((1516281215783438201960217601 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 960443374261079285486376010)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (38 : ZMod 1516281215783438201960217601) ^ ((1516281215783438201960217601 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 812479305062210227196)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (38 : ZMod 1516281215783438201960217601) ^ ((1516281215783438201960217601 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1341171272924303772169434523)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_11606845971299344457 : (38 : ZMod 1516281215783438201960217601) ^ ((1516281215783438201960217601 - 1) / 11606845971299344457) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 896430435256541915585723089)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_3
    · exact hne_3
    · exact hne_3
    · exact hne_3
    · exact hne_3
    · exact hne_5
    · exact hne_5
    · exact hne_7
    · exact hne_11606845971299344457

private theorem prime_1395659 : Nat.Prime 1395659 := by
  refine LucasCertificate.prime_of_factors (p := 1395659) (a := 2)
    (qs := [2, 11, 63439]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 1395659) ^ ((1395659 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1395658)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_11 : (2 : ZMod 1395659) ^ ((1395659 - 1) / 11) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1316552)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_63439 : (2 : ZMod 1395659) ^ ((1395659 - 1) / 63439) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 7327)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl
    · exact hne_2
    · exact hne_11
    · exact hne_63439

private theorem prime_32892891313 : Nat.Prime 32892891313 := by
  refine LucasCertificate.prime_of_factors (p := 32892891313) (a := 5)
    (qs := [2, 2, 2, 2, 3, 491, 1395659]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_1395659
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (5 : ZMod 32892891313) ^ ((32892891313 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 32892891312)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (5 : ZMod 32892891313) ^ ((32892891313 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 15635976547)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_491 : (5 : ZMod 32892891313) ^ ((32892891313 - 1) / 491) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 14245760886)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1395659 : (5 : ZMod 32892891313) ^ ((32892891313 - 1) / 1395659) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 25021626039)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_491
    · exact hne_1395659

private theorem prime_15443702344465804616358740401 : Nat.Prime 15443702344465804616358740401 := by
  refine LucasCertificate.prime_of_factors (p := 15443702344465804616358740401) (a := 11)
    (qs := [2, 2, 2, 2, 3, 3, 3, 3, 3, 5, 5, 7, 7, 7, 1151, 2089, 5857, 32892891313]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_32892891313
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (11 : ZMod 15443702344465804616358740401) ^ ((15443702344465804616358740401 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 15443702344465804616358740400)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (11 : ZMod 15443702344465804616358740401) ^ ((15443702344465804616358740401 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12306414066456932221967767845)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (11 : ZMod 15443702344465804616358740401) ^ ((15443702344465804616358740401 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 15443697712225406602612851002)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (11 : ZMod 15443702344465804616358740401) ^ ((15443702344465804616358740401 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 7069621973772683193247129364)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1151 : (11 : ZMod 15443702344465804616358740401) ^ ((15443702344465804616358740401 - 1) / 1151) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9293785314744751555668848790)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_2089 : (11 : ZMod 15443702344465804616358740401) ^ ((15443702344465804616358740401 - 1) / 2089) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 7100344706216740639165829244)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5857 : (11 : ZMod 15443702344465804616358740401) ^ ((15443702344465804616358740401 - 1) / 5857) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 6852141067608242741823413316)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_32892891313 : (11 : ZMod 15443702344465804616358740401) ^ ((15443702344465804616358740401 - 1) / 32892891313) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1203225671093224771424329224)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_3
    · exact hne_3
    · exact hne_3
    · exact hne_3
    · exact hne_5
    · exact hne_5
    · exact hne_7
    · exact hne_7
    · exact hne_7
    · exact hne_1151
    · exact hne_2089
    · exact hne_5857
    · exact hne_32892891313

private theorem prime_14002631 : Nat.Prime 14002631 := by
  refine LucasCertificate.prime_of_factors (p := 14002631) (a := 11)
    (qs := [2, 5, 23, 23, 2647]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (11 : ZMod 14002631) ^ ((14002631 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 14002630)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (11 : ZMod 14002631) ^ ((14002631 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12161331)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_23 : (11 : ZMod 14002631) ^ ((14002631 - 1) / 23) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12895394)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_2647 : (11 : ZMod 14002631) ^ ((14002631 - 1) / 2647) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 7074264)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_5
    · exact hne_23
    · exact hne_23
    · exact hne_2647

private theorem prime_75875207 : Nat.Prime 75875207 := by
  refine LucasCertificate.prime_of_factors (p := 75875207) (a := 7)
    (qs := [2, 11, 23, 113, 1327]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (7 : ZMod 75875207) ^ ((75875207 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 75875206)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_11 : (7 : ZMod 75875207) ^ ((75875207 - 1) / 11) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 13852042)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_23 : (7 : ZMod 75875207) ^ ((75875207 - 1) / 23) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 71432130)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_113 : (7 : ZMod 75875207) ^ ((75875207 - 1) / 113) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 6387787)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1327 : (7 : ZMod 75875207) ^ ((75875207 - 1) / 1327) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 4296155)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_11
    · exact hne_23
    · exact hne_113
    · exact hne_1327

private theorem prime_188170513361 : Nat.Prime 188170513361 := by
  refine LucasCertificate.prime_of_factors (p := 188170513361) (a := 3)
    (qs := [2, 2, 2, 2, 5, 31, 75875207]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_75875207
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (3 : ZMod 188170513361) ^ ((188170513361 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 188170513360)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (3 : ZMod 188170513361) ^ ((188170513361 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 155168332676)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_31 : (3 : ZMod 188170513361) ^ ((188170513361 - 1) / 31) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 164544115984)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_75875207 : (3 : ZMod 188170513361) ^ ((188170513361 - 1) / 75875207) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9095747951)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_5
    · exact hne_31
    · exact hne_75875207

private theorem prime_38444883251934144754095623861 : Nat.Prime 38444883251934144754095623861 := by
  refine LucasCertificate.prime_of_factors (p := 38444883251934144754095623861) (a := 10)
    (qs := [2, 2, 5, 23, 23, 521, 2647, 14002631, 188170513361]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_14002631
    · exact prime_188170513361
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (10 : ZMod 38444883251934144754095623861) ^ ((38444883251934144754095623861 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 38444883251934144754095623860)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (10 : ZMod 38444883251934144754095623861) ^ ((38444883251934144754095623861 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 38444883251934144754081621230)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_23 : (10 : ZMod 38444883251934144754095623861) ^ ((38444883251934144754095623861 - 1) / 23) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 27297113769942361893165129754)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_521 : (10 : ZMod 38444883251934144754095623861) ^ ((38444883251934144754095623861 - 1) / 521) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 23160269713145716972909968640)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_2647 : (10 : ZMod 38444883251934144754095623861) ^ ((38444883251934144754095623861 - 1) / 2647) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 21889957573208691399946802662)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_14002631 : (10 : ZMod 38444883251934144754095623861) ^ ((38444883251934144754095623861 - 1) / 14002631) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 29495138267493673457281244925)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_188170513361 : (10 : ZMod 38444883251934144754095623861) ^ ((38444883251934144754095623861 - 1) / 188170513361) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 29444528217905621931483849702)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_5
    · exact hne_23
    · exact hne_23
    · exact hne_521
    · exact hne_2647
    · exact hne_14002631
    · exact hne_188170513361

private theorem prime_14993287 : Nat.Prime 14993287 := by
  refine LucasCertificate.prime_of_factors (p := 14993287) (a := 7)
    (qs := [2, 3, 7, 11, 17, 23, 83]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (7 : ZMod 14993287) ^ ((14993287 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 14993286)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (7 : ZMod 14993287) ^ ((14993287 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 4333417)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (7 : ZMod 14993287) ^ ((14993287 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9893219)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_11 : (7 : ZMod 14993287) ^ ((14993287 - 1) / 11) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2358126)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17 : (7 : ZMod 14993287) ^ ((14993287 - 1) / 17) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9389818)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_23 : (7 : ZMod 14993287) ^ ((14993287 - 1) / 23) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1091271)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_83 : (7 : ZMod 14993287) ^ ((14993287 - 1) / 83) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 412440)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_3
    · exact hne_7
    · exact hne_11
    · exact hne_17
    · exact hne_23
    · exact hne_83

private theorem prime_3070600397 : Nat.Prime 3070600397 := by
  refine LucasCertificate.prime_of_factors (p := 3070600397) (a := 2)
    (qs := [2, 2, 1451, 529049]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 3070600397) ^ ((3070600397 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3070600396)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1451 : (2 : ZMod 3070600397) ^ ((3070600397 - 1) / 1451) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2983225108)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_529049 : (2 : ZMod 3070600397) ^ ((3070600397 - 1) / 529049) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2834063719)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_1451
    · exact hne_529049

private theorem prime_50534431948278626456085548341 : Nat.Prime 50534431948278626456085548341 := by
  refine LucasCertificate.prime_of_factors (p := 50534431948278626456085548341) (a := 6)
    (qs := [2, 2, 3, 5, 7, 11, 17, 23, 83, 7321, 14993287, 3070600397]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_14993287
    · exact prime_3070600397
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (6 : ZMod 50534431948278626456085548341) ^ ((50534431948278626456085548341 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 50534431948278626456085548340)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (6 : ZMod 50534431948278626456085548341) ^ ((50534431948278626456085548341 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 14197039922487772605962773215)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (6 : ZMod 50534431948278626456085548341) ^ ((50534431948278626456085548341 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3370470527795447819820)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (6 : ZMod 50534431948278626456085548341) ^ ((50534431948278626456085548341 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 48386869263505687592828211170)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_11 : (6 : ZMod 50534431948278626456085548341) ^ ((50534431948278626456085548341 - 1) / 11) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 40897631636788912593766487181)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17 : (6 : ZMod 50534431948278626456085548341) ^ ((50534431948278626456085548341 - 1) / 17) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 7368225428591868881970922881)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_23 : (6 : ZMod 50534431948278626456085548341) ^ ((50534431948278626456085548341 - 1) / 23) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 21169028003874666999733143592)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_83 : (6 : ZMod 50534431948278626456085548341) ^ ((50534431948278626456085548341 - 1) / 83) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 10518904254888623248762150381)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7321 : (6 : ZMod 50534431948278626456085548341) ^ ((50534431948278626456085548341 - 1) / 7321) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 34623600245299037415210501779)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_14993287 : (6 : ZMod 50534431948278626456085548341) ^ ((50534431948278626456085548341 - 1) / 14993287) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 48017946279401895914872307516)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3070600397 : (6 : ZMod 50534431948278626456085548341) ^ ((50534431948278626456085548341 - 1) / 3070600397) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 33959704962379263363404016838)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_5
    · exact hne_7
    · exact hne_11
    · exact hne_17
    · exact hne_23
    · exact hne_83
    · exact hne_7321
    · exact hne_14993287
    · exact hne_3070600397

private theorem prime_13966193 : Nat.Prime 13966193 := by
  refine LucasCertificate.prime_of_factors (p := 13966193) (a := 3)
    (qs := [2, 2, 2, 2, 523, 1669]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (3 : ZMod 13966193) ^ ((13966193 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 13966192)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_523 : (3 : ZMod 13966193) ^ ((13966193 - 1) / 523) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 317044)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1669 : (3 : ZMod 13966193) ^ ((13966193 - 1) / 1669) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12197853)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_523
    · exact hne_1669

private theorem prime_24004511 : Nat.Prime 24004511 := by
  refine LucasCertificate.prime_of_factors (p := 24004511) (a := 13)
    (qs := [2, 5, 17, 337, 419]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (13 : ZMod 24004511) ^ ((24004511 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 24004510)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (13 : ZMod 24004511) ^ ((24004511 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1612960)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17 : (13 : ZMod 24004511) ^ ((24004511 - 1) / 17) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12657053)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_337 : (13 : ZMod 24004511) ^ ((24004511 - 1) / 337) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 10694526)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_419 : (13 : ZMod 24004511) ^ ((24004511 - 1) / 419) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 21301392)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_5
    · exact hne_17
    · exact hne_337
    · exact hne_419

private theorem prime_20628977 : Nat.Prime 20628977 := by
  refine LucasCertificate.prime_of_factors (p := 20628977) (a := 3)
    (qs := [2, 2, 2, 2, 23, 29, 1933]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (3 : ZMod 20628977) ^ ((20628977 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 20628976)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_23 : (3 : ZMod 20628977) ^ ((20628977 - 1) / 23) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 8420798)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_29 : (3 : ZMod 20628977) ^ ((20628977 - 1) / 29) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1802615)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1933 : (3 : ZMod 20628977) ^ ((20628977 - 1) / 1933) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12273575)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_23
    · exact hne_29
    · exact hne_1933

private theorem prime_332025496759579002018518932421 : Nat.Prime 332025496759579002018518932421 := by
  refine LucasCertificate.prime_of_factors (p := 332025496759579002018518932421) (a := 10)
    (qs := [2, 2, 5, 17, 337, 419, 13966193, 20628977, 24004511]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_13966193
    · exact prime_20628977
    · exact prime_24004511
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (10 : ZMod 332025496759579002018518932421) ^ ((332025496759579002018518932421 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 332025496759579002018518932420)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (10 : ZMod 332025496759579002018518932421) ^ ((332025496759579002018518932421 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 576216548349121)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17 : (10 : ZMod 332025496759579002018518932421) ^ ((332025496759579002018518932421 - 1) / 17) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 310128591935844707430297324289)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_337 : (10 : ZMod 332025496759579002018518932421) ^ ((332025496759579002018518932421 - 1) / 337) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 26506739386344732719605072261)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_419 : (10 : ZMod 332025496759579002018518932421) ^ ((332025496759579002018518932421 - 1) / 419) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 142356307159180253552784086174)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_13966193 : (10 : ZMod 332025496759579002018518932421) ^ ((332025496759579002018518932421 - 1) / 13966193) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 219264314745829156914205180406)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_20628977 : (10 : ZMod 332025496759579002018518932421) ^ ((332025496759579002018518932421 - 1) / 20628977) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 292155230865252116708371937939)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_24004511 : (10 : ZMod 332025496759579002018518932421) ^ ((332025496759579002018518932421 - 1) / 24004511) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 67182263254843715797038397872)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_5
    · exact hne_17
    · exact hne_337
    · exact hne_419
    · exact hne_13966193
    · exact hne_20628977
    · exact hne_24004511

private theorem prime_3596183 : Nat.Prime 3596183 := by
  refine LucasCertificate.prime_of_factors (p := 3596183) (a := 5)
    (qs := [2, 421, 4271]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (5 : ZMod 3596183) ^ ((3596183 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3596182)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_421 : (5 : ZMod 3596183) ^ ((3596183 - 1) / 421) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1574915)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_4271 : (5 : ZMod 3596183) ^ ((3596183 - 1) / 4271) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1311550)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl
    · exact hne_2
    · exact hne_421
    · exact hne_4271

private theorem prime_547065742693 : Nat.Prime 547065742693 := by
  refine LucasCertificate.prime_of_factors (p := 547065742693) (a := 6)
    (qs := [2, 2, 3, 7, 1811, 3596183]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_3596183
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (6 : ZMod 547065742693) ^ ((547065742693 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 547065742692)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (6 : ZMod 547065742693) ^ ((547065742693 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 394230832430)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (6 : ZMod 547065742693) ^ ((547065742693 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 532546010479)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1811 : (6 : ZMod 547065742693) ^ ((547065742693 - 1) / 1811) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 320000412782)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3596183 : (6 : ZMod 547065742693) ^ ((547065742693 - 1) / 3596183) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 497617381185)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_7
    · exact hne_1811
    · exact hne_3596183

private theorem prime_1628067650254369 : Nat.Prime 1628067650254369 := by
  refine LucasCertificate.prime_of_factors (p := 1628067650254369) (a := 19)
    (qs := [2, 2, 2, 2, 2, 3, 31, 547065742693]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_547065742693
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (19 : ZMod 1628067650254369) ^ ((1628067650254369 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1628067650254368)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (19 : ZMod 1628067650254369) ^ ((1628067650254369 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 429115754424782)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_31 : (19 : ZMod 1628067650254369) ^ ((1628067650254369 - 1) / 31) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1447013762029823)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_547065742693 : (19 : ZMod 1628067650254369) ^ ((1628067650254369 - 1) / 547065742693) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 309847758906859)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_31
    · exact hne_547065742693

private theorem prime_22551993091323519389 : Nat.Prime 22551993091323519389 := by
  refine LucasCertificate.prime_of_factors (p := 22551993091323519389) (a := 2)
    (qs := [2, 2, 3463, 1628067650254369]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · exact prime_1628067650254369
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 22551993091323519389) ^ ((22551993091323519389 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 22551993091323519388)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3463 : (2 : ZMod 22551993091323519389) ^ ((22551993091323519389 - 1) / 3463) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 16401398380100507070)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1628067650254369 : (2 : ZMod 22551993091323519389) ^ ((22551993091323519389 - 1) / 1628067650254369) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 4001152770208306523)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_3463
    · exact hne_1628067650254369

private theorem prime_1063453667496939003840703960001 : Nat.Prime 1063453667496939003840703960001 := by
  refine LucasCertificate.prime_of_factors (p := 1063453667496939003840703960001) (a := 17)
    (qs := [2, 2, 2, 2, 2, 2, 5, 5, 5, 5, 7, 7, 7, 7, 491, 22551993091323519389]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_22551993091323519389
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (17 : ZMod 1063453667496939003840703960001) ^ ((1063453667496939003840703960001 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1063453667496939003840703960000)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (17 : ZMod 1063453667496939003840703960001) ^ ((1063453667496939003840703960001 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1063453556766648313601759900002)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (17 : ZMod 1063453667496939003840703960001) ^ ((1063453667496939003840703960001 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 865533429767946885060536538847)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_491 : (17 : ZMod 1063453667496939003840703960001) ^ ((1063453667496939003840703960001 - 1) / 491) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 733566010851208344970253133832)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_22551993091323519389 : (17 : ZMod 1063453667496939003840703960001) ^ ((1063453667496939003840703960001 - 1) / 22551993091323519389) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 250751017492202148294509892516)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_5
    · exact hne_5
    · exact hne_5
    · exact hne_5
    · exact hne_7
    · exact hne_7
    · exact hne_7
    · exact hne_7
    · exact hne_491
    · exact hne_22551993091323519389

private theorem prime_4898323 : Nat.Prime 4898323 := by
  refine LucasCertificate.prime_of_factors (p := 4898323) (a := 2)
    (qs := [2, 3, 3, 11, 11, 13, 173]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 4898323) ^ ((4898323 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 4898322)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (2 : ZMod 4898323) ^ ((4898323 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1030410)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_11 : (2 : ZMod 4898323) ^ ((4898323 - 1) / 11) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3191975)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_13 : (2 : ZMod 4898323) ^ ((4898323 - 1) / 13) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1557315)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_173 : (2 : ZMod 4898323) ^ ((4898323 - 1) / 173) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2904976)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_3
    · exact hne_3
    · exact hne_11
    · exact hne_11
    · exact hne_13
    · exact hne_173

private theorem prime_6070393884186337 : Nat.Prime 6070393884186337 := by
  refine LucasCertificate.prime_of_factors (p := 6070393884186337) (a := 7)
    (qs := [2, 2, 2, 2, 2, 3, 613, 21059, 4898323]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_4898323
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (7 : ZMod 6070393884186337) ^ ((6070393884186337 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 6070393884186336)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (7 : ZMod 6070393884186337) ^ ((6070393884186337 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 604465848651837)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_613 : (7 : ZMod 6070393884186337) ^ ((6070393884186337 - 1) / 613) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 4325725317151160)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_21059 : (7 : ZMod 6070393884186337) ^ ((6070393884186337 - 1) / 21059) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1420032916643853)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_4898323 : (7 : ZMod 6070393884186337) ^ ((6070393884186337 - 1) / 4898323) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 5043345880551071)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_613
    · exact hne_21059
    · exact hne_4898323

private theorem prime_20202270846572129537 : Nat.Prime 20202270846572129537 := by
  refine LucasCertificate.prime_of_factors (p := 20202270846572129537) (a := 3)
    (qs := [2, 2, 2, 2, 2, 2, 2, 2, 13, 6070393884186337]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_6070393884186337
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (3 : ZMod 20202270846572129537) ^ ((20202270846572129537 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 20202270846572129536)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_13 : (3 : ZMod 20202270846572129537) ^ ((20202270846572129537 - 1) / 13) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9089652128704759)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_6070393884186337 : (3 : ZMod 20202270846572129537) ^ ((20202270846572129537 - 1) / 6070393884186337) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 13229879549486648317)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_13
    · exact hne_6070393884186337

private theorem prime_15694333640948256254427461041601 : Nat.Prime 15694333640948256254427461041601 := by
  refine LucasCertificate.prime_of_factors (p := 15694333640948256254427461041601) (a := 13)
    (qs := [2, 2, 2, 2, 2, 2, 5, 5, 7, 7, 7, 7, 7, 7, 4127, 20202270846572129537]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_20202270846572129537
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (13 : ZMod 15694333640948256254427461041601) ^ ((15694333640948256254427461041601 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 15694333640948256254427461041600)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (13 : ZMod 15694333640948256254427461041601) ^ ((15694333640948256254427461041601 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 833747726696455218155196)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (13 : ZMod 15694333640948256254427461041601) ^ ((15694333640948256254427461041601 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2555082760368039819323205505163)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_4127 : (13 : ZMod 15694333640948256254427461041601) ^ ((15694333640948256254427461041601 - 1) / 4127) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 5799732452687939841657455834729)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_20202270846572129537 : (13 : ZMod 15694333640948256254427461041601) ^ ((15694333640948256254427461041601 - 1) / 20202270846572129537) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3659426929821564470774477978515)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_5
    · exact hne_5
    · exact hne_7
    · exact hne_7
    · exact hne_7
    · exact hne_7
    · exact hne_7
    · exact hne_7
    · exact hne_4127
    · exact hne_20202270846572129537

theorem fifthPrimes : ∀ p ∈ ([12318477961, 815490382061, 2155423127411, 6440927505281, 9257375211911, 150929537548434757056551, 488279296878124997500001, 3162859330309718607834341, 45701921727694361080224001, 1516281215783438201960217601, 15443702344465804616358740401, 38444883251934144754095623861, 50534431948278626456085548341, 332025496759579002018518932421, 1063453667496939003840703960001, 15694333640948256254427461041601] : List ℕ), Nat.Prime p := by
  intro p hp
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact prime_12318477961
  · exact prime_815490382061
  · exact prime_2155423127411
  · exact prime_6440927505281
  · exact prime_9257375211911
  · exact prime_150929537548434757056551
  · exact prime_488279296878124997500001
  · exact prime_3162859330309718607834341
  · exact prime_45701921727694361080224001
  · exact prime_1516281215783438201960217601
  · exact prime_15443702344465804616358740401
  · exact prime_38444883251934144754095623861
  · exact prime_50534431948278626456085548341
  · exact prime_332025496759579002018518932421
  · exact prime_1063453667496939003840703960001
  · exact prime_15694333640948256254427461041601

end Erdos939
