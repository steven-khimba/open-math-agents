# A local obstruction to an odd multiplier near a high-phase root

Consider a unary prime path ending at \(z\equiv1\pmod{2^t}\). Its
last step with an odd multiplier greater than one is
\(u\mapsto M2^g u-1\), with \(M>1\) odd. Let \(S\) be the total
dyadic cost from \(u\) to \(z\), including the charged step. Suppose
the segment before \(u\) is pure for the reverse precision being
tested. This is automatic on a path with exactly one charged step
and with enough total dyadic cost before that step.

## The forced pure prefix above the charge

The successive steps from \(u\) to \(z\) give
\[
 z=M2^S u-W,\qquad 0<W<2^S.
\]
Here \(W\) is an ordinary reverse marker sum, since the charged step
is the first step of this segment and there are no later multipliers.
If \(t\ge S\), then \(W\equiv-1\pmod{2^S}\), so \(W=2^S-1\).
The markers must occupy every position and every step from \(u\)
to \(z\), including the charged step, costs one. Also
\[
 u\equiv M^{-1}\pmod{2^{t-S}}.
\]
If the pure segment before \(u\) has cost at least \(N\) and
\(t-S\ge N\), its reverse markers through precision \(N\) must
therefore be the low bits of \(-M^{-1}\) modulo \(2^N\).

## Testing the forced word

For any auxiliary odd prime \(p\), begin with all nonzero residues
of \(u\) modulo \(p\). At a marker gap \(j\), replace a possible
residue \(r\) by \((r+1)2^{-j}\bmod p\) and discard zero. Whenever
\(u>p2^{N-1}\), all prime vertices in this window exceed \(p\), so
the rejection is valid. For the indicated odd multiplier the mask
becomes empty at these precisions:

| Multiplier \(M\) | Auxiliary prime \(p\) | Precision \(N\) |
| ---: | ---: | ---: |
| 3 | 3 | 5 |
| 5 | 5 | 10 |
| 17 | 17 | 66 |

For example, \(M=5\) has markers \(0,1,4,5,8,9\) at precision 10.
The residue sets have sizes \(4,3,2,1,1,0\) at those markers.
Thus in the single-charge case with multiplier 5, upstream pure
cost at least ten, and \(u>2560\), the charge must have
\(S>t-10\). Equivalently a high-order root forces that charge
farther down the path. This tests each root separately and is
independent of how many other seed arms are present.

There is a general test when \(T=\operatorname{ord}_{M}(2)\) and
\(J=(2^T-1)/M\) is prime to some prime \(p\mid M\). The low bits of
\(-M^{-1}\) repeat the \(T\)-bit word of \(J\), because its first
\(nT\) bits equal \(J(1+2^T+\dots+2^{(n-1)T})\). Each position
\(iT\) is a marker since \(J\) is odd. Over each block the backward
map on residues is \(r\mapsto(r+J)2^{-T}=r+J\pmod p\). In at most
\(p-1\) blocks a nonzero starting residue hits zero. It is therefore
sufficient to take \(N=(p-1)T+1\). In particular this applies to
a prime multiplier \(p\) whenever \(v_p(2^{\operatorname{ord}_p(2)}-1)=1\).

For a primitive root in a binary layer with exponent \(bm\), where
\(b\ge4\) is a power of two and \(m\) is odd, the order \(2bm\)
forces \(z\equiv1\pmod{4b}\) by the quadratic-residue condition for
2. One may therefore take \(t\ge\log_2(4b)\) in the obstruction.
When a path has several charges, the test instead requires a long
enough pure segment immediately before its final charge. It then
gives a condition on the distance between those charge positions.

## Several charges supported on one prime

Suppose the total odd multiplier product divides \(p^e\), where
\(p\) is an odd prime with
\(v_p(2^{\operatorname{ord}_p(2)}-1)=1\). Set
\[
 T=\operatorname{ord}_{p^e}(2),\quad
 N=(p-1)T+1,\quad B=\lceil\log_2(2p^e)\rceil,\quad
 C=(e+1)(N+B+1).
\]
If the first charged step encountered going backwards ends at
reverse cost \(S\), the following three conditions cannot all hold:
\[
 t\ge S+C,\qquad z>p^{e+1}2^{S+C},\qquad
 \text{total path cost}\ge S+C.
\]
In particular, when the phase grows unboundedly, a fixed-budget
charge cannot remain a bounded reverse distance from the endpoint
if the preceding pure and charged path extends far enough.

To prove the bound, continue backwards from the residue reference
\(1/M\) at the predecessor of the first charge. At any further
vertex let \(A/d\), in lowest terms, be its current dyadic residue
reference. It remains strictly between zero and one with odd
numerator and denominator. With enough precision, the next cost is
exactly \(g=v_2(A+d)\le B\). On crossing an edge of odd multiplier
\(m\), the new reference is \((A+d)/(2^g d m)\). It again lies
strictly between zero and one, and its reduced denominator is a
nontrivial divisor \(p^j\) of \(p^e\). In particular no amount of
cancellation in this recurrence returns the reference to one.

At a vertex with reference \(A/d\), a pure reverse run must have
the low markers of \(-A/d\). If \(T_j=\operatorname{ord}_{p^j}(2)\),
its period word is \(A(2^{T_j}-1)/p^j\). Lifting gives
\(v_p(2^{T_j}-1)=j\) from the assumed valuation one at \(p\).
Thus the translation over the period is nonzero modulo \(p\), by
the same argument as for \(-M^{-1}\). Since \(T_j\mid T\), a
pure reverse run of cost at least \(N\) is impossible while all
its inspected vertices exceed \(p\).

If the three displayed conditions held, every inspected vertex
within cost \(S+C\) would exceed \(p\): its growth factor up to
\(z\) is at most \(p^e2^{S+C}\). Hence before each next charge we
can traverse fewer than \(N\) pure bits, and crossing the charge
itself costs at most \(B\). There are fewer than \(e\) further
charges. The definition of \(C\) leaves a full pure-run test after
all of them have been crossed, still before hitting the anchor or
exhausting the precision. That last run gives the contradiction.
