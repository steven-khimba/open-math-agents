# Pure negative layers and prime-square indices

Write the dyadic exponent as \(a=km\), with \(k\) a power of
two and \(m\) odd. For a layer at an odd index \(d>1\), put
\(b=d/\operatorname{rad}(d)\) and \(B=kb\). If its cyclotomic
error is negative and it has no odd return, then \(315\mid b\)
whenever \(4\mid k\). No such layer is pure for any power
of two \(k\) from 4 through 1024. In particular every prime-power layer spends an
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
unit when no advance remains. Treat every potential unborn
terminal through \(H\) as present for this upper bound and
apply the same path estimate to it.

Let \(S\) be the current visible sum plus all of these integer
upper bounds. For the even horizons used here, completely
unseen terminals add at most \(4/3\) units before the factor
\(x/(x-1)\) in the log bound. If \(S+1<U\), integrality gives
\(S\le U-2\). The upper bound on \(x\log A\) is then at most
\((1-2/(3U))x/(x-1)<1-1/x\) for \(x\ge 8U\).
The verifier checks this size condition and the modular
periods before searching.

The following rows exhaust with no surviving profile.

| \(k\) | \(H\) | Visited states |
| ---: | ---: | ---: |
| 16 | 40 | 66 |
| 32 | 76 | 138 |
| 64 | 144 | 289 |
| 128 | 272 | 622 |
| 256 | 528 | 1,244 |
| 512 | 1040 | 2,488 |
| 1024 | 2064 | 4,996 |

## Consequences for transfer and the \(k=2\) branch

If \(k\ge4\) and the whole binary abundance is below \(4/3\),
the positive layers must also spend return. Thus with \(J\)
units of return available outside the initial layer,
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

## Pure negative layers at \(k=1\)

Here \(B=b\) is odd. If \(B\ge3\), then \(x\ge8\), and every
terminal has positive even offset \(j\) since its Mersenne
exponent is odd. The terminal-path sum gives
\[
  x\log A\le \frac{2x}{3(x-1)}\le \frac{16}{21}.
\]
The lower bound from the leading log term is
\(1-1/(2x)-2/x^2\ge29/32\), a contradiction.

This leaves \(B=1\), a squarefree index \(d\). There is no
simple 3 in this noninitial layer: the initial seed 3 either
supplies it in the initial layer or contributes a repeated
factor. Every remaining pure abundance is below 1.319 by
the certified no-3 gap. If \(3\nmid d\), the log correction
after the leading term is at most \(\sum_{j\ge5,\ j\ {\rm odd}}
2^{-j}=1/24\), giving abundance at least
\((3/2)(1-1/24)>1.319\). If \(3\mid d\) and \(5\nmid d\),
keep the 3 term. The remaining log correction is at most
\(1/96\), giving abundance at least \((4/3)(1-1/96)>1.319\).
Thus the only possible pure negative layers at \(k=1\)
are squarefree indices divisible by 15. In particular
all negative layers spend transfer if \(v_3(D)\le1\):
an odd exponent divisible by 3 would put a direct factor
9 into \(D\).

## Pure negative layers at \(k=2\)

For \(B=2b\ge13\), test all residues \(B\equiv2\bmod4\).
At horizon 12, the primes below 8000 whose base-2 order
divides 1260 leave only residues \(430,1150,1258\) modulo
1260. Each surviving profile has the terminal \(8x-1\).
The six lifts of these residues are all at least 430.
At horizon 20, testing primes below 50,000 whose base-2
order divides 2520 leaves only \(B\equiv2518\pmod{2520}\).
This conclusion holds for any pure negative index, including
those with composite reduced index \(b\).

At \(B=6\), the log bound places the abundance in the
certified no-3 gap \([1.009,1.032)\). At \(B=10\) the
mandatory terminal would be \(2^{11}-1=23\cdot89\).
At \(B=2\) the index is squarefree. If \(3\nmid d\), the log
correction after the leading term is at most
\(\sum_{j\ge5,\ j\ {\rm odd}}4^{-j}=1/960\). The abundance
is then in the certified no-3 gap \([1.245,1.252)\).
If \(3\mid d\) and \(d>3\), keep the term at 3. The next
term in the correction is positive: it corresponds to
the least remaining prime, and its coefficient is positive
because \(d\) has an odd number of prime factors.
It dominates the subsequent tail. The resulting abundance
belongs to \([(16/13)(1-1/960),16/13)\), which the replay
excludes outright. Thus the sole pure negative squarefree
index at \(k=2\) is \(d=3\), with seed 13 and chain
\(13\to7\).

For a pure prime-power index \(d=\ell^j\) with \(j\ge2\),
the nonsquarefree criterion is \(\ell^{j-1}\equiv-1\bmod1260\).
In particular \(j\) must be even and
\(\ell\equiv59\bmod60\): modulo 4 the exponent \(j-1\)
must be odd, and modulo 3 and 5 this odd exponent must
take \(\ell\) to \(-1\). These restrictions are independent
of the number of terminals.

## A third terminal in the surviving nonsquarefree phase

The phase \(B\equiv2518\pmod{2520}\) gives \(1260\mid N=b+1\)
and \(4x=2^{2N}\). The compulsory vertices are \(P=2x-1\),
its parent \(Q=4x-3\), and a second terminal \(M=8x-1\).
Any additional terminal has offset \(j\ge13\). Indeed,
at \(j=5,7,9,11\) its Mersenne exponent \(B+j=2N+(j-2)\)
is divisible by 3, 5 or 7.

Let \(m\) be the number of consecutive cost-one unary steps
above \(M\), ending at
\(M_m=2^m(8x-2)+1\). The first non-unit unary cost above \(M_m\)
is at least 11. The costs \(3,5,7,9\) all divide \(2N\);
a step of one of those costs \(u\) would give a vertex
divisible by \(2^u-1\), since \(M_m\equiv1\bmod(2^{2N}-1)\).
A merging parent at that point has successor at least
\(2xM_m\), which gives the same tail bound.

For a first unary cost \(v\) above \(Q\), the candidate
\(2^v Q-1\) is divisible by 5 when \(v\equiv1\bmod4\).
Otherwise it is 3 modulo 5 and its next unary cost cannot
be one. The costs \(v=3,11\) are impossible since
\(v+1\mid N\) makes \(2^{v+1}+1\) a proper divisor of the
candidate. The only possible unary cost below 15 is 7.
If that cost occurs, the leading weight of \(P,Q\), the
new vertex, and the unit-cost \(M\)-path is
\(1-2^{-(m+3)}+2^{-9}\), so \(m\le5\). The remaining
normalized log abundance is bounded by the geometric paths.
Including the visible part, the normalized upper bound is
\(x/(x-1)\) times
\[
  1-2^{-(m+3)}+2^{-9}+2^{-11}+2^{-(m+13)}+1/3072.
\]
The term \(2^{-11}\) bounds the tail above the new vertex
since its next step costs at least three. The \(M\)-tail
starts at least eleven steps after its prefix, giving
\(2^{-(m+13)}\). The other terminal paths start at odd
offsets at least 13, giving \(1/3072\). For any merge, the
factor \(2x\) is sufficient for the corresponding tail
estimate on the marked path. At \(m=5\) this upper bound
is already below \(1-1/x\). Thus a first unary cost above
\(Q\) is at least 15.

The same leading bound now requires \(m\ge9\). The entire
continuation of \(Q\) contributes at most \(2^{-16}x/(x-1)\)
regardless of whether it is unary or merges. At \(m\le8\)
the normalized upper bound is at most \(x/(x-1)\) times
\(1-2^{-11}+2^{-16}+2^{-21}+1/3072\), again below \(1-1/x\).
Both numerical comparisons use the actual phase, which
has \(x\ge 2^{2518}\).

For the next scale put \(s=2^{-m}\), \(y=xs\), and let \(A_0\)
be the abundance of \(P,Q,M,\ldots,M_m\). Telescoping gives
\[
 A_0=\frac{4x}{4x-3}\frac{8x}{8x-2+s},\qquad
 R=x^2(A/A_0-1).
\]
At the comparison abundance \(1+1/x\), the same expansion
gives
\[
 R_0=x^2((1+1/x)/A_0-1)
     =\frac y8-\frac{13}{16}+\frac{s+(6-3s)/x}{32}.
\]
The log correction from the comparison abundance is
positive and at most \(x^{-3}/(1-x^{-2})\). Since \(A_0>1\),
this yields \(0\le R_0-R<2/x\). For a prime-square top
layer the exact correction is
\((x^2+R_0)x^{-\ell}/(1+x^{-\ell})\).
In either case
\(y/8-13/16-2/x\le R\le R_0<y/8\).
Also \(R\ge0\), so \(y\le4\) is impossible. In particular
\(m\le B-3\).

For a unary extension of \(Q\) at cost \(v\), put \(z=x2^{-v}\).
Its first vertex \(r=2^vQ-1\) contributes at least \(z/4\)
to \(R\). Its next step has factor at least eight, so the
entire path past \(Q\) contributes at most
\(x^2(1/r+2/(8r-2))\le z/3\) to \(x^2\log(A/A_0)\).
If \(Q\) is a root or its first extension is a merge, put
\(z=0\) and end its marked path there. In the merge case
the parent is assigned to another child. This accounts
for that parent in the other child's terminal path. The
\(M\)-side remainder contributes at most
\(x^2 2^{-10}/(M_m-1)\le y/4096\) on the same scale.

Write \(E\) for the scaled log abundance of all terminal
paths other than these two. As \(A/A_0<1+1/x\), the log
bound gives
\[
  z/4\le R\le \frac{101}{100}
     \left(\frac z3+\frac{y}{4096}+E\right).
\]
Both \(y\) and nonzero \(z\) are powers of two. If \(y=8\)
then \(R<1/4\), so \(z\le1/2\). For \(y=16\) we have
\(R<5/4\), giving \(z\le4\), and \(z=4\) would give the
even unary cost \(v=B-2\). For \(y\ge32\), \(z<y/2\)
gives \(z\le y/4\). In each case the lower bound for \(R\)
exceeds the displayed upper bound if \(E\le y/512\).
The replay checks the first two values and the value and
slope for \(y\ge32\).

If every additional offset were at least \(m+11\), the
terminal-path sum would give
\[
 E\le \frac{x}{x-1}
       \sum_{\substack{j\ge m+11\\j\ {\rm odd}}}2^{B+1-j}
   \le \frac{x}{x-1}\frac{y}{768}<\frac{y}{512}.
\]
Thus a third Mersenne terminal has offset
\(13\le j\le m+10\). In particular its exponent is at
most \(2B+5\): the bound \(m\le B-3\) gives \(2B+7\), but
\(2B+7\) is divisible by 3 in the surviving phase.

In an unbounded family with a fixed prime transfer \(q\)
and \(a=2\ell^2\), the initial chain \(5\to3\) has one
terminal and the charged prime-index layer has another
once \(\ell\) is large. Indeed, a prime factor of that
layer's seed is either a prime of order \(4\ell\), or
\(\ell\) with \(\ell\mid5\). A fixed \(q\) therefore cannot
be a direct factor of the growing seed, so a charged
vertex and its terminal must exist. The pure top layer
requires three further terminals. The prime-square shape
is therefore excluded for any unbounded family with at
most four binary terminals.

## Root and terminal costs in the remaining phase

Let \(\rho\) and \(t\) be the numbers of roots and terminals
of the pure top layer. The root product is
\(F=(x^\ell+1)/(x+1)\). For \(\ell\ge7\), \(x\equiv4\bmod\ell\)
and \(F\equiv1\bmod\ell\). A prime divisor \(r\) of \(F\)
cannot divide \(x+1\), since then \(F\equiv\ell\bmod r\).
Thus the order of \(x\) modulo \(r\) is \(2\ell\), and the
order of 2 modulo \(r\) is \(4\ell^2\). Every root is 1
modulo \(4\ell^2\), so its dyadic cost is one. Its odd
successor part is greater than one and has a child
greater than \(x\). Hence \(r>2x-1\). Comparing the root
product with \(F<x^{\ell-1}\) gives \(\rho\le\ell-2\).

Since \(x\equiv-1\bmod5\), \(F\equiv\ell\equiv4\bmod5\).
An individual vertex cannot be 4 modulo 5, since its
successor would supply 5, below the vertex lower bound.
This forces \(\rho\ge2\). If \(\rho=2\), both roots must
be 2 modulo 5 or both 3 modulo 5. In the first case each
root must have at least two children: its child product
\((r+1)/2\) is 4 modulo 5, the residue forbidden for a
single child. The first case therefore requires \(t\ge4\).

For every terminal exponent \(B+j\), \(j\) is positive
and odd and \(\gcd(j-2,105)=1\) since \(1260\mid\ell+1\).
Let \(S_t\) sum the \(t\) least such distinct offsets.
The roots are nonterminal, so the exact layer cost gives
\[
  2\ell t+S_t+\rho\le 2\ell(\ell-1).
\]
There are 48 eligible offsets per period 210, and thus
\(S_t=(35/16)t^2+O(t)\). In particular
\(\limsup_{\ell\to\infty}t/\ell\le
8(\sqrt{43/2}-2)/35<0.603\) in this phase.

A terminal \(2^{B+j}-1\) with \(j+1<\log_2(\ell+1)\)
cannot lead to a root along unit-cost steps alone. Such
a chain preserves residue 1 modulo \(\ell\) in both
directions. The terminal would therefore satisfy
\(2^{B+j}\equiv2\bmod\ell\), or
\(2^{j+1}\equiv1\bmod\ell\), using \(2^B\equiv4\bmod\ell\).
This is impossible when \(2^{j+1}-1<\ell\). In particular
the two compulsory terminals both need a non-unit step
or a merge on their way to a root.

At \(k=2\) a fixed finite collection of auxiliary primes
cannot alone remove every residue from the leading-profile
test. Choose \(B\equiv-2\) modulo the common order modulus
and the tested terminal exponent moduli. Then \(x\equiv1/4\)
at each auxiliary prime. The first terminal and its parent
reduce to \(-1/2\) and \(-2\), and the terminal \(8x-1\)
and each of its successive cost-one parents reduce to \(1\).
The resulting formal profile survives every finite horizon:
the first two vertices contribute \(3/4\) and the other
path contributes \(1/4-2^{-H}\). This leaves the general
\(k=2\) case open.

Run the replay from this directory.

~~~sh
python3 erdos1052-pure-prime-square.py
~~~
