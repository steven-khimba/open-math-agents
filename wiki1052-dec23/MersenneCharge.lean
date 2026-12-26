import Mathlib.Tactic
namespace MersenneCharge1052

theorem parity (B H : ℕ) (hb : B%2=1) (hh : H%2=0)
    (h : B ≤ H) : B+1 ≤ H := by omega

theorem loss : (4/3 : ℚ)+1/128 < 27/20 := by norm_num

theorem roundIndex (m l : ℕ) (hl : l%4=3) (hm : m%8=0)
    (h : 1120*m < 1512+2187*l) : m ≤ 2*(l-1) := by omega

theorem budget (B H : ℕ) (h : H-2 < B) : H-1 ≤ B := by omega

#check MersenneCharge1052.roundIndex
end MersenneCharge1052
