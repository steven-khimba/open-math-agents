import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic
namespace ReuseGap1052

theorem eliminate (I I' D D' D'' M N K K' : ℤ)
    (h : D*(M-1)=I+K*D') (h' : D'*(N-1)=I'+K'*D'')
    (hi : K*I'=I*M) :
    D*M*N = I*(M+N)+(D*(M+N-1)-I+K*K'*D'') := by
  linear_combination (N-1)*h + K*h' + hi

theorem regroup (D M N I R : ℤ) (h : D*M*N=I*(M+N)+R) :
    N*(D*M-I)=I*M+R ∧ M*(D*N-I)=I*N+R := by
  constructor <;> linear_combination h

theorem bound (g d w w' k k' f f'' e c H H' : ℝ)
    (hg : g ≤ 3*d+2*(w'-w)+2*k+2*k'+f''+e)
    (hk : k' ≤ H) (hd : d ≤ f) (hf : k ≤ f)
    (hw : w'-w ≤ 2*f+k'+2*c+e)
    (hnext : f'' ≤ 3*f+H'+2*e) (hc : 4*c ≤ e) :
    g ≤ 12*f+4*H+H'+6*e := by linarith

theorem alternate (b b' b'' b''' : ℝ) :
    2*b''-b'''=3*(2*b-b')-2*(3*b-b'')+(3*b'-b''') := by linarith

#print axioms eliminate
#print axioms regroup
#print axioms bound
#print axioms alternate
end ReuseGap1052
