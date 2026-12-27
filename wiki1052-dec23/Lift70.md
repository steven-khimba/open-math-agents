# Excluding equal positive extra inputs

In the entropy equality setup of [Top64](Top64.md), the draft
conclusion is

    w < x.

Use [Propagate69](Propagate69.md) for w≤x and Distance66 for
x>0. We exclude equality. The proof uses only the first three
sections of [Equal70](Equal70.md), through the identification
of the matched leg. It allows arbitrarily many small jumps.

## The bottom boundary

Assume w=x=t. Keep the notation of Equal70. The matched payment
R* supplies I up to a small factor and its corresponding output
W does not divide a or M. Use Y as an indeterminate evaluated
at the physical I. The core at 2t has inputs R* N and outputs
W L. By (1) there, R*,N,W,L have polynomial representations
of degree one over small rationals. In particular

    R*(Y)=Y/Iₑ,      W(Y)=(m_* Y/Iₑ−B)/i_*,

so W(0) is an odd ratio. Here Iₑ=I/R* is odd and small.
All substantial payments in R* N land on the two selected legs,
and all substantial payments of L come from the long leg.
Consequently these three labelled groups persist across the
higher cuts up to 1/2, after discarding factors of negligible
aggregate height. To be precise, keep from N just the factors
landing on the selected rows, and from L just the factors
originating there on the long leg. Each retained product still
has an affine representation by division by a small integer.
We do not claim that individual factors within these groups
have polynomial representations.

Use simultaneous good cuts approaching the finitely many levels
2t,4t,...,1/2 from below as in Layers64. The retained groups
cross all of them. At each level s the incoming and outgoing
products have height s and positive odd small difference
(outgoing minus incoming).

## Polynomial representations at larger cuts

At each successive level, outside those three fixed groups,
both boundaries consist of a bounded list of labelled payments
of positive limiting height and factors of negligible aggregate
height. Each listed payment is represented exactly at Y=I by
a polynomial of bounded degree with small rational coefficients.
In addition, each listed outgoing payment has constant term
with nonnegative 2-adic valuation. Every newly introduced
outgoing payment has constant term with strictly positive
2-adic valuation (including zero). This is true at the base
by the formula for W.

Here is the induction from s to 2s. Use the actual path of
Layers64 outside the higher core, starting with z and returning
with r₀. Write V,U for the higher outgoing and incoming products
and T=V−U (local notation). Write the path equation

    i z+B₀=m r₀.

As in Layers64 the expanded configuration has products
(V/z)m and (U/r₀)i, with positive odd small difference T₀.
Unselected payments internal to this configuration have product
dividing T₀, hence are small. The return and departure are
outside the persistent groups since their band endpoints lie
below the higher cut.

In fact the path takes every row between the cuts. Otherwise
let C be the remaining set. All its rows have height at least
s−o(1). The expanded configuration sends at most s−t+o(1)
in total to C because the retained part of L already leaves
the lower cut. No substantial such payment is possible: it
would fill its lower endpoint of height at least s−o(1).
The aggregate is negligible by the small-input bound. From
below the lower cut, at most s−2t+o(1) can go to C because
the retained inputs R* and the selected part of N already
cross there. This contradicts the subset input bound for C.

Thus V/z and m, and likewise U/r₀ and i, consist of labelled
subproducts of the lower boundary plus small internal factors.
The retained outgoing group belongs entirely to V/z and both
retained incoming groups entirely to U/r₀. They are never
split. All four products therefore have polynomial
representations by induction. So does B₀ by path expansion:
only a bounded number of listed factors occur, no label occurs
twice per term, and all other factors together are small.
A product of the finitely many coefficient denominators clears
the entire sum, with subexponential term count.

The identities from Layers64 give representations for the new
individual payments

    T₀ z  = m T + (U/r₀) B₀,
    T₀ r₀ = i T + (V/z) B₀.

Their degrees stay bounded since the number of layers is fixed.
All other higher boundary labels are inherited from the lower
one, apart from small factors. Most importantly, U/r₀ contains
the exact factor R*(Y) and hence vanishes at zero. The product
m consists of physical path multipliers, excluding the retained
group, and is coefficientwise a product of an even integer,
small odd factors and the listed outgoing polynomials.
In particular m(0) is divisible by two in the 2-adic sense:
there is at least one path row and its binary multiplier has
not been absorbed into any odd payment. Since T₀ is odd,
z(0) has strictly positive valuation. This proves induction.
No assertion about valuations of the incoming polynomials or
of the nonconstant coefficients is necessary.

## The merge polynomial cannot have such a divisor

The long side product a has height b≥2t. Only t of this is
accounted for by the retained part of L. Internal side payments
are small by the full configuration defect. No substantial
selected side payment can land on an outside row above the top
cut, as the retained part of L already consumes t of the total
1/2. Hence at least one substantial individual payment in a is
a newly introduced outgoing label z at some layer: it cannot
be W by Equal70. Let Z(Y) represent this payment. We have

    Z(I)=z odd,      v₂(Z(0))>0.

As in Origin69, composing from the single marked short-leg row
gives m₁ r=λ₁ I^{n+1}+S₁, n=1/(2t), where λ₁ is a small
ratio of odd integers, S₁ odd and small, m₁ even and small.
In the following formula T,T' again denote the theta defects.
The polynomial

    F(Y)=T' λ₁ Y^{n+1}−m₁ T Y+T' S₁

has odd leading and constant coefficients after clearing small
odd denominators, and F(I)=m₁ M a S is divisible by z.

Consequently Z divides F in the rational polynomial ring
for all sufficiently late examples. Indeed division has bounded
degrees and small coefficients. A nonzero remainder evaluated
at I has upper height at most (deg Z−1)t, whereas Z(I) has
height (deg Z)t by dominance of its leading term. A multiple
of Z(I) with small denominator must therefore vanish, and
a nonzero polynomial of this size cannot vanish at I either.

Write Z=c Z₀ for a primitive integer polynomial Z₀. By Gauss's
lemma its constant term divides the odd constant of the cleared
F. Thus Z₀(0) is odd. But then v₂(c)>0 and Z(I) cannot be an
odd integer. This contradiction proves the claim.

The argument leaves x>w≥0. It is not a proof of finiteness.
