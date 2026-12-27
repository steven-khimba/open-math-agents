# The zero case forces a long return and arbitrarily early common jumps

Assume entropy equality at x=1/8. By Odd114 we need only
consider w=0. In sixteenth units x=2, the heights of D,r
are 18,8 and I is small. We claim:

1. The physical return below four supplies P.
2. The merge extra has negligible height. The positive common
   extra jumps have no first one in forward order.

This is conditional on the earlier entropy-equality draft.
We use two consecutive small dyadic cuts to handle accumulation
on either output list.

## The two input placements

Let G,Z and R₄,N be the departure, complementary output,
return and complementary input below four. All of P crosses
up to negligible factors. Thus either R₄ supplies P, or N
is proportional to P. In both cases R₄ has height two, so
the exterior extra i₄ is small. Write the local equations

    T₁ R₄=i₄ T₀+B₄ Z,    T₁ G=m₄ T₀+B₄ N,
    T₁=m₄ Z−i₄ N.

In either case P has a small residue c modulo Z. For R₄
use c=(P/R₄)i₄ T₀/T₁. For N use c=−(P/N)T₁/i₄.
The quotient (P−c)/Z has small odd denominator in both
cases, even when its numerator is large. All ratios of
labelled input groups here are odd over odd.

If N accounts for P, no positive common extra jump smaller
than two is possible. Its constituents would cross below
four outside P and be too small to supply R₄. We therefore
need only exclude the following common hypothesis in both
placements: the merge extra is negligible and the common
series begins with a positive jump bounded away from zero,
after an initial interval of negligible total extra mass.
Here 'begins' refers to the first positive limiting jump.

Under this hypothesis the common series K/Q equals a small
rational Y of odd denominator up to an error of upper height
−δ for some fixed δ>0. Use the prefix strictly before the
first positive jump, containing the merge row. The after-peak
bound is d−6≤−4. By Quarter77,

    (E/T') B = Y + error of upper height −δ,

decreasing δ if needed. Here E=J+T' R_long/a, B=S_full/m,
and E,B have upper height zero by Floor75 and I small.

## Long truncations away from the exceptional departure

Read the long list in reverse. Stop provisionally before
the first row with multiplier jump ≥4 or carrying G, whichever
comes first. Use the entire list if neither occurs. Denote
the retained product by A₁ and the offset by R₁. Write p₁
for its height. If the stopping jump has height g, the
omitted ordinary tail has height 2−p₁−g. Except when
g=2 and p₁=0 this is strictly negative. In the nonexceptional
case decrease δ to bound this tail by −δ as well.

For sufficiently small dyadic t<δ/3 take the shorter prefix
before the first jump ≥t, or the full list if there is none.
Write A,R₀ for this prefix product and offset, p for its
multiplier height. As in Next109,

    R₁/A₁=R₀/A+P B*,      E_t=J/T'+R₀/A+(P−c) B*.

The added rows are on the descent, so B* has upper height
−p−f where f is the first omitted jump if this addition
is nonempty. The denominator divides A₁ times a small odd
factor. Every substantial constituent in A₁ crosses below
four outside G. All binary outputs in A₁ occur in Z. Thus
(P−c) B* has small odd denominator. Consequently E_t has
denominator height at most p and even reduced denominator
by the odd offset of the nonempty terminal interval.
The omitted error E/T'−E_t has upper height at most

    max(−δ,−p−f),

with f infinite if there is no added term. The sign of c
is immaterial. We may instead take f to be the next actual
jump whenever this weakens the bound.

## The exceptional departure

Here the first long jump in reverse has height two and is
accounted for by G. The local m₄,B₄ are small. If R₄ supplies
P then P≡(P/R₄)B₄/m₄ modulo G by the path equation. This
residue has even reduced denominator. The ninth power
formula m_D D=u P⁹+v of Odd114 gives a small residue for D
of strictly negative two-adic valuation since u is odd over
odd and v integral. But r≡IT/T' modulo G is small and odd
over odd. Since D⁴/r⁹ is small and odd over odd, reduction
followed by separation at G forces an impossible equality
of these valuations.

If N supplies P then

    P/G = κ + error of height −2,      κ=(P/N) T₁/B₄

by the second local equation. Here κ is odd over odd.
Keep the row of G and continue in reverse until just before
the first subsequent jump ≥t, or to the end. Let p count
only the retained multiplier mass outside G. In R_long/a
each term from the G row onwards in reverse has a factor
P/G, up to division by the omitted initial long extras,
which are small odd integers on the descent. Replace this
factor by κ in those retained terms. The total replacement
error has upper height −2. The omitted tail has upper
height −p−f where f is the next jump, since G has already
contributed two. This constructs E_t after including J/T',
with the same denominator and error bounds as above.
Indeed the common multiplier denominator omits G but retains
all powers of two. After clearing the remaining small odd
denominators only the last retained reverse term contributes
an odd numerator, as its replacement coefficient is odd
over odd. Take δ≤1.

## Two successive thresholds

On the short leg truncate B before its first reverse jump
z≥t, keeping everything if absent. Its prefix B_t has
denominator height at most j, its retained multiplier mass,
and even reduced denominator by the terminal parity test.
Its error has upper height −j−z. Use infinity for absent
jumps. We have p+j≤t by Distance66, since both retained
lists counted here consist entirely of jumps below t.

Now E_t B_t−Y cannot vanish by parity. Its lower height
bound is −p−j, while its upper bound is

    max(−δ,−p−f,−j−z).

Thus j≥f≥t or p≥z≥t. In the first case p=0, j=t.
At threshold t/2 the long prefix still has zero mass and
its next jump is still at least t. Indeed there was no
positive jump before that stopping point. So neither
alternative is possible since the new short prefix mass
is at most t/2. In the other case the identical argument
with short and long exchanged applies. The exceptional
long list always starts its threshold test after G.

Thus the return supplies P, and if the merge extra is
negligible the positive common jumps have no first one.

## Excluding a positive merge extra

Suppose the merge extra has height ℓ>0. We already know the
return supplies P since the other placement would leave no
room for a positive merge extra. The exceptional departure
with this return was ruled out independently of the common
series. Use the nonexceptional long truncation alone, with
δ>0 now chosen solely from its ordinary tail (or take δ=1
if the entire leg was retained provisionally).

The common numerator K has upper height max(6−ℓ,d), since
each pre-peak term omits at least the merge extra. By (4)
of Floor75, E has strictly negative upper height at most
max(−ℓ,d−6,−6), where d≤2. Choose a sufficiently small
dyadic t below δ and the absolute value of this negative
bound. Then p≤t, so both E/T' and its truncation error
have upper heights strictly below −p. But E_t has even
reduced denominator of height at most p, a contradiction.

## What must accumulate

At least one leg also has positive multiplier jumps with
no first one in reverse order. Otherwise take t below both
first jumps (ignoring empty lists). Then p=j=0 and the
long and short truncations show K/Q differs from a small
rational by an error of strictly negative upper height −ε.
Truncate the common series before an early positive extra
of size z and preceding mass l with l+z<ε. Such a jump
exists by summability and absence of a first jump. Its
prefix has denominator height at most l and its positive
tail has height −l−z, taking ε<1 to suppress the after-peak
part. This contradicts separation from the small rational.

Thus P is concentrated and D has the ninth-power formula.
Accumulation here concerns subsequential limiting jumps,
not an infinite list of rows in a single integer.
