# A large divisor shared across the simultaneous suppliers

Under the conditional hypotheses of [Binary23](Binary23.md),
its second alternative can be strengthened. Fix k,m,B,ε as
there and any 0<δ<1. Write L=log₂ a, J=log* a and L_m for
the m-fold binary logarithm of a. There are choices of η,c>0
for which failure of the fixed-power bound forces **one odd
integer H**, the same for all the selected clusters, with

    H ≥ a^(c₁/√J),          gcd(H,a) ≤ L^14,                         (1)
    d_{v_i(u)} = H e_u r_i,       1 ≤ e_u ≤ a^ρ,
    ρ = 2^(−(L_{m+1})^δ).

Here c₁>0 is absolute. The r_i≤L_m and the pairwise coprime
squarefree blocks F_i | r_i of Binary23 are fixed across all
clusters. The residual multiplier e_u is the same at all k
selected rows within a cluster. One can take H to be the gcd
of the selected D_u of Binary23, so the common prime p₀ there
divides H. The integer e_u in this note is a multiplier, distinct
from the exponents of primes in n.

The number M of clusters still satisfies

    M ≥ √(a/L) / L_m.                                                (2)

Thus for every prime power q^w dividing H, all kM distinct
simple rows supply at least w copies of q. Each of those rows
also pays its prescribed block F_i, with multiplicities added
if the factors overlap. In particular

    H^(kM) (∏_i F_i)^M | n,
    Σ_{q prime, q|H} ν_q(n) log₂ q ≥ kM log₂ H
                                    ≥ c₁ k √(aL)/(√J L_m).          (3)

All the common factors together cover nearly all the odd output
on each of these rows, in the precise sense

    log₂(d_{v_i(u)}/H) / log₂ H ≪ √J (ρ + L_{m+1}/L) = o(1).

In particular the large product here is obtained from the same
suppliers for all its prime factors. A list of separate lower
bounds on the number of suppliers of individual primes would
not give this conclusion.

## Coordinatewise gcd in a low dimensional family

Let positive integers D_u≤2^W have prime valuation vectors z_u
of linear rank r≥1 over the rationals. Given an integer K≥1,
partition them into at most (2K)^r classes so that in each
nonempty class with H the gcd,

    0 ≤ log₂(D_u/H) ≤ rW/K.                                         (4)

Choose r of the z_u as a basis of maximum absolute determinant
in fixed coordinates on the span, as in [Packing22](Packing22.md).
Every z_u has all its basis coefficients in [−1,1] by replacing
one column. Split this interval into 2K intervals of length 1/K,
assigning boundary points once. Within a resulting box, at each
prime q the difference of the largest and smallest valuations
is at most

    (1/K) Σ_{i=1}^r z_{u_i}(q).

This uses nonnegativity of the **original** prime coordinates
of the selected basis vectors. The minimum at q need not
come from the same integer as the minimum at another prime.
Multiply by log₂ q and sum over q to obtain (4).
The argument uses no bound on the number of prime factors.

## Retaining enough of the fixed tuple

Use the construction in Binary23 up through freezing the tuple,
before rounding down to its displayed cluster count. There are

    ≫ √(a/L) / (J^(1+ε) (1+L_{m+2})^(k+2))                        (5)

clusters with that tuple and the same assigned p₀. Write
G for the gcd of their fixed coefficients A_{h_i}. Each
D_u=G/b_u satisfies

    a^(c₀/√J) ≤ D_u ≤ a^η,

and all its valuation vectors belong to the span of the
valuation vectors of the b_u together with that of G. Thus
their rank r is O_ε(1+J^ε), by Packing22. The extraction of
the F_i in Binary23 is independent of u and is unchanged by
any further thinning of (5).

Take W=ηL≤L and K=⌈r/ρ⌉. Then rW/K≤ρL and

    log₂((2K)^r) ≪ r (1 + log₂ r + (L_{m+1})^δ) = o(L_{m+1}).

Indeed J=m+1+log* L_{m+1} for sufficiently large a. The
denominator in (5) likewise has log o(L_{m+1}). Taking the
largest box in (4) therefore leaves at least (2), and
log₂ H ≥ (c₀/√J−ρ)L gives the first inequality in (1)
with c₁=c₀/2. Every D_u in the box was divisible by p₀.

For the other inequality in (1), any one of the selected rows
has the [Packing22 congruence](Packing22.md#reduction-to-one-circle)

    2^u d_{v_i(u)} ≡ A_{h_i}  (mod g),       g | a,    a/g ≤ L^13.

Since H divides the output, gcd(H,g) divides A_{h_i}. By the
height bound h_i≤L_{m+2} in Binary23 we have
A_{h_i}≤2^(L_{m+2}+O(1))=O(L_{m+1})≤L. Consequently
gcd(H,a)≤(a/g) gcd(H,g)≤L^14. In fact (1) also holds with
D_u in place of H in this gcd bound.

Finally, by the unitary perfect identity the product of the
odd parts of all odd row successors divides the odd part of n.
Restrict to the distinct selected rows and use the exact
factorisations in (1) to obtain (3).

## A consequence for prime factors larger than the residue

For every prime q>a^ρ the entire q-adic valuation of the odd
output is fixed across all kM rows, since r_i≤L_m<a^ρ and
e_u≤a^ρ. Such a q dividing an output cannot divide a, by (1)
and a^ρ>L^14 eventually. The argument still permits the whole
of H to consist of smaller prime powers and gives no upper
bound on their exponents in n.

## More suppliers when only the common part is prescribed

Without requiring fixed r_i, for each fixed 0<ε<1/2 there
is a common integer H₀≥a^(c₁/√J) with gcd(H₀,a)≤L^14
receiving at least

    √(a/L) 2^(−O_ε(J^ε))                                          (6)

distinct simple suppliers, in the sense H₀ divides each odd
output. This improves the loss L_m for that particular assertion
for every fixed m. One can take H₀ to divide the H above.

To prove this, use the retained clusters before freezing the
tuple, including the selection of p₀. Apply the rank bound
with ε/2 in place of ε. There are ≫√(a/L)/J^(ε/2) entries
in those clusters. In every cluster the earliest coefficient
A_{h₀} is ≤L, so the reduced denominator of b_u=A_{h₀}/d
is at least a^(2c₀/√J)/L by the earlier deletion. It divides
**every** output at u.

Use the determinant argument of (4) on the signed valuation
vectors of the b_u, of rank s≪_ε J^(ε/2). Each has weighted
absolute coordinate sum at most 2L by using the earliest entry.
Split the basis coefficients as before, now with K=⌈sJ⌉.
The valuation of the reduced denominator at q is the negative
part max(0,−ν_q(b_u)), a 1-Lipschitz function. Its range in
a box is bounded by the sum of the **absolute** basis coordinates
at q divided by K. Thus the loss in log from taking the gcd H₀
of these denominators in a box is ≤2sL/K≤2L/J. This gives
the stated height. The gcd bound follows as in (1).

Choose a box of greatest total number of entries. The loss is
at most (2K)^s=2^(O_ε(J^ε)), proving (6). If this step precedes
the tuple selection, it adds just that factor to the denominator
in (5), which still has log o(L_{m+1}). Each reduced denominator
divides D_u=G/b_u, so H₀ divides the final H.

## Finite check of the box inequalities

In coordinates at 3,5,7,11,13 take basis vectors (6,12,0,6,6)
and (0,6,12,6,0). Use all linear combinations with coefficients
in {−6,…,6}/6 having nonnegative coordinates. For the signed
test change the signs in coordinates 2,3,5 of both basis vectors
and keep every combination, extracting the negative parts.
For 1≤K≤9 and W the maximum weighted absolute norm of the
two basis vectors, exact integer tests of (D/H)^K≤2^(2W)
passed on all 441 unsigned and 1,521 signed instances. These
check the coordinatewise losses, independent of the path inputs.
