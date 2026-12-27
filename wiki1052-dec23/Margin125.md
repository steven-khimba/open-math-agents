# A quantitative margin below seven eighths

Under the entropy-equality hypotheses, the draft bound for one incoming
row is now **979/2240** in original units, or **979/1120** of all input.
This is conditional on the earlier limiting arguments. It gives no
uniform bound on the binary exponent in Erdős 1052.

By [Strict123](Strict123.md) and [Near124](Near124.md) it suffices to
exclude a long row of height 7−h in sixteenth units for 0<h<1/140.
Use Near124 throughout. All heights below are limiting logarithms,
passing to subsequences if needed. Cost n for an integer means upper
height nh. For a rational polynomial it bounds the integer coefficients
and a single common denominator after clearing. Therefore products
add costs. A nonzero integer has nonnegative height.

## Locate the physical payments

Write W₈,V=W₄,W=W₂ and R₈,R₄,y=R₂ for the departures and returns
of [Layers64](Layers64.md) just below eight, four and two. The selected
theta rows have height at least eight and their side outputs total
eight. Every substantial such payment fills its target and is strictly
below eight by the row bounds. Thus they exhaust the cut below eight,
and W₈, of height ≥4, is on the long jump f. Outside W₈ the total
nonshort mass is at most 8−4−j≤1+h. The short jump g is at most
2+2h and the rest of the short output totals at most 1+2h.

Consequently all selected side payments except W₈ cross below four
and leave room at most 2h there, since ht W₈≤4+2h. W₈ itself
cannot cross below four, by endpoint filling. Hence V, of height
at least two, is on g. Removing V as well, each remaining payment
has height at most 1+2h. They cross below two leaving room at most
4h. Therefore W belongs to the selected rows, with height in
[1,1+2h]. As in Near124, y supplies the short input, of which it
accounts for all but at most h. Write I=y I₀.

By the path at two,

    J W=A y−B,      A=m₂,   B=B₂,   J=i₂,

with respective costs 2,3,1 for A,B,J by Layers64. A is even,
B,J odd. The marked short row taking y lies on the ascent. Its
entering path payment b has height in [8,8+h] since at most h
of extras precede it. Its base is that of y. Compose from this
row to the merge as in [Theta64](Theta64.md) to obtain

    m₁ r=λ y⁹+S₁,      λ=(b/y⁸) times the remaining extras
                           on this segment other than y.

Here m₁ is even of cost zero, S₁ odd of cost one. The odd ratio
λ has cost nine since b/y⁸ is a ratio of powers of one prime
with height between −8h and h. With t=T' put

    F(X)=t λ X⁹−m₁ I₀ T X+t S₁.

Clearing its odd denominator gives an integer polynomial of cost
at most ten with odd leading and constant coefficients. Its value
at y is divisible by S since t r=I T+M a_long S.

If W divided M a_long, this cleared value would also be divisible
by W. Substitution of Ay=JW+B after multiplying by A⁹ makes the
constant A⁹ times the cleared polynomial at B/A divisible by W.
It is odd, and of cost at most 10+9·3=37, impossible. Thus W is
short, on a distinct row from V since ht g≤2+2h. Write m=m₀ W V
for the short multipliers. Then m₀ costs at most two and L=m₀ I₀
costs at most three.

## Work with integer coefficients

Take the D,B of the first section of Strict123, now multiplied by
a₁ P₀ of [Spread117](Spread117.md), and denote the results by D,N.
They are integers by the retained multiplier denominator and the
formula for H there. Both are positive of height l+k+p≤1+3h,
at least 1−h. By [Transfer120](Transfer120.md),

    ht(D Z−N) ≤ −4+h,       Z=S/(m I).

Indeed the three error upper heights before scaling are −l−f,
s−x and k−8. Scaling costs l+p in height. Here f≥4 and
l+k≤1+2h. The positive comparison for D has height k before
scaling and dominates the omitted terms.

Group the terms of S according to the factors y,W,V they contain.
Both drops precede the marked input. With positive integer coefficients
c,H,F₁,G of cost at most three, the two forward orders give

    V then W:   S=c y W V+H W V+F₁ y V+G y,
    W then V:   S=c y W V+H W V+F₁ y W+G y.

Each coefficient sums products dividing L and the row count has
negligible log height. The marked row and both drop rows ensure
H,F₁,G are present. Without c the height of S would be below
three, whereas ht S=j+w≥4 since W,V are short and ht Z=0.

Set C=L N−c D and E=D S−L N y W V. Then E costs at most seven
using ht(y W V)≤4+3h from j+w. Also C is positive of cost at
most six, since C=D(L Z−c)−L(D Z−N) and the first term has
height between −3h and 6h by the H/y term and the row bounds.

## V then W is impossible by signs alone

Let R=D(H W+F₁ y)−C y W. Then R V=E−G D y, so R is negative
of cost at most seven. Put P=H A+F₁ J and β=P D−A C y.
Then

    β y=J R+B(H D−C y),
    (β P+B F₁ J C)y=J P R+B H β.

The first gives β cost at most ten. The right side in the second
has cost at most sixteen. Since ht y≥1 its integer coefficient
on the left must vanish. This makes β negative, so the right
side is strictly negative, a contradiction.

## W then V makes V quadratic

Set β=H D−C y. Then

    β W V+D y(F₁ W+G)=E.

The second term dominates E, so β is negative, of cost at most
seven by division by W V. Define

    P(X)=−F₁(C X+β) X A²−G J [A(C X+β)+C B],
    Q=H β A².

Direct expansion gives

    (A y−B)(Q V−P(y))=J (H E A²−G B(C B+A β)).

The right side costs at most sixteen, so Q V=P(y) exactly.
Both P and Q cost at most fourteen. This avoids a rational
division with uncontrolled coefficient denominators.

The path at four gives T'₄ V=m₄ T₄+B₄ N₄. The payment y enters
a selected row from below four and differs from R₄, so y divides
N₄. Consequently y divides T'₄ P(0)−Q m₄ T₄. This has cost
at most sixteen since m₄ costs at most two. Therefore P(0)/Q
is even over odd.

## Force polynomial divisibility

In the second formula for S substitute X for y, (A X−B)/J for W
and P(X)/Q for V. Call the result U(X). It has degree four by
the nonzero leading coefficients and c>0. Its cost is at most
3+3+14=20 with denominator J Q. We have U(y)=S odd, but U(0)
is even over odd since only H W V survives.

Pseudo-divide the cleared F by the integral J Q U. Each step
multiplies by the fixed leading coefficient of the divisor and
subtracts a shifted multiple of the divisor. At most six steps
give a remainder of degree at most three and cost ≤10+6·20=130.
At y this is a multiple of S of upper height ≤3+133h<4, hence
zero. A nonzero remainder cannot vanish at y by dominance of
its leading term since 130h<1. Thus U divides F over the rationals.

By Gauss's lemma the primitive integer part of U divides the
cleared F, so its constant is odd. The rational content of U
must have positive binary valuation by U(0). This contradicts
U(y) odd. Both orders are excluded, yielding (7−1/140)/16.

The [checks](margin125.log) cover identities, cost arithmetic and
the last separation margin. Independent review of the simultaneous
cuts, coefficient bounds and earlier entropy assumptions remains
necessary.
