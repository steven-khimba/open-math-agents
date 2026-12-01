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
