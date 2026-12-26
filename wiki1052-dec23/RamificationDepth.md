# A concentrated return requires arbitrarily many ramified extensions

**Conditional written deduction.** Use the rational-point case of
[OpenAI, Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249)
through the log-model arguments of [SaturatedPaths](SaturatedPaths.md)
and [ReverseDepth](ReverseDepth.md). Neither the external proof nor
the geometric application is independently verified here. Logs are
binary. Use the field over **the rationals**, without adjoining
arbitrary small sequences as coefficients.

Let n be unitary perfect, a=ν₂(n) tending to infinity, log n≤Ca.
Suppose the first k odd suppliers of 2 account for a+1−o(a) copies
for some fixed k. On any diagonal limit as in ReverseDepth there
is a backwards simple path of odd primes

    q₀ ← q₁ ← q₂ ← ...

ending at a supplier with c=lim ν₂(q₀+1)/a>0. Every vertex
has a positive log-base rate b_i=lim log q_i/a, and Σ b_i≤C.
Fix a nonprincipal ultrafilter. On the field generated in the
ultraproduct by these coordinates put v=lim ν₂/a. Then

    v(ℚ(q₀,...,q_j)*) = (c/m_j) ℤ,
    m₀=1,   m_j divides m_{j+1},   c/m_j ≤ b_j.                   (1)

Consequently Σ 1/m_j≤C/c and m_j/j tends to infinity. In
particular this field has nondiscrete 2-adic value group despite
each finite stage having discrete value group.

Even if one adjoins 2^a and **all** odd vertices in the visible
return component of ReverseDepth, the full group is a nondiscrete
subgroup of ℚ. In every enumeration starting with 2^a in which
each new odd prime is supplied by a previous row, infinitely many
steps are algebraic with ramification index at least two. Such an
enumeration exists by reachability, e.g. successively append finite
connecting paths to the next listed vertex, skipping repeats.

## A local estimate with a positive initial cost

Use a finite chain from q_j down to q₀, taking **prime bases** as
coordinates. All exponents on the chain are bounded and may be
fixed in the ultrafilter. A coordinate has log height O(a).
The normalised valuation on the generated field is defined since
any fixed rational expression has height O(a) by elementary
height inequalities. It is trivial on ℚ.

On each fixed smooth projective model with reduced simple normal
crossings boundary D define the slack

    σ = lim (N¹(D) − h(K+D))/a.

It is nonnegative by truncated Vojta at arbitrarily small fixed
errors. Track also the normalised local height l of D at 2.
Start with the q_j-line and boundary 0,∞. Its log canonical
bundle is trivial and the count costs b_j because q_j is prime.
Here l=0. We can keep

    σ+l ≤ b_j                                                      (2)

as we adjoin the successive primes. The following details matter
because the starting slack is positive.

* For a generically finite morphism including resolution, take
  the reduced inverse boundary. The log discrepancy is effective
  and the counts agree up to O(1), so σ cannot increase. The
  reduced inverse divisor is at most the full pullback, so l
  cannot increase either.
* To expose a shift q^e+1 or another function, first resolve the
  maps with the old boundary. Add the remaining reduced zero and
  pole components E. The increment of the count is at most
  h(E)−λ_{E,2}+O(1) since the prime 2 costs at most one bit in
  the count. Thus (2) persists by additivity.
* For a new transcendental coordinate take the product with its
  projective line, with sections 0,∞. The log canonical bundle
  pulls back. The added prime support already meets the exposed
  shift of its supplier, up to fixed bad primes. The added local
  cost at 2 is zero since the new coordinate is an odd prime.
  For an algebraic coordinate use the first rule and expose its
  map as needed. All operations involve finitely many fixed models.

Expose q₀+1 at the end. Its normalised 2-order is c>0. The centre
of the valuation therefore lies on at least one component of the
reduced boundary. The local height of that component is the value
of a local equation at the centre, as in the
[centre argument](SaturatedPaths.md#the-starting-prime). This is
a strictly positive member of the value group of the chain field.
In particular its **least positive value**, if one exists, is at
most l≤b_j. A bound on the reduced divisor alone would not give
c≤b_j, since the pullback of q₀+1 can have high multiplicity.

## Why the groups are discrete at finite stages

By ReverseDepth a fixed finite directed path from 2 reaches q_j.
Follow this path and then the chain to q₀, skipping adjoining
coordinates already present. Start at P=2^a, whose value is 1.
The initial model now has zero slack. The codimension-one centre
argument of SaturatedPaths applies with the prime coordinates,
exposing each fixed power shift before adjoining a child. At a
transcendental step the residue is transcendental over the old
residue field and the group does not change. At an algebraic
step the value group grows by the finite ramification index.
Thus the enlarged finite field has group (1/M)ℤ, where M is
the product of those indices. This also proves c rational.

Its chain subfield has a nonzero subgroup containing c, necessarily
of the form (c/m_j)ℤ. On ℚ(q₀) the valuation of a polynomial is
the multiplicity at −1 times c, by factoring off q₀+1. Nested
subfields give divisibility. Applying (2) proves (1). For the
growth statement, monotonicity gives

    floor(j/2)/m_j ≤ Σ_{i=ceil(j/2)}^j 1/m_i → 0.

Each finite prefix of a forward enumeration has discrete group
as above. Their union contains the arbitrarily fine groups from
(1), forcing infinitely many genuine index increases. In
particular no uniform bound on the product of algebraic degrees
along all forward constructions is possible.

## Finite arithmetic consequences

For every fixed C,k and positive integers N,D there exist η,δ>0
and integers B,L such that for sufficiently large a, log n≤Ca
and R_k≤ηa force the following finite configuration.

Start with P=2^a. List at most L distinct odd prime factors,
each supplied by an earlier member of the list or P, each of log
size at least δa. At **N distinct steps**, writing z for the
new prime and X for all the preceding coordinates including P,

1. There is an integer polynomial F(X,Z) with degree and absolute
   coefficients at most B, of degree at least two in Z, satisfying
   F(X,z)=0 with nonzero leading coefficient after substitution.
2. There is no representation z=A(X)/B₀(X) with nonzero evaluated
   denominator and integer polynomials of degree and absolute
   coefficients at most D.

Indeed choose N ramified steps of one forward enumeration and
the finite prefix through them. Each minimal polynomial gives
the positive witness by clearing denominators. Each new coordinate
is outside the predecessor field, so each of the finitely many
rational-function candidates fails on an ultrafilter-large set.
Intersect these sets and take δ below the smallest positive base
rate. A diagonal sequence of failures with η,δ decreasing to zero
and B,L increasing to infinity would contradict these fixed
witnesses. The bound B may depend on D.

There is also a simple-path consequence. On some odd path of at
most L edges ending at a leading binary supplier, with all base
logs at least δa, some ratio of integer polynomials in the path
bases of complexity at most B has 2-order between δa and a/N.
Take a stage in (1) with least value strictly below 1/N and use
a field element of that value. Increase B,L and decrease δ,η
as necessary. The estimates here give no numerical search limits.

## Scope

For a single positive limiting binary payment, the same cost
bound holds along any fixed visible odd ancestry path, by the
last paragraph of ReverseDepth. Infinite ancestry is forced here
only under concentration. Unbounded ramification is possible for
abstract towers of fields. This argument does not eliminate it
for unitary perfect numbers.

[Lean](RamificationDepth.lean) checks the budget updates, a block
sum and the reciprocal inequality ([output](RamificationDepth.log)).
It does not check the model construction or the limiting field proof.
