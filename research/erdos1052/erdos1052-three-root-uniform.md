# Three pure paths at large fixed Fermat seeds

Fix three positive odd anchors, which need not be prime. A pure path
has prime vertices after its anchor and steps \(p\mapsto2^u p-1\),
with integral \(u\ge1\). Its endpoint is prime. For every fixed
power of two \(b\ge16\), there are only finitely many solutions of
\[
 (1+2^b)P_1P_2P_3=2^a+1
\]
with endpoints of three such paths. The paths can share vertices.
The proof combines numerical congruences at fixed precision with a
finite-state periodicity check. Run
`python3 erdos1052-three-root-uniform.py` in this directory to check it.

The [layer count with arbitrary anchors](erdos1052-charged-layer-count.md)
and the [uniform two-root theorem](erdos1052-fixed-seed-odd-anchors.md) show
that any infinite family at this seed can be taken to have all three
roots growing, \(a=bm\) for growing odd primes \(m\), and each endpoint
of order \(2bm\) for base 2. Write each root as \(2^{S_i}x_i-V_i\)
from its anchor \(x_i\). The reverse shift \(V_i\) has one-bits, called
markers, at the reverse cumulative costs of the prime vertices above
the anchor. The order gives \(P_i\equiv1\pmod{2b}\). Since the prime
is \(1\pmod8\), the order also divides \((P_i-1)/2\), giving
\(P_i\equiv1\pmod{4b}\). Thus each shift begins with at least
\(\log_2(4b)\) consecutive low ones. The equation gives
\[
 (1+2^b)V_1V_2V_3\equiv-1
\]
at every fixed dyadic precision for sufficiently large members, as
\(a\) and all three total costs tend to infinity.

## The first possible zero is at position at least b minus two

Let \(L\) be the earliest zero position across the three shifts and
put \(X=2^L\), \(r=b-L\). It suffices to exclude \(r\ge3\). After
the first \(L-1\) unit steps in reverse, the vertex at bit \(L-1\) is
\(1\pmod{15}\). In fact 2 generates the nonzero residues modulo 3 and
5. On a run of at least four unit steps any other initial residue
hits zero at one of the vertices, which are all large at any fixed
reverse distance from a growing root.

From residue one at a marker, a reverse step of gap \(g\) gives
residue \(2^{1-g}\) modulo 3 and 5. A gap \(1\bmod4\) therefore keeps
residue one in both primes. Any even gap gives residue \(-1\) modulo
3, and a gap \(3\bmod4\) gives residue \(-1\) modulo 5. The vertex
before it in the forward path is divisible by 3 or 5 respectively.
If that predecessor is the initial anchor, there are no further
markers. Otherwise it is a prime and must equal 3 or 5; rerooting at
it makes the new marker the final one in the shift. This is called
a freeze in the verifier. Cost before the new anchor is bounded
because the original path grows strictly and the new anchor is at
most 5. Thus rerooting preserves any fixed precision eventually.
In particular three frozen shifts cannot occur in an
infinite family: the exact positive integer \((1+2^b)V_1V_2V_3+1\)
would have to vanish modulo arbitrary powers of two.

Write \(V_i=-1+X(1+t_i)\), where \(t_i\) records the indicators of
markers from position \(L\) upwards. Reducing the product modulo
\(2^{L+6}\) gives \(\sum_i t_i\equiv 2^r-3\pmod{64}\) since \(L\ge6\).
The six-bit enumeration rejects a marker after a freeze, requires
the parity of at least one initial bit to be zero, and imposes this
sum. For \(r\ge6\) the only triples, up to order, are
\((2,11,48),(4,9,48),(5,8,48)\). In each case the first two freeze;
their full shifts are \(uX-1,vX-1\) with
\((u,v)=(3,12),(5,10),(6,9)\). For \(r=4,5\), every listed triple
also has at least two freezes. For \(r=3\), one frozen shift always
has coefficient \(f\in\{3,5,6\}\).

When two shifts freeze, set \(s=u+v\), \(c=uv\) and \(R=2^r\).
The remaining shift is the negative inverse of
\((1+RX)(uX-1)(vX-1)\). Modulo \(X^3\), it is
\[
 -1+(R-s)X+(c-s^2+sR-R^2)X^2.
\]
For \(r<L\), the low relative word is \(R-s-1\) and its next ten
bits are \(c-s^2+sR-R^2\) modulo 1024. The table gives \(R>s\).
With fixed \(r\) from 4 through 9, the transition to the high word
depends only on \(L\bmod4\), fixed by \(L+r=b\). If \(r\ge10\), then
\(s=15\), the low word has markers at positions 4 through \(r-1\),
and the high word modulo 1024 is independent of \(r\). The crossing
gap depends on \(L-r\equiv -2r\pmod4\), so \(r=10,11\) test these
two classes. For \(r\ge L\), the low word is \(2^L-16\) and the
next word is \(c-225-1+2^{r-L}\) modulo 1024. The crossing gap is
independent of \(L\), so it suffices to test even \(r-L=0,2,4,6,8\)
and the common word for \(r-L\ge10\). These uses of the quadratic
expansion assume \(L\ge10\). The finite possibilities with \(L<10\)
are tested separately by exact inversion at a larger precision.
In every test the third word freezes as well, a contradiction.

For \(r=3\), one rerooted shift is \(fX-1\), with \(f=3,5,6\).
The other two satisfy the congruence with target
\((1+8X)(1-fX)V_2V_3=1\). This is the two-root period-180 test
with the modified coefficient. In detail let \(A-1,B-1\) be the
first 40 bits after position \(L-1\), and put \(\eta=8-f\). Their
sum must be \(6-f\pmod{2^{40}}\). With outgoing carry \(j\), the
remaining target consists of \(L-40\) copies of the bit \(j\), then
the low 40 bits of \(AB-\eta(A+B)-8f-j\). The exact tagged state
sets repeat after 180 steps, starting at steps 141, 141 and 142
respectively. The small lengths and all twelve eventual power-of-two
classes are rejected. Thus \(r\ge3\) is impossible.

## The three-path periodic check

Put \(H=b-2\), \(X=2^H\) and \(K=100\). The three shifts all have
\(H\) low ones. Write them as \(-1+X A_i\), and define \(s_1=\sum A_i\)
and \(s_2=\sum_{i<j}A_i A_j\). Through precision \(2H+K\) the
product condition is
\[
 X(s_1-4)+X^2(4s_1-s_2)\equiv0\pmod{2^{2H+K}}.
\]
Here \(H\ge K\), so terms divisible by \(X^3\) vanish. First take
the \(K\)-bit prefixes \(A_i=1+t_i\). They have \(\sum t_i\equiv1
\pmod{2^K}\), giving \(s_1=4+j2^K\) for carry \(j=0,1,2\).
If the remaining bits after these prefixes form words \(U_i\), their
sum must satisfy
\[
 \sum U_i\equiv -j+2^{H-K}(s_2-4s_1)\pmod{2^H}.
\]
The first low bit is \(j\bmod2\). It is followed by \(H-K-1\)
identical bits, equal to one exactly when \(j>0\). The high word
is \(s_2-4s_1-\mathbf{1}_{j>0}\pmod {2^K}\). This consumes the low
bit separately, including when \(j=2\).

The verifier tests the prefix and subsequent addition using the
[two-root residue masks](erdos1052-fixed-seed-uniform.md#a-finite-state-certificate-for-all-powers-of-two).
The masks stabilise at all eight auxiliary primes within 40 unit
updates, and their gap period is 180. A state retains all three mask
and gap states, the current carry, the constant middle bit and the
fixed high word. The tagged sets coincide after respectively 96 and
276 middle bits. The cases \(b=128,256\) are rejected directly. For
\(b\ge512\), the required middle length is \(b-103\), and powers of
two modulo 180 repeat with period 12. All twelve classes end with
no possible high word. This contradicts the assumed infinite family.

## The finite checks for b equal to 16, 32 and 64

These three values still have \(L\ge6\), so the early-zero proof
applies. At \(r=3\) for \(b=16,32\), there are too few initial unit
edges for the 40-bit periodic calculation. Instead, the verifier uses
the exact congruence with negative odd coefficient
\((1+2^b)(1-f2^{b-3})\), building both shifts bit by bit. It rejects
the three \(f\) values at precisions \((33,34,40)\) and \((65,66,74)\)
respectively. The period check already handles \(b=64\) at \(r=3\).

With at least \(b-2\) low ones now established, the direct bit search
rejects the triples at precisions 107, 131 and 161 respectively.
These finite checks use the primes through 97. At each bit the
product congruence fixes the parity of the new markers because the
coefficient and each shift are odd. The search tries each choice of
the other markers and applies the same nonzero predecessor masks.

## Every fixed odd seed and arbitrary odd anchors

For \(b=2,4,8\), the [coupled residue certificate](erdos1052-three-root-coupled.md)
checks the three shift congruences using the odd seed quotient residues
as well. The reverse inspection uses a fixed window whose actual
prime vertices exceed the sieve primes as the endpoints grow.
Consequently that check also permits arbitrary fixed positive odd
anchors.

For \(b=1\), the [modulo-256 pair test](erdos1052-three-moving-pure-roots.md#the-case-d3)
only needs the following adjustment. A growing endpoint with final
cost two has a prime predecessor of residue two modulo 3, since a
predecessor of residue one would give a multiple of 3, and a
predecessor equal to 3 would give a bounded endpoint. Its own
predecessor is then divisible by 3. If this predecessor is prime,
reroot at 3. If it is the fixed composite initial anchor, the shift
already ends there. In either case the shift is 5, so the existing
pair calculation applies unchanged.

For arbitrary fixed odd \(D\), an infinite family with all three roots
growing and with an unbounded odd prime factor of \(a\) reduces by the
[arbitrary-anchor layer count](erdos1052-charged-layer-count.md)
to one of these Fermat cases. A bounded root reduces to the
[two-root theorem](erdos1052-fixed-seed-odd-anchors.md). If instead
\(a\) is a growing power of two, then \(D=1\), as the order of 2 at
any prime factor of \(D\) would fix \(a\). Some endpoint is
\(2\pmod3\) and all endpoints are \(1\pmod4\), so that endpoint's
last cost is one. Its predecessor must then be 3 or the fixed
initial anchor. This bounds the endpoint, a contradiction to its
order \(2a\). Thus every fixed odd seed has only finitely many triples
from arbitrary fixed positive odd anchors.

## Bounded odd multipliers must occur near a growing root

Allow each path to have steps \(p\mapsto2^u m p-1\) with positive
odd \(m\), and bound the product of those odd multipliers. For any
fixed seed factor \(D\), an infinite family cannot have the dyadic
costs of the final pure segments tending to infinity on all its
growing arms. Here a final pure segment is the consecutive run
of steps with \(m=1\) ending at a root.

If there is a bounded endpoint, the other two growing arms are
covered by the [charged two-root result](erdos1052-charged-root-factorization.md#at-least-one-charge-stays-close-to-a-root).
If all three grow, the charged layer count forces a Fermat seed as
above, except for unit seed and a growing power-of-two exponent.
In that exception the modulo-3 argument still works when every
growing endpoint has a pure last step. In a Fermat case, the
required exponent and primitive orders are unchanged. In a reverse
window of any fixed cost, every marker is in the pure segment
eventually. The weighted reverse sum
therefore has ordinary marker weights one within the window, and
the same congruences and residue masks apply. If the freeze test
requires one more edge to reach a prime divisible by 3 or 5, that
edge is also pure because the pure segment cost exceeds the fixed
cost at the last detected marker. Its source is 3 or 5, unless it
is the initial fixed anchor. Rerooting at 3 or 5 loses only bounded
dyadic cost, since before such a small vertex every step at least
doubles the preceding vertex minus one. The argument for three
frozen full shifts thus still applies, as do the finite-state checks.

Consequently, in any infinite family, some nonunit odd multiplier
lies within bounded reverse dyadic cost of a growing root along a
subsequence.
This leaves internally charged paths with a charge near an endpoint.

## Four roots are necessary for each first growing prime layer

Fix a power of two \(b\), an odd \(D\), and \(k\) fixed positive
odd anchors. Consider an unbounded family
\(D\prod_{i=1}^k P_i=2^{bm}+1\) with pure endpoints and odd \(m\).
On a subsequence write \(\ell_1,\ldots,\ell_r\) for the distinct
prime factors of \(m\) that tend to infinity, with multiplicities
\(e_1,\ldots,e_r\) fixed on that subsequence. The
[layer count](erdos1052-charged-layer-count.md)
already bounds the total multiplicity, so this choice is possible.
Then
\[
 \sum_{i=1}^r(e_i+1)\le\lfloor k/2\rfloor.
\]

The exact cyclotomic factorisation of \(2^{bm}+1\) has an integer
factor \(\Phi_{2\ell_i^j}(2^b)\) at each \(1\le j\le e_i\).
Allocate the prime copies from \(D\) and the endpoints to these
factors, counting multiplicity. For the first layer, multiplying
by \(2^b+1\) gives \(2^{b\ell_i}+1\). If this layer takes at most
three endpoint copies, after fixing its divisor of \(D\) and the
endpoint indices it contradicts the single-root obstruction, the
uniform two-root theorem, or the three-root classification and the
present theorem. In the all-growing three-root case the fixed seed
must be \(2^b+1\) itself, since \(b\) is the dyadic part of the
exponent. Thus the first layer takes at least four endpoint copies.

Each higher layer is a quotient with denominator \(2^{b\ell_i^{j-1}}+1\)
and numerator \(2^{b\ell_i^j}+1\), asymptotic to
\(2^{b(\ell_i^j-\ell_i^{j-1})}\). The single-root layer obstruction
for arbitrary odd anchors gives at least two endpoint copies. Summing
these costs proves the bound. In particular with at most five arms
and fixed \(b\), at most one odd index prime can grow, and its
multiplicity is one.
