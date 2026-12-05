# Small repeated receivers in the signed binary split

Let \(a=2m\), with \(m\) an odd prime. Write
\[
 t=2^{(m+1)/2},\qquad S_\pm=2^m+1\pm t,\qquad
 G_\pm=S_\pm/c_\pm,\quad \{c_+,c_-\}=\{1,5\}.
\]
The two signed seed factors \(G_\pm\) are coprime. The factor
five removed on one side starts a disjoint initial component.
Let \(B_\pm\) be the simple forests of the two signed halves,
\(T_\pm\) their full repeated transfer, \(C_\pm\) the dyadic
costs, and \(\mathcal A(B)=\prod_{p\in B}(1+1/p)\). The exact cuts are
\[
 G_\pm\mathcal A(B_\pm)=2^{C_\pm} T_\pm,\qquad
 \frac{\mathcal A(B_+)}{\mathcal A(B_-)}
 =2^{C_+-C_-}Q\,\frac{S_-}{S_+},\qquad
 Q=\frac{c_+T_+}{c_-T_-}.
\]
For \(Q=P/R\) in lowest terms, put \(H(Q)=\max(P,R)\).

## The small-cofactor obstruction

Suppose \(S_\pm\) have prime factors \(q_\pm\) whose odd cofactors
\(M_\pm=S_\pm/q_\pm\) are at most \(2^{m/2}/16\), with \(m\ge9\).
If \(H(Q)<\min(q_+,q_-)\), both primes must be simple.

Indeed, the two giants are larger than every other signed seed
root, and the larger giant cannot receive any indirect signed
payment. A path from the larger \(q_L\) to the smaller \(q_s\)
through simple rows would use even multipliers, since every edge
divides the successor of an odd row. Substitution would give
\[
 q_L=Aq_s-B,\qquad A\ \text{even},\quad 0<B<A.
\]
Write \(X=2^m\) and use subscripts \(L,s\) for the corresponding
signs and cofactors. As \(S_+ - S_-=2\sqrt{2X}\) and both
\(S_\pm\) lie between \(X/2\) and \(2X\), this implies
\[
 \begin{aligned}
 |A M_L-M_s| &\le
 M_s\left|\frac{S_L}{S_s}-1\right|+\frac{A M_L}{q_s}\\
 &\le \frac{4\sqrt2\,M_s}{\sqrt X}+\frac{16M_s^2}{X}<1 .
 \end{aligned}
\]
Here \(AM_L<S_L/(q_s-1)\le8M_s\) and \(q_s\ge X/(2M_s)\).
The integer on the left has odd parity, a contradiction.
Thus neither selected prime can obtain an opposite-side
payment cancelling its direct seed unit. If either is repeated,
that unit appears in the numerator or denominator of \(Q\),
which violates the cap. This proves simplicity.

Every odd \(r\mid\gcd(q_++1,q_-+1)\) is consequently a repeated
receiver with at least \(2v_r(\gcd(q_++1,q_-+1))\) indirect
binary units. Also a *single* forced simple signed root paying
5 suffices to make 5 repeated, because the initial component
already pays it. A single such root paying 3 makes 3 repeated
if 5 is simple, since then the initial row 5 pays 3. If 5 is
repeated, it is itself a small receiver from the initial seed.

## A phase obstruction without small cofactors

For \(m\ne5\) every prime of \(G_\pm\) has order \(4m\) for base
two, so it is \(1\bmod4m\). Consider a possible simple path
from a primitive seed prime \(p\) to a primitive seed factor
\(q\). In its affine description \(p=Aq-B\) as above, this gives
\[
 A-B-1\equiv0\pmod{4m}.
\]
If \(p\le(4m+2)(q-1)\), then \(A<4m+2\), so this difference
is zero. Hence the path uses only multiplier two: evaluating
the affine composition at one gives one, and any larger even
multiplier would make the value exceed one permanently.
If \(q\equiv2\bmod3\), the immediate predecessor \(2q-1\)
would be composite. Thus a primitive direct \(q\equiv2\bmod3\)
cannot be paid across the split unless an opposite seed prime
exceeds \((4m+2)(q-1)\).

In particular, when \(m\equiv5,7\bmod8\), both \(G_\pm\) are
\(2\bmod3\). Select a prime \(q_\pm\equiv2\bmod3\) from
each half. If the opposite largest seed prime is at most
\((4m+2)(q_\pm-1)\) for both choices, the cap
\(H(Q)<\min(q_+,q_-)\) forces both selected primes simple
and hence forces repeated 3. This includes the case in
which all prime factors of the two \(G_\pm\) are at most
\(4m(4m+2)\). More generally, if \(q\equiv-1\bmod r\) and
\(q>r\), a pure multiplier-two path of length at least
\(\operatorname{ord}_r(2)-1\) is impossible: one of its
predecessors is a larger multiple of \(r\).
Any remaining shorter affine predecessors can be checked directly.

The separate condition that neither signed half receives 3
also gives a parity test for every reduced \(Q\). All simple
rows then are \(1\bmod3\). Since the signed \(S_\pm\) have
opposite, nonzero residues modulo three,
\[
 Q\equiv (-1)^{1+\sum_{p\in B_+\cup B_-}(v_2(p+1)-1)}\pmod3.
\]
Here \(Q\) is a unit modulo three. If \(Q\equiv1\bmod3\),
an even-cost simple row \(p\) therefore exists. Its simple
children are all \(1\bmod3\), so its successor has an odd
valuation at some repeated \(r\equiv2\bmod3\), and
\(r\le(p+1)/4\).

## Certified conditional gaps

The optimiser processes odd primes in descending order. With
one total signed incoming unit it either expands the prime
as a simple row or stops it as repeated. Multiple units
force it to stop. A stopped prime contributes its exact
signed exponent to the reduced ratio. The prime 5 always
stops, with its one raw initial unit recording the adjustment
by \(c_\pm\). Simple descendants are smaller, so an input
account cannot change once processed. The numerator and
denominator of the reduced ratio are nondecreasing along a
search branch, which gives exact pruning by the best completed
ledger. A forbidden prime with two accumulated units can be
rejected immediately.

The conditional profiles forbid *signed repeated payment*
to a specified set, allowing an ordinary single simple receipt.
For 5 the one raw adjustment remains permitted, while a second
unit is a forbidden signed receipt. The search uses the
dominant dyadic cap \(C_++C_-\le m\) and the strict abundance
bound \(\mathcal A(B_+)\mathcal A(B_-)<2/(1+2^{-2m})\).
Every minimising ledger is checked independently by exact
rational cut products and the simple-uniqueness condition.
Factorisations use certified PARI/GP with a few inline,
independently verified Cunningham divisor hints.

Run the [conditional optimiser](erdos1052-signed-layer-optimise-fast.py) and [structural replay](erdos1052-signed-giant-receivers-replay.py) with Python 3 and PARI/GP installed.

    python3 erdos1052-signed-layer-optimise-fast.py --ceiling 97 --receiver-conditions
    python3 erdos1052-signed-giant-receivers-replay.py

All 24 odd prime indices through 97 completed in the
conditional optimiser. Running only the four forbidden
profiles also completed all 25 additional prime indices
from 101 through 229 under the same runtime cap.

    python3 erdos1052-signed-layer-optimise-fast.py --floor 101 --ceiling 229 --only-forbidden
Some exact minimum height multipliers are:

| \(m\) | Unrestricted receivers | Forbid 3 | Forbid 5 | Forbid 3 and 5 |
|---:|---:|---:|---:|---:|
| 19 | 457 | 10,511 | 262,205 | 262,205 |
| 29 | 675 | 107,367,629 | 536,838,145 | 536,838,145 |
| 31 | 9 | 1,923,865 | 435 | 82,599,715 |
| 53 | 14,283 | 900,719,997,543,637 | 9,007,199,388,958,721 | 9,007,199,388,958,721 |
| 71 | 5,428,576,984,375 | 136,243,853,986,531,625 | 1,180,591,620,963,137,399,245 | 1,180,591,620,963,137,399,245 |
| 97 | 26,401,359,985 | 1,319,157,204,665,872,053,433,831 | 78,059,136,581,153 | 35,126,412,405,852,090,364,561,147 |

Every height below a conditional minimum forces a signed
repeated receiver in its forbidden set, if an actual dominant
ledger exists. The relaxed optimum does not solve the odd
residual completion.

The structural replay through 211 certified six giant-root
cases, forcing 3 at \(m=29,103,191,211\), 5 at \(m=89\),
and both at \(m=197\), below their respective printed caps.
The separate phase test certified 3 at \(m=13,23,29,31,191\).
For \(m=29\) the two giant roots are \(536903681\) and
\(107367629\), and the smaller-root cap agrees with the exact
no-3 conditional gap.
