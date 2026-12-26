# More than a third via two steps beyond a square

The last section improves the proportion to 2/5. [Half10](Half10.md) proposes 1/2 by handling branching.

**Proposed conditional result for independent review.** Use the
rational-point truncated Vojta input and generic-sequence convention
of [VojtaTwoSteps](VojtaTwoSteps.md), including the use of fixed
total models with small parameters. No number-field input is
required. In the notation of [Order10](Order10.md), for fixed
η,ε>0,

    m ≤ (8/3+η) U + O_{η,ε}(2^(ε k)).                                (1)

Here m counts odd primes, U those of exponent one, and k odd
split recipients. In particular k=O(log m) forces an asymptotic
lower proportion of at least 3/8 simple primes. The proof works
on every prefix by full power, counting the open targets used,
and with matching size as explained below. It leaves the general
problem open. Logs are binary.

## Independence for two different small Pell labels

Suppose p,p' are distinct odd primes with logs comparable to
a scale H tending to infinity. Write D(p) for the squarefree
part of p²+1. Assume log D(p), log D(p') are o(H) and both
labels exceed two. Then p,p' are algebraically independent
over the field of height o(H) in the rational sequence field.

Indeed repeat the odd-zero argument of [Pell10](Pell10.md)
over the small field instead of ℚ. Here are the details for
moving coefficients. In case of dependence take the smooth
projective curve with coordinates f,g given by p,p'. The small
field is relatively algebraically closed by the rational root
bound. Use B for the reduced union of the poles and Z for the
reduced union outside B of odd-order zeros of f²+1 and g²+1.

Descend the curve, functions and marked divisors to a finitely
generated field of small coefficients over ℚ, preserving the
geometric degrees and smoothness. Over a smooth projective
model of this base take a resolved projective total model with
the marked horizontal divisors and bad base fibres in a normal
crossings boundary. Shrink the good base open so all marked
points, zeros and poles extend as disjoint finite étale divisors
after grouping coincident points, with the specified orders.
At the generic sequence the bad base costs o(H) in count
and height, since the base coordinates have height o(H).
The maps and fixed ample heights on the total space cost O(H).
At good primes integrality excludes poles. Simple contact with
Z forces a divisor of D(p)D(p'), while higher contact counts
at most half its local height. Thus

    h(K_total+B+Z/2) ≤ o(H),

where B,Z denote the horizontal closures. This follows by
subtracting half the global height of Z from the truncated
inequality, using lower bounds at the other places and dropping
the effective bad boundary. Any positive degree on the generic
fibre would contradict this by comparing a large multiple with
the pole divisor of f by Riemann–Roch and clearing vertical poles
at cost o(H), as in [VojtaChildren](VojtaChildren.md#a-curve-over-the-small-field).
Hence the genus is zero and deg B + deg Z/2 ≤ 2.

For one pole it is rational and the two polynomials have the
same odd zero pair. The ratio (f²+1)/(g²+1) is a square by
leading coefficients. For two poles neither squared function
plus one can vanish at the other function's pole, by conjugacy
or reality. Each squared function plus one has even divisor
and is a constant times a square. This works even on a conic
without a small rational point, since a rational degree-zero
divisor on a genus-zero curve is principal by Riemann–Roch.
The two constant square classes agree by the sign action on
the poles in Pell10. In either case specialisation gives equal
labels, impossible by [Pell descent](PellSupply.md#parity-labels-and-negative-pell-descent).

## Two counting tools

Put S={2} together with the open targets, s=|S|. For a successor
or other integer Y, its S part includes all copies of primes in S.
Group by the largest ceil(αs) distinct S primes present, or all if
fewer, for small fixed α>0. There are O_ε(2^(ε k)) groups by
[Order10](Order10.md#repeated-powers-with-a-substantial-payment-to-prescribed-primes).
For entries Y in one group, all S supports together cost at most

    (1+1/α) min log Y.                                               (2)

The common list is present in the smallest Y, and all unlisted
S primes occurring have log at most min log Y divided by the
list length if that length is ceil(αs).

Consider disjoint triples of distinct rows

    p²+1=A q²,       q²+1=B r,

where p,q,r are odd primes and H=log p². First we need only
the first relation and disjoint pairs. Suppose D(p)>2 or A=2.

**Tool I.** For any fixed γ,ε>0, if log A≤δH for sufficiently
small fixed δ, there are O_{γ,ε}(2^(ε k)) such pairs with the
S part of q²+1 of log at least γH.

For D(p)>2, group Y=q²+1 as above. If no uniform choice of δ
and per-group count exists, take δ tending to zero and
groups of unbounded size. The H in a group are comparable
by (2) and the γ condition. Their minimum tends to infinity
by distinctness. Select any fixed number t of pairs and pass
to limits at the scale of the minimum. On the p-line the
polynomial p²+1+A has full radical rate H in the sense that
its log radical is H+o(H). Indeed mark infinity, zero and
the roots of x²+1 and x²+1+A. Their log canonical height
is 4 log p+o(H). The prime p and p²+1 cost at most
2 log p+o(H) by the small label. The remaining mark must
therefore supply its full height, and A is negligible.
For two selected pairs the same argument on the product
applies by the independence just proved. Thus their q²+1
supports overlap in o(H) bits. These applications use the
total model over the small parameters with bad fibres as
above, or directly the marked products in [Path4](Path4.md).
The S parts have full distinct weight up to o(H). Taking
tγ>2(1+1/α) contradicts (2).

For A=2 the individual marks are fixed, including x²+3.
The full-radical calculation applies to each large p outside
a fixed finite set. For every t distinct entries in one group
the product of those marked p-lines now loses at least
γ Σ H_i − (1+1/α) min H_i − o(Σ H_i) in truncated count,
by (2), compared with its log canonical height. Take t as
above. The exceptional-set grid argument of [Order10](Order10.md#a-uniform-bound-from-a-product-of-marked-lines)
bounds the size of the group: all distinct t-tuples lie in
a fixed proper closed set, and multiplying a vanishing polynomial
by all pair differences covers the entire Cartesian power.

**Tool II.** For sufficiently small fixed δ, if both log A and
log B are at most δH, all but O_ε(2^(ε k)) triples have a simple
closed child at r. Here the prime labels need no restriction.

First log rad(r+1) ≥ 0.9 H once δ is small enough and H is
large enough. Otherwise take a sequence with δ tending to zero.
Use the same single p-line calculation with the last polynomial

    x²+1+A(1+B),

whose value at p is AB(r+1). The shift is different from 0
and 1, all coefficients are small, and the same count gives
log rad(r+1)=H+o(H). If r has no simple closed child, every
prime of r+1 outside S occurs to exponent at least two. Thus
its S part has log at least 0.7 H for large H, from the
0.9 bound and log(r+1)≤H+O(1).

Group Y=r+1 by (2). Apply the marked-line grid now to the
rational coordinates

    z=B(r+1)/q²=1+(1+B)/q².

For δ<1/20 and H large the denominator in lowest terms is q²
since 1+B<q. These coordinates are distinct, of heights
at least (1−δ)H. Mark 0,1,∞. Per row the count apart from
the S part of r+1 is at most

    log q + log(1+B) + log B + (log(r+1)−0.7H)/2
      ≤ (0.65+2δ)H+O(1).

Counting the S primes of r+1 once across the tuple adds at most
(1+1/α) min log(r+1). Primes in q,B,1+B were already fully
allowed in the per-row estimate, including any in S. Take t
large in terms of α. Every distinct t-tuple has a fixed
proportional deficit outside bounded height. The same exceptional
polynomial argument gives a uniform per-group bound. This proves
Tool II.

## Counting without reusing a simple child

Take an integer J large. Mark repeated rows with a simple closed
child as M. Among other repeated rows discard as exceptions
those of bounded size, those sending at least c log X to S,
and those with more than J repeated closed children. Write A₀
for the remaining rows, using M,A₀ also for counts. By Order10
(4) and disjointness of closed children the exception count is

    E₀ ≤ m/(J+1) + O_{c,ε}(2^(ε k)).

Each A₀ row is a square p² with small label by [Pell10](Pell10.md#applying-the-lemma-to-a-forest).
Uniformly as c decreases and the initial cutoff increases,
log D(p)/H tends to zero, and every closed child of comparable
log height is a square: the odd-exponent children together cost
at most (3c+o(1))H there, and an exponent ≥4 likewise costs
at least a quarter of its height in extra radical loss relative
to counting at half height. By (2) of Pell10 no A₀ child can
have comparable height. For clarity all required small errors
below are fixed by taking c sufficiently small and the cutoff
sufficiently large with J fixed. The assertions follow by
contradiction along c→0 and cutoff tending to infinity.

Set aside A₀ rows with any exceptional closed child. There are
at most E₀ of them. Every remaining A₀ row has a child in M,
since at most J children in A₀ cannot carry its height. Write
B₀ for those with two or more children in M. Then

    B₀ ≤ M − A₀ + E₀.

All remaining rows have a unique M child q² with
p²+1=A q² and log A/H arbitrarily small. For the moment
take just those with D(p)>2 or A=2. Call their number G₀.
The shifted radical of q²+1 is at least (1−ρ)H for any
prescribed small ρ by [Pell10 (4)](Pell10.md), including
label two. Consequently repeated closed children of q² cost
at most 2ρH+O(1) in total. Outside the exceptions of Tool I,
its S part costs less than γH. If q² has only one simple
closed child r, then log B≤(2ρ+γ)H+O(1), so Tool II applies.
Choose the Tool II threshold first, then ρ and γ sufficiently
small, then the Tool I threshold, and finally c and the size
cutoff. This order of choice is independent of m,k.

Reserve one simple closed child for each M row. For each of
the G₀ parents, except the bounded groups in the two tools,
there is an **additional** simple row: either a second simple
child of q² or a simple child of r. These are all distinct by
unique closed supply, and a child of a simple row cannot already
be reserved by a repeated row. Hence

    G₀ ≤ U−M + O_{J,ε}(2^(ε k)).

It remains to count the parents with D(p)=2 and A>2. At most
k of them hit an odd open prime, since their odd successors
are pairwise coprime by Order8. Every other such parent has
an additional closed child: ν₂(p²+1)=1, and its q² payment
has already been removed. This child must be in A₀, and
cannot itself have label two by Order8. The children are
distinct and therefore number at most G₀+B₀+E₀. Combining,

    A₀ ≤ 2G₀+2B₀+2E₀+k
       ≤ 2U−2A₀+4E₀+O_{J,ε}(2^(ε k)).

Thus m=U+M+A₀+E₀ ≤ (8/3)U+(7/3)E₀+O_{J,ε}(2^(ε k)),
giving (1) by taking J large.

To replace k by a matching size, take a maximum matching from
**all odd rows** to open odd targets. Treat matched rows as
exceptions and their matched targets as the entire open list
for the unmatched rows. Discard configurations encountering
matched rows at any of the three named positions, at cost
O(h) by unique closed parents, where h is the matching size.
Every unmatched row has only matched open targets. All original
closed edges retain their status. The proof then uses h instead
of k. If j open targets are removed before matching use h+j.
Consequently U≤(3/8−δ)m forces h/log m→∞ even after removing
O(log m) open targets. No assertion here bounds either count
in general.

## A first improvement using only rational points

In fact the coefficient 8/3 in (1) can be replaced by **5/2**.
Tool I holds for all A. It remains to check the case of labels
two and variable A. Use the same grouping and comparable sequence
of pairs with log A=o(H), now all of label two. As before it
suffices to prove pairwise negligible overlaps of q²+1. For
independent p,p' over the small field this follows exactly as
in Tool I.

For dependent p,p', work on their curve over the small field
with the same argument as in the independence section. Write

    p²+1=2y²,   y=Lq,   t=p+√2 y=(1+√2)^m,

and use primes on symbols for the other row, with m,m' distinct
growing odd primes by Order8. Here L,L' are odd positive integers
of small height. Adjoin y,y' to the curve field before applying
the pole bound. Integrality still applies. Over the extension
by √2 the function t is a nonconstant unit away from the pole
set since its inverse is −p+√2 y. The same holds for t'.
There must be exactly two geometric poles, since one cannot
support the divisor of a nonconstant unit. Comparing divisors
gives t^i/(t')^j of small height for some fixed positive i,j.
Indeed its divisor is zero for some signed nonzero exponents,
the constant lies in the small field extended by √2, and the
positive real rates force the same sign. Thus b=im−jm' is
o(H) and eventually nonzero.

Put ε₀=1+√2. At every odd prime dividing q²+1 the equation

    (t+1/t)²+8L²=0

holds in reduction, and likewise at the other row. At a common
prime ε₀^b therefore equals a quotient of powers of two roots
of these equations in reduction, one from each equation.
The corresponding complex roots have absolute values

    ρ_L or 1/ρ_L,       ρ_L = √2 L + √(2L²+1),

and similarly for L'. Equality with ε₀^b in characteristic
zero would give ε₀^b = ρ_L^(±i) ρ_{L'}^(±j). This is
impossible. The positive odd integers 2L²+1 and 2(L')²+1
are 3 modulo 8, hence neither is square in ℚ(√2). There
is an automorphism fixing √2 negating both radicals, whether
their quadratic extensions coincide or are distinct. It sends
each ρ to its negative reciprocal. Taking absolute values
after this automorphism gives ε₀^b = ε₀^(−b).

The product over all root pairs of the differences from ε₀^b
is consequently a nonzero algebraic integer in ℚ(√2), of
height o(H). The roots and ε₀ are units, and the product
is symmetric in both root sets. Each common prime divides
its rational norm by reduction, so their log sum is o(H).
This proves Tool I in the remaining case.

We may now include all unique-M parents in G₀, giving

    A₀ ≤ G₀+B₀+E₀ ≤ U−A₀+2E₀+O_{J,ε}(2^(ε k)).

Thus m ≤ (5/2)U+2E₀+O_{J,ε}(2^(ε k)). This gives the
asymptotic lower proportion 2/5 for k=O(log m), and the
matching version as before. No bounded-degree extension of
the height input is used here. The argument with √2 after
the pole count uses only a fixed quadratic field and norms.
