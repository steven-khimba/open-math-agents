# A gap between repetitions of a square class

Assume three-term abc over the fixed field K = ℚ(√23). This is a
number-field input beyond the rational inequality used in Radicals.pdf.
The argument below does not require the four-term exceptional-set estimate.

Use the [23 family](recurrence.md), with U=(cη^i)^23/4096, UU′=1/2,
x_i=U+U′. Suppose that at indices i and i+h, h>0, the respective open
intervals ((x−2)²,x²−2) contain powerful non-squares a²b³ and d²b³ with
the same squarefree b>1. Equivalently their ratio is a rational square.
Write L=η^(23h). For every ε>0, uniformly in i,h,a,b,d,

    b ≪_ε L³ (LU)^ε.

In particular, for any δ>0, along such pairs with b≥x_i^δ and i→∞,

    liminf h/i ≥ δ/3.

Indeed log U=(i+1/2)·23 log η+O(1). Take logarithms, divide by
i·23 log η and then let ε decrease to zero. This also applies to b≥x_j^δ
at each of several indices j in [N,2N] with the same b. Their number is
bounded in terms of δ alone, by applying the gap to successive indices.

## Proof

Let S=b^(3/2), e=U−Sa, f=LU−Sd. Both errors lie in (0,2) by the
endpoints, since x_i²−2=U²−1+1/(4U²). Put W=L−1/L and β=d−a/L.
These are algebraic integers with W′=−W, W comparable to L. Then

    Sβ = WU + e/L−f,       Sβ′ = Le−f.

In particular β is nonzero and |Nβ| ≪ L²U |e−f/L| / b³.
Consider the three coordinates

    X=W²U²,   Y=b³β²,   Z=X−Y.

They are nonzero. Indeed Z=0 would imply √b ∈ K, forcing b=23.
That core already gives the upper endpoint x_i²−2, and consecutive
positive square roots of multiples of the form a²·23³ are spaced by
23^(3/2)>2. Thus it cannot give an interior point.

Let T=max(|X′|,|Y′|). We have T ≪ L² and

    max(|X|,|Y|) ≍ L²U²,  |Z| ≪ LU |e/L−f|,  |Z′| ≤ 2T.

Fix an integer C clearing the denominators of X,Y,Z independently of
i,h (4096² works). Let G be the absolute norm of the ideal generated
by CX,CY,CZ. Use multiplicative heights and radicals without dividing
their logarithms by [K:ℚ]. Thus the projective height H is the product
of the archimedean maxima for the cleared coordinates divided by G.
In particular

    L²U² T ≪ HG ≪ L²U² T,       H ≪ L⁴U².

For the radical ℛ count each prime ideal where the valuations are
not all equal once, with weight its absolute norm. After subtracting
the common ideal valuation any such prime divides at least one of the
three resulting integral ideals. For X the cost is ≪ L², since U is
a unit outside 2 and |NW|=W². For Y it is ≪ b² |Nβ|. For Z retain
the full saving from dividing out the common ideal, giving cost at
most |N(CZ)|/G. These bounds hold even at primes common to W and β.
Consequently

    ℛ G ≪ L² b² |Nβ| LU |e/L−f| T
        ≪ L⁵ U² T |e−f/L| |f−e/L| / b.

Apply abc in the form H ≪_ρ ℛ^(1+ρ), or H ≪_ρ ℛ H^(ρ/(1+ρ)).
Cancel G and T using the lower height bound. Taking ρ=ε/4 gives

    b ≪_ε L³ (LU)^ε |e−f/L| |f−e/L|.

Both extra factors are bounded. This proves the claim. It also excludes
either error combination being smaller than U^(−δ) infinitely often at
a fixed lag, for any fixed δ>0.

## Scope of verification

[SquareRecovery.lean](SquareRecovery.lean) checks the recovery identities,
difference of squares and the final algebraic cancellation with constants
absorbed. Run `bash check.sh SquareRecovery` here. The ideal estimates and
application of number-field abc are written arguments. The gap permits
a different b at every index, and it allows fixed small cores to recur.
It therefore does not imply that any interval is free of intruders.
