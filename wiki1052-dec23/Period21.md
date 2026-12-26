# A fixed power when a large divisor has an order with few prime factors

Use the analytic and path inputs of [Binary19](Binary19.md).
Write a=ν₂(n), L=log₂ a and ω for the count of distinct primes.
Fix 0<θ<1 and a positive integer B. Suppose some odd divisor G of a has

    G ≥ a^θ,                  ω(ord_G(2)) ≤ B.                      (1)

Then for all sufficiently small fixed η>0 the disjoint whole-seed
paths of [Binary18](Binary18.md) ending at odd output d≤a^η satisfy

    Σ log₂ P ≪_θ (1+log* (B+2)) η a + o(a).                       (2)

Here log* counts binary logarithms down to one, and P is the full
power at the top. The implicit constant is independent of η and B,
with the onset allowed to depend on both. With the additional
conditional arguments of [Binary16](Binary16.md), some fixed
η=η(θ,B)>0 gives

    Σ_{v in B*, d_v>a^η} log₂ X_v ≫ a,                            (3)

where B* means odd rows branching to at least two odd targets or
paying at least nine copies to 2. This includes a=2^p−1 for p prime
and all large a with an odd divisor of size ≥a^θ dividing 2^m−1
for some m of bounded ω. The period itself can be arbitrarily large.

## Shorten the period without losing the given divisor

Take W=ηL. Use the reductions in [Binary19, fixed powers](Binary19.md#a-fixed-power-outside-a-sparse-set-of-binary-exponents).
The paths with h>C₁W cost o(a), as do those with T<√a/L^5 in
the short range and the preliminary deletions. The bounded h and
γ=0 cases cost O(ηa)+o(a). Fix one remaining pair of bounded words,
so γ>0, ν₂(C+1)=ν₂(γ) and

    P=2^T d−C,    C+1=α2^h−γ,      T=t+h+b,     d odd,
    T,log₂ P ≤ R = C₃ √(aW),       C+1,d ≤ 2^D,      D=(C₁+3)W.

Here b is fixed and g_T, the odd part of half the order of 2 modulo
P, divides a, has index ≤L^13 and satisfies 2^T d≡C+1 mod g_T.
Each path has its own g_T. There are O(L) paths per T. Indeed
the comparison modulo gcd(g_T,g_T') makes (C+1)/d identical
for equal T by size, hence h determines d and then the terminal.

As in [Binary20](Binary20.md#one-short-period-controls-all-odd-outputs),
if every interval of M=⌊2^(L^κ)⌋ consecutive integers contains
fewer than M/L³ distinct T, the total is o(a). Otherwise (8) of
Binary19 supplies g₀|a of index ≤L^(26r) and

    g₀ | D₁ (2^v−1),       1≤D₁≤2^(rD),        v≤2^(L^0.2).

Choose η so small that (r+4)D<θL/4, after fixing r and C₁.
Put G₁=gcd(G,g₀)/gcd(G,g₀,D₁). Then G₁ divides both G and 2^v−1,
and G₁≥G/(L^(26r) D₁)≥a^(θ/2). Thus

    V=ord_{G₁}(2) ≤ 2^(L^0.2),           V | ord_G(2).

## Pack the occupied residues on a circle

For two occupied residues modulo V with directed distance j≥0
choose corresponding entries T,T' so T'−T≡j mod V. Then

    2^j d' (C+1) ≡ d (C'+1)    modulo gcd(G₁,g_T,g_T') ≥ a^(θ/2)/L^26.

This uses no cancellation of d. For j<θL/4 equality holds over
the integers. Comparing two-adic valuations forces j=0. Thus the
number of occupied residues is O_θ(V/L), since V≥log₂(G₁+1).
At a fixed residue the ratio (C+1)/d is fixed, hence each h has
a single d even across all periods. The gain V/L instead of V
is essential here.

## Use a second period for each run length

Let Q_h be the product of primes q≤h/2 with 2 primitive, excluding
those dividing the fixed prefix constant C₂+1 in the run input
2^(b₀+t)d−C₂. Put U_h=lcm_{q|Q_h}(q−1), taking the empty lcm as 1.
By [Binary18 (5)](Binary18.md#a-large-least-common-multiple),

    log₂ U_h ≫ h^0.49

for large h. The input is 1 mod every such q, since otherwise
two vertices in the run share a prime. Thus d is a unit there.
For fixed residue modulo V and fixed h the d is fixed, so the
difference between any two T is divisible by both U_h and V.
There is at most one path per T for that h. Define

    J_h = U_h / gcd(U_h,V).

Every prime power in U_h is ≤h, so log₂ gcd(U_h,V)≤B log₂ h.
For h≥H=C₄(B+2)^4 with sufficiently large absolute C₄ this gives
J_h≥2^(c h^0.49). Summing first over h≥H then over the occupied
residues bounds the number of paths there by

    O_θ((V/L) Σ_{H≤h≤C₁W} (1+R/(V J_h))) = O_θ(V+R/L).

The cost is O_θ(ηa)+o(a) since RV=o(a). For h<H count directly
at each T. The cluster argument of [Binary19](Binary19.md#shorter-runs-and-multiplicities-at-a-common-t)
gives O(1+log* H) choices by the successive gaps ≥2^(c h^0.49).
There are O_θ((V/L)(1+R/V)) possible T. Multiplying by R proves
(2). Taking η small enough permits the absorption in Binary19
and gives (3) with exactly its additional hypotheses.

## Only small factors of the order matter

In (1) it actually suffices that for every 2≤x≤L,

    #{primes ℓ≤x : ℓ divides ord_G(2)} ≤ B + x^0.48.

Indeed C₁η<1, and now the loss in log₂ U_h is at most
(B+h^0.48) log₂ h, still absorbed for h≥H by increasing C₄.
Thus even an unbounded number of factors above L is harmless.

## The cost if the order test fails

There is a separate bound requiring **no** condition on a. Fix
an integer H≥2, independent of a. Let S_H be the sum of log₂ p
over simple primes of n with

    √a/L^6 ≤ log₂ p ≤ C₅ √(aW),       p ≡ 1 mod q

for every odd prime q≤H/2 having 2 primitive. Here C₅ is a
sufficiently large absolute constant. Then

    Σ log₂ P ≪ η a (1+log* H) + S_H/H + o(a).                    (4)

Indeed the same preliminary deletions apply. For h<H use the
cluster bound and ordinary spacing ≫L of distinct T from Binary19.
For h≥H the reverse run contains H distinct simple primes by
[the abc argument](Binary18.md#tracing-back-from-every-small-output-row).
All are 1 modulo every indicated q by the two-hit argument.
Their logs are uniformly asymptotic to T because T≥√a/L^5 and
the entire word costs O(L). Disjointness gives (4).

Consequently if (3) fails along a sequence in the sense that the
left side is o(a) for every fixed η>0, then for **every** fixed H
we have S_H ≫ H a with an absolute constant, on taking η small
enough in terms of H. This uses the positive lower bound for
whole-seed weight in [Binary20 (1)](Binary20.md#a-large-family-of-paths).
In particular bounded log rad(n)/a already suffices for (3).
The local restriction is stronger, since only primes in the
specified range and progression enter the count. Neither argument
rules out unrestricted growth of this local radical.

[Finite arithmetic checks](check_period21.py) exercise the directed
distance, equal residues with nonunits and the second period
([results](period21.log)). They do not prove the asymptotic bounds.
