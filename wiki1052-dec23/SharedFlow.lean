import Mathlib.Tactic
namespace SharedFlow1052

theorem trade (x y z h c : ℝ) (hh : h^2 ≤ 2*x+y)
    (hy : c^2 ≤ y + (c^2-1)*z) :
    c*h ≤ x+y+(c^2-1)/2*z := by nlinarith [sq_nonneg (h-c)]

theorem count_rate (y z c : ℝ) (hc : 0 < c)
    (h : 1 ≤ (1/c^2)*y + (1-1/c^2)*z) :
    c^2 ≤ y+(c^2-1)*z := by
  field_simp at h
  linarith

theorem net_cut (fresh incoming outgoing sink local0 local1 : ℝ)
    (hi : fresh ≤ incoming) (bal : incoming + local0 = outgoing + sink + local0)
    (cap : sink ≤ local1) : fresh - local1 ≤ outgoing := by linarith

theorem off_path (fresh direct intoRest fromRest sink extras : ℝ)
    (split : fresh ≤ direct+intoRest)
    (bal : intoRest ≤ fromRest+sink)
    (cap : direct+fromRest ≤ extras) :
    fresh ≤ extras + sink := by linarith

theorem maximise (b f a : ℝ) (hf : 0 < f) (h : a/f*a ≤ b+((a/f)^2-1)/2*f) :
    a^2+f^2 ≤ 2*b*f := by
  field_simp at h
  nlinarith

end SharedFlow1052
#print axioms SharedFlow1052.trade
#print axioms SharedFlow1052.count_rate
#print axioms SharedFlow1052.net_cut
#print axioms SharedFlow1052.off_path
#print axioms SharedFlow1052.maximise
