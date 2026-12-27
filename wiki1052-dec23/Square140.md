# A positive square using both cut equations

**Draft under entropy equality.** The incoming share of one row is at
most **33/40**, or **33/80** in original height units. This excludes
the 19/23 boundary of [Match139](Match139.md). The argument uses
the positive difference from [Residue119](Residue119.md) twice.
It does not bound the binary exponent in general.

## Reduction to the possible tie

Use sixteenth units and suppose a row reaches 7−h with h<2/5.
It suffices to take h≥9/23 by Match139. Keep its preliminary
reductions, valid for h<2/5, and write

    z=w−1,   η=3h−1,   ε=j+p+w−g,   τ=j+z−v,
    α=2−l+u,   σ=l−u−1−x,   π=2l+3p+3s+w+2q+k−8.

Thus 0≤v≤z, j+2z+q≤η, l≥2−η+j+2z+q and g≥l−z−8v
by (1) there with g≥1+x.
The transfer error E is odd with upper height ε<1.
Keep the actual output O₂/F=N/C of Match139. Thus N is even
of height α, and C odd of height zero. Write

    R=F/W,   L=O₂/W,   N R=C L.

R is an integer of height σ. The two cut equations are

    λ y=N t² ρ S'−C T₂ E,    b y=c+B L,    c=J T₂.            (1)

Here λ is an integer by Match139, with no division modulo y.
The second equation is from [Complement132](Complement132.md).
The numerator defining λ is odd, and cannot be negative since
C T₂ |E| is smaller than y. Hence λ≥1 and ht λ≤ε−2v
by the second height estimate in Match139. In particular ε≥2v.

## The positive numerator

Use the positive number of formula (F) in Residue119 divided by I
as in [Transfer120](Transfer120.md). To distinguish it from the
cut numerator N call it Π. Put D₀=Q T a₁ P₀ P₁² and let A* be
the integer of Distance66 with E of Spread117 equal to I A*/a.
Substitution of Y=R₀/(a P₀) gives

    Π=a A* T κ − Q K a₁ P₀² P₁² a R₀ − D₀ R₀².

It has height π and is strictly positive by the earlier comparison.
Let Δ be the positive denominator of κ, of height zero. Since
F divides a and R₀=F Rₜ+ρ,

    F divides Δ(Π+D₀ ρ²).                                     (2)

This is the first use of positivity. As π≤η−j−2z−q<1≤g≤l−u
and ht ρ≤p+l−u−g, (2) forces

    l−u ≤ 3p+2s+q+2(l−u−g).

In fact g>3p+2s+q. To see it, the lower bound on g gives

    ε ≤ h−1+η+7z,

using v≤z. Therefore g−3p−2s−q≥1−2h+3z−ε
≥2−3h−η−4z≥2−3h−3η>0. Thus u+g<l. In the
two-tail estimate of [Offset138](Offset138.md) the positive
long tail strictly dominates the short error of height k−j−f≤−l
and the smaller marked-row error. **E is positive.**

## Eliminate y before squaring

Set G=C b t² S'. Multiplying out (1) and using N R=C L gives

    N (G ρ−λ B R) = C(C b T₂ E+λ c).

Thus Z=G ρ−λ B R is a positive integer. Its upper height is
ε−α since ht c=v and ht λ≤ε−2v. In particular α≤ε.
This is an integer equality, so common factors of N and R
cause no difficulty.

Now Z≡G ρ modulo R and R divides F. By (2),

    R divides Δ(G² Π + D₀ Z²).                                (3)

The integer on the right is strictly positive. Its two terms
have upper heights π+2τ and p+2s+q+2(ε−α). Both are below σ.

* First σ=2−α−1−x≥2−ε−g≥1−h−j. On the other hand
  π+2τ≤η+j−2v. The gap is at least 1−h−3η>0.
* Second σ−p−2s−q−2(ε−α)≥2−g−p−2s−q−2ε
  ≥1−2h+z−j−ε≥2−3h−η−6z−j≥2−3h−4η>0,
  since j+2z≤η and h<2/5.

This contradicts (3). The claimed bound follows from
(7−2/5)/16=33/80. Both the common-input placement check and
the last strict inequality need further work at h=2/5.

## Replay

Run `uv run --with z3-solver --with sympy python check_square140.py`.
The [log](square140.log) covers linear implications, the expansion
of the positive numerator, the exact elimination and the square
identity. These checks do not certify the underlying entropy,
physical cut or asymptotic comparison arguments.
