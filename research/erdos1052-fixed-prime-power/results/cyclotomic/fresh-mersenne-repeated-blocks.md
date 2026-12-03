# Growing Fermat divisors for repeated gap blocks

Let a unary chain begin at a Mersenne prime \(p_0=2^h-1\), with \(h>2\).
Let a block of positive gaps repeat from that leaf. Write \(G\) for its
total span, and write
\[
 F(x)=2^Gx-C,\qquad C=\sum_{t\in E}2^t,
\]
where \(E\) is the set of proper trailing sums of the gaps, including
0 and excluding \(G\). The labels at block boundaries are
\(p_j=F^j(p_0)\). This extends the [constant-gap divisor](fresh-mersenne-constant-gap.md)
for blocks whose suffix exponents match two residual powers modulo a
Fermat number.

## Variable-modulus criterion

Suppose \(b\) is odd, \(0<b<G\) and \(h\ne b\). Set
\[
 d=2^{v_2(|h-b|)},\qquad M=2^d+1,
\]
and assume \(C\equiv1+2^b\pmod M\). Then \(2^h\equiv-2^b\pmod M\)
because \((h-b)/d\) is odd and 2 is invertible modulo \(M\). In
particular \(p_0\equiv-C\pmod M\). Iterating the block yields
\[
 p_j\equiv-C\sum_{i=0}^j 2^{iG}\pmod M.
\]
Every prime divisor \(r\) of \(M\) has \(\operatorname{ord}_r(2)=2d\):
its order divides the power of two \(2d\) and cannot divide \(d\),
since \(2^d\equiv-1\pmod r\). Moreover \(r\nmid C\), because an odd
\(b\) cannot be congruent to \(d\) modulo \(2d\), as would be required
for \(2^b\equiv-1\pmod r\).

Put \(L=2d/\gcd(2d,G)\). If \(L>1\), then \(2^G-1\) is a unit
modulo \(M\), and the geometric sum vanishes at \(j=L-1\). Thus
\(p_{L-1}\) is divisible by the entire integer \(M\). If \(L=1\),
then \(2^G\equiv1\pmod M\). At \(j=r-1\) for any prime divisor
\(r\mid M\), the geometric sum vanishes modulo \(r\), giving a
prime divisor of \(p_j\).

Both divisibilities are proper, including when \(L=2\) and the first
block endpoint is affected. Since \(C\le 2^G-1\),
\[
 p_1\ge 2^G(2^h-2)+1\ge 2^{G+h-1}+1>2^d+1.
\]
The final inequality follows from \(d\le |h-b|\) and \(0<b<G\).
All later endpoints are larger, as each positive gap increases a label
above 1. Therefore the prime chain cannot complete the indicated
number of repeats.

For a block of two odd gaps \((a,b)\) with \(h\ne b\), the hypothesis
on \(C\) holds exactly, since \(E=\{0,b\}\). This yields an explicit
composite after at most \(L-1\) blocks in the case \(L>1\), even when
\(a\) or \(b\) varies with \(h\). The condition \(h\ne b\) and the
transition case \(L=1\) are material.

## Longer blocks by suffix cancellation

A sufficient condition for the same congruence is that, after deleting
0 and \(b\) from \(E\), all remaining suffix exponents can be paired
with differences congruent to \(d\pmod{2d}\). Each pair contributes zero
modulo \(M\), while the two unpaired powers give \(1+2^b\). More
generally the criterion just needs the sum of residual coefficients
in class \(i\) minus that in class \(i+d\), weighted by \(2^i\),
to give \(1+2^b\pmod M\). Thus exact pair matching is sufficient
but is not necessary.

For example, set \(d=2^{v_2(h-1)}\), take a positive odd gap \(a\), and
after it take \(2d+1\) consecutive unit gaps. The proper suffixes are
exactly \(0,1,\ldots,2d+1\). Leaving 0 and 1 unpaired, pair \(i\)
with \(i+d\) for \(2\le i\le d+1\). This gives a growing family
with \(b=1\), \(G=a+2d+1\), and the same composite bound whenever
\(2d\nmid G\). It includes nonconstant blocks, for example \(a=5\).

The result controls a run beginning at the Mersenne leaf. It does not
apply to the same repeated gaps first appearing above an arbitrary
prefix, unless the starting label at that phase has the needed
congruence \(-C\) modulo \(M\). It also imposes no resonance on
nonrepeating gaps or arbitrary collections of fresh chains.

## Arbitrarily many fresh chains with growing short periods

Consider the initial window of a cut in the [unary carry
bound](unary-window-binary-carries.md). The exact tail is
\(T=1+2^{-s}\). No old root attaches below the right cutoff \(U<2h\).
Suppose \(h\) grows, the collision excess through \(U\) is \(o(h)\),
and every early chain repeats two odd gaps \((a,b)\) from its fresh
leaf for every step that it makes through \(U\). A nonunit chain may
terminate before the cutoff or depart from its block above \(U\). Require a unit chain, meaning one
using the block \((1,1)\), to continue wherever its next unit step lies
at or below the cutoff. This last hypothesis prevents multiple finite
unit segments from covering the window in succession.

For every nonunit block with \(G=a+b\) and \(C=2^b+1\), there is a
prime \(r\le\max(5,2^{G/2})\) dividing \(2^G-1\) and coprime to
\(C\). If \(4\mid G\), take \(r=5\), which does not divide \(2^b+1\)
for odd \(b\). Otherwise \(G=2m\) for odd \(m>1\), and any prime
factor of \(2^m-1\) works because 2 has odd order modulo it. The entire
block is a nonzero translation modulo \(r\), so among \(r\) consecutive
block endpoints one is divisible by \(r\). If the leaf label exceeds
\(r\), there are therefore \(O(2^{G/2})\) marks on the whole early
nonunit arm. This uses no variable-modulus resonance.

Fix \(\epsilon>0\) and assume all nonunit periods satisfy
\[
 G\le 2(1-\epsilon)\log_2\log h.
\]
All large fresh leaf exponents are distinct primes in \([h,2h]\).
There are \(O(h/\log h)\) such primes because each prime in \((h,2h]\)
divides \(\binom{2h}{h}\le 4^h\). The total number of early nonunit
marks is consequently \(o(h)\). This requires no fixed bound on the
number of fresh arms or on their periods.

For clarity, let \(J=U-O(\log h)\) be the end of the bit interval from
the dyadic carry estimate and suppose \(J-s\ge\delta h\) for some
fixed \(\delta>0\). Since one mark at or below \(s\) would already
contribute \(2^{-s}\), the strictly positive remainder gives
\(h\ge s+1\). The truncated binary expansion has ones at every
position from \(s+1\) through \(J\), and binary carries can create at
most one new one per collision. Hence the actual span support misses
at most \(o(h)\) positions there, and in particular \(h=s+o(h)\).
Nonunit arms cannot supply a positive proportion of those positions.
If there are unit arms, their union through \(J\) is the interval
starting at the earliest such leaf and ending at \(J\), by the
continuation assumption. That earliest unit arm therefore starts at
\(h+o(h)\) and has an actual initial unit run of length at least
\((\delta-o(1))h\). This contradicts
[the growing divisor and checked fixed-modulus bound](fresh-mersenne-constant-gap.md)
whenever \(\delta>2/4{,}674{,}281{,}300{,}714{,}025\).

In the collision-free case there is a simpler restriction that holds
without periodicity. The exact support from \(s+1\) through \(J\) has
one mark at every span, with \(h=s+1\) odd. Count odd minus even spans
along each prefix of each fresh arm. The count on an individual arm
is always 0 or 1 because its first span is odd and its gaps are odd.
At each even span in the full interval the aggregate count is zero.
Hence every consecutive odd-even pair in the interval belongs to one
arm. In particular any arm using a repeated two-gap block from its
leaf necessarily starts with a unit gap if it starts before the last
position of the window.
