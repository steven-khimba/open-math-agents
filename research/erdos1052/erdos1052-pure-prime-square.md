# Pure negative layers and prime-square indices

Write the dyadic exponent as \(a=km\), with \(k\) a power of
two and \(m\) odd. For a layer at an odd index \(d>1\), put
\(b=d/\operatorname{rad}(d)\) and \(B=kb\). If its cyclotomic
error is negative and it has no odd return, then \(315\mid b\)
whenever \(4\mid k\). No such layer is pure for any power
of two \(k\) from 4 through 8192. In particular every prime-power layer spends an
odd return when \(k\ge4\). These results allow any number
of terminals.

## What the first dyadic scales must contain

Put \(x=2^B\) and let \(A\) be the simple abundance of the layer.
The [pure negative-layer estimate](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index)
gives
\[
 \log(1+1/x)-2/x^3\le\log A<\log(1+1/x).
\]
The log bound also holds at \(x=16\). In the Möbius expansion the
first term is \(-\log(1+1/x)\), the next nonzero term is positive,
and its absolute size exceeds the sum of all the subsequent
terms. The absolute size of the remainder after the first term
is at most \(x^{-3}/(1-x^{-2})\).
In particular \(x\log A<1\) and \(x\log A\ge 1-1/x\) for the
values of \(x\) used below. Every simple prime in the layer
exceeds \(x\), since \(A<1+1/x\).

For \(B\ge8\), the same negative-layer estimate forces terminal
\(2x-1\) and its parent \(4x-3\) when \(B\) is even. Each other
terminal is \(2^j x-1\), where \(j\ge3\) is odd and \(B+j\) is
prime. Before any merge, an upward unary edge has the form
\[
 p\longmapsto 2^u p-1.
\]
The dyadic cost \(u\) is odd because both simple vertices are
1 modulo 3. No vertex or successor can be divisible by an odd
prime below \(x\), since all vertices exceed \(x\) and the layer
is pure.

Mark one child at each nonterminal vertex. The marked edges
partition the forest into disjoint upward paths starting at
the terminals. An upward edge along a marked path may enter
a parent with other children, but its prime is still at least
twice the preceding prime minus one. For each path, keep only
the portion preceding its first merge and with cumulative
exponent \(e\le H\), starting with \(e=j\) at its terminal.
Every vertex in this portion has form \(2^e x-C\) with
\(1\le C<2^e\). At a unary edge of cost \(u\), the offset changes
to \(2^u C+1\). This exact form lets us exclude composite values
and forbidden successor factors by modular tests.

Let \(U=2^H\), and let \(n\) be the number of paths with a visible
portion. Give a visible vertex with exponent \(e\) weight
\(2^{-e}\) and write \(s/U\) for the sum of the visible weights.
The normalized log abundance of that vertex is at least
\(2^{-e}\), by \(\log(1+1/p)\ge1/(p+1)\), and at most
\(2^{-e}x/(x-1)\).

For \(x\ge2U\), the first omitted vertex in a visible path is
at least \(2^{H+1}(x-1)+1\). A unary jump beyond \(H\) has this
bound from its affine form. A merge has prime at least
\(2x^2-1\), which is at least as large. The upward log tail
from a first omitted prime \(p\) is at most \(2/(p-1)\), by
telescoping the lower bound \(p_{\rm next}\ge2p-1\).
Thus each visible path contributes at most \(x/(U(x-1))\)
to the omitted normalized tail. The entirely unseen terminal
paths have odd \(j>H\) and contribute at most
\[
 \frac{x}{x-1}\sum_{\substack{j>H\\j\ {\rm odd}}}2^{1-j}
 \le \frac{2x}{U(x-1)} .
\]
Any merge shared by several descendant paths belongs to only
one marked path. Truncating the others and giving each its own
tail allowance can only increase the bound.

Consequently
\[
 \frac{s}{U}\le x\log A
 \le \frac{x}{x-1}\frac{s+n+2}{U}.
\]
The strict upper bound \(x\log A<1\) gives \(s<U\). If
\(s+n+2\le U-1\), the displayed upper bound is less than
\(1-1/x\) for \(x\ge2U\), since \(x^2/U>2x-1\).
So any pure layer must have a profile satisfying
\[
 s<U\le s+n+2.
\]

## The dyadic cost of a pure tree

In a pure negative layer with \(B\ge8\), let \(r=\operatorname{rad}(d)\)
and \(f=\varphi(r)\). The cyclotomic factor is \(\Phi_{2r}(x)\),
since \(\Phi_{2d}(Y)=\Phi_{2r}(Y^b)\). The total dyadic cost is
\(k\varphi(d)=Bf\). Each terminal exceeds \(x\) and has a power of
two as its successor, so its cost is at least \(B+1\). Thus the
number of terminals is at most \(\lfloor Bf/(B+1)\rfloor<f\).

Write each tree as an integer polynomial evaluated at \(x\).
A terminal of cost \(B+e\) has polynomial \(2^eX-1\).
An internal vertex of cost \(u\) has polynomial
\(2^u\prod_j P_j(X)-1\), where the \(P_j\) are its children's
polynomials. A subtree with \(L\) terminals and total cost \(C\)
has degree \(L\) and leading coefficient \(2^h\), where
\(h=C-BL\). In particular \(h\ge1\) and it increases by at
least one from any child to its parent.

For a subtree polynomial \(P\), the sum of absolute
coefficients satisfies \(\|P\|_1\le2^{h+L}-1\).
At a terminal this is \(2^e+1\le2^{e+1}-1\). At a
parent the coefficient norm is at most
\(2^u\prod_j\|P_j\|_1+1\). By induction the product is at
most \(\prod_j(2^{h_j+L_j}-1)<2^{\sum_j(h_j+L_j)}\).
These are integers, so multiplying by \(2^u\) and adding
one still leaves at least one unit of slack.

The root prime \(p=P(x)\) divides \(\Phi_{2r}(x)\), so the
polynomials share a root modulo \(p\) and \(p\) divides their
integer resultant. This resultant is nonzero because the
cyclotomic polynomial is irreducible of degree \(f>L\). Its
roots have absolute value one, so the product formula for the
resultant gives
\[
 x^L < p \le \left|\operatorname{Res}(\Phi_{2r},P)\right|
 < 2^{f(h+L)}.
\]
The strict lower bound follows from the terminal values and the
fact that each parent is at least the product of its children.
Thus every root tree satisfies \(h>(B/f-1)L\).
This bound allows any number of forks.

If \(f\ge4\), the whole layer has at most \(f-2\) terminals.
To exclude \(f-1\), take the product \(Q\) of all root
polynomials. At \(f-1\) terminals its leading coefficient is
\(x\) and its degree is odd. The constant of each subtree has
sign \((-1)^L\) and absolute value strictly below its leading
coefficient. To see the strict bound, write \(A_j\) for the
children's leading coefficients and \(c_j\) for their absolute
constants. The difference between the parent's leading coefficient
and absolute constant is
\[
 2^u\Bigl(\prod_j A_j-\prod_j c_j\Bigr)+(-1)^L.
\]
At a terminal the difference is \(2^e-1\ge1\). At a unary
parent a difference of one requires cost one and a child with
difference one. At a fork the product difference is at least
\(A_1A_2-(A_1-1)(A_2-1)\ge3\), since \(A_j\ge2\) and
\(c_j\ge1\). The same product estimate applies when combining
multiple roots. Hence the full forest can have difference one
only for a single unary tree with one terminal. But \(Q(x)\)
equals \(\Phi_{2r}(x)\equiv1\pmod{x}\), and \(-x<Q(0)<0\).
It follows that \(Q(0)=1-x\), giving difference one with
\(f-1\ge3\) terminals, a contradiction.

## Replay and consequences

The [certificate](erdos1052-pure-prime-square.py) checks these
integer inequalities at \(H=12\) by enumerating the possible
visible sections. It includes the two compulsory vertices,
then allows each other terminal at most once and allows any
valid unary section from it. It does not impose disjointness
between different candidate sections, which only enlarges
the set of profiles tested.

The vertex moduli are \(3,5,7,11,13,19,29,37,113,421\), and the
terminal exponent moduli are \(3,5,7\). The tests depend only
on \(B\) modulo 1260. Among all residues divisible by 4, only
the zero residue survives. Hence \(315\mid b\) when \(4\mid k\).
This covers \(B\ge13\), where \(x\ge8192\).
For \(B=12\), the replay uses \(H=11\) and excludes the residue.
For \(B=8\) the compulsory Mersenne exponent would be 9. For
\(B=4\), the log bound places \(A\) strictly within the certified
pure no-3 gap \([1.060,1.142)\). This completes the claim for
all \(k\ge4\).

At \(k=4\) and \(k=8\), odd \(b\) divisible by 315 gives
\(B\equiv1260\pmod{2520}\) and
\(B\equiv2520\pmod{5040}\), respectively. The replay excludes
the first residue at \(H=12\) by adding modulus 17. It excludes
the second at \(H=20\) using vertex moduli \(7,19,31,127,181,257\).
The lower bounds on \(B\) in these two cases are well above
the required cutoffs \(H+1\).

## Extending the cutoff for larger dyadic parts

For each remaining \(k\), odd \(b\) divisible by 315 gives the
single residue \(B\equiv315k\pmod{630k}\). The larger-cutoff
replay checks this residue with every prime below 2000 whose
base-2 order divides \(630k\), together with \(2^k+1\).
The latter modulus works whether or not it is prime: it is odd,
below \(x\), and divides \(2^{630k}-1\). If it divides a vertex or
its successor, a forbidden odd divisor below \(x\) follows.
All auxiliary tests therefore apply throughout this residue.

The search processes successive exponents \(e\) through \(H\).
At a step each existing path can stay dormant or advance to an
allowed vertex at \(e\). An allowed terminal at \(e\) can also
be added once. This gives every visible profile used above.
As soon as a partial profile reaches \(U\) visible units it
can be discarded.

For the other direction, bound each visible path independently.
An eligible first advance at exponent \(t\) contributes
\(2^{H-t}\) units to the visible sum. Every later first advance
has exponent at least \(t+2\), because the edge cost is odd.
Even awarding one vertex at each exponent from \(t+2\) through
\(H\) and a full unit for the path beyond the cutoff gives at
most \(2^{H-t-1}\) units. Thus greedily taking the earliest
eligible step bounds the continuation from above, with one
unit when no advance remains. For each potential unborn
terminal at scale \(e\le H\), allow a vertex at every scale
from \(e\) to \(H\) and a full tail unit. This bounds its
contribution by \(2\cdot2^{H-e}\) units.

The replay also uses the terminal spacing proved below.
The second terminal must start at the first missing scale
on the compulsory path and at most \(2k-1\). While the
third terminal is absent, its upper spacing bound limits
the current scale. The first two stems must occupy each
scale through two before the current one exactly once.
Their unary offsets encode their occupied scales as bits,
so the replay checks this occupancy directly. Once exactly three
stems have begun, the [fourth-terminal spacing bound](#forcing-an-early-fourth-terminal)
also limits the current scale whenever \(k<2^{15775}\).

Let \(S\) be the current visible sum plus all of these integer
upper bounds. For the even horizons used here, completely
unseen terminals add at most \(4/3\) units before the factor
\(x/(x-1)\) in the log bound. If \(S+1<U\), integrality gives
\(S\le U-2\). The upper bound on \(x\log A\) is then at most
\((1-2/(3U))x/(x-1)<1-1/x\) for \(x\ge 8U\).
The verifier checks this size condition and the modular
periods before searching.

At each search step the same inequality applies at any even
cutoff between the current scale and the final horizon. The
verifier uses the nearest even cutoff at least 24 scales ahead,
clipped at the final horizon. The integer deficit before scale
\(e\) is \(2^{e-1}\) times one minus the visible weight.
If scale \(e\) is added to \(c\) paths, the next deficit is
exactly twice the old deficit minus \(c\). This arithmetic
avoids carrying an integer with the width of the final horizon
in the search state.

The following rows exhaust with no surviving profile.

| \(k\) | \(H\) | Visited states |
| ---: | ---: | ---: |
| 16 | 40 | 45 |
| 32 | 76 | 87 |
| 64 | 144 | 188 |
| 128 | 272 | 395 |
| 256 | 528 | 821 |
| 512 | 1040 | 1,629 |
| 1024 | 2064 | 3,263 |
| 2048 | 4112 | 6,674 |
| 4096 | 8208 | 13,770 |
| 8192 | 16400 | 28,481 |

## A second terminal close to the first

For every \(k\ge4\), a pure negative layer must contain a second
terminal \(2^j x-1\) with odd \(3\le j\le2k-1\).
The modulus-1260 screen implies \(315\mid b\), so \(B\ge315k\).
Set \(H=2k-1\) and \(U=2^H\). In particular \(x\ge8U\).

Suppose the compulsory terminal \(2x-1\) is the only one visible
through \(H\). A path that occupies every scale from 1 to \(H\)
must use unary edges of cost one, because merges are beyond the
cutoff and consecutive scales differ by one. Its vertex at scale
\(e\) would be \(2^e(x-1)+1\). Since \(b\) is odd, the odd
modulus \(2^k+1\) gives \(x\equiv-1\), so it divides
\(2^H(x-1)+1\equiv1-2^{2k}\). The putative vertex is larger
than the modulus and therefore composite.

The total visible weight on that path is at most \((U-2)/U\):
the sum with all scales present is \((U-1)/U\), and at
least one unit is missing. Its far tail contributes at most
one unit before the factor \(x/(x-1)\). Since \(H\) is odd,
each unseen terminal starts at an odd offset at least \(H+2\),
and their path bounds contribute at most \(2/3\) units in
total. Hence
\[
 x\log A\le \frac{x}{x-1}\left(1-\frac{1}{3U}\right)
 <1-\frac1x.
\]
The strict inequality follows from \(x\ge8U\). This contradicts
the lower bound on the normalized abundance, proving the claim
without a final cutoff on \(k\).

## A long stem before the first fork

For every \(k\ge4\), some subtree with exactly one terminal
has excess cost \(h_v\ge B+12\). The bound is uniform in
\(f=\varphi(\operatorname{rad}(d))\).

First the compulsory path from \(2x-1\) occupies all scales
from 1 through 10, with unit cost at each step. Set
\(H=11\) and \(U=2^{11}\). Since \(315\mid B\), the
Mersenne exponents \(B+3,B+5,B+7,B+9\) are composite.
So the only possible additional visible terminal is at
scale 11. All vertices are 1 modulo 3, since a prime
2 modulo 3 would supply a factor of 3 forbidden in this
pure layer. A unary edge therefore has odd cost.
If the compulsory path misses a scale at most 9, it
loses at least four visible units. If it first misses
scale 10, it also misses scale 11 because the step from
9 to 11 would have even cost. Either way its visible
weight is at most \((U-4)/U\). The possible extra
visible terminal adds one unit and the two visible
tails add at most two. Unseen terminal paths beyond
11 add at most \(2/3\) units. The resulting bound is
again \(x\log A\le x(1-1/(3U))/(x-1)<1-1/x\), a
contradiction. Merges are above the visible cutoff, so
the first ten vertices have polynomials \(2^eX-(2^e-1)\)
for \(1\le e\le10\).

Every zero \(z\) of a tree polynomial lies in
\(\lvert z-1/2\rvert<1/2\). Outside that disk each terminal
polynomial has absolute value at least one, since the disk
\(\lvert2^e z-1\rvert<1\) is contained in it for \(e\ge1\).
The parent recurrence \(2^u\prod_jP_j(z)-1\) preserves the
lower bound one. In particular \(\operatorname{Re}z>|z|^2\).
Let \(z_i\) be the zeros of the full forest polynomial \(Q\),
including multiplicity, and put \(S_n=\sum_i z_i^n\).
Write \(-\alpha\) and \(E\) for the first two coefficients below
the leading one in the monic normalization of \(Q\).
Then \(\alpha=S_1>0\), and \(S_2=\alpha^2-2E\). All \(S_n\) are real
by conjugation, and \(\lvert S_n\rvert\le \alpha\) for \(n\ge2\)
by the disk bound.

The leading coefficient of \(Q\) is \(x^{f-L}\) for \(L\)
terminals. Set \(y=1/x\) and \(R=Q(x)/x^f\).
Taking logarithms of the root product gives
\[
 -\log R = \alpha y + S_2 y^2/2 + \varepsilon,\qquad
 |\varepsilon|\le \frac{\alpha y^3}{3(1-y)}.
\]
From the cyclotomic product for a negative layer,
\[
 -\log R=\log(1+y)+\delta,\qquad
 |\delta|\le\frac{y^3}{1-y^2}.
\]
The terms other than \(\log(1+y)\) have odd indices at least
three. In particular \(\lvert-\log R-y\rvert<y^2\) for
\(y\le1/256\). The root product also gives
\(\lvert-\log R-\alpha y\rvert\le \alpha y^2/(2(1-y))\), whence
\(1-2y\le \alpha\le1+2y\). Comparing the second-order terms
now yields
\[
 \frac{1-\alpha}{y}=\frac{1+S_2}{2}+\theta,\qquad |\theta|<2y.
\]
Indeed the error in \(\log(1+y)-y+y^2/2\) is at most \(y^3/3\).

For each terminal \(i\), let \(a_i\) be the sum of
\(2^{-h_v}\) on its stem of one-terminal subtrees and let
\(s_i\) be the largest excess on that stem. The polynomial
recurrence gives \(\alpha=\sum_i a_i\). Its second coefficient is
\[
 E=\sum_{i<j}a_i a_j-\sum_{v:\,L_v=2}2^{-h_v}.
\]
The first coefficient adds across children and takes another
\(-2^{-h_v}\) at degree one. The second coefficient adds the
products of first coefficients from distinct children and
subtracts \(2^{-h_v}\) at degree two. This yields the formulas
also for terminals and for the product over forest roots.

In particular \(S_2=\alpha^2-2E\) equals
\(\sum_i a_i^2+2\sum_{v:L_v=2}2^{-h_v}\). The compulsory
stem includes the first ten scales, so one \(a_i\) is
at least \(1-2^{-10}\). It follows that
\[
 \frac{1-\alpha}{y}> 1-2^{-10}+2^{-21}-2y>1-2^{-10}.
\]

For a fixed pair of terminals, the vertices with exactly that
pair as descendants form a chain, if any. Its first excess is
at least \(s_i+s_j+1\) and the excesses strictly increase,
so its contribution subtracted from \(E\) is at most
\(2^{-s_i-s_j}\le a_i a_j\). For the compulsory terminal
\(i\), \(a_i\ge3/4\) and \(s_i\ge2\) from the first two
vertices. For the second terminal \(j\) proved above, write
\(t\le2k-1\) for its offset. Then \(a_j\ge2^{-t}\) and
\(s_j\ge t\), so this pair alone contributes at least
\(2^{-t-1}\ge2^{-2k}\) after subtraction. Consequently
\[
 \frac{1-\alpha}{y}
 <\frac{1+(1+2y)^2}{2}-2^{-2k}+2y
 < 1+5y-2^{-2k}<1,
\]
where \(B\ge315k\). Let \(\lambda\) be the least odd prime
not dividing \(B\). Every odd offset \(3\le j<\lambda\)
shares a prime divisor with \(B\), making \(B+j\)
composite. The second terminal gives \(\lambda\le2k-1\).
With odd cutoff \(\lambda-2\), only the compulsory
terminal is visible. A missing scale would leave at most
\(2^{\lambda-2}-2\) visible units. Its one visible tail
and the unseen paths add at most \(1+2/3\) units, so the
abundance bound forces the main stem to occupy all
those scales. It therefore reaches every scale through
\(H=\max(10,\lambda-2)\). Using
\(a_0\ge1-2^{-H}\) in the lower bound on \(S_2\) gives
\((1-\alpha)/y>1-2^{-H}\).

### The first missing scale and the terminal cap

Let \(K\) be the first missing scale of the compulsory
stem. Then \(H<K\le2k-1\), because the unit-cost path
would otherwise reach the composite vertex at \(2k-1\).
Odd edge costs mean the stem also misses \(K+1\). Put
\(q=2^{-K}\) and \(s=1-a_0\), so \(3q/2\le s\le2q\).
The other stems have total weight
\(\beta=\alpha-a_0\), and \(3q/2-y<\beta<2q\) since
\(0<(1-\alpha)/y<1\). An additional terminal at offset
less than \(K\) would alone contribute at least \(2q\).
If \(K\) were even, the other stems would start at odd
offsets at least \(K+1\) and could contribute at most
\(4q/3\) in total. If \(K\) were odd but lacked a
terminal, their offsets would start at \(K+2\) with
total at most \(2q/3\). Both bounds follow by summing
\(2^{1-j}\) over the possible odd offsets \(j\), since
each stem has strictly increasing excess and each
terminal occurs only once. Thus \(K\) is odd and is
exactly the offset of the second terminal.

The second power sum further relates this first missing
scale to the high excesses. The two-terminal corrections
among the noncompulsory stems and their squared weights
sum to at most \(\beta^2\), by the pair bound above.
The one possible two-terminal chain containing the
compulsory terminal contributes at most
\(2^{1-s_0}\beta\). As \(s_0\ge K-1\), this yields
\[
 0\le S_2-a_0^2\le\beta^2+2^{1-s_0}\beta\le12q^2.
\]
Write \(\eta=(1-\alpha)/y\). From the logarithm estimate,
\(1-\eta\) differs from
\(s-\bigl(s^2+S_2-a_0^2\bigr)/2\) by less than \(2y\).
Consequently \(q<1-\eta<2q\), since \(K\ge11\) and
\(B\ge315k\). So \(1-\eta\) is not a power of two.
We already have \(0<1-\eta<2^{-H}\). If every
one-terminal excess were at most \(B+H+1\), then
\(1-\eta\) would be a multiple of \(2^{-(H+1)}\).
The only such multiple in the interval is a power
of two. Thus some excess is at least \(B+H+2\), in
particular at least \(B+12\) and \(B+\lambda\).

If the layer attains the terminal cap \(L=f-2\),
the total excess cost is \(B(f-L)=2B\). Only one
one-terminal stem can reach beyond \(B\), since distinct
stems have disjoint costs. Such a stem exists by the
long-stem bound. The part of \(\alpha\) through excess
\(B\) is a multiple of \(y\), and its finite tail on the
single long stem is less than \(y\). Since
\(\alpha=1-\eta y\) with \(0<\eta<1\), the truncated sum
is exactly \(1-y\). Its odd coefficient in units of
\(y\) requires a vertex at excess \(B\) on that stem.
If its next edge has cost \(u\), the tail in units of
\(y\) lies in \([2^{-u},2^{1-u})\). This tail equals
\(1-\eta\), which lies strictly in
\((2^{-K},2^{1-K})\), so \(u=K\). Its cost is exactly the offset of the
second terminal.

### A terminal count using the forest constant

The same argument also gives
\[
 B(f-L-1)>
 \frac{L-1}{2}\bigl(H+\log_2(L-1)\bigr)+\log_2(1-2^{-B}).
\]
In particular a layer at the terminal cap \(L=f-2\)
must spend at least this much of its reduced exponent
\(B\) on the other \(L-1\) terminals.

The forest constant satisfies \(Q(0)\equiv1\pmod{x}\)
and \(\lvert Q(0)\rvert>1\). The compulsory vertex at
scale 2 has constant \(-3\), and the absolute constant
of an ancestor is at least the product of those of
its children, by the recurrence and the signs of the
constants. Thus \(\lvert Q(0)\rvert\ge x-1\).

The compulsory vertex at scale \(H\) has the real zero
\(1-2^{-H}\). Every ancestor has value \(-1\) at a
child's real zero and positive value at 1, so the root
polynomial of that tree has a real zero at least
\(1-2^{-H}\). The other \(L-1\) zeros have sum of squared
moduli less than \(2^{-H}\), since \(|z|^2<\operatorname{Re}z\)
and \(\alpha<1\). The geometric mean bound and the
leading coefficient of \(Q\) therefore give
\[
 x-1\le |Q(0)|<
 x^{f-L}\left(\frac{2^{-H}}{L-1}\right)^{(L-1)/2}.
\]
Taking base-2 logarithms proves the inequality.

### Exactly two terminal stems

Suppose a pure negative layer has exactly two terminals.
The two stems together occupy each excess scale from 1
through \(B-1\) exactly once. Otherwise let \(i\) be the
first scale in that range that is not occupied once.
It cannot be occupied twice, since then the weight
through \(i\) alone is 1 and \(\alpha<1\). If neither
stem occupies \(i\), the maximum possible weight through
\(i-1\) and after \(i\) is also 1. Since
\(\alpha>1-y\), both stems must occupy every scale from
\(i+1\) through \(B\): a single missed contribution
in that range costs at least \(y\). But the stem at
\(i-1\) cannot extend to \(i+1\) by a cost-two unary
edge. This proves the claimed occupancy.

Every completed pair of consecutive scales \((2t-1,2t)\)
in this range belongs to one stem. The first run of the
compulsory stem has even length \(K-1\). Every later
completed run before a return to the other stem must
also have even length, since that return has odd cost.
These facts fix the parity of all switches after both
stems are present.

The compulsory stem cannot resume after just one,
two, three or four pairs on the second stem. Its last
vertex before the switch has polynomial
\(2^{K-1}(X-1)+1\), which evaluates to 1 modulo
any prime whose base-2 order divides 1260, since
\(1260\mid B\). On returning after \(r\) pairs, the
two new vertices would be \(2^{2r+1}-1\) and
\(2^{2r+2}-3\) modulo every such prime. The first
or second of these is divisible by 13, 31, 127
and 7 at \(r=1,2,3,4\), respectively. Thus the
second stem has at least its first eight vertices,
all at consecutive scales \(K,\ldots,K+7\).

Those vertices are \(2^{K+j}x-2^{j+1}+1\) for
\(0\le j\le7\). Neither a vertex nor its successor
can be divisible by 11, 5, 13, 37, 29, 113, 127 or
421, whose base-2 orders divide 1260. The
[residue replay](erdos1052-pure-prime-square.py) checks
these eight conditions across all odd residues of \(K\)
and leaves only \(K\equiv1\pmod{1260}\). As \(K\ge11\),
this forces \(K\ge1261\). We use the congruence as
the first step of an unbounded doubling argument.

The same residue test propagates to later switches as long
as eight further scales are covered through \(B-1\).
At the first switch the compulsory stem has residue 1
modulo all the primes used above, including the four
return obstructions. Once the second stem starts at
\(K\equiv1\pmod{1260}\), it also has residue 1
throughout its initial run. At any later switch, if the
resuming stem was idle for \(S\) scales, its first vertex
has residue \(2^{S+1}-1\). The stem giving way has residue
1 and cannot return after just one through four pairs,
by the same four obstructions. The resuming stem
therefore supplies all of the next eight covered scales.
Apply the residue test with \(K=S+1\) to get
\(1260\mid S\). This restores residue 1 at the new
active stem and proves the propagation. In particular
every completed run whose successor starts at least
eight covered scales before the end has length divisible
by 1260.

### Exclusion by doubling the switch period

No pure negative layer at \(k\ge4\) has exactly two
terminals. Work through a cutoff \(D_0\) of consecutive
single occupancy, with only the first two terminals
present. For exactly two terminals we may take
\(D_0=B-1\). Suppose every completed block whose next
switch starts by scale \(D_0-w\) has length divisible
by \(P\), with \(P\mid B\) and \(P\mid K-1\). We start
with \(P=1260\), \(w=7\), provided \(K+7\le D_0\),
using the residue test and \(1260\mid B\).

Write \(E=2^{v_2(P)}\), so \(P=315E\), and set
\(F=2^E+1\). This odd modulus satisfies
\(2^E\equiv-1\pmod F\). As \(P\mid B\), we have
\(x\equiv\pm1\pmod F\). The initial compulsory block
has at least \(P\) consecutive vertices of the form
\(1+2^e(x-1)\). If \(x\equiv-1\), its vertex at
\(e=2E-1\le P\) is divisible by \(F\) and exceeds
\(F\). This contradicts primality regardless of
whether \(F\) is prime. Hence \(x\equiv1\pmod F\)
and \(2P\mid B\).

Now consider switches at scales \(t\le D_0-(w+2E-2)\).
Each new block supplies at least \(2E-1\) consecutive
scales. An earlier switch would itself meet the old
buffer, forcing the intervening length to be divisible
by \(P\). Induct through the switches modulo \(F\).
The first stem has residue 1 throughout its initial
block. A resuming stem last had residue 1 before
its idle block, of length \(S\). At the first
switch the unused stem has virtual value \(x\equiv1\)
at scale zero. The first \(2E-1\) consecutive
vertices in the new block therefore have residues
\(1+2^j(2^S-1)\), starting at \(j=1\).
By the old switch condition, \(P\mid S\), so
\(2^S\equiv\pm1\pmod F\). The negative sign would
give a composite vertex at \(j=2E-1\). Thus
\(2^S\equiv1\), which forces \(2P\mid S\) and
restores residue 1 throughout the block.

The new period is \(2P\), with buffer \(w'=w+2E-2\).
After \(j\) doublings the buffer is \(2E-1-2j\), where
\(E\) is the dyadic part of the current period. At a
doubling we therefore have \(w'<4P/315\). If
\[
 D_0\ge K+\max\left(7,\left\lfloor\frac{4(K-1)}{315}\right\rfloor\right),
\]
the first switch meets every new buffer, since the current
period divides \(K-1\) and so is at most \(K-1\). The
induction would make \(K-1\) divisible by every
\(1260\cdot2^j\), a contradiction. In the two-terminal
case the displayed condition follows from \(K\le2k-1\)
and \(B\ge315k\).

### Before the third terminal

For any pure negative layer at \(k\ge4\), let \(T\) be
the third terminal's offset. The two-terminal exclusion
and the second-terminal bound ensure that \(T\) exists.
It satisfies
\[
 T\le K+\max\left(8,1+\left\lfloor\frac{4(K-1)}{315}\right\rfloor\right).
\]

In fact the first two stems give single occupancy through
\(D_0=\min(T-2,B-3)\). Suppose \(i\le D_0\) is the first
exceptional scale. It is empty because a double would
already give weight 1. As \(K\) itself is occupied once,
both stems have begun before \(i\). Compare the first
two stems' weights with the upper bound obtained by
occupying each earlier scale once and every scale after
\(i\) twice. This upper bound is exactly 1.

If \(i\) is even, the first two stems lose at least
\(2^{-i-1}\), since the stem at \(i-1\) cannot take
\(i+1\) by a cost-two step. The remaining terminal
offsets are distinct odd integers at least \(i+3\),
and each stem starting at \(j\) contributes at most
\(2^{1-j}\). They restore at most \(2^{-i}/3\) in total.
If \(i\) is odd, both prior stems last end at even
scales by the pair rule, so neither can take the even
scale \(i+1\). They lose at least \(2^{-i}\), and the
later stems start at odd offsets at least \(i+2\),
restoring at most \(2^{1-i}/3\). In either case the
deficit exceeds \(y=2^{-B}\) for \(i\le B-3\), contrary
to \(\alpha>1-y\).

If \(T\) exceeded the displayed bound, this cutoff would
meet the doubling condition. The bound \(B\ge315k\)
ensures that \(B-3\) also meets it. As the doubling
only inspects the covered scales, its contradiction
applies again and proves the bound on \(T\).

With exactly three terminals, consider the first scale
\(i\le B-3\) for which the occupancy of the one-terminal
stems is not one. If the third terminal starts strictly
later than \(i\), then \(i\) is even and unoccupied.
Scale \(i+1\) is occupied twice, by the new terminal
and the stem that did not supply scale \(i-1\).

Before \(i\) the weight is \(1-2^{1-i}\).
A double at \(i\) would already give weight at
least 1, so that scale is unoccupied. The first
two stems could recover the missing weight only by
occupying every later scale twice. But the stem at
\(i-1\) cannot take \(i+1\) by a cost-two edge. This
loses at least \(2^{-i-1}\) from the two-stem maximum.
A third stem that starts after \(i+2\) could restore
at most \(2^{-i-2}\), leaving the total below
\(1-y\).

If \(i\) is odd, the completed pairs before \(i\)
put the last occupied scales of both earlier stems
at even positions. Neither can take the even scale
\(i+1\), and the third terminal, which starts at an
odd position, can restore at most \(2^{-i-1}\) from
\(i+2\) onward. This again leaves too much missing.
Thus \(i\) is even and the third terminal starts at
\(i+1\). If it were alone there, all three stems
would have to occupy every scale from \(i+2\)
through \(B\) to get within \(y\) of 1. Yet the
previously idle stem ended at an even position
among the completed pairs and cannot extend to
the even position \(i+2\). Hence it must occupy
\(i+1\) alongside the third terminal.

### Exactly three terminal stems

The [three-stem replay](erdos1052-pure-three-stem.py)
leaves two types of initial arrangement. If \(T-K\le8\),
then \(T=K+2\) and \(K\equiv1259\pmod{1260}\). If
\(T-K\ge10\), then \(K\equiv1\pmod{1260}\) and
\(T\equiv1\) or \(1259\pmod{1260}\). The doubling
argument below rules out the close case and the later
case with \(T\equiv1259\). The only remaining type
therefore has \(T-K\ge1260\), with both offsets
1 modulo 1260.

For the replay, let \(c_e\) count the one-terminal stems
occupying scale \(e\). At each scale before \(B\), the
scaled deficit
\[
 2^e\left(1-\sum_{h\le e}c_h2^{-h}\right)
\]
is a positive integer at most three. Positivity follows
from \(\alpha<1\). Each of the three finite tails
contributes less than \(2^{-e}\), and
\(\alpha>1-2^{-B}\), giving the upper bound. The replay
doubles the deficit and subtracts the number of stems
advanced. It tests the odd cost of each advance and
rejects a vertex or its successor divisible by a listed
prime. The orders of 2 at those primes divide 1260, so
the costs may be reduced modulo 1260.

For the close gaps the state at \(K\) has scaled deficit
one. The compulsory stem last appeared at \(K-1\)
with residue 1 at each tested prime, and the second
terminal appeared at \(K\). The third terminal must
enter at \(T\). The replay covers the next 56 scales.

For the later gaps, there is single occupancy through
\(T-2\), so every switch through \(T-9\) meets the
seven-scale buffer. In particular \(K\equiv1\pmod{1260}\)
and each completed block up to that point has length
divisible by 1260. At \(T-9\) both stems have residue 1
at their last occupied scales. The inactive stem last
appeared at a scale divisible by 1260. The replay uses
that residue for its timestamp, which preserves every
later cost parity and power-of-two residue. It then
covers the scales through \(T+40\), forcing the third
terminal at \(T\). Both horizons are below \(B\) by
the bounds on \(K,T\) and \(B\ge315k\).

#### Removing the two-scale branch

In the close case the replay pins the second stem
at \(U,U+1\) for \(U=K\), and the third stem at
\(U+2,U+3\). In the case \(T\equiv1259\) with a
later third stem, it pins the third stem at \(U,U+1\)
for \(U=T\), with the formerly idle stem resuming
at \(U+2,U+3\). There is also one arrangement
when the later third stem has \(T\equiv1\pmod{1260}\):
the old idle stem occupies \(U,U+1\) for \(U=T-2\),
then the third stem starts at \(U+2,U+3\).
In all three arrangements there is single occupancy
before \(U\), and every normal switch before \(U\)
is 1 modulo 1260.

The stem at \(U,U+1\) has residue \(-2\) at the
latter scale modulo every test prime. It supplies
no further vertices through \(B-16\). To see this,
start after the pair \(U+2,U+3\), with scaled deficit
one. The active stem has residue 1. The idle stem
last appeared at phase \(1258\) with residue 1, and
the stem at \(U+1\) last appeared at phase zero
with residue \(-2\). For each odd phase, the replay
tests all ways to fill the next pair and continue
through 14 scales. A surviving pair lies wholly
on the active stem or wholly on the idle stem.
The latter requires phase 1259. In either case
the state conditions persist for the next pair.
This gives single occupancy on the two continuing
stems, with switches at phase 1259, through
\(B-16\).

We now double a period \(P=315E\), starting at
\(P=1260\), with \(E\) a power of two. We maintain
\(P\mid B\) and \(P\mid U+1\), and ordinary switches
before and after the two special scales have phases
1 and \(-1\) respectively modulo \(P\). Before \(U\),
every block has length at least \(P-2\), since the
last block runs from phase 1 through \(U-1\).
The first post-switch block starts at \(R=U+2\),
at phase 1. It also has length at least \(P-2\)
before an ordinary switch at phase \(-1\), or
until the end of the relevant buffer.

Use the modulus \(2^E+1\). The initial compulsory
run first forces \(2P\mid B\), using the collision
at scale \(2E-1\le P-2\) as before. Each pre-switch
run then forces its idle length divisible by
\(2P\), and each start is 1 modulo \(2P\).
Let \(j\) denote the last pre-switch start. The
stem occupying \(R\) last appeared at \(j-1\).
When it is a new terminal at \(R\), it has instead
virtual scale zero and we use \(j=1\).
Its idle length is \(R-j\), congruent
to \(U+1\) modulo \(2P\). The first \(2E-1\)
vertices of its block force the positive sign
modulo \(2^E+1\), giving \(2P\mid U+1\).

The first ordinary switch after \(R\) resumes
the stem that last occupied \(U-1\), so its idle
length is its start minus \(U\). This is divisible
by \(P\) by the old alignment. The same collision
test forces divisibility by \(2P\), hence phase
\(-1\) for the switch. Later ordinary switches
use the differences of their start scales, so
the alignment doubles throughout. As in the
two-terminal argument, each step adds \(2E-2\)
to the buffer. With initial buffer seven it is
less than \(4P/315\) at the next doubling.
The start \(R\) meets every new buffer, since
\(P\le U+1\), \(U\le5k\), and \(B\ge315k\).
The iteration forces the positive integer
\(U+1\) divisible by unbounded powers of two.
This excludes all three arrangements.

#### The remaining three-terminal case

If both offsets are 1 modulo 1260, the
two-colour prefix extends through \(T-2\),
at least 1,258 scales beyond \(K\).
Take each prime \(p\le1253\) for which 2 has
order \(p-1\) modulo \(p\). The initial run
forces \(p-1\mid B\), since otherwise it contains
a multiple of \(p\). Applying the same argument
across a switch needs only \(p-1\) consecutive
vertices, so the seven-scale buffer increases
to at most \(p+5\le1258\). It still covers the
first switch. Therefore \(p-1\mid K-1\) as well.

The exact replay identifies 78 such primes. Write
\(P_1\) for the least common multiple of 1260 and their
predecessors. It has 268 bits. This whole enlargement
also applies at each earlier switch. Indeed, all
switches before \(T\) have phase 1 modulo 1260,
so the last is at most \(T-1260\), within the enlarged
buffer for the cutoff \(T-2\). The occupied vertices
on both stems have residue 1 at each additional
test prime whose predecessor divides \(P_1\).
The dormant stem's last occupied scale is zero
modulo \(P_1\).

We can therefore repeat the modular replay from
\(T-9\) through \(T+80\) at three larger moduli for the
scale. Each is the least common multiple of 1260 and
the predecessors of the primes in one of these sets.
\[
 \{67,661,4621\},\qquad
 \{53,131,547,1171\},\qquad
 \{59,349,523,1741,2437\}.
\]
In each case the replay leaves phase 1 for \(T\).
Their combined period is 5,225,220 and divides
\(P_1\), so \(K\) has the same phase. This gives
\(T-K\ge5{,}225{,}220\), enough to apply the
primitive-order argument a second time with
primes through 100,001. These 3,603 witnesses give
a 15,776-bit common period dividing both \(B\)
and \(K-1\). Since \(K\le2k-1\) and \(k\) is a power
of two, we obtain \(k\ge2^{15775}\).

The last period contains 1,269 distinct odd prime
factors, including 3. Every one divides \(b=B/k\),
hence its square divides the odd part \(m\) of the
exponent. The divisors of the product of those
squares that omit 3 all spend binary transfer
by the
[divisor-count bound](erdos1052-semiprime-shapes.md#a-subquadratic-divisor-count-for-arbitrary-transfer).
Consequently this case requires
\(\Omega(D)\ge3^{1268}\).

Every preceding switch is at least 5,225,220 scales
before \(T\), because its start is 1 modulo \(P_1\).
Thus it also meets the second enlarged buffer.
At the original phase \(T\equiv1\), the finite
replay leaves two arrangements after ruling out
the two-scale branch. Either the third stem alone
starts at \(T\) in place of the previously active
one, or scale \(T-1\) is empty and the third and the
previously idle stems both start at \(T\).

In the latter arrangement the formerly active stem
last appeared at \(T-2\), and the scaled deficit at
\(T\) is two. Let \(P_2\) be the 15,776-bit period.
The old stem has residue 1 modulo \(2^g-1\) for
every odd prime \(g\mid P_2\). In fact \(P_2\mid B\)
and all its earlier idle lengths were multiples of
\(P_2\), so \(x\) and all vertices on its unary runs
have residue 1 modulo \(2^g-1\). A return with odd
cost \(c\) is impossible if some prime divisor \(g\)
of \(c\) divides \(P_2\), because the new vertex is
then divisible by \(2^g-1\) and exceeds it.
The least odd prime missing from \(P_2\) is 1,163.
Hence the earliest possible return is at \(T+1161\).

Until the old stem can return, both active stems
must occupy every scale. Skipping two vertices
would give deficit four. Skipping one would give
deficit three and force all three stems to occupy
the next scale and every later scale through \(B\).
The stem that just skipped a scale cannot do so
by a cost-two step. Thus the third stem runs
consecutively from \(T\) through \(T+1160\). For
a prime \(p\le1162\) with full base-2 order, these
vertices have residues
\(1+2^{j+1}(2^{B+T-1}-1)\). They can all be prime
only if \(p-1\mid B+T-1\). Since \(p-1\mid P_2\), it
also divides \(T-K\). The 73 full-order primes
in this range give a 244-bit divisor of \(T-K\)
in the vacancy case.

### Forcing an early fourth terminal

Let \(T_4\) be the fourth terminal offset when there are
at least four terminals. Unless both
\(k\ge2^{15775}\) and \(\Omega(D)\ge3^{1268}\), it satisfies
\[
 T_4 < T + \max\left(83,21+\left\lfloor\frac{4(T+1)}{315}\right\rfloor\right).
\]

Let \(D_3=\min(B-1,T_4-3)\). Through this cutoff, all
stems beyond the first three together have weight at
most \(\sum_{j\ge T_4,\,j\text{ odd}}2^{1-j}
=(8/3)2^{-T_4}\), because terminal offsets are distinct.
At every scale \(e\le D_3\), their contribution to the
scaled deficit is therefore at most \(1/3\). The first
three stems have scaled tail strictly below three, and
the error in replacing \(\alpha\) by 1 is at most \(1/2\)
in scale units. The integer deficit is consequently
still in \(\{1,2,3\}\). The same three-stem traces and
the pair invariant are valid through \(D_3\).

If \(T_4\) meets or exceeds the displayed cutoff,
then \(D_3\ge T+80\). The finite tests on the third
arrival all apply. In the two-scale branch the
continuing pair now has a cutoff of \(D_3-16\) instead
of \(B-16\). The doubling still reaches the first
post-switch block at \(R=U+2\): its required buffer is
strictly below \(4P/315\le4(U+1)/315\), with \(U\le T\),
and \(D_3\ge T+18+\lfloor4(T+1)/315\rfloor\).
The other checks use the unchanged two-colour prefix
through \(T-2\) and the finite traces through \(T+80\).
They give the same bounds on \(k\) and \(\Omega(D)\).
Here \(B-1\) meets both cutoffs because \(B\ge315k\)
and \(T\le5k\).

## Positive layers must spend transfer at even reduced exponent

A positive layer has no pure completion when \(B=kb\)
is even and at least four. Thus every positive layer
at \(k\ge4\) spends transfer. At \(k=2\) the same holds
for non-squarefree positive layers, since those have
\(B\ge6\).

Write \(g_d\) for the logarithm of the normalized
cyclotomic factor and \(x=2^B\). A pure positive layer
has abundance \(2\exp(-g_d)\). The leading term of
\(g_d\) is \(\log(1+1/x)\) and the remaining series
starts with the opposite sign. Each successive term
is smaller than the preceding term's remaining
geometric bound, so \(g_d\le\log(1+1/x)\). For
\(B\ge36\) even the lower abundance
\(2/(1+2^{-B})\) lies above the
[unconditional pure-forest gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests).

For even \(B\) from 10 to 34 the
[positive-layer replay](erdos1052-pure-prime-square.py)
uses center \(C=2/(1+1/x)\) and
\(\varepsilon=1/(x(x^2-1))\). The omitted odd terms
have absolute sum strictly below \(\varepsilon\),
so the abundance lies in
\([C,C/(1-\varepsilon))\). The existing pure-forest
interval verifier excludes each such interval with
no terminal cap.

At \(B=4,6,8\) the replay splits on the small primes in
\(\operatorname{rad}(d)\). At \(B=4,6\) it keeps the
primes through 7, and at \(B=8\) it keeps just 3.
For \(B=6\), the only possibility is \(k=2,b=3\),
so 3 is compulsory. If \(S\) is the retained subset,
the refined center is
\[
 C=2 \prod_{I\subseteq S}
 \left(1+x^{-\prod_{p\in I}p}\right)^{-(-1)^{|I|}} .
\]
Here an empty product of primes is one. The omitted
indices are odd and at least the first unavailable prime
\(u\), so the logarithmic error is strictly smaller
than \(\varepsilon=x^{-(u-2)}/(x^2-1)\). The abundance
lies in \([C(1-\varepsilon),C/(1-\varepsilon))\).
The exact verifier excludes all of these intervals.

## Consequences for transfer and the \(k=2\) branch

If \(k\ge4\), every positive layer must spend return.
Thus with \(J\) units of return available outside the initial layer,
\[
 \tau(m)-1-\tau(m/(3^3 5^2 7^2))\le J ,
\]
where the last term is zero when \(3^3 5^2 7^2\nmid m\). Indeed
\(315\mid d/\operatorname{rad}(d)\) requires \(3^3 5^2 7^2\mid d\).
Independently, all prime-power layers and all noninitial
squarefree layers are charged, giving
\[
 \Omega(m)+2^{\omega(m)}-1-\omega(m)\le J .
\]
In particular one unit outside the initial layer can no
longer support a prime-square odd index when \(k\ge4\).

At \(k=2\) and \(m=\ell^2\) with \(\ell\ge7\), a refinement
uses every prime below 8000 whose base-2 order divides 1260.
The cutoff ensures that all these primes are below \(x\).
The only surviving residue is \(B=2\ell\equiv-2\pmod{1260}\),
and every surviving profile contains the second terminal
\(8x-1\). In particular \(\ell\equiv629\pmod{630}\), and both
\(2^{2\ell+1}-1\) and \(2^{2\ell+3}-1\) must be prime. This
leaves an unbounded congruence class. Within \(\ell<10^6\),
the replay checks all 54 triples where \(\ell\), \(2\ell+1\)
and \(2\ell+3\) are prime. It uses actual \(B=2\ell\) in the
modular arithmetic with \(H=20\) and trial-verified primes
below 50,000, and all 54 fail. For \(\ell=3,5\) the top seed
factor has a prime divisor below \(x\), respectively 37 or 5,
which is impossible in a pure layer.

### A modular sieve for the pure top layer

For a pure top layer at \(a=2\ell^2\), the
[negative-layer test](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index)
also requires \(4^{\ell+1}-3\) to be prime. The
[one-return theorem](erdos1052-one-return-layer-gaps.md#exponent-shapes-for-all-prime-transfers)
already excludes this exponent shape for prime transfer.
The sieve can therefore be used in composite-transfer cases
that still admit a pure top layer. A triple
\((d,h,r)\) with prime \(d\), \(\operatorname{ord}_d(4)=h\),
and \(4^{r+1}\equiv3\pmod d\) excludes \(\ell\equiv r\pmod h\).
Indeed \(d\) divides \(4^{\ell+1}-3\) throughout that
class, and the number exceeds \(d\) for \(\ell\ge629\)
and every divisor in the table.

| \(d\) | \(h\) | \(r\) | \(d\) | \(h\) | \(r\) |
|---:|---:|---:|---:|---:|---:|
| 23 | 11 | 3 | 359 | 179 | 123 |
| 47 | 23 | 20 | 383 | 191 | 91 |
| 59 | 29 | 24 | 431 | 43 | 27 |
| 83 | 41 | 35 | 467 | 233 | 224 |
| 107 | 53 | 34 | 479 | 239 | 131 |
| 167 | 83 | 23 | 503 | 251 | 64 |
| 179 | 89 | 53 | 563 | 281 | 264 |
| 227 | 113 | 22 | 587 | 293 | 238 |
| 263 | 131 | 106 | 719 | 359 | 111 |
| 347 | 173 | 75 | 839 | 419 | 113 |

For each row, primality of \(h\) and the congruence
\(4^h\equiv1\pmod d\) give the asserted order, since
\(4\not\equiv1\pmod d\). All the \(h\) are distinct and
coprime to 630. The three primality conditions on
\(\ell,2\ell+1,2\ell+3\) already forbid three residues
modulo each \(h\). In every row \(r\) is distinct from
these three residues. The Chinese remainder theorem
therefore gives an exact fraction of excluded residue
combinations within \(\ell\equiv629\pmod{630}\) after
the three existing modular tests. The excluded fraction is
\[
  1-\prod_h\frac{h-4}{h-3}
  =\frac{792883796835615264518155891}{2511627860719962461128622080}
  \approx31.57\%.
\]

## Every noninitial layer at \(k=1\) spends transfer

The initial seed at \(k=1\) is 3. Either it supplies simple
3 in the initial layer or it spends return at repeated 3.
A different pure layer contains no 3 and cannot supply it.
Its simple vertices are all 1 modulo 3, so all their
dyadic costs are odd.

If \(d>1\) is squarefree, its cyclotomic seed factor \(F_d\)
is 3 modulo 8: in the signed product for \(F_d\), only
the factor at divisor 1 is nontrivial modulo 8, and both
3 and its inverse are 3. Every prime divisor of \(2^a+1\)
at odd \(a\) has order for 2 with dyadic valuation one.
The quadratic character of 2 then forces the prime to be
1 or 3 modulo 8. In the latter case its dyadic cost is
two. If the layer were pure, all its seed roots would
therefore be 1 modulo 8, contradicting \(F_d\equiv3\bmod8\).

For every positive layer, purity would give abundance at
least \(2/(1+1/2)=4/3\), above the certified pure no-3
cap of 1.319. For a negative nonsquarefree layer, \(B=b\)
is odd and at least three. Every terminal has positive
even offset from \(B\), since its Mersenne exponent is
odd. With \(x=2^B\), the terminal-path sum gives
\[
  x\log A\le \frac{2x}{3(x-1)}\le \frac{16}{21}.
\]
The lower bound from the leading log term is
\(1-1/(2x)-2/x^2\ge29/32\), again a contradiction.

## Pure negative squarefree layers at \(k=2\)

Here \(B=2\) and \(x=4\). If \(3\nmid d\), the log
correction after the leading term is at most
\(\sum_{j\ge5,\ j\ {\rm odd}}4^{-j}=1/960\). The abundance
is then in the certified no-3 gap \([1.245,1.252)\), since
every vertex exceeds \(x\). If \(3\mid d\) and \(d>3\),
retain the term at 3. The next term in the correction
corresponds to another prime and has positive coefficient,
since \(d\) has an odd number of prime factors. It
dominates the remaining tail. The abundance therefore
belongs to \([(16/13)(1-1/960),16/13)\), which the replay
excludes. Thus the sole possible pure negative squarefree
index is \(d=3\), with seed 13 and chain \(13\to7\).

## The split seed excludes all other pure negative layers at \(k=2\)

For odd \(c\), the two factors from the Sophie Germain
identity are
\[
 S_c^\pm=2^c\pm2^{(c+1)/2}+1,\qquad
 S_c^+S_c^-=4^c+1.
\]
They are coprime since their difference is a power of
two and both are odd. For odd \(r\), put
\(\chi_8(r)=1\) if \(r\equiv1,7\bmod8\), and \(-1\)
otherwise. Then \(S_c^\sigma\mid S_{cr}^{\sigma\chi_8(r)}\).
Indeed, modulo \(S_c^\sigma\), set \(Y=2^c\) and
\(U=2^{(c+1)/2}\). We have \(Y^2=-1\) and
\(U=-\sigma(Y+1)\). Checking \(r\bmod8\) gives
\(Y^r+1=\chi_8(r)(Y+1)Y^{(r-1)/2}\), yielding the
divisibility.

For a fixed odd layer index \(d\), write its two factors as
\[
 G_d^\sigma=\prod_{c\mid d}
        (S_c^{\sigma\chi_8(d/c)})^{\mu(d/c)} .
\]
These are coprime integers whose product is \(F_d\).
In fact a prime in \(S_d^\sigma\) can occur among the
factors \(4^c+1\) only in the sign transported to
\(\sigma\), by the divisibility and coprimality above.
Its valuation in \(G_d^\sigma\) therefore equals its
nonnegative valuation in \(F_d\); the opposite primes
have valuation zero. Normalize \(G_d^\sigma\) by
\(2^{\varphi(d)}\), since \(\sum_{c\mid d}\mu(d/c)c=\varphi(d)\).

Now suppose the layer is pure and negative, with
\(b=d/\operatorname{rad}(d)\ge3\). Select the sign for
which the first nonzero term at \(c=b\) divides by
\(S_b^-\). Write
\[
 \alpha_c=2^{(1-c)/2},\qquad S_c^\pm/2^c=1\pm\alpha_c+\alpha_c^2/2 .
\]
The selected normalized factor has a leading multiplier
\((1-\alpha_b+\alpha_b^2/2)^{-1}\le8/5\) and log
at least \(3\alpha_b/4\). Every further index is an odd
multiple of \(b\) at least \(3b\), so \(\alpha_c\le1/16\)
and the absolute log of either normalized factor is
at most \(16\alpha_c/15\). Summing those terms bounds the
remaining absolute log by
\[
 \frac{16}{15}\frac{\alpha_b\,2^{-b}}{1-2^{-b}}
 \le\frac{16}{105}\alpha_b\le\frac8{105}.
\]
In particular the selected \(G_d^\sigma/2^{\varphi(d)}\)
is strictly greater than 1 and at most
\((8/5)\exp(8/105)\le168/97\).

In a pure layer each seed factor is simple and the
trees descending from distinct roots are disjoint.
The roots in \(G_d^\sigma\) and their descendants
therefore form a pure subforest of abundance
\(2^{C}/G_d^\sigma\ge1\). Since \(G_d^\sigma>2^{\varphi(d)}\),
its dyadic cost \(C\) is at least \(\varphi(d)+1\). That
subforest has abundance at least \(97/84\), whereas
the entire negative layer has abundance less than
\(1+4^{-b}\le65/64\). This contradiction excludes every
nonsquarefree pure negative layer at \(k=2\), including
all pure prime-power layers \(d=\ell^j\) for \(j\ge2\).

Run the finite parts of the proof with:

~~~sh
python3 erdos1052-pure-prime-square.py
~~~
