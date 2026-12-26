# Orders on large divisors must agree up to small factors

Use the conditional hypotheses of [Binary25](Binary25.md).
Write L=log₂ a, J=log* a and L_m for the m-fold binary
logarithm of a, for fixed m≥1. For an odd integer b>1 write
v(b)=ord_b(2).

**Exclusion.** Fix 0<θ<1. The fixed-power bound

    Σ_{p∈𝓑, d_p>a^η} log₂ X_p ≥ c a                                (1)

holds for suitable fixed η,c>0 at all sufficiently large a
with odd divisors A,B≥a^θ satisfying

    v(A) / gcd(v(A),v(B)) ≥ L_m.                                   (2)

Here 𝓑 contains the odd rows branching or paying at least nine
copies to 2. There is no upper bound on the orders in this
criterion. When A,B are primes, it suffices to have the ratio
in (2) exceed C J for a suitable constant C. In particular
this excludes a product of two comparable odd primes whose
orders have quotient by their gcd growing faster than J.

**Structure of a failure.** Fix also 0<ε<1. After taking η,c
sufficiently small, any failure at large a has an odd divisor
G of a, with V=v(G), such that

    a/G ≤ L_{m+1},           V ≤ L^(C_ε J^ε).                       (3)

For some integer 1≤s≪_ε J^ε and an absolute C₀, every divisor
b>1 of G satisfies

    V/v(b) ≤ C₀ J (C₀ L / log₂ b)^(s+1).                           (4)

For each fixed θ we additionally have

    V/v(b) ≪_θ J       whenever b≥a^(θ/2).                        (5)

In particular, under the probability distribution on primes
assigning p weight ν_p(a) log₂ p / L, we have

    ord_p(2) = V^(1−o(1))                                          (6)

outside a set of weight o(1), with the exceptional set including
2. The proof gives a common divisor of a on which all the
selected rational labels are units, then uses their low rank
to compare orders even on much smaller divisors. A single
prime carrying nearly all of a still fits these conditions.

## Retain all the labels on one modulus

Use [Binary25 (1)](Binary25.md#a-cutoff-on-the-index-of-the-seed-order)
before selecting p₀ or a common tuple. As in Binary23, retain
only positions having at least n₀ sufficiently large distinct
run lengths, for a fixed n₀ chosen below. Removing all smaller
clusters and bounded lengths costs O_{n₀}(ηa)+o(a), so a fixed
pair of bounded words still carries ≫a bits for small enough η,c.
At these positions u we have

    0<u,log₂ P≤R=C₃√(aηL),      b_u=A_h/d<1,
    2^u d ≡ A_h mod g,          g|a odd,     a/g ≤ 2^O(J).

The ratio b_u does not depend on h at u. At each position take
the shortest retained h. Since two successive gaps at large h
in [Binary19](Binary19.md#shorter-runs-and-multiplicities-at-a-common-t)
take h to at least 2^h and h≤a, we may take n₀=1+2(m+4)
to ensure h≤L_{m+4}. Thus A_h≤C₄ L_{m+3} for an absolute
constant C₄. Put

    Z=lcm(1,…,⌈C₄ L_{m+3}⌉),        G=g/gcd(g,Z).

By the elementary lcm estimate of Binary25,

    log₂(a/G) ≪ J+L_{m+3} = o(L_{m+2}),

which proves the first inequality of (3). Write b_u=B_u/D_u
in lowest terms. Its cancelled common factor divides Z.
Consequently 2^u D_u≡B_u mod G, and both B_u and D_u are
units modulo G by coprimality. This cancellation works
simultaneously for **every** retained u.

Let N be the number of these positions. By the O(J) entries
per position, N≫a/(JR). By [Packing22](Packing22.md#arbitrarily-small-powers-of-j-in-both-repetition-bounds)
the valuation vectors of these labels span a space of dimension
1≤s≪_ε J^ε. Their coordinates are integers in [−L,L], so
projection onto s independent coordinates bounds the number
of labels by (2L+1)^s. Two equal labels occur with positive
gap O(R(2L+1)^s/N). The gap is divisible by V, proving (3).

Equal labels are equivalent to equal positions modulo V. For
the converse, cross-multiply the two unit fractions modulo G.
Both products are at most a^η C₄ L_{m+3}<G, so equality is
exact. The occupied residues F modulo V therefore satisfy

    |F| ≥ N/(1+R/V) ≫ V/(JL),                                      (7)

since (3) gives V=o(R).

## Separation after passing to any divisor

Fix b|G, b>1, and write w=log₂ b and v=v(b). On the span
of label vectors use the norm

    ‖z‖ = Σ_p |z_p| log₂ p.

All vectors lie in the ball of radius 2L about zero. Cover
them by at most (1+32L/w)^s balls of radius w/8. Indeed take
a maximal set of points separated by more than w/8 and compare
volumes of disjoint balls of radius w/16 with the containing
ball of radius 2L+w/16.

Within a ball any two labels have ratio B/D in lowest terms
with log₂(BD)≤w/4. Choose one representative u per residue
in F. If z is the directed gap from u to u' modulo v and
b_{u'}/b_u=B/D, we have

    2^z D ≡ B mod b.

A gap 0≤z<w/2 forces equality in the integers since each side
is below b. Oddness implies z=0 and the labels coincide, so
the representatives came from the very same residue in F.
Thus the chosen points within the ball are distinct modulo v
and separated by at least w/2 on that circle. There are at
most 2v/w, using v≥log₂(b+1) for the singleton case.
Combining with (7) proves (4).

If w≥θL/2, every label has norm at most ηL+O(log L) by the
shortest representative. Taking η sufficiently small in terms
of θ, a single ball suffices, giving (5).

## Comparing two divisors of the original exponent

For A,B as in (2), put A'=gcd(A,G), B'=gcd(B,G).
They are both ≥a^(θ/2) for large a. Moreover

    v(A') | v(A),          v(A)/v(A') ≤ A/A' ≤ L_{m+1}.

Indeed the subgroup of units modulo A reducing to one modulo
A' has size at most A/A', and contains the powers of 2^(v(A')).
Since v(A') divides V and v(B') divides v(B),

    v(A)/gcd(v(A),v(B)) ≤ (A/A') V/v(B') ≪_θ J L_{m+1}.

This is o(L_m), proving the exclusion. For prime A we have
A'=A, so the stronger O_θ(J) upper bound holds even if B is
composite.

## Almost all prime mass

For d|V put G_d=gcd(G,2^(V/d)−1). Its order divides V/d
when G_d>1. By (4), with β=1/(s+1),

    log₂ G_d / L ≤ C₀ (C₀ J/d)^β.                                 (8)

To use this estimate for prime factors even with high
multiplicity, put G*=G/gcd(G,V). The lost log is at most
log₂ V=o(L). If p is prime and p^e exactly divides G,
lifting 2^(v(p))−1 to 2^V−1 adds ν_p(V/v(p))=ν_p(V) copies
of p by the odd-prime lifting formula, since v(p)|p−1.
Thus the entire p-part of G* divides 2^(v(p))−1.

Set Y=log₂ V and U=log₂ Y. We have V≥log₂ G and hence
U→∞, with s=o(√U). Put λ=1/√U. For each p|G* with
v(p)≤V^(1−λ), the divisor d=V/v(p) of V is ≥V^λ, and
its p-part in G* is counted by G_d. Therefore the sum of
these prime logs with multiplicities, divided by L, is at most

    C₀ (C₀ J)^β τ(V) V^(−λβ) = o(1).

Indeed log₂ τ(V)=O(Y/U). To see this, primes ≤√Y contribute
at most √Y log₂(1+Y), and larger primes occur at most 2Y/U
times counting multiplicity. The negative exponent λβY
dominates Y/U since s=o(√U). This proves (6) after restoring
the negligible log losses from G* to a. The argument does not
assume squarefreeness or any bound on Wieferich valuations.

## Finite checks

For odd 3≤g<1200, 0≤u≤8 and odd 1≤d≤31, take A the
least residue of 2^u d modulo g when positive and odd.
Cancellation by h=gcd(A,d) modulo g/gcd(g,h) gave the claimed
unit congruence in all 28,237 cases, including 13,578 with h>1.
The prime-power reduction for G* passed on all 950 prime parts
from odd 3≤G<1200. For G=p^e, p in {1093,3511} and 2≤e≤5,
the same test retained p² and verified that it divides
2^(v(p))−1 in all eight cases.
