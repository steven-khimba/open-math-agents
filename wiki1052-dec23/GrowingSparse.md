# Allowing a growing number of binary terms per prime power

The [sparse divisor determinant](OrderGap.md#counting-long-shifts-at-fixed-b)
also works for growing support. Use binary logs, a=ν₂(n), L=⌈log a⌉,
R=√(aL). Fix H≥1, δ>0 and 0<ε<1/2. For sufficiently large a let

    1 ≤ k ≤ (log L)/16.

Select at most a^(1/2−ε) distinct primes p of F=2^a+1.
Suppose their exact powers P in F have Σ log P≥δa, and each
P is a ratio of two positive sums each of at most k terms c·2^j,
with integral 1≤c≤2^(HR), 0≤j≤Ha. Then

    log n ≥ 3a + Ω_{H,δ,ε}(R/k).

In particular, for log n≤3a+O(√a) such powers must carry o(a)
bits in every selection of this size. The count condition is
automatic if only powers of log size at least 2a^(1/2+ε)
are selected. No bound on the number of paths is imposed.

## Uniformity of the determinant

As in OrderGap, for a positive sum N with at most 2k terms,
now allowing coefficient logs up to (H+1)R, count indices u
with B·2^u−1 dividing N. For every odd B, circular rotation
of the exponents and the largest gap give

    u/(2k) ≤ (H+1)R + log(2k)+1 + Ha(log B)/u,
    u ≪_H kR + √(ka log B).                                       (1)

For B≤a^(ε/2) and u≥√(a/L) the number of u for fixed N,B
is a^o(1) uniformly. Here are the details needed when using
the determinant with a variable number of terms.

Use the bands U≤u<2U starting at √(a/L). In the direction
reduction there are at most 2k eliminations. The parameter
C=L^c starts at c=2 and each elimination multiplies c by 14.
Thus c≤2·14^(2k)≤2√L and

    (k+1) log C = O(√L (log L)^2) = o(L).

The elimination bound CU+4CDU+4kCE≤C^14 U still holds for
D=C^10 and E=C³. Directions now have size at most Ha. The
number r left is at most 2k. Both the raw monomial count
(D+1)(E+1)^r and the number of boxes are a^o(1). Indeed the
latter per band is bounded by

    O(D) · [O_H((1+r) E L²)]^(2r),

using j_i≤2U and floor(T_i/u) log B≤HaL/U≤HU L².
Use K=rE ceil(Ha/U) to clear the denominators. The missing
fraction of Y columns is at most 2rC/(E+1)=o(1).
Also (K+D)log B=o(DU), since rE L²=o(D) and L=o(U).

The H(Y) columns in the determinant now have coefficient cost
at most 2CU+(H+1)R=O_H(CU) per column before counting the
at most 2k summands. This is o(DU) since R/U≤L. For the
n₀ columns the total permutation and expansion cost is at most
n₀ log(n₀(2k+2))=o(n₀ U). Thus the determinant contradiction
and lowest valuation argument in OrderGap apply unchanged.
There are a^o(1) candidate monomial pairs. The nonzero integer
divided by u for a realised pair has size at most
Du+rEHa=a^(1+o(1)) or smaller, so its divisor count is a^o(1).

## The total weight

Suppose the claim fails along a sequence. As in the
[application in OrderGap](OrderGap.md#applying-the-count-to-unitary-perfect-numbers),
the Mersenne loss O(√(a/L)) is o(R/k). Hence we can take
log n=3a+o(R/k), and the number of odd rows, log H there
(the product of the odd parts on rows of binary cost at least
three), and the excess log input on the seed rows are all
o(R/k). In this paragraph H in a subscript still denotes our
fixed constant.

Writing X_p=P D_p for the full power in n gives log D_p=o(R/k).
For P=A/B' as above the successor X_p+1 divides D_p A+B',
a sum of the permitted kind. As in OrderGap the selected rows
must together pay at least δa−o(a) bits to simple prime targets
q=B·2^u−1 of binary cost u≥3. These targets are distinct,
Σ log B=o(R/k) and Σ u≥δa−o(a).

* Those with u<√(a/L) contribute o(a) by the row count.
* Those with B>a^(ε/2) have number M=o(R/(kL)).
  By (1) their total u is at most a constant times
  kRM+√(kaM Σ log B)=o(a).
* For the remainder the uniform determinant gives at most
  a^(1/2−ε/2+o(1)) possibilities after summing over B and p.
  Each costs O_H(kR) by (1), again giving o(a).

This contradiction proves the claim. It leaves unrestricted
binary representations and large collections of small factors open.
