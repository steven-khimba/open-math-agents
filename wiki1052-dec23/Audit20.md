# Adding binary inputs at a moving exponent threshold

I found no contradiction in [Merge19](Merge19.md) under its
conditional height and field assumptions. Here is a larger
simultaneous charge. It also locates the possible obstruction
to using an arbitrarily slow exponent threshold.

Use the notation of Merge19. Let a=ν₂(n)→∞, W={odd v:e_v≥J},
where J→∞. For a seed p dividing Y=2^a+1 put d_p=ord_p(2)/2.
For fixed δ>0 write B_δ for the binary weight at seeds with
log₂ p≥δ d_p, **including all copies**. Let D_K discard from
the odd edge sum the K largest payments at each odd supplier,
with K fixed. There is no cap on H. Then

    H(W) + B_δ ≤ D_K + o(H)                                        (1)

under any of these conditions:

* ln J / ln ln a → ∞,
* the odd part of a has boundedly many distinct prime factors,
* outside a set of binary exponents of natural density zero,
  for any prescribed threshold J=J(a)→∞.

The exceptional set in the last statement is among integers a,
not among unitary perfect numbers. Nothing here rules out a
sequence lying entirely in that set. For fixed large A and
J≥(ln a)^A, the error in (1) is at most

    a exp(−A ln A+O(A)) + o(H).                                    (2)

The constant in O(A) is absolute.

## The cut at the appropriate scale

Choose any G→∞ with G=o(min(J,a)). In fact (1) holds without
any of the three conditions if B_δ is restricted to the seeds

    log₂ p≥δ d_p,            g_p=a/d_p ≤ G.                          (3)

More generally for this restricted statement it suffices to
assume log₂ p≥δ a/G and d_p≤H_p/δ. To prove it, first consider
H=O(a). The case H/a→∞ follows from Merge19's normalised result
alone since the entire binary input is O(a). These cases suffice
by passing to subsequences.

Denote the chosen seeds by S. They are outside W eventually:
their base logs are at least δa/G whereas every v in W satisfies
log₂ v≤H/J. Fix C≥1 and L. Expand U₀=W∪S forwards to U_t for
t≤L along every edge satisfying H_u≤C H_v. As in Merge19
take t<L with H(U_(t+1) minus U_t)≤H/L, and put U=U_t.

Every endpoint u reached in at most L steps from S has height
at least δa/(GC^L), tending to infinity. Its earlier full
heights and starting binary order parameter are O_(δ,C,L)(H_u).
Thus the local observation of [ReturnCut18](ReturnCut18.md)
applies. In particular ν₂(X_u+1)=o(H_u). Moreover for every
v in W,

    log₂ v/H_u ≤ (H/a) GC^L/(δJ) → 0.                              (4)

Consequently there is no edge of weight ≥εH_u from such a u
to W for any fixed ε>0 eventually. This is a uniform statement
about individual edges by the moving-prime version of the
observation. It does not sum small errors over an unbounded
outgoing list.

At u reached from W, the high-exponent restart argument in
Merge19 gives the same sink bound. For fixed M all payments
back into W with H_u≤M log₂ v have total O_(M,C,L)(H/J)
by the unrestricted merger count, and for fixed ε every
payment ≥εH_u back into W satisfies that comparison for some
fixed M. All these estimates apply to the union of the two
types of reachability, counting overlaps only once.

Let I' be all odd weight arriving from outside U into U minus W,
and let B' be all binary weight arriving into U minus W.
Conservation gives the exact identity

    H(W)+B'+I' = M(U,Uᶜ)+M(U,W)+Σ_(u∈U) τ_u.                       (5)

Here complements are among odd vertices. In particular B'
counts every selected seed input. The first term loses at most
H/L to comparable edges by the layer choice. The second loses
o(H) to H_u≤C log₂ v. The K largest payments per supplier can
be excluded from both remaining sets together. In the first,
each costs H_u/C at most. In the second, heavy payments are
negligible in aggregate as just proved, and the remaining K
cost at most KεH in total. Thus (5) localises the charge, up
to (1/L+K/C+Kε+o(1))H, on

* payments from U to its exterior with H_u>C H_v,
* payments from U into W with H_u>C log₂ v,

outside the chosen K. One can also omit K arbitrary incoming
edges per target in W, by the following aggregate
multiplicity argument. Namely the aggregate
high-multiplicity conclusion of [Audit19](Audit19.md) applies
on U uniformly, so payments of multiplicity ≥M' cost an
arbitrarily small fraction for sufficiently large fixed M'.
The other deleted incoming edges cost ≤K M'H/J. This
additional deletion is not asserted at exterior targets.

Take the limit first with fixed L,C,ε and then send the three
errors to zero. This proves the restricted version of (1).
The exact extra terms B' and I' in (5) are useful when a
particular layer is retained. The hypotheses on S were only
needed to obtain the local estimate and (4).

## The omitted divisors

Write a=2^t m with m odd. Each g_p divides m and p divides
Φ_(2a/g_p)(2), since the order is exactly 2a/g_p. For every
G the omitted seed weight is at most

    a Pr(gcd(U,m)>G) + o(a),                                       (6)

where U is uniform modulo m. Indeed log₂ Φ_k(2)=φ(k)+O(1)
uniformly by Möbius inversion and convergence of
Σ_{j≥1}|log₂(1−2^(−j))|. The number of indices is at most
τ(m)=a^o(1), and the repeated part of Y is o(a) by rational
abc. The degree at g|m is precisely

    φ(2a/g)=2^t φ(m/g)=a Pr(gcd(U,m)=g).

If m has at most b distinct prime factors, the probability in
(6) is ≤b G^(−1/b) for b≥1. Indeed some prime-power component
of the gcd must exceed G^(1/b), and divisibility by its least
such power has probability at most G^(−1/b). For m=1 the tail
is empty.

For arbitrary a, the mean of ln gcd(U,m) is at most
Σ_{p|m} ln p/(p−1) ≪ 1+ln ln a. To see the bound, use the
Mertens estimate for ln p/p up to ln a and Σ_{p|m} ln p≤ln a
above it. Thus the probability tends to zero if
ln G/ln ln a→∞. Taking G=√min(J,a) gives the first assertion.

For (2) put x=ln a, choose G=x^A/ln x and s=ln A/ln x,
with A large and fixed while x→∞. For large x, 0<s≤1/2.
Independence of the prime-power components gives

    ln E gcd(U,m)^s ≤ Σ_{p|m} (p^s−1)/(p−p^s) ≪ A.

The estimate above x uses at most x/ln x prime divisors and
p^(s−1)≤A/x there. Below x use
p^s−1=∫₀^s p^r ln p dr. Partial summation of the Chebyshev
bound for Σ_{p≤y} ln p gives
Σ_{p≤x} p^(r−1) ln p ≪ 1+(x^r−1)/r+x^r uniformly for 0≤r≤1/2,
with the limit convention at zero. Integrating gives O(A)
using (exp(t)−1)/t≤exp(t) for t≥0. Markov's inequality now
gives (2), since s ln G=A ln A+o(1).

Finally for a fixed prescribed J(a)→∞ take G(a)=√min(J(a),a).
The probability in (6) is at most Σ_{g|a,g>G(a)} 1/g.
Averaging with a fixed lower cutoff G₀ over 1≤a≤X gives
at most Σ_{g>G₀}1/g². Letting G₀ grow shows the moving tail
converges to zero in density. It converges ordinarily outside
one density-zero set: choose increasing X_k so for X≥X_k
the fraction up to X where the tail exceeds 1/k is ≤1/k.
On [X_k,X_(k+1)) delete just those exceptions. Earlier deleted
integers above X₁ also exceed the current smaller threshold,
so the total discarded density tends to zero.

## Audit and finite checks

The proof of the unrestricted local merger count must use at
least two distinct high-exponent restarts, not merely two paths.
Removing the largest intervening exponent at each backwards
stage achieves this: if the second largest diverges, two distinct
vertices have bounded-interior paths to the same visible endpoint.
The two-path contradiction then applies. The suffix height lower
bounds follow from a copy of the next prime and the fixed exponent
bound. The initial local lemma uses the disjoint-support theorem
for two different fresh lines; after a shared fresh line it is
essential to shorten to the common prime first. This descent
terminates since both prefixes strictly shorten.

I reproduced all 7,000 finite cuts of Merge19, including 644 with
heavy internal returns and 198 with nonzero selected tail. I
also tested 6,000 divisor-tail comparisons at 1≤a≤1,000 and
G in {1,2,3,7,30,89}, comparing the exact totient sum, a direct
gcd count and the reciprocal-divisor upper bound. These checks do
not validate the external geometric hypotheses.
