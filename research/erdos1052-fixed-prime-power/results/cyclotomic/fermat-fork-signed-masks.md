# Signed masks at arbitrary charged Fermat forks

Take a charged ordinary prime \(r\mid2^{2^t}+1\), and set \(H=t+1\).
Its shift is \(r+1=2\cdot3^j\prod p_i\) with \(j>0\), and its odd
part is \(1\pmod{2^H}\). Use the visible tree through cumulative dyadic
depth \(H\) from [the sparse precision bound](fermat-fork-sparse-precision.md).
There is a stronger way to ignore side branches, even when their
number and sizes are unbounded.

## Collapsing inert side branches

At a visible vertex at depth \(d\) with dyadic shift valuation \(b\),
the product of its children matters only modulo \(2^{H-d-b}\).
Any child whose actual prime is congruent to \(+1\) or \(-1\) to that
precision may be replaced by that sign. Its entire descendant subtree
then disappears from the calculation. One can replace all such
children at once. Only the product \(\sigma\) of their signs remains,
so the effective recurrence evaluates at \(X=2\) as
\[
 P=\sigma 3^a X^b\prod P_i-1,
\]
where \(a\) is the local charge and the product is over the retained
children. This replacement is valid at every depth by induction on
the available precision. In particular a child whose own shift has
valuation at least the relevant precision is automatically a negative
sign, irrespective of its arity.

On an effective unary segment, one can group neutral signed shifts
\(p=\sigma 2^b p'-1\) into a repeated block. The map of one block is
\(F(x)=A x-C\), where \(A=\epsilon 2^G\), \(\epsilon\) is a sign, and
\(G\) is the sum of its dyadic shift valuations. With
\(\alpha=C/(A-1)\), its \(n\)-fold iteration is represented by
\[
 P=\alpha+\epsilon^n X^{nG}(P_{\rm end}-\alpha).
\]
This is an exact identity at \(X=2\) and remains valid after discarding
terms beyond the horizon. If the reduced denominator of \(\alpha\) is
coprime to 3, the block can be compressed without losing the modulo-3
information that underlies the precision estimate. Its coefficient
cost is bounded by the block itself, independently of \(n\).

For example, the alternating effective unit steps \(+2x-1\) and
\(-2x-1\) combine to a block with multiplier \(-4\). Its fixed point
has denominator dividing 5. Thus an effective path can alternate
these masks arbitrarily often, with arbitrarily many collapsed negative
side children, and the whole run still has a fixed coefficient cost.
In contrast a constant negative mask \(-2x-1\) has fixed point
\(-1/3\). It can carry the denominator required by a charged root.

## A precision bound using mask blocks

For each retained polynomial \(P\), choose a positive common odd
coefficient denominator \(D\) with \(3\nmid D\), and give it weight
\(W(P,D)=\max(D,\|DP\|_1)\). A sign literal has weight 1. At an
ordinary retained vertex, taking the product of child denominators
gives
\[
 W(P,D)\le(3^a+1)\prod_i W(P_i,D_i).
\]
At a compressed block whose fixed point is \(u/v\) in lowest terms
with \(3\nmid v\), choose denominator \(vD_{\rm end}\). Its weight
is at most \((v+2|u|)W(P_{\rm end},D_{\rm end})\), by the two exact
affine terms above. A block crossing the horizon can use just the
fixed point, and satisfies the same bound.

At the charged root, use the product \(D\) of all retained child
denominators. The polynomial for \(D((r+1)/2-1)\) has every coefficient
a multiple of 3 except the contribution \(-D\) at exponent zero.
Its integer evaluation vanishes modulo \(2^H\). As \(3\nmid D\), all
partial sums below the horizon are nonzero, and the [signed precision
inequality](fermat-fork-sparse-precision.md) bounds \(H\) by the total
integer coefficient mass. In particular
\[
 H\le (3^j+1)\prod_i W(P_i,D_i).
\]
With bounded charge budget, this excludes charged Fermat roots of
unbounded height whenever the effective visible tree is covered by
boundedly many retained vertices and repetitions of boundedly many
blocks from a fixed finite library whose fixed denominators are
coprime to 3. There is no bound on the number, arity, shifts, or
sizes of collapsed side subtrees.

Blocks whose reduced fixed denominators contain 3 can instead be
expanded with no denominator. Indeed
\(F^n(x)=A^n x-C\sum_{k<n}A^k\), so its polynomial weight is at most
\(W(P_{\rm end},D_{\rm end})+n|C|D_{\rm end}\). With a fixed finite
library and boundedly many compressed operations, the number of
repetitions of at least one such obstructing block must grow. On a
single effective path with boundedly many blocks and ordinary steps,
this gives a linear bound: the final denominator remains bounded
because only the 3-free compressed blocks contribute to it, and each
of the other repeated blocks then adds at most a fixed multiple of its
repetition count. Thus the sum of the repetition counts of the blocks
with 3 in their fixed denominators is \(\gg H\). If every such block
uses at least one negative sign, the path has \(\gg H\) negative
masks. A negative mask must use a real negative side child and cannot
be produced by arbitrarily many positive side children.

## Dyadic cost of a long signed-unit spine

The cost can also be proved directly for an effective path of signed
unit steps, without placing the masks in a finite library. Suppose its
starting value is congruent to one of a fixed finite set of rational
2-adic units \(N/M\), each reduced with \(3\mid M\), to the full
remaining precision. This is the situation when the charged root has
just one retained child and its fixed noncollapsed side factors are
absorbed into \(M\). Along its effective unit steps, the same
congruence propagates to declining precision under
\[
  \frac{u}{M}\longmapsto\frac{\sigma(u+M)}{2M}.
\]
The numerator is odd, coprime to \(M\), and bounded in magnitude by
\(K=\max(|N|,M)\). Coprimality follows because 2 is a unit modulo \(M\).
The numerator is odd as long as a subsequent unit step is feasible,
which is checked modulo 4 before the division. To continue with a
unit step at the next node, the sign is in fact unique while two bits
of precision remain: it is the one making the next value
\(1\pmod4\). The bound on positive runs needs only integrality. After
\(\ell\) consecutive positive masks the numerator is
\(M+(u-M)/2^\ell\). Since \(u-M\ne0\), integrality gives
\(2^\ell\le K+M\). Therefore a signed-unit prefix of length comparable
with \(H\) has \(\gg H\) negative masks, with constants uniform over
the finite set of starting values.

Each negative mask involves at least one distinct side child
\(p\equiv-1\) at the remaining child precision \(h_p\). Its actual
shift valuation satisfies \(v_2(p+1)\ge h_p\). Along a single unit
path these precisions are distinct positive integers, so \(m\) negative
masks contribute at least \(m(m+1)/2\) to the dyadic forest budget.
Distinctness of the side primes follows from unique ordinary supply.
Thus this branch spends \(\gg t^2\) dyadic units on negative side
children alone. If these side children are all ordinary leaves, only
boundedly many can be charged. All others are distinct Mersenne primes
with distinct prime exponents. The sum of \(m\) distinct prime exponents
is \(\gg m^2\log m\) by the elementary upper bound
\(\pi(x)=O(x/\log x)\). In that subcase the dyadic cost is
\(\gg t^2\log t\), and an escaping family would force infinitely many
Mersenne primes. The exponential total dyadic budget alone does not
exclude this possibility.

## Exact mask density for a pure charge denominator

For odd \(M>1\), every unit residue class modulo \(M\) taken up to
sign has exactly one representative \(u\) satisfying
\(|u|<M\), \(u\equiv M\pmod4\). Indeed each ordinary residue class
has exactly one odd representative in that interval, the two classes
up to sign give opposite odd representatives, and exactly one of those
is \(M\pmod4\). The signed-unit map on these representatives induces
multiplication by \(2^{-1}\) on the quotient by sign. At every retained
step for which the next shift is still a unit, the congruence forces
precisely that representative. This identifies the full mask word
along a signed-unit interval, except possibly its final boundary step.

For \(M=3^j\), the order of 2 modulo \(M\) is \(2\cdot3^{j-1}\), by
lifting the exponent. The quotient by sign is one cycle of length
\(3^{j-1}\). Since \(u+M>0\), a mask is negative precisely when the
next representative is negative. The number of negative states in a
period is
\[
 N_-(j)=\frac{3^{j-1}+(-1)^{j-1}}2.
\]
To count them, take \(v=-u\) in \([1,3^j-1]\) with
\(v\equiv-3^j\pmod4\) and \(3\nmid v\). If \(j\) is odd this is the
progression \(1\pmod4\), and if \(j\) is even it is \(3\pmod4\).
Deleting one member in each complete block of three progression
terms, and checking the final one or two terms, gives the formula.
In particular \(M=3\) forces the only state \(-1/3\), with a negative
mask at every interior shift.

When a full signed-unit path starts with this pure charge denominator,
write \(\theta=N_-(j)/3^{j-1}\). Its negative side valuations sum to
at least \(\theta H^2/2-O_j(H)\), by summing the remaining precision over
this periodic set of masks. Further, the first half of the path has
\(\theta H/2-O_j(1)\) actual forks with both a negative side child and
the retained path child above \(2^{H/2-O(1)}/3^j-1\). For the negative
side this follows from its congruence to \(-1\). For the path child
with precision \(h\) and label \(p\), the integer \(3^j p-u\) is a
positive multiple of \(2^h\), since \(|u|<3^j\) and \(p>1\).
This proves the bound at a growing height in the actual prime forest.

## A finite-sieve model with many genuine local forks

The charge, dyadic root congruence, and global dyadic budget alone
do not exclude the negative-mask behavior. For an exact integer
recurrence model, take any finite set of odd sieve primes containing
3 and let \(L\) be the least common multiple of their orders for 2.
Take \(H\) distinct side labels \(Q_i=2^{k_i}-1\), and one distinct
bottom leaf, with every exponent at least \(H+1\) and congruent to 1
modulo \(L\). Choose them in an interval of length \(O_L(H)\). Set
\(P_H\) to be the bottom leaf and define
\[
 P_i=2Q_iP_{i+1}-1\qquad (0\le i<H).
\]
All side labels and path labels are 1 modulo each sieve prime. Also
\(Q_i\equiv-1\pmod{2^H}\), so the masked map is \(-2x-1\) modulo
\(2^H\). After \(H\) such steps, \(P_0\equiv-1/3\pmod{2^H}\).
For the charged root add a distinct side label \(Q_*=2^{k_*}-1\),
with \(k_*\ge H+1\) and \(k_*\equiv-1\pmod L\), and set
\[
 r=6Q_*P_0-1.
\]
Then \(r\equiv1\pmod{2^{H+1}}\). Modulo any sieve prime,
\(Q_*\equiv-1/2\), and therefore \(r\equiv-4\), which is nonzero.
The root spends exactly one charge, since both its children are 1
modulo 3. Every other shift is neutral. All labels are distinct:
the leaves have different exponents, the interior labels increase
upward, and no interior shift is a pure power of 2. Each side label is
used once. The total dyadic sum is \(O_L(H^2)\), much less than the
pure Fermat packet budget \(2^{H-1}\) as \(H\) grows.

This produces arbitrarily many actual branches in the integer
recurrence, with a fixed prescribed sieve and the required Fermat
terminal congruence. Its labels are allowed to be composite and its
root is not required to divide \(2^{2^{H-1}}+1\). Thus a proof for
the Erdős witnesses still needs primality or the exact seed
factorization in a way that cannot be replaced by this finite sieve
and these budget identities.

## An exact seed-complement obstruction to negative masks

The formal recurrence model does not impose the full Fermat seed.
When \(r\) genuinely divides the seed, write
\(P=(2^{2^t}+1)/r\) for its integer complement. An ordinary immediate
child \(p\) divides \(r+1\), so
\[
 2^{2^t}\equiv-(P+1)\pmod p.
\]
For \(t\ge1\), the expression on the left is a nonzero square.
Consequently \(\bigl(\frac{-(P+1)}p\bigr)=1\), using the Legendre
symbol. A negative collapsed immediate child at precision at least
three satisfies \(p\equiv7\pmod8\). For this residue, \(-1\) is a
nonsquare and 2 is a square, so the exact seed equation forces
\(\bigl(\frac{P+1}p\bigr)=-1\).

In particular no such negative immediate child is possible when
\(P+1\) is a power of 2 times a square. This includes \(P=1\), when
the entire Fermat number is prime. More generally, if
\(P+1=2^a3^v u^2\), any negative collapsed child must be neutral and
\(v\) must be odd. In fact \(p\equiv3\pmod4\), and reciprocity gives
\(\bigl(\frac3p\bigr)=-\bigl(\frac p3\bigr)\), which is negative
exactly for a neutral child \(p\equiv1\pmod3\).

For a root of odd charge \(j\) with just one retained child and no
negative collapsed immediate children, the retained label satisfies
\(p\equiv3^{-j}\pmod{2^H}\). Since \(3^j\equiv3\pmod8\), its
own shift has dyadic valuation exactly 2 for \(H\ge3\). This contradicts an initial signed-unit spine.
It also forces a charge at that child or at one of its ordinary
children. If they were all neutral, reducing the child's shift
modulo 3 would instead force an odd dyadic valuation. This supplies
an unconditional rejection of the negative-spine model at the full
Fermat prime, or at any proper factor with the stated square class
of the complement, without restricting subtree arities.

In fact the square-class condition gives a finite charge restriction
without **any** mask hypothesis. If \(j\) is odd, the product of all
ordinary immediate children is \(3\pmod4\), since it equals
\((r+1)/(2\cdot3^j)\). An odd number of those children are thus
\(3\pmod4\). None can be \(7\pmod8\) under the square-class condition,
so each is \(3\pmod8\) and has an even shift valuation of 2. Each
requires a charge either at itself or among its ordinary children.
The resulting charged witnesses are distinct for distinct immediate
children by supplier uniqueness. In particular any odd-charge full
Fermat prime terminal has another charged vertex within depth two,
with no bound on its arity or on its ordinary leaves.

For a further exact special case, suppose \(r=2^{2^t}+1\) is prime,
\(t\) is odd, and it has exactly two ordinary children. Put
\(b=2^t-1\). Its root charge is 1, by lifting at 3. The two children
multiply to \((2^b+1)/3\). If a fixed ordinary prime \(q\) satisfies
\(2^b\equiv2\pmod q\), it cannot be a child of either of these two
children. Otherwise one of the two would be \(-1\pmod q\), and the
other would be \(-1\pmod q\) as well because their product is 1
modulo \(q\). That would supply the same ordinary prime twice.
Thus if both immediate children are neutral, at least one charged
ordinary grandchild \(q\) must satisfy \(2^b\not\equiv2\pmod q\).
For fixed \(q\), the prohibited congruence is equivalent to its
order for 2 dividing \(2^t-2\), which is an exact finite modular
restriction on the possible charged labels at that depth.
