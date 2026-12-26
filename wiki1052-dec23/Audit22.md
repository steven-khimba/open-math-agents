# A fixed power for periods of logarithmic size

Use the hypotheses and notation of [Period21](Period21.md). Fix
θ>0 and K≥1. Suppose a has an odd divisor G satisfying

    log₂ G ≥ θ L,         V=ord_G(2) ≤ K log₂ G,        L=log₂ a.

There is **no restriction on the prime factors of V**. For every
sufficiently small fixed η>0 depending on θ,K the whole-seed paths
ending at odd output d≤a^η satisfy

    Σ log₂ P ≪ η a + o(a).                                         (1)

The implied constant can be absolute. With the additional conditional
inputs of [Binary16](Binary16.md), the absorption of [Binary19](Binary19.md)
therefore gives Period21 (3) at some fixed η>0. This covers, for
example, every sufficiently large a=2^m−1, including m divisible
by arbitrarily many small primes. More generally it covers any a
sharing at least a^θ as a common divisor with 2^m−1 for some m=O(L).

## Reduction to the odd part of C+1

Keep the preliminary deletions of Period21 up to its first display
for P, at total cost O(ηa)+o(a). Fix the two bounded words, write
A=C+1=α2^h−γ and D=(C₁+3)ηL. We have

    1≤A,d≤2^D,       2^T d ≡ A mod g_T,       g_T|a,      a/g_T≤L^13.

Put F=gcd(G,g_T), so log₂ F≥log₂ G−13 log₂ L. With N=⌈3K⌉,
two of the N+1 residues iT mod V for 0≤i≤N lie in the same one
of N equal half-open intervals in [0,V). Hence for some 1≤k≤N

    kT ≡ j mod V,      |j| ≤ V/N ≤ (log₂ G)/3.

The signed remainder gives

    2^max(j,0) d^k ≡ 2^max(−j,0) A^k mod F.

Choose η small enough that ND≤θ L/3. Both sides are strictly
smaller than F for large a, hence equal. No inversion of d or A
was used. Oddness of d implies j=kν₂(A) and

    d=A/2^ν₂(A).                                                   (2)

In particular log₂ d≤h+O(1). The small denominator in this
identity is crucial for summing the paths with a common T.

## Sum over dyadic run lengths

For H≤h<2H with H a positive power of two including 1, (2) and
[SeedPathMass (4)](SeedPathMass.md#2-a-bound-on-each-payment)
give T,log₂ P≪√(aH) since s=h+O(1) and m≤a. Distinct T have
spacing ≫L by [Binary19 (7)](Binary19.md#a-fixed-power-outside-a-sparse-set-of-binary-exponents)
and stabilisation of ν₂(A). For a common T the gap between
successive h in this band is at least 2^(c H^0.49) for large
H by the cluster estimate there. Hence only O(1) paths occur
per T in this band, including the bounded bands by uniqueness
at fixed T,h. Its total cost is

    O(√(aH)+aH/L).

Summing geometrically for H≤C₁η L and over the bounded word
pairs proves (1). Equivalently, (2) makes the run determine d,
so the original height bound no longer needs the common ηL
allowance at short run lengths.

## A pathwise polynomial criterion

In fact the dyadic bound applies to the subfamily admitting the
following certificates, allowed to vary independently with T,h.
Fix θ>0 and integers N,M≥1. For each such path suppose there is
an odd divisor G≥a^θ of a and an integer polynomial f of degree
1≤k≤N such that

    f(2^T) ≡ 0 mod G,          max |f_i| ≤ G^(1/3),
    odd part of |f_k| ≤ 2^(M(h+1)).

Take ND≤θ L/3 as above. The integer d^k f(A/d) vanishes modulo
gcd(G,g_T) by homogeneity, and has magnitude at most
(N+1) G^(2/3). Thus f(A/d)=0 exactly. In lowest terms the odd
denominator d/gcd(A,d) divides the leading coefficient by the
rational root theorem. Hence log₂ d≤log₂ A+M(h+1), giving the
same geometric sum with a constant depending on M. The signed
remainder proof uses the special binomial with coefficients
2^max(−j,0) and −2^max(j,0). The criterion also allows relations
with more terms and needs no common divisor across the family.

## Audit of Period21

The directed comparison there uses only the invertibility of 2.
Reduction to the common gcd loses at most L^26, since each g_T
has index at most L^13 in a. The circle packing applies also
to the wrap-around gap. The cost of the additive 1 in the count
per residue and h is O(VR) after summation, which is o(a).
For the extension involving B+x^0.48 small factors, the term
h^0.48 log₂ h is eventually o(h^0.49), so the increased
absolute cutoff suffices. The last radical estimate uses
disjointness across runs, and its S_H depends on η through
the upper endpoint. I reran [the finite checks](check_period21.py)
and obtained the [recorded counts](period21.log).

The new argument requires a remainder small compared with log₂ F
using a bounded k. Periods with V/L unbounded and many small
prime factors remain outside this sufficient condition.
