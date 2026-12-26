# Removing the denominator hypothesis in the path matrix

Assume the rational-point truncated Vojta input used in
[PrefixTorus](PrefixTorus.md). The argument below uses only its
logarithmic differential estimates in §§3–4, without the finite-cover
theorem. The external input has not been independently proved here.

Suppose the number of canonical paths is bounded and L=log₂ n=O(a),
where a=ν₂(n) tends to infinity through unitary perfect numbers.
For every fixed δ>0, **every top p^e with log₂(p^e)≥δa has bounded e**.
Consequently [PathMatrix](PathMatrix.md) applies without its assumption
on payment denominators. In particular the odd part of a stays bounded
and every prime dividing 2^a+1 has log size ≫a. All paths receiving
binary input have bounded length and only unit steps.

## A local consequence of the differential estimates

Set H=a and use the sequence fields and ultrafilter of PrefixTorus.
Suppose F is a fixed finite sum of signed nonzero integers T, each of
log size O(a), log radical o(a) and ν₂(T)=o(a). If the sum of the
terms of rate zero is odd, then

    ν₂(F)=o(a).

Indeed collect the terms as Laurent monomials in representatives of
a basis of their multiplicative group modulo the small field k*.
Terms combined in a single group differ by factors of height o(a)
and have the same rate. Some collected term c survives by oddness.
It still has ν₂(c)=o(a), since it equals one original term times a
nonzero element of k. Independence in [§3](PrefixTorus.md#3-separating-rates)
gives F≠0. The local estimate in
[§4](PrefixTorus.md#4-each-collected-laurent-term-has-bounded-height)
gives log⁺|c/F|₂=o(a), including 2 in the finite support set at cost
one if needed. This proves the claim. In fact nonvanishing of the
rate-zero sum suffices.

## Reducing just the bounded exponents

Pass to an extracted sequence as in [SixSize](SixSize.md), fixing the
number of paths, the limiting normalised log heights and the limiting
normalised costs. At each large top either fix e or let e tend to
infinity. Write B for the fixed-exponent large tops and U for the
remaining large tops. All long paths belong to B by SixSize. The
prime base of every top outside B has log size o(a), including those
in U since L=O(a).

Use variables xⱼ=pⱼ for j in B. For each short path i with large top
write the exact relation

    Xᵢ + Vᵢ = mᵢ ∏_{j∈B} xⱼ^hᵢⱼ,      mᵢ=2^sᵢ cᵢ.

Here hᵢⱼ is the valuation supplied from head i, fixed by extraction
since hᵢⱼ≤eⱼ. The remaining odd head output cᵢ is supported on top
bases outside B by path cancellation. Thus mᵢ has log size O(a),
log radical o(a) and 1≤ν₂(mᵢ)=sᵢ=o(a). Also Vᵢ is odd and has
log size o(a).

Work modulo 2^N for N=⌊εa⌋ as in SixSize. For j in B reduce xⱼ^eⱼ
to −vⱼ on long paths, and to the right side of the displayed formula
minus Vⱼ on short ones. As in PathMatrix the monomial weight decreases
strictly using the log primes of one fixed member of the sequence.
Hence for any fixed monomial G in these variables, the vector w of
monomials with exponents below eⱼ satisfies

    G w ≡ M w  modulo 2^N,

where each entry expands as a bounded sum of signed products of
boundedly many mⱼ, Vⱼ and vⱼ. This includes B empty, with w=(1)
and M=(1).

## Oddness at rate zero

Suppose i belongs to U. Its path is short. Use G=∏ xⱼ^hᵢⱼ from
its exact relation. The constant coordinate of w is 1, so the
adjugate identity gives

    2^N divides F = det((Xᵢ+Vᵢ)I−mᵢ M).

Expand without collecting. Every nonzero term satisfies all three
size conditions of the local estimate, since Xᵢ itself is an odd
prime power of log radical o(a). Every term containing Xᵢ has
positive rate since the other factors are nonzero integers.
Among terms of rate zero the product of the diagonal Vᵢ entries is
odd. Every other such term contains mᵢ and is even. This contradicts
the local estimate. Therefore U is empty.

This argument excludes unbounded large-top exponents even when
their incoming shares have bounded denominators. It leaves open
whether the remaining bounded-exponent configuration exists.
