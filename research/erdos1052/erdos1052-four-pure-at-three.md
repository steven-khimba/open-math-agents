# Necessary conditions for four pure roots at odd seed three

Fix four positive odd anchors and take pure paths with prime vertices
after their anchors. In an infinite family satisfying
\(3P_1P_2P_3P_4=2^a+1\), every root grows along a subsequence and
\(a\) is eventually prime with \(a\equiv1\pmod6\). Exactly one
path ends with dyadic cost two. Its rerooted shift is 5, and the
other three end with cost one and have reverse shifts satisfying
\[
 15 V_1V_2V_3\equiv1
\]
at every fixed dyadic precision for large members. At least one of
these three shifts has its first zero at position at most four.

A bounded root reduces the product to
[three pure roots at a fixed odd seed](erdos1052-three-root-uniform.md#every-fixed-odd-seed-and-arbitrary-odd-anchors),
so all four roots must grow. Divisibility by 3 makes \(a\) odd.
The [pure layer count](erdos1052-charged-layer-count.md) bounds
\(\Omega(a)\le2\). If \(a=\ell q\) is composite, take a prime
factor \(\ell\) growing along a subsequence, with \(q\ge3\). Then
both \(2^\ell+1\) and \((2^{\ell q}+1)/(2^\ell+1)\) grow. The
first factor needs four endpoint copies by three-root finiteness,
since the part of the fixed seed 3 allocated to this factor stays
fixed along a subsequence. But the second factor needs at least
one endpoint copy too. Thus \(a\) is eventually prime.

No endpoint is \(7\pmod8\), since 2 has odd order at any such
prime. A final step of cost at least three would give residue 7,
so all final costs are one or two. Reducing the seed modulo 4
shows that an odd number of those costs are two. A growing path
ending with cost two has a prime predecessor that is \(2\pmod3\):
residue one would make the endpoint divisible by 3, and
predecessor 3 itself would give the fixed endpoint 11. That prime
predecessor must be reached from a vertex divisible by 3. If this
earlier vertex is prime, reroot at 3; if it is the fixed initial
anchor, the path already ends there in reverse. The shift is then
exactly \(1+2^2=5\). In particular with prime anchors such an endpoint
has the form \(3\cdot2^S-5\). This already gives finiteness when all
anchors are primes greater than 3, or more generally when the odd
anchors are greater than 1 and coprime to 3: a prime 3 cannot be
reached from any such anchor, and the original anchor cannot be the
required multiple of 3 either.

If three costs were two, the remaining shift would be congruent
to \(375^{-1}\) at each fixed precision. Modulo \(2^{12}\) the
inverse is 2119, with markers at positions \(0,1,2,6,11\).
Reading backwards modulo 3, a gap \(g\) changes a residue \(r\)
to \((r+1)2^{-g}\). The two initial unit gaps force residue one
at positions 1 and 2, because zero residues are unavailable at
fixed reverse positions from a growing root. The gap four then
gives residue two at position 6. The gap five gives zero at
position 11, a contradiction. Thus exactly one cost is two.

The other endpoints finish with a unit step, so they are all
\(1\pmod3\): residue two would force predecessor 3, or a fixed
initial anchor divisible by 3, making the endpoint bounded. The
cost-two endpoint is also \(1\pmod3\) from its rerooted form.
Consequently \((2^a+1)/3\equiv1\pmod3\), which for a prime
\(a>3\) forces \(a\equiv1\pmod6\). Using the four shifts in the
seed equation gives the congruence with coefficient 15 above.
If the three remaining shifts all had five low ones, their
product times 15 would be \(-15\equiv17\pmod{32}\), a
contradiction. The case with one cost-two ending remains to be
excluded.

With prime anchors, the charged-shift root and its predecessor are
\(3\cdot2^S-5\) and \(3\cdot2^{S-2}-1\). The predecessor modulo 5
excludes \(S\equiv3\pmod4\), and the root modulo 7 excludes
\(S\equiv2\pmod3\). Modulo 11, the predecessor and the root exclude
respectively \(S\equiv4\) and \(6\pmod{10}\). These exclusions apply
to the unbounded branch since both values are larger than the fixed
sieve primes.

## The three remaining shifts cannot freeze early

At most one of the unit-ending shifts has seven low ones. If two
did, the third would be \(15^{-1}\equiv111\pmod{128}\), with
markers \(0,1,2,3,5,6\). The reverse gap two forces residue minus
one modulo 3 after the initial unit run, and the next marker
would then give zero. Also none of the shifts has fourteen low
ones: the other two would satisfy \(15VW\equiv-1\pmod{2^{14}}\),
contradicting the [seed-three pair test](erdos1052-three-moving-pure-roots.md#the-case-d3).

The [early-freeze certificate](erdos1052-four-pure-at-three-prefix.py)
also shows that no marker in the first 22 bits of any unit-ending
shift has residue minus one modulo any of
\(3,5,7,11,13,19,37,41\). At the root, residue minus one would
give a fixed predecessor prime after a unit step, so the endpoint
would be bounded. At a later marker, residue minus one at prime
\(q\) would force its earlier predecessor to be the prime \(q\),
or to be the fixed composite initial anchor if that is the end of
the path. Reroot at \(q\) in the first case. Both cases make the
shift equal the finite word \(f\) consisting of markers through
the current marker. A reroot loses bounded cost, so the other
two unit-ending shifts must satisfy \(15 f V W\equiv1\) at every
fixed precision.

The verifier works through the possible finite words of just one
unit-ending arm. At each new marker whose mask permits minus one,
it checks the resulting two-arm equation at 96 bits. All 3,293
candidate words fail, making it valid to erase minus one from
each such mask before proceeding. In particular every gap
between markers in the 22-bit window is odd: the first reverse
unit step gives residue one modulo 3, and an even gap from state
one would give minus one. This narrows the surviving branch but
does not yet exclude it.

## Two further arms cannot both freeze

For a pure path from a fixed odd anchor, the normalised endpoint
\(P/2^S\) cannot converge to a rational number strictly from above
along a growing sequence. One proof is the forward-prefix argument
in the [charged single-root theorem](erdos1052-charged-root-factorization.md#a-single-root-at-fixed-multiplier).
A first unbounded cost after a fixed prefix forces convergence to
that fixed head after normalisation, strictly from below because
all subsequent subtractions are positive. If every fixed prefix
stabilises instead, a rational limit gives an eventually periodic
binary word and hence eventually periodic pure costs. Iterating
one affine period modulo a prime on its path then gives a larger
multiple of that prime. This proof depends on the rational
one-sided limit, independently of any exact endpoint equation.

Now suppose a family at any fixed odd seed \(D\) has \(k\) growing
pure endpoints, and that \(k-1\) of the reverse shifts are fixed
after rerooting at fixed anchors. Each normalised endpoint lies in
a bounded interval away from zero, so we may fix
\(c=a-\sum_i S_i\) on a subsequence. The product \(B\) of the
\(k-1\) normalised endpoints with fixed shifts tends to the integer
product \(B_0\) of their anchors strictly from below. The remaining
normalised endpoint equals
\[
 \frac{2^c(1+2^{-a})}{DB},
\]
so tends to the rational number \(2^c/(DB_0)\) strictly from above.
This is impossible. In the four-root seed-three branch the cost-two
arm is already frozen; at most one of the three unit-ending arms may
therefore freeze at any bounded reverse position.

## The coupled five-bit and modulo-five constraint

With prime anchors, write the cost-two root as \(3\cdot2^S-5\).
Using the first five bits of the freeze test, each unit-ending root
is \(1\) or \(3\pmod5\), since reversing its last unit edge from
any other nonzero residue would give zero or minus one. A root
of residue one remains in residue one at each further visible
marker, whose gap must be \(1\pmod4\). A root of residue three
reverses first to residue two; its next marker must be at a gap
\(3\pmod4\), where it reaches residue one. Thus the low five
bits of a unit-ending shift are among \(3,7,15,19,31\), with
root residue one for words 7, 15, 31 and residue three for word
19. The word 3 allows either class because its next marker is
not visible.

The condition \(15V_1V_2V_3\equiv1\pmod{32}\) leaves only
\((3,7,19),(7,7,31),(15,15,15),(15,31,31)\) up to permutation.
Let \(j\) count the unit-ending roots of residue three modulo
5. The odd seed quotient condition is
\[
 3^{j+1}2^S\equiv (2^a+1)/3\equiv
 \begin{cases}1,&a\equiv1\pmod4,\\3,&a\equiv3\pmod4.\end{cases}
 \pmod5
\]
It gives \(S\equiv j+1\pmod4\) in the first case and
\(S\equiv j\pmod4\) in the second. Combining this with the
predecessor constraint \(S\not\equiv3\pmod4\) gives:

| Low shift words | \(S\bmod4\) if \(a\equiv1\pmod4\) | \(S\bmod4\) if \(a\equiv3\pmod4\) |
| --- | --- | --- |
| \((3,7,19)\) | 2 | 1 or 2 |
| \((7,7,31),(15,15,15),(15,31,31)\) | 1 | 0 |

## The cost-two root consumes only a sublinear part of the exponent

More generally, let a growing prime \(P=A2^S-C\) divide \(2^a+1\),
where \(A,C\) are fixed distinct positive odd integers. Then
\(\log P=O_{A,C}(\sqrt a)\) and \(S=O_{A,C}(\sqrt a)\).
Put \(H=\lceil\sqrt a\rceil\). Among the \(H+1\) residues
\(jS\bmod a\) for \(0\le j\le H\), two fall in the same one of
\(H\) intervals of length at most \(H\). Taking their difference
gives \(1\le j\le H\) and \(r=jS-la\), with \(|r|\le H\).
Modulo \(P\) we have
\[
 (C/A)^j=2^{jS}=(-1)^l2^r.
\]
After clearing denominators this gives a nonzero integer multiple
of \(P\) of size at most \(2(2\max(A,C))^H\). It is nonzero by
parity if \(r\ne0\), and by \(A\ne C\) if \(r=0\). This proves
the bound. The same proof permits \(A=C\) when \(a\) is prime and
\(0<S<a\), since \(r=0\) is then impossible for \(j\le H<a\).

For seed three the mandatory cost-two root has \(C=5\) and
\(A\) either 3 or an original fixed anchor divisible by 3. Thus
it uses only \(O(\sqrt a)\) dyadic cost. For each fixed pair \(A,S\)
this root determines \(a\) in the growing branch, since its order
for 2 is \(2a\). There are therefore only \(O(\sqrt X)\) candidate
exponents \(a\le X\) for fixed anchors, a density-zero subset of
the prime exponents. The other three paths must carry a combined
cost of \(a-O(\sqrt a)\): their total together with the cost-two
arm differs from \(a\) by a bounded integer, since each normalised
endpoint is bounded above and away from zero.
