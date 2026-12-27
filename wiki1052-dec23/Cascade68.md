# The quarter endpoint requires short inputs with no first positive jump

Under [Cube66](Cube66.md) and [Parity67](Parity67.md), suppose
x=w=1/4. In path order on the short leg every positive limiting
row-extra jump has positive total extra mass strictly before it.
In particular no finite list works, even at irrational heights.

Use the original H=A_peak/2 units. Write τ=1/4 and M=l C.
Thus b+d=2τ, b,d>0, c=q=0. The integer A of Distance66 is small.
Let V=P Q, E=r²/D, F=D/r, with

    r=λ E³,    F=λ E²,    λ² E⁵=α V⁵+δ

as in Cube66. All of λ,α,δ are positive small rationals. A
small rational has numerator and denominator of log o(H).

## Three positive series

Split immediately before the unique long-leg extra of height τ:

    a₀ B=P₀ y+R₀,      a₁ D=U P₁ B+R₁.

Here a₁,P₀,P₁ are small, P=P₀ U P₁, a=a₀ a₁ and δ=R₁/a₁.
Thus R=P R₀/P₀+aδ. Define

    Y=R₀/(a P₀ Q),     J=K/M,     L=S/I,     X=E/V.

Y is a small positive multiple of R₀/a₀. Read this series
backwards, with successive denominators the prefix products of
the reversed multipliers, and numerators the corresponding
products of earlier reversed extras. They are small. Likewise
J=(N+l)/(l C) starts with 1/C and continues in reverse order
through the common multipliers, with small numerators since Q is
small. L is the forward short-leg series with denominators the
prefix products of extras and small numerators since c=0.

For either reversed series a jump of size f with preceding mass
p gives a truncation immediately before it of denominator height
at most p and positive tail of log height −p−f. This follows
from the first omitted term and the subexponential row count.
All positive multiplier jumps occur in these two lists. For all
dyadic t≤τ their combined mass strictly below t is at most t
by Distance66, and vanishing jumps have vanishing total.
Use ranked subsequence extraction with relative orders fixed.
Preceding masses are sums of the preceding limiting jumps.

The exact equations from Distance66 and Theta64 give

    Y + δ/V + A/(a V²) = T λ X²,
    J + T Q (Y+δ/V)/M = A Q m r/[V(T'+V I)],
    L = m(T' r−I T)/[I(T'+V I)].

Indeed the first two are a T F=A+V R and A r=T R+a P K.
All three series have height zero (for J use k=d). The
corrections on the left have upper heights −τ and −d.
Squaring the second right side and dividing by L gives

    (A² Q² m λ/T') X³ · [V I/(T'+V I)] · [T' r/(T' r−I T)].

Both bracketed factors equal one up to errors of upper height
−2τ. Hence for B*=T A² Q² m α/T',

    Y J² = B* L + O(2^{(−min(τ,d)+o(1))H}).             (1)

Suppose there is a positive short input jump of size u with
zero preceding mass. Truncating L before it gives a positive
small rational L₀, since the first row is unmarked. Its tail
has height −u. For η=min(u,τ,d)>0 we have

    Y J² = B* L₀ + O(2^{(−η+o(1))H}).                   (2)

## Neither output series can have a first jump

Set ξ=(α/λ²)^{1/5} positive. Then X−ξ has height −5τ.
The number ξ is irrational for all sufficiently large examples:
a rational fifth root would be small, and E−ξ V would have
small denominator and exponentially small nonzero size.
Neither ξ² nor ξ³ can be rational since ξ⁵ is rational.

Thus Y is exponentially close to T λ ξ² and J² to
B* L₀/(T λ ξ²), by (2). Both comparison values are irrational
with small rational fifth powers. Neither series can have a
positive jump with zero preceding mass: its preceding truncation
would be small rational and exponentially close to the series,
so taking fifth powers (tenth for J) and clearing small
denominators would give exact equality, a contradiction.
More generally a Y jump of size f after mass p satisfies

    min(p+f,τ) ≤ 5p.                                       (3)

Indeed the truncation's fifth power has denominator height at
most 5p. Its difference from the comparison fifth power is
nonzero with upper height −min(p+f,τ). This argument for Y
alone needs no hypothesis on L.

## All sufficiently small output jumps are dyadic

Take a sufficiently small dyadic t, with 5t<η and each list
having a jump ≥2t. Take the first jump ≥t in each list.
Write f,g for their respective sizes and p,q for their preceding
masses in Y,J. Here q is local notation. Then p,q>0 and
p+q≤t. Denote the two truncations by Y₀,J₀. They have
height zero since their tails are exponentially small.
Positivity gives Y J²−Y₀ J₀² height −min(p+f,q+g).
By (3), p+f≤5p<η. Thus the rational B* L₀−Y₀ J₀² is
positive and has the same height as this difference. Comparing
with its denominator gives

    p+2q ≥ min(p+f,q+g).                                  (4)

If there were no jump in [t/2,t), then p+q≤t/2,
so p+2q<t while the right side is at least t. There is at
least one in each such band. Summing the lower bounds t/2,
t/4,... gives t, the full allowance below t. Therefore every
sufficiently small dyadic band contains exactly one jump,
at its lower endpoint, and the total strictly below t is t.

## A transition gives opposite signs

Both lists occur arbitrarily far down this dyadic sequence.
Thus for arbitrarily small t the jump t is in J and the jump
t/2 in Y. Choose such a t with 5t<η. Then f≥2t, and q<t/2
since the common list lacks t/2 and Y has further smaller jumps.
Consequently p+2q≤t+q<2t. Equation (4) forces g=t and
p+q=t. Thus all smaller jumps on each list occur before
the chosen jump, and in J the jump t precedes every larger one.

Keep Y₀ fixed and extend J₀ to J₁ immediately before its first
jump ≥2t. Write J₀=B/D₀ and J₁=(B W+e)/(D₀ W) using the
actual prefix products. Then W has height t, e is a positive
integer of height zero since all factors after the t jump in
this extension have negligible total, and D₀ has height q.
Write Y₀=N₀/D with positive integers of upper height p.
The error B* L₀−Y₀ J₁² is positive and has upper height
−p−2t: the omitted Y tail starts at f≥2t, the J tail at
preceding mass q+t and size at least 2t. The Y tail still
dominates the error in (2) by (3).

Choose small positive integer h clearing B* L₀. The integer

    Z*=h[N₀(B W+e)²−B* L₀ D(D₀ W)²]

is negative of upper absolute height p+2(q+t)−p−2t=2q<t.
Modulo W it equals h N₀ e², positive of upper height p<t.
Their difference is too small to be a nonzero multiple of W.
This is impossible. The first short input jump is excluded.

This is a necessary condition in the entropy equality argument.
A list of positive limiting jumps with no first one remains
possible at this stage.
