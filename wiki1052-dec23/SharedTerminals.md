# A simultaneous radical bound allowing a shared supplier

**Proposed conditional theorem for Erdős 1052.** Use the rational-point
truncated Vojta input and the written geometric deductions of
[TerminalRadical](TerminalRadical.md) and [PrefixTorus](PrefixTorus.md),
including the finite-cover input in the latter. The external proofs
and geometric applications have not been independently checked.
Logs are binary. Use a=ν₂(n), P=2^a, X_p=p^e_p, t_p=ν₂(X_p+1)
for odd primes, and write y→z if z divides X_y+1.

Fix k≥1 and ε>0. There are η,δ>0 such that for every sufficiently
large a and every unitary perfect n, take at most k distinct odd
prime divisors z in a set Z satisfying

    Σ_Z t_z ≥ εa,                 Σ_Z log rad(z+1) ≤ ηa.

Then

    log rad(n) ≥ 2a + Σ_Z t_z + δa.                                 (1)

There is no bound on log n. The same y can supply every z in Z.
Neither a matching nor separate suppliers are required. The
condition on rad(z+1) concerns distinct factors. A large odd
cofactor of z+1 is allowed if concentrated in high powers.

In particular, for fixed k and a sufficiently small γ>0, if
the top k payments cover all but γa binary copies, then either
log rad(n)≥(3+γ)a or the odd parts of the selected z+1 have
combined log radical ≥γa, counting the union only once. This
uses (1) with ε=1/2, kγ<η/2 and 2γ<δ. The second alternative
is still possible.

## The limiting field

Suppose (1) fails with η,δ decreasing to zero and a tending to
infinity. Use the limiting setup of [TerminalRadical](TerminalRadical.md).
Write K for the small field of height o(a) in the field of rational
sequences of height O(a), U for elements with log radical o(a)
of their combined numerator and denominator, and F=K(U). Use
b_p=lim log p/a, c_p=lim t_p/a and s_p=b_p−c_p. A seed divides
P+1. Discard selected primes with zero limiting binary share
and fix the remaining finite list Z. Put C=Σ_Z c_z≥ε.

As in that note, every individual full height is O(a), and
for every fixed finite list I of distinct odd nonseeds

    Σ_I s_p ≤ C,                s_p≥0.                               (2)

Each odd vertex on a fixed path to Z has positive base rate,
hence fixed exponent. In particular every z in Z has a fixed
finite list of suppliers, identified in the ultrafilter. Each
supplier is odd and a nonseed by the seed and surface exclusions
of TerminalRadical. The selected z belong to F since z+1∈U.

We prove the stronger limiting statement in which the hypothesis
z+1∈U is replaced by **z∈F** for each z in Z, keeping c_z>0.
Thus a fixed algebraic expression in numbers of negligible log
radical is enough, even allowing algebraic extensions by the
relative closure result of [SpineFields](SpineFields.md).

## One budget for all payments from y

Let Y be the union of the supplier lists. For every y in Y we claim

    Σ_{z∈Z} ν_z(X_y+1) b_z ≤ s_y.                                    (3)

### When y is transcendental over F

Use finitely many elements of U giving expressions for all z.
Choose a multiplicative basis modulo K* for their finitely
generated subgroup. Its representatives are algebraically
independent over K by PrefixTorus §3. Start with their product
of lines with zero and infinity boundary, including the small
parameters as usual. This is saturated since the count and log
canonical height have rate zero. Resolve and expose all selected
prime coordinates z on this old field. Saturation persists by
[SaturatedPaths](SaturatedPaths.md).

Take the product with the independent y-line with 0,∞ and
y^e_y+1=0. The log canonical height increases by e_y b_y in
rate. The extra count has rate at most

    b_y + e_y b_y − c_y − Σ_Z ν_z(X_y+1) b_z.

Indeed all copies of the selected primes can be removed from
the shift because their supports are already counted, and 2
itself costs at most one bit. This proves (3).

### When y belongs to F

Here is the real-root argument in detail. By PrefixTorus §2 the
integers y,z and (X_y+1)/z for every actual payment have finite
Laurent expansions in a common multiplicative basis of U modulo
K*. Enlarge the finite list before choosing that basis. The
resulting Laurent polynomial ring over K injects into the sequence
field, so the divisibilities are polynomial identities in the ring.

Each z has just one nonunit irreducible factor, with multiplicity
one. To see this, each nonunit irreducible g has numerator radical
of positive rate. Otherwise its denominator radical is already
negligible by the Laurent expression, so g belongs to U. Adding
g to the finite subgroup and changing to its multiplicative basis
would make a sum of distinct monomials a monomial, impossible
by independence. Outside the supports of the finitely many basis
elements and nonzero coefficients (total log o(a)), every factor
is integral. Thus the positive numerator radical must include z
itself, since their product up to a unit is the prime z. Its
order in z is one, proving the assertion. This argument also
works after any fixed enlargement of the lattice.

For a nonzero sequence f put v(f)=lim ν₂(f)/a. Scale each basis
element u by the real factor t^v(u) for t>0, leaving coefficients
fixed. The evaluated Laurent expression for z+1 has **only terms
of positive weight** after collecting identical monomials.
For z+1∈U this follows by including it among the generators.
More generally PrefixTorus §4 bounds each term divided by z+1
at the prime 2 by 2^o(a), since the exceptional support there
can include 2. Thus each term has weight at least c_z>0.
Consequently z(t) tends to −1 at zero and is positive at t=1.
This argument evaluates the finitely many identities at any
index of an ultrafilter-large set, with the fixed limiting
weights used as real exponents.

At a positive zero of z(t), the identity z | y^e_y+1 implies
that y(t)=−1 and e_y is odd. Since the irreducible z divides
the product of y+1 and the complementary polynomial, and the
latter evaluates to e_y at y=−1, it divides y+1 in the Laurent
ring. The quotient has negligible denominator radical, hence
is integral at the moving prime z. In fact the full multiplicity
in X_y+1 occurs in y+1, since z tends to infinity and cannot
divide the fixed e_y. Multiplying over all selected z paid by
y and including the binary power 2^t_y in y+1 proves (3).

The two cases exhaust the possibilities by relative algebraic
closure of F. In particular the proof has no loss depending on
how many selected primes share y.

## Why equality is impossible

Sum (3) over distinct y. Unitary perfection gives the exact
incoming multiplicities at every selected odd prime. Thus

    C ≥ Σ_Y s_y ≥ Σ_Z e_z b_z ≥ Σ_Z c_z = C.

It follows that each selected z has e_z=1 and b_z=c_z. Every y
in Y has positive surplus by (3), so Y and Z are disjoint.
Every nonseed of positive base rate outside Y has zero surplus
by (2), applied to the union with that one prime.

Now take any input r→y with y in Y and choose z in Z paid by y.
The prime r cannot be 2 because y is not a seed. If r is a seed,
[ThirdReturn (1)](ThirdReturn.md) gives positive odd radical
rate in z+1, impossible since b_z=c_z. Otherwise r has positive
base rate along r→y→z. If it lies outside Y its surplus is zero,
contradicting the two-edge exclusion of TerminalRadical. Thus
every supplier into Y is in Y. This statement covers **all**
inputs because each e_y is fixed, so the finitely many slots
can be selected simultaneously.

Internal incoming weight now equals Σ_Y e_y b_y. Total outgoing
weight is at most that same sum, by the finite product of the
shifts, yet there are also positive exits to Z. This contradiction
proves (1). The argument uses no summation over an infinite graph.

## Scope

Large odd radical in z+1 does not by itself imply z lies outside
F. A genuine failure of the simultaneous bound along a limiting
sequence forces at least one selected positive-share z to be
transcendental over F. The argument does not yet charge such
recipients jointly. Nor does it handle binary weight spread among
an unbounded number of negligible shares.

## Stronger alternative for arbitrary finite sets, including cycles

For any fixed K₀≥k, the same conclusion (1) holds if the small
radical hypothesis on z+1 is **replaced** by the existence of
a set B of at most K₀ odd prime factors containing Z with

    log rad(∏_{v∈B} L_v) ≤ ηa,
    L_v = (X_v+1) / ∏_{w∈B} w^m_vw,       m_vw=ν_w(X_v+1).          (4)

The constants may depend on K₀. Thus if (1) fails, every bounded
enlargement of the selected list must send payments to outside
primes whose combined base logs exceed ηa. Only one copy of each
outside prime counts, irrespective of how many rows use it.
This version uses full shifts. The preceding z+1 test can be
preferable for an odd exponent greater than one.

Indeed in a limiting failure discard from B any vertices with
zero limiting base rate. The cost in (4) changes by o(a) before
normalisation, since only a bounded list of new outside primes
has been introduced. All retained exponents are now fixed, as
are the internal multiplicities. Write E=diag(e_v) and M=(m_vw).
Every column of M sums to at most the corresponding e_w.

Every nonempty subset J of B has a vertex with a supplier
outside J. Otherwise the internal payments multiply to ∏_J X_v,
and ∏_J(1+1/X_v) is an integer. It is strictly between one
and two by the full abundance identity, since 2 is omitted.
This applies at the original integers and hence to the fixed
internal data, since a missing copy at an odd recipient is
detected by the column difference.

It follows that E−M is invertible. Otherwise take a nonzero
real vector in the kernel of its transpose and let J be the
indices of largest absolute coordinate. At a deficient column
of the restriction to J the triangle inequality is strict,
since an incoming copy is missing or comes from an index of
smaller absolute value. This contradicts the kernel equation.

In the sequence field the equations are

    v^e_v + 1 = L_v ∏_{w∈B} w^m_vw,               L_v ∈ U.

For any derivation fixing F, logarithmic differentiation gives
a homogeneous system for Dv/v with matrix

    diag(e_v X_v/(X_v+1)) − M.

Its real specialisations tend to the invertible E−M, so it
is invertible in the sequence field. All the coordinates are
algebraic over F, since otherwise a transcendence basis chosen
among them admits a nonzero partial derivative in characteristic
zero. Relative closure puts them in F. The simultaneous argument
now applies. This proof allows internal cycles and does not
assume that every vertex has an external supplier of its own.

The same argument permits an additional fixed finite list of
outside primes already in F in the limiting calculation. Remove
their powers from each L_v first. Their multiplicities are fixed
for positive base rates and negligible base rates can be left
in the radical.

[Lean](SharedTerminals.lean) checks the finite sum, exhaustion
and cut arithmetic ([output](SharedTerminals.log)). [Exact
integer checks](check_shared_terminals.py) test the internal
matrix and the external products on the known examples
([output](shared_terminals.log)). No geometric argument or
asymptotic conclusion has been formally verified here.
