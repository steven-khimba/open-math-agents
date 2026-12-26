# A finite bound for all ancestors in the small-support field

Use [PrefixTorus](PrefixTorus.md), [SpineFields](SpineFields.md)
and the admissible-field lemma in [Path5](Path5.md). These are
conditional on the written geometric deductions and external
truncated Vojta input. Take the limiting odd ancestry there of
a terminal z with lim ν₂(z+1)/a=c>0 under log rad(n)≤Ca.
All logs are binary. Let k be the small field at scale a, U
the multiplicative group of rational sequences of height O(a)
with log radical o(a) in numerator and denominator, and K=k(U).

**There are at most C/c distinct ancestors in K, including the
terminal if present.** In fact this counts even those ancestors
whose moving prime has nonzero order on some element of K. No
restriction on transcendence degree or on the number of terms in
the representations is needed.

Indeed K is relatively algebraically closed by SpineFields.
It is admissible in the sense of Path5 by taking a multiplicative
basis of any finite list of U elements modulo k*, using the
marked axes on the torus, and including the small coefficients.
The count costs zero on the scale a. Thus if the moving prime of
an ancestor detects K, or the ancestor belongs to K, all primes
on its path to z including itself are in K by the fresh-coordinate
argument of Path5. A prime detects K if its valuation is nontrivial
on K. The converse follows by evaluating the prime itself.

Fix one such path. By PrefixTorus its primes have Laurent
representations over k in a common multiplicative basis of U
modulo k* for the finite data, choosing signs to make basis
elements positive. The basis is algebraically independent.
Each prime polynomial has one nonmonomial irreducible factor
with multiplicity one, up to a Laurent unit. Indeed the proof in
[SpineFields](SpineFields.md#finite-trees-and-the-support-of-a-fixed-rational-function)
applies to any Laurent polynomial taking a prime value of positive
rate. A nonunit factor must have positive radical rate outside
the basis support, or its inverse would be a Laurent polynomial
in a larger lattice. All such support must be at that prime and
its order is one. Two coprime factors cannot meet at the prime,
by the same codimension-two blowup argument. Thus along an edge
u→v the Laurent polynomial for v divides the one for u^e_u+1.

Scale each basis element s by t^β(s) for t>0, where β=lim ν₂/a.
This respects products and the finite Laurent identities, since
β is zero on small constants. Every term in the collected Laurent
polynomial for z+1 has β at least c. This is precisely the
finite-place interpolation estimate of PrefixTorus §4 applied
with 2 included in the old support. Namely the log positive part
of the 2-adic absolute value of each term divided by z+1 is o(a).
Consequently the scaled z tends to −1 as t decreases to zero
and is positive at t=1. Here real functions of t are evaluated
at each actual index on an ultrafilter-large set, with the
exponents β fixed.

At a positive zero of the scaled v the scaled u must be −1,
so e_u is odd and u itself has a zero further towards 1.
Moreover v divides u+1 in the Laurent ring. To see the latter,
factor u^e_u+1 as (u+1) times the alternating quotient. At −1
the quotient takes value e_u, so v cannot divide that quotient.
The evaluation of the resulting Laurent divisibility at the
moving prime v gives v | u+1 since denominators of the basis
terms and fixed coefficients have negligible log radical.
Iterating from z shows b_u≥b_v on each edge. Every prime on the
path therefore has b≥b_z≥c. The radical budget proves the claim.

In particular beyond a finite part of the ancestry, all these
moving prime valuations are trivial on the entire field K.
For any infinite simple backwards path, the tail beyond this
finite set has positive transcendence degree even over K.
The conclusion leaves open paths with algebraic dependences
over K involving additional transcendental generators.
