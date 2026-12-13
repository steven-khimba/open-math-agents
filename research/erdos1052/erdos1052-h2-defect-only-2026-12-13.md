# The maximum prefix defect alone controls the binary exponent

Order the odd full powers of an even unitary perfect n arbitrarily.
For each nonempty prefix reduce half its abundance to A/O and put
d=O−A. Let M be the maximum d. With binary logarithms,

    a = v₂(n) ≤ 2^(M + O(log(2M))).                            (1)

No bound on the odd transfers or on the prime support is assumed.
Thus H2 is equivalent to the existence of an absolute bound on the
*minimum over orderings* of M on the H2 class. This note proves
one direction via the constant form of abc. Conversely bounded a
bounds the number of rows by a+2 and hence gives finiteness by the
compactness argument in the [bounded-state proof](erdos1052-h2-defect-cycles-2026-12-13.md).
The required absolute defect bound remains open.

## Growth before the final closed segment

Use the [adjacent cut notation](erdos1052-h2-cut-defects-2026-12-13.md).
A prefix has A=2^s F with F odd. A transition adding X=p^e gives

    P=2^S G+f=R X/B,    O=R D=2^s F+d,    S=s+t,
    GB=FW,    X+1=2^t W D,    R=2^t Wd−Bf.

Here B is the power of p paid by the prefix to X. All quantities
are positive integers. Combining the equations gives

    d(X+1)=O+B D f,     P < O(R/B+f)/d ≤ (1+M)O².

At the first row O=2d+1≤2M+1. As s starts at least at zero and
increases by at least one per transition, every prefix satisfies

    log O ≤ 2^s log((M+1)(2M+1)).                              (2)

The final prefix has F=1, s=a, d=1. Consider the last transition
from F>1 to G=1 if it exists. Since B and W are coprime (X+1 is
prime to p), W=1 and B=F>1.

### A simple row closes the cut

If e=1 then B=p and R=P. Substituting p=2^t D−1 in the two
expressions for R gives

    d=2^s+D f.

In particular 2^s<M. Since P=R divides O, (2) gives
S≤log P≤O(M log(2M)). This case cannot occur in increasing
order of full powers because a smaller odd row cannot supply p.

### A repeated row closes the cut

For e≥2 we claim R p ≤ 2M P^(2/3). If e=2 then t=1, so R and B
are at most 2M by R+Bf=2d. Then (R p)²=R B P≤(2M)²P.
If e≥3, then 2^t ≤ p+1 ≤ 2p (for even e use t=1, and for
odd e the quotient by p+1 is odd). Thus both R and B are at most
2Mp. It follows that

    R p² ≤ 2M P,    (R p)³ = (R p²)² R/p ≤ (2M)³ P².

The identity 2^S+f=P is primitive since P is odd. The radical
of the triple divides 2fRp since P divides R p^e. Applying the
[constant form of abc](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean)
with exponent 5/4 gives

    P ≤ K (4M² P^(2/3))^(5/4),    P ≤ K^6 4^(15/2) M^15.

Hence S=O(log(2M)) regardless of the incoming transfer B.

## Finishing the ordering

Write L=log(2M). By the preceding cases the final segment with F=1
throughout starts at s=O(ML). If there was no transition from F>1
it starts at the first row with s=O(L). In this segment the two cut
parameters of the [bounded-state proof](erdos1052-h2-defect-cycles-2026-12-13.md)
are bounded by M. We spell out the change needed for the larger
initial s.

Ignore transitions starting below C L for the absolute threshold C
of that proof. Crossing it from below costs O(L) by the adjacent
bound t=O(L+√(sL)). If any transitions remain, their initial s is
O(ML). At every such transition X is a simple prime, B=W=1, and
the next shared product divides the current R, exactly as proved
there using only the two adjacent states. The first log R is
O(L+√(sL))=O(√M L). Thus there are polynomially many constant-R
blocks and every step costs at most log(R+M)=O(√M L).

If R>4M², a block has at most one step. Indeed two consecutive
steps with defects d,f,g would give

    R+f=2^t d,     R+g=2^u f,

where both powers of two exceed 4M. Hence f≡g modulo a power of
two above M, so f=g. Equal adjacent states with odd transfers one
force f=g=1 and u≤2 by the adjacent cut lemma. This implies R≤3,
a contradiction. Large blocks therefore contribute at most a
polynomial in M in total.

For R≤4M², the backward map and periodic prime obstruction in the
bounded-state proof apply unchanged. Each such block costs at most
2^(M+O(L)) since its cycle cost is at most M+floor(log(R+M)).
This proves (1).

## Exact checks

Run python3 experiments/h2_defect_only.py. For each nonempty subset
J the program minimises the maximum defect by taking the larger of
d(J) and the best value among its one-row deletions. The five example
numbers in increasing order have exact minima 1, 1, 2, 3 and 2389.
For the largest, an attaining order of bases is

    79, 157, 313, 5, 3, 7, 11, 13, 19, 37, 109.

Across all subset transitions the script checks the growth estimate
and every possible closing step, including 173 simple steps, one
square and 36 higher powers. It does not check the abc theorem or
give a universal cut bound.
