# Divisors of the deficit before a neutral unit tail

In a binary packet at \(a=2^t\) with \(t\ge2\), suppose a
Fermat root \(r\) ends a sequence of \(h\) neutral unary
unit shifts from an ordinary prime \(p\). Thus all
\[
 p_j=1+2^j(p-1),\qquad 0\le j\le h ,
\]
are prime and \(p_h=r\). If the entire component below
and including \(p\) is neutral, put \(\Delta=2^B-p\)
for its deficit, where \(B\) is its dyadic span.
There is no bound on its arity or depth.

**Every odd prime divisor \(\ell\) of \(\Delta+1\)
with even order of 2 must satisfy
\(\operatorname{ord}_{\ell}(2)\ge h+2\).**
In fact \(p-1\equiv2^B\pmod\ell\). If the even order
were \(d\le h+1\), one of \(0,\ldots,d-1\) would
satisfy \(B+j\equiv d/2\bmod d\), so \(\ell\mid p_j\).
This is a proper divisor. The subtree gain is below 2,
so \(0<\Delta<p\); also \(\Delta,p\) are odd, giving
\(\ell\le\Delta+1<p\le p_j\).

The charged analogue writes \(p=Q2^B-\Delta\) with
\(Q=3^J\). For \(\ell\mid\Delta+1\) with \(\ell\nmid Q\),
the same argument applies whenever
\(-1/Q\in\langle2\rangle\bmod\ell\) and
\(\operatorname{ord}_\ell(2)\le h+1\).
The gain bound still makes the resulting divisor proper.

## A single first nonunit shift

Suppose a neutral chain from a Mersenne leaf \(2^k-1\)
uses first a nonunit shift of odd valuation \(g\ge3\),
and then only unit shifts, ending at a Fermat root.
The nonunit parent has deficit \(2^g+1\) and
\[
 \Delta+1=2(2^{g-1}+1).
\]
Set \(d=2^{v_2(g-1)}\). Then \(2^d+1\mid2^{g-1}+1\),
and each prime divisor of \(2^d+1\) has order \(2d\)
for base 2. A nonunit shift resets \(v_2(p-1)\) to 1,
while the Fermat root has \(v_2(r-1)\ge t+2\), so
there are at least \(t+1\) final unit shifts. The
divisor obstruction forces
\[
  2d\ge h+2\ge t+3 .
\]
In particular a fixed first nonunit gap \(g\) is
**impossible for every \(t\ge2^{v_2(g-1)+1}-2\)**.
More generally its dyadic congruence \(g\equiv1\bmod d\)
has modulus larger than \((t+2)/2\).

If \(u\) initial unit steps precede the single nonunit
step, the deficit of its parent obeys
\[
  \Delta+1=2\bigl(2^{g-1}(2^{u+1}-1)+1\bigr).
\]
The same conclusion holds when \(2d\mid u\), since the
parenthesized factor is then zero modulo \(2^d+1\).

At the start of a final unit run following a fixed
neutral unary prefix from a Mersenne leaf, the deficit
depends only on the prefix gaps. An even-order prime of
its deficit plus one prevents arbitrary growth of the
terminal run. This gives a test for more than one
nonunit step as well.

The [Lean proof](FermatUnitTailDeficit.lean) checks the
Fermat-modulus instance directly. If \(2^d+1\) divides
\(\Delta+1\), an exact rung within indices \(0,\ldots,2d-1\)
is a multiple of \(2^d+1\).

## Exact exclusion of short nonunit prefixes

In a neutral unary chain from a Mersenne leaf of exponent
\(k>97\), suppose every gap is \(1\bmod4\). Take the
prefix ending at the last nonunit gap, including that gap.
If the prefix span is at most 48, no such chain ends at
a Fermat root when \(t\ge97\).

For each prefix keep its pairs \((s_i,\delta_i)\) of
dyadic span and deficit, starting with \((0,1)\).
A step of valuation \(g\) maps \((s,\delta)\) to
\((s+g,2^g\delta+1)\), and the actual prime label is
\(2^{k+s_i}-\delta_i\). All these labels exceed 97.
At any odd sieve prime \(\ell\le97\), let
\(H_\ell=\langle2\rangle\) and \(d_\ell=|H_\ell|\).
The \(t+1\) or more terminal unit steps visit a full
multiplicative cycle unless the final prefix label
is 1 modulo \(\ell\). More precisely that label must
avoid \(\{1-y:y\in H_\ell\}\), because membership
would make a rung divisible by \(\ell\).
Each earlier prefix label must be nonzero modulo
\(\ell\), and \(\gcd(k,d_\ell)=1\) because \(k\)
is a prime greater than the sieve primes.

These conditions filter residues of \(k\) modulo
\(d_\ell\). The replay starts with no restriction.
If exactly one residue is compatible with the
current progression, it intersects that residue
using the Chinese remainder theorem. Multiple
residues may be retained by skipping the modulus,
an overestimate. No compatible residue is a
contradiction. The [exact replay](check_fermat_bounded_unit_prefix.py)
tests all 2,073,942 prefixes and leaves zero.
[Replay output](fermat-bounded-unit-prefix.out)

## The low-deficit roots carry negligible mass

For any fixed odd prime power core \(q^e\), in a pure
binary Fermat packet the roots whose component deficit
\(\Delta= q^J2^B-r\) is strictly below \(2^{50}E\) carry
\(o(E)\) logarithmic mass as \(t\to\infty\), where \(E=2^t\).
There is no bound on the number, arity, or size of the
other components.

First the [shape-free lattice estimate](fermat-deficit-lattice.md)
bounds each such root's logarithm by \(K=O_{q,e}(\sqrt{Et})\).
The \(O_e(1)\) components spending charge or containing
ordinary 3 or 5 therefore contribute \(o(E)\). Of the
remaining neutral components, if one has two or more
leaves, its gain is at least \(1+1/v\) for each leaf
\(v\). Thus \(\Delta\ge2^B/(v+1)\). Two leaves give
\(B\ge2(B-\log_2\Delta)\), so \(B\le2\log_2\Delta=O(t)\).
Such roots have distinct Mersenne leaves with
exponents \(O(t)\), and their combined logarithm is
\(O(t^2)=o(E)\).

Every remaining component is a neutral unary chain
from a Mersenne leaf \(2^k-1\). The finitely many
possible \(k\le97\) cost \(O(K)\) in total. For \(k>97\)
the [modulo 5 argument](fermat-irregular-mass-limit.md)
forces every gap to be \(1\bmod4\). This only uses the
absence of ordinary 3 and 5 and their suppliers in
the component, which holds here for every fixed core.
The chain deficit is at least \(2^G\) where \(G\)
is its total internal shift valuation. Thus
\(\Delta<2^{50}E\) implies \(G\le t+49\).
A last nonunit gap would leave a prefix of span at
most 48, since at least \(t+1\) unit steps must follow
it. The replay excludes this, so the remaining
components are all-unit chains.

For all-unit chains the [initial run bound](fresh-mersenne-constant-gap.md)
requires \(k\equiv1\bmod d_t\), where \(d_t\) is the
smallest power of two greater than \((t+3)/2\).
There are \(o(K/d_t)\) prime exponents \(k\le K+1\)
in this progression. Indeed, sieve it by any fixed
finite set of odd primes, whose product is coprime
to \(d_t\). The surviving fraction is bounded by the
product of \(1-1/\ell\) for those primes, with an
additive error bounded in terms of the sieve alone.
The product can be made arbitrarily small. Distinct
roots have distinct leaf exponents, so their log
mass is \(o(K^2/d_t)=o(E)\).
