import Mathlib.Tactic
import Mathlib.NumberTheory.Multiplicity
namespace OrderPowers1052

theorem strip {q r d j : ℕ} [Fact r.Prime] (hr : Odd r) (hj : Odd j)
    (hd : r ∣ q^d+1) (hn : ¬r ∣ q^d) :
    padicValNat r (q^(d*j)+1) =
      padicValNat r (q^d+1) + padicValNat r j := by
  have h := padicValNat.pow_add_pow hr hd hn hj
  simpa [pow_mul] using h

theorem third (r f : ℕ) (h : r % 4 = 1) : (r^f+1)%4 = 2 := by
  rw [Nat.add_mod, Nat.pow_mod, h, one_pow]
  decide

-- Payments entering R from Q are internal. Other incoming payments to
-- Q and R must fit within their joint height after these are removed.
theorem outside (q r internal incoming paid lost exitWeight err : ℝ)
    (hcap : internal + incoming + paid ≤ q+r)
    (hkeep : q ≤ internal + err)
    (hout : r ≤ paid + lost + exitWeight) :
    incoming ≤ exitWeight + lost + err := by linarith

#print axioms strip
#print axioms third
#print axioms outside
end OrderPowers1052
