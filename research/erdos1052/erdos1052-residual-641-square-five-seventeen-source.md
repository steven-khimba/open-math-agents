# After a singleton source at \(641^2\), the pair \((5,17)\) has one remaining component

Suppose the downstream group with input \(641^2\) has simple rows
5 and 17 and sixteen additional repeated bases. Assume \(641^2\)
is a singleton source after removing the two simple rows. The
[simple-5 reduction](erdos1052-residual-641-square-five.py) and
the unit dyadic cost force an even exponent at least six at 3.
Then the 16 remaining rows form one strongly connected
component. They receive \(3^3\cdot205441\) and send \(5\cdot17\)
to the already removed simple rows.

The [source replay](erdos1052-residual-641-square-five-seventeen-source.py)
checks these statements about possible components. Each source
with \(k\) rows, external input \(I\) and odd outgoing product
\(O\) has abundance \(2^kO/I\), between one and the remaining
group's abundance \(5570560/5546907\). The odd output cannot
supply a repeated factor to 641 or more than one copy of either
simple row. The possible source inputs are divisors formed from
the unsplit packets \(3^3\) and 205441, since every packet lands
on its unique prime base.

## Both external inputs must enter the same source

The input windows for \(I=1\) and \(I=3^3\) are empty. A source
receiving only 205441 cannot be a singleton, because one input
copy cannot support a repeated row and that row cannot supply
itself. The least eligible repeated row outside the fixed
bases that can return a factor to 205441 is
\(2053769^2=4217967105361\). The verifier proves this lower
bound by checking prime-power exponents and the roots of
\(-1\) modulo 205441. It uses primitive root 13 and solves
the linear exponent congruence in each case.

The product of the abundance bounds for \(205441^2\) and
this first-return power excludes a two-row source. The
exact ordered search excludes all remaining 104 outgoing
products in 1,920 states. The maximum next-row bound is
198,244,723. This leaves a unique source containing both
3 and 205441.

## The source cannot be proper

A two-row source with both bases cannot supply the needed
internal copies of 3, since 205441 is \(1\bmod3\) and the
row at 3 cannot supply itself. In a three-row source, if
the row at 3 returns to 205441, its exponent is at least
20 by direct modular checks. Its available external input
is \(3^3\), so the third row must send at least 17 copies
of 3. Its value is at least \(2\cdot3^{17}-1\), and the
three abundance caps fall below the first odd output
window. Otherwise the third row has at least the
first-return power. The corresponding cap excludes
exponents at least 12 on 3, and for exponents 6, 8 and
10 the abundance interval contains no integer output.

| Source widths | Replay | Outgoing targets | States |
| --- | --- | ---: | ---: |
| 4–9 | Exact source rows | 927 | 19,606 |
| 10–13 | Exact complement rows | 14 | 328 |
| 14–15 | Empty odd-output windows | 0 | 0 |

For the complement replays, remove the factors of 5 and 17
from the source output. What remains is the complete input
to the complement. The complement must deliver whichever
copies of 5 and 17 the source did not already supply. The
prime bases in the source that are known to be unavailable
are 3 and 205441; excluding any other source bases would
only strengthen the search. These complement replays rule
out the remaining proper sources.

## Return requirements inside the full component

The exponent on 205441 differs from two modulo four, because
its square supplies \(17^2\) and would oversupply the simple
row at 17. Thus this exponent is at least three, and at least
two copies of 205441 must come from the component itself.
The exponent also differs from 32 modulo 64, which would
return a factor of 641 to the saturated row at \(641^2\).

A single donor returning two copies of 205441 has row value
at least \(10^{21}\). For three copies the value is at least
\(10^{31}\). The verifier proves both floors by enumerating the
roots of \(-1\) modulo the corresponding powers of 205441.
The primitive root 13 lifts because its \((205441-1)\)th
power is not one modulo \(205441^2\). The checks allow all
odd integer bases, preserving the lower bounds for primes.

An odd number of rows are \(5\pmod8\). In fact every row
value \(x\) is \(1\pmod4\), so the product of \((x+1)/2\)
modulo 4 is \((5\cdot17)/(3^3\cdot205441)\equiv3\).
Among the two possible residues of \(x\) modulo 8, only
\(5\) gives \((x+1)/2\equiv3\pmod4\). Such a repeated
row uses a prime \(5\pmod8\) raised to an odd exponent
of at least three. As 5 itself is simple, the component
contains \(13^3\) or has a row of this form at least \(29^3\).

If the exponent on 205441 is an odd multiple of 4 or 8, its
successor is divisible by the respective prime
\[
\frac{205441^4+1}{2}=890673407125096039681,\qquad
\frac{205441^8+1}{2}=1586598236319654161489050544141490461084161.
\]
Each must occur as a repeated base, since neither is a fixed
simple row. The replay verifies the two primes by Pocklington
certificates. When the exponent is an odd multiple of 16,
it instead forces the repeated base 3,556,801 by the same
odd-multiple divisibility.

## Odd exponents on 205441 are excluded

Write \(Q=205441\). If its exponent is odd, it is at least
three, and the known odd successor \((Q+1)/2=139\cdot739\)
divides its actual odd successor. The replay reserves the
row at \(Q\), admits any abundance between 1 and \(A(Q^3)\),
and retains both known recipient factors. There is one
external copy of \(Q\) from \(641^2\), so the remaining
visible rows must send at least two more copies to \(Q\).
When two copies are still needed, either one remaining row
has value at least \(10^{21}\), or two remaining rows have
value at least \(4{,}217{,}967{,}105{,}361\).
When just one copy remains, the latter bound applies to
one row. Rejecting this relaxed search in 254,004 states
excludes all odd exponents on \(Q\).

## A required large row from an odd exponent divisor

The remaining exponent on \(Q\) is divisible by four. Write
it as \(e=2^t m\) with \(t\ge2\) and odd \(m\), and take an
odd prime \(r\mid m\). Put \(X=Q^{2^t}\). The integer
\[
B=\frac{X^r+1}{X+1}
\]
divides the actual odd outgoing product. If \(r\mid B\),
then \(r\mid X+1\) and \(v_r(B)=1\) by lifting the exponent.
Remove that one copy if present. Any remaining prime
divisor \(q\) has order \(2r\) for \(X\): the alternatives
are order two or \(2r\), and order two would make \(q\)
divide \(X+1\) and hence \(r\). Thus its order for \(Q\)
is \(2^{t+1}r\) and \(q\equiv1\pmod{8r}\).

There are at most thirteen recipient rows for this retained
block. Neither \(Q\) nor 3 qualifies. At least one of the
16 component rows is \(5\pmod8\), whereas all
these recipient rows are \(1\pmod8\). The simple rows 5
and 17 cannot receive such a factor, and 641 has order 64
for \(Q\), so it cannot receive a factor of order with odd
part \(r\). Therefore the product of those recipient rows
is at least \(B/r>Q^{4(r-1)}/(2r)\). For \(r\ge11\),
\[
2\cdot11\,(10^{16}-1)^{13}<Q^{40}
\]
and monotonicity of \(Q^{4(r-1)}/r\) force a recipient
row of value at least \(10^{16}\) whose base is \(1\bmod8\)
and at least 89. This is a necessary bound for the remaining
even-exponent branch.

The baseline layer \((X+1)/2\) requires a different repeated
recipient. Every prime in that layer has order \(2^{t+1}\)
for \(Q\), whereas the large recipient just found has order
\(2^{t+1}r\). For \(t=2,3,4\) the certified factors above
give a baseline row of value at least \(3{,}556{,}801^2\).
The case \(t=5\) is forbidden by the return to 641. For
\(t\ge6\), the baseline product is at least
\((Q^{64}+1)/2\) and its at most thirteen recipient rows
cannot all have value below \(3{,}556{,}801^2\).
This second large row is also \(1\bmod8\), so the parity
row \(5\bmod8\) is distinct from both.

## The power supplied directly by 205441

The preceding count can reserve a baseline recipient before
estimating the retained block. For every allowed \(t\),
\((X+1)/2>1\) and all its prime factors have order
\(2^{t+1}\) for \(Q\). The primes 3, 5 and 17 have
orders dividing four, and 641 has order 64, which would
require the forbidden phase \(t=5\). Therefore the
baseline has a recipient inside the component, distinct
from \(Q\), 3, the parity row, and all retained-block
recipients. This argument also applies when \(r=3,5,7\).

At most twelve rows remain to receive the retained block.
Its prime powers divide the individual supplies from
\(Q\), so at least one recipient at a prime \(q\) has
direct supply \(q^{v_q(Q^e+1)}\) at least \(L\) whenever
\[
2r(L-1)^{12}<Q^{2^t(r-1)}.
\]
For all allowed \(t\), floors \(L=10^3,10^7,
3\cdot10^{10},3\cdot10^{17}\) apply for \(r=3,5,7,r\ge11\),
respectively. The last floor follows at \(r=11\) and then
by monotonicity of the right-hand side divided by \(2r\).

For \(r\ge11\), the [exact exponent bound](erdos1052-fermat-exponent-horizons.md)
gives \(e/(2^tr)\le3609/44<89\le q\). This multiplier
is odd and coprime to \(q\). Lifting the exponent gives
\[
v_q(Q^e+1)=v_q(Q^{2^tr}+1).
\]
Once \(t,r,q\) are specified, the floor can therefore be
tested by modular exponentiation at the least power of
\(q\) at least \(L\). It constrains the contribution from
\(Q\) even when other rows also supply \(q\).

Every prime power \(r^j\mid m\) gives a separate layer.
Apply the same argument to the ratio
\((X^{r^j}+1)/(X^{r^{j-1}}+1)\). After stripping at most
one copy of \(r\), all prime divisors have order
\(2^{t+1}r^j\) for \(Q\). Their orders show that the
retained blocks for distinct prime powers use disjoint
recipient bases. Each retained block exceeds one, since
the ratio divided by \(r\) exceeds
\(Q^{2^t(r^j-r^{j-1})}/(2r)\). With \(k\) prime factors
of \(m\) counted with multiplicity, any one layer can
therefore use at most \(13-k\) recipients. Its direct
supply floor \(L\) follows from
\[
2r(L-1)^{13-k}<Q^{2^t(r^j-r^{j-1})}.
\]
For example, the layers at \(r^2\) have respective floors
\(10^{11},10^{38},10^{81},10^{212}\) when
\(r=3,5,7,11\). As above, the direct valuation at a
recipient is fixed by the layer exponent whenever
\(r^j\ge11\).

## An unconditional upper bound on odd prime divisors

The retained-layer argument also gives an absolute upper
bound without an ordered search. Use the fixed abundance
\(R=N/D=5570560/5546907\) of the 16 rows. Suppose two
rows each have value at least \(M=2^{458750}\).
Delete them and sort the other 14 row values
\(x_1\le\cdots\le x_{14}\). Write
\(S_i=\prod_{j\le i}x_j\) and
\(A_i=\prod_{j\le i}(1+1/x_j)\), with empty products one.
All \(A_i<R\). Since the denominator of \(A_i\)
divides \(S_i\), the nonzero difference satisfies
\[
R-A_i\ge\frac{1}{D S_i}.
\]
The two deleted factors give \(R-A_{14}<2R/M\).

Let \(C=14(2N+1)\). Inductively \(S_i\le C^{2^i-1}\).
Indeed, this bound implies \(M>4NS_i\), since
\(4N<2^{25}\), \(C<2^{28}\), and \(i\le14\).
For \(i<14\) it follows that
\(A_{14}-A_i>1/(2DS_i)\). Thus the product of the
remaining \(k=14-i\) visible factors exceeds
\(1+1/(2NS_i)\). If \(x_{i+1}>k\), its upper bound
\[
(1+1/x_{i+1})^k\le (1-k/x_{i+1})^{-1}
\]
gives \(x_{i+1}\le k(1+2NS_i)\le CS_i\).
When \(x_{i+1}\le k\) this last bound holds directly.
Multiplication by \(S_i\) proves the induction. At
\(i=14\) the gap estimates contradict one another.

For any \(r\ge85000\), the retained layer exceeds
\(M^{13}\): at \(r=85000\) this follows from
\(Q^5>2^{88}\) and \(2r<2^{18}\), and the ratio
\(Q^{4(r-1)}/(2r)\) is increasing. Hence one recipient
row has value at least \(M\), and the central row
\(Q^e\ge Q^{4r}\) also exceeds \(M\). This contradicts
the preceding separation argument. Every odd prime
divisor of the even exponent on 205441 is therefore
strictly below 85,000.

## What the baseline recipient can return

The [exact height bound](erdos1052-fermat-exponent-horizons.md)
bounds every row in the component below \(Q^{3610}\).
The certified baseline primes at \(t=2,3\) have order
1070 modulo \(Q\); their exponents would have to be odd
multiples of 535 to return a factor to \(Q\).
In the \(t=2\) phase the exponent is below \(Q\), and
the 535th power plus one has valuation exactly one at
\(Q\). Lifting the exponent therefore gives at most one
returned copy of \(Q\). In the \(t=3\) phase even the
535th power exceeds \(Q^{3610}\). The \(t=4\) baseline
prime has order 20,544 modulo \(Q\), and its exponent
is below 3,610, so it cannot return to \(Q\) either.

If \(r\ge11\) divides \(e\), reserving the row at \(Q\)
and the certified baseline row in these three phases
leaves visible supply requirements of at least
43, 88 or 176 copies of \(Q\), respectively. These
counts include the one copy already supplied by
\(641^2\). The bounds apply before any factorisation of
the odd-layer recipient is attempted.

## Twenty-nine additional exponent exclusions

The [singleton layer replay](erdos1052-residual-641-square-five-seventeen-layers.py)
adds certified prime divisors to the
[exponent presieve](erdos1052-fermat-exponent-presieve.md).
For example, the three primes
\(61057\), \(5850913\), and \(8882554088935072214934259329121\)
have order 24 for \(Q\), so all three are required bases
whenever \(e\equiv12\pmod{24}\). The last prime has a
Pocklington certificate verified by modular exponentiation.
The other additions are verified by trial factorisation and
exact order checks.

Known primes each consume a row. Each unrepresented order
layer needs a further row, and one separate row is reserved
for the \(5\bmod8\) parity requirement. The replay rejects
14 exponents by counting these rows and 15 by bounding the
abundance from above with exact rational arithmetic. The
additional checks leave 810 of the presieve's 839 exponents.
