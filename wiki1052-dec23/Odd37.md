# A long chain cannot have a small odd ancestor at bounded distance

Use the [maximal odd chains](Gaps32.md) and the notation of
[Reach35](Reach35.md). Write x_p for the head of the chain ending at
y_p=p^{e_p}, h_p for its number of steps and

    s_p=x_p+1,     t_p=ν₂(s_p),     R=Σ_ends log₂ p,
    a=ν₂(n),       Y=2^a+1,        L_paid=Σ_paid log₂ s_p.

Here paid means s_p/2 composite. Draw an arrow p→q when q divides
s_p, and an arrow from the binary source to q when q divides Y.
Logs below are binary. The exact identities are

    y_p−1=2^{h_p}(x_p−1),      Y ∏_ends (s_p)_odd = ∏_ends y_p,
    a+1=Σ_ends(h_p+t_p).                                             (1)

**Conditional result.** For every fixed d and every ε>0 there is
η>0 such that in every sufficiently large unitary perfect n, if
h_p+t_p≥εR then every odd ancestor r of p at distance at most d
satisfies log r≥ηR. Distance zero is allowed. No tightness or
bound on the number of chains is assumed.

More generally in the limiting description below, an end with
positive rate for h_p+t_p must either be reached from the binary
source at some fixed finite distance or have odd ancestors of
**infinite total full rate**. The second alternative forces
unbounded exponents and L_paid/R tending to infinity along the
chosen ultrafilter. For positive rate of h_p, [Seed36](Seed36.md)
also excludes direct binary supply under its additional inputs.

The first assertion and the alternative use the rational-point
[truncated Vojta input](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249)
through the model argument of [SaturatedPaths](SaturatedPaths.md)
and [rational abc](ArtinForest.md#inputs-and-provenance) through
the [individual height bounds](Dispersion34.md#scale-and-a-cut).
No finite-cover, stable-curve or density input is needed for these
two assertions. This is a written conditional deduction.

## An odd support construction

Take a nonprincipal ultrafilter along a sequence with n tending to
infinity. Then R tends to infinity and a and every log y_p are
O(R) uniformly by the individual height bounds. Work in the field
of rational sequences of height O(R), identifying sequences equal
along the ultrafilter. Rational height here is the log of the
larger absolute entry of a reduced fraction. Write k for the
subfield of height o(R).

Start with all nonzero rationals in this sequence field whose
numerator and denominator together have log radical o(R) and
whose two-order has absolute value o(R). This includes k* and
all odd prime powers y_r with log r=o(R), even for growing e_r.
Let F₀ be the relative algebraic closure of the field they
generate. From F_j one may adjoin every sequence of odd primes
z of log O(R) for which some f∈F_j* has ν_z(f) nonzero along
the ultrafilter. Take relative algebraic closure again to form
F_{j+1}. Only individual fixed witnesses are needed. Then

    |ν₂(g)|=o(R)    for every nonzero g in ⋃_{j≥0} F_j.                (2)

The support condition concerns a single prime at each adjunction.
We need no positive lower bound on its rate.

Here is the model proof, spelling out the place at two. Any
fixed element uses a finite list of initial entries, witnesses,
adjoined primes and algebraic equations, in order of dependence.
Indeed a field expression or a polynomial uses only finitely many
coefficients and the layer index is finite. Use smooth projective
models over the rationals of these finitely generated sequence
fields. A tuple is generic on its model along the ultrafilter by
the ideal of its identities. The ample heights on a fixed model
are O(R) by rational expressions on an affine chart. Thus for
each fixed reduced normal crossings boundary D on a model V the
input for all fixed positive errors gives

    h(K_V+D) ≤ N¹(D)+o(R),

with truncated finite-prime count, as in
[the generic sequence convention](VojtaTwoSteps.md#working-with-generic-sequences).
We maintain simultaneously

    h(K_V+D) = N¹(D)+o(R),         λ_{D,2}=o(R),                     (3)

where λ is local height. Begin on a point with empty boundary.
Equivalently start on the product of projective lines for any
independent initial coordinates with zero and infinity marked.
Its log canonical bundle is trivial and both the count and
the local contribution at two are o(R).

* A finite algebraic extension or resolution, with reduced
  inverse boundary D', preserves (3). On a resolved morphism
  π the determinant of pullback of log differentials gives
  K_{V'}+D'=π*(K_V+D)+E with E effective. The count changes by
  O(1), so the upper inequality forces h(E)=o(R). Also D'≤π*D,
  giving the local bound. This includes algebraic adjunctions
  of any required coefficients.
* Resolve any fixed nonzero rational function as a map to the
  projective line and enlarge the boundary by its remaining
  zero and pole components G, reduced, first resolving the union.
  If Δ is the count increment then
  Δ≤h(G)−λ_{G,2}+O(1). Indeed away from two and finitely many
  bad places each new hit costs at most its intersection
  multiplicity times log prime. The truncated contribution of
  two is bounded even if two is bad. All omitted local heights
  other than the displayed one are bounded below with summable
  errors. Apply the upper inequality to D+G and use (3) for D.
  This gives λ_{G,2}=o(R) and equality in the height estimate
  for D+G. In particular we may expose any witness this way.
* A new transcendental coordinate is adjoined by taking the
  product with its projective line, marking zero and infinity.
  The log canonical divisor pulls back. For an initial entry
  the new count and local cost are o(R) by definition. For an
  adjoined odd prime z expose its witness first. The only possible
  new finite prime z already meets the old boundary outside a
  fixed finite set of bad primes, by the resolved witness map.
  Thus the increment is O(1). The coordinate has two-order zero,
  so it adds O(1) to the local cost at two.

These are the operations of
[SaturatedPaths](SaturatedPaths.md#keeping-equality-in-the-height-inequality)
with S={2}. At the end expose g itself. The full pullback of
zero and infinity is bounded by a fixed multiple of the final
boundary, so its local height |ν₂(g)|+O(1) is o(R). This proves
(2). All model constants are used for one finite calculation
at a time. In particular no passage to uniformly bounded
multiplicities over a growing tower is involved.

## Application along a path

If y_r belongs to F_j then (2) applied to y_r−1 and (1) show

    h_r ≤ ν₂(y_r−1)=o(R).

Consequently 2^{h_r} belongs to k, and s_r=2+(y_r−1)/2^{h_r}
belongs to F_j. In particular t_r=o(R) by (2). Any next prime
q dividing s_r belongs to F_{j+1}. If its limiting log divided
by R is positive then e_q is bounded, hence fixed along the
ultrafilter, and y_q belongs to F_{j+1}. Otherwise y_q is one
of the initial entries. This last distinction avoids raising a
field element to a varying exponent.

Starting at log r=o(R), induction reaches any fixed depth, with
h+t=o(R) at every reached chain. If the asserted uniform η
failed, choose n tending to infinity and witnesses with
log r/R tending to zero, passing to a fixed length at most d.
The induction contradicts h_p+t_p≥εR. The vertices of these
paths need not be fixed primes.

## A backward sum and the largest end

Call an end base visible when b_q=lim(log q)/R is positive and
write H_q=e_q b_q for its full rate. The visible bases form a
countable set since any finite list of distinct ones has total
base rate at most one. All arrows mean divisibility along the
ultrafilter. Suppose p has positive limiting (h_p+t_p)/R and
no finite path from the binary source reaches it. Let A consist
of p and every odd ancestor at any fixed finite distance. Every
member is visible by the first assertion. No member receives
a copy from Y. Each q∈A has precisely e_q incoming copies from
A by (1). Indeed these finitely many suppliers can be selected
along the ultrafilter, including a supplier repeatedly if needed.
Each selected supplier is again at fixed distance from p.

Write m_{rq}=ν_q(s_r) along the ultrafilter and
d_r=lim(h_r+t_r)/R. The exponents in each column are bounded by
e_q. With nonnegative sums we have

    Σ_{r∈A} m_{rq} b_q = H_q,       Σ_{q∈A} m_{rq} b_q ≤ H_r−d_r.

The second inequality first holds on finite subsets by taking
the log of the odd part of s_r, since log s_r=log y_r−h_r+O(1).
If Σ_{q∈A} H_q were finite, summing and interchanging the sums
would contradict d_p>0. Hence this series diverges. Since
Σ b_q≤1 the exponents on A are unbounded. Also the actual sum
of log y_q over all ends is bounded by a+1+L_paid+R by (1).
Indeed each unpaid odd payment other than that of 3 supplies
one distinct end base, and 3 has no odd payment. Taking finite
subsets of A with arbitrarily large full rate proves that
L_paid/R tends to infinity along the ultrafilter.

Finally suppose the largest end base p has limiting log rate
b>1/2. The refined cut in [Tail35](Tail35.md#the-largest-prime-needs-no-density-assumption)
forces e_p=1 and lim h_p/R≥2b−1. By [Seed36](Seed36.md), under
its additional density and prime-ideal inputs, p does not divide
Y. Thus a direct supplier must be an odd end with visible base
and exponent at least two, since its head successor is divisible
by p and a distinct simple end has smaller base than p. More
precisely its head is at least 4p−1, since 2p−1 would have the
predecessor p and could not be a head. All its own odd ancestors
are visible too. Either there is a binary path of length at
least two to p, or the divergent ancestor alternative above holds.
Neither possibility is excluded by this argument.
