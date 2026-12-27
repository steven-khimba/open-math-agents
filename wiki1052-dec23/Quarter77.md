# The quarter output must be short when 0<w<x<1/8

Use the entropy-equality notation of [TwoSided76](TwoSided76.md).
Put s=1/8, X₀=x+w and h=max(x,2w). Assume 0<w<x<s, so

    h<X₀≤s,     d≤h,     q=4s−X₀≥3s.

We show that no long multiplier jump has size ≥2s.
The short leg must therefore carry the quarter output.

## Selecting the two drops

Suppose a long jump has size f≥2s, with reverse preceding
mass p. The argument in TwoSided76 gives c≥f−h>s.
Thus p≤4s−f−c≤h. Take the first reverse short jump
g≥s with preceding mass j. There is one by the cut at s.
The remaining long mass outside f is ≤h<s, so p+j≤s.
By the parity bounds p≥w and j≥X₀−h, both positive.

Write R₀/a₀ and S₀/m₀ for the two reverse prefixes of
R/a and S/m as in Floor75. Let J be the integer there and set

    E=J+T' R/a,       E₀=J+T' R₀/a₀,
    B=S/m,            B₀=S₀/m₀.

By (4) of Floor75, E has upper height −w. The positive
tails E−E₀ and B−B₀ have heights x−p−f and w−j−g.
Also B has height w. Direct substitution gives

    K/Q = B E/T' + (I T J/T'+B E)/(P Q I).              (1)

The last term has upper height X₀−4s≤−3s.

## A third prefix forces saturation

Take the common forward series K/Q from Zero65. Stop before
its first extra jump u≥s, of preceding mass t. It exists since
q≥3s. The combined input cut gives t≤s−X₀ since all leg
inputs are smaller than s. Write the prefix as F₀/Q₀ using
the actual prefix extras. The omitted tail has upper height max(−t−u,d−q).
Indeed the first omitted term has height −t−u since substantial
extras precede substantial multipliers. Up to the peak the
later terms have no greater height. After the peak their
upper height is d−q. If this exceeds −t−u, we only use the
upper bound max(−t−u,d−q) below. In particular d−q<−2s.

The rational B₀ E₀/T'−F₀/Q₀ cannot vanish. Each retained
leg interval is nonempty with odd offset and even multiplier.
Thus B₀ E₀/T' has even reduced denominator, while Q₀ is odd.
Clearing denominators gives a lower absolute height −p−j−t.
But (1) gives upper bounds from the respective errors

    X₀−p−f,    −j−g,    −3s,    −t−u,    d−q.

The first is strictly below −p−j−t since j<s and t≤s−X₀.
The second is also strictly below since p≤h<X₀. The third
and fifth are strictly below by p+j≤s and t<s.
Therefore p+j=u=s. The output budget forces

    f=2s,   g=s,   d=0,   b=p+2s,   c=j+s.

In particular the nonzero rational
N=T' a₀ m₀ Q₀ (B₀ E₀/T'−F₀/Q₀) is a small integer.

## The physical path at the next cut

Write U for the actual common extra with size u=s. It contains
one physical payment of size s up to small factors. Otherwise
all constituents cross the cut below s, in addition to the leg
inputs of total X₀>0. The output jumps preceding f and g
exhaust that same cut's outgoing budget s. Thus g also
consists of one physical payment of size s up to small factors:
no substantial constituent below s is possible. These
statements use the vanishing payment bounds of Distance66.

At the cut just below 2s the entire outgoing budget consists
of the preceding products a₀ m₀ and the payment at g, up to
small factors. By Layers64 the exterior path starts with the
payment at g since all preceding constituents are smaller
than s. It returns with a payment of size ≥s. The input U
already crosses this cut, so either the return is its main
payment or it is disjoint and uses the complementary mass s.
In either case the path has small multipliers and extras.
In fact the disjoint case is impossible since the leg inputs
also cross the cut and have individual sizes <s and total
X₀>0. By the return identity at the end of Layers64,

    U=α a₀ m₀+β

with α,β positive small rationals. The complementary output
product there is proportional to a₀ m₀ up to small factors.

## The remaining common series cannot have this error

Consider the positive forward sum

    H=U Q₀ (K/Q−F₀/Q₀).

Its first term is the product of multipliers before the row U.
Subsequent denominators are nested products of the common
extras strictly after U, with small numerators since d=0.
Put H*=α N/T', a small rational. Equation (1) and the
affine expression for U give

    H−H* = β N/(T' a₀ m₀)
           + U Q₀ [B(E−E₀)+E₀(B−B₀)]/T'
           + O(2^{(s+t−3s+o(1))H_scale}),

where H_scale is the original height unit. Put r₀=s−X₀−t≥0.
The first term has upper height −s. The term from E−E₀
is positive of height −p−r₀, with r₀<p+r₀<s since
0<p<X₀. The term from B−B₀ has upper height t−j<−r₀,
since j=s−p>s−X₀. If E₀ were negative, this term might
cancel. In fact E₀>0: E has height x+k−1/2 by Floor75 and
p≥1/2−x−k by TwoSided76, whereas x−p−f<−p.
Thus H−H* has negative height −v with r₀<v<s.

The remaining input mass is q−t−s=2s+r₀. Every remaining
jump below s has size ≤r₀ by the combined cut. There is a
remaining jump ≥s, so a first one above this threshold exists.
If there is no first positive jump at all, truncate before
a jump with preceding mass l and size z satisfying l+z<v.
The truncated sum then differs from H* by a nonzero amount
of height −l−z despite denominator height at most l.
This is impossible. Otherwise the small prefix before the
first positive jump equals H* by separation. The tail forces
that first jump to have size v, strictly between r₀ and s,
again impossible. This proves the claim.

## The short quarter needs preceding mass

Keep 0<w<x<s. Now let f≥2s be a short jump with preceding
mass j. The opposite long leg has mass ≥f−h>s by the same
two-prefix argument, so j≤h. Let p be the mass preceding
the first long jump ≥s. Then p+j≤s. In fact

    j ≥ (s+x−h)/2,     p ≤ (s+h−x)/2.

To see this use (1) of Floor75 to replace E in (1) above
by J+T I λ B, again at cost of upper height X₀−4s≤−3s.
Compare the same common prefix with

    B₀(J+T I λ B₀)/T',

where B₀ now stops before f. This rational has even reduced
denominator by parity and denominator height at most 2j+h−x.
Its distance from K/Q has upper height max(−3s,X₀−j−f),
by expansion using ht B=w and ht J≤x. The common tail has upper height max(−t−u,d−q).

If 2j+h−x<s, the combined denominator height is less than
s+t<2s. Both common tail bounds and the −3s error are then
strictly below the separation threshold. The remaining error
would require f≤j+t+h+w, hence j≥s+x−h by t≤s−X₀.
This contradicts the supposition and proves the bounds.

In particular when x≥2w the short quarter must be preceded
by at least 1/16 of reverse output mass. The short product
then has total height at least 5/16. The strict comparisons require w>0. The case w=0 remains open.
