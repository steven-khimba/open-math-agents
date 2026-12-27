# The complementary output keeps all the binary factors

**Draft bound under entropy equality.** Each incoming row extra has
height at most **12/29** in original units, or **24/29** of all
incoming mass. This excludes the five-sixths configuration left in
[Boundary131](Boundary131.md).

The new observation is that a small rational root forced by a large
odd part of a cut product would force divisibility by its entire
binary part as well. This gives a direct test at the physical return.
The argument assumes the earlier limiting reductions. It gives no
uniform bound on the binary exponent of a unitary perfect number.

## An integer lemma

Let F be an integer polynomial of degree at most n, y an integer,
and L,b positive integers with b odd. Suppose L divides b y−c and

    ν₂(F(y)) < ν₂(L).

Then bⁿ F(c/b) is a nonzero integer divisible by gcd(L,F(y)).
Indeed bⁿ F(y)−bⁿ F(c/b) is an integer multiple of b y−c.
If F(c/b) vanished, L would divide bⁿ F(y), contradicting the
valuation inequality. In particular

    gcd(L,F(y)) ≤ |bⁿ F(c/b)|.

No inverse modulo L is needed. The large divisor in this estimate
may come from a different set of rows than the strict valuation.

## Apply it to the short input

Use sixteenth units. Suppose the physical return y below two
supplies an extra on the short leg, ht y=1+v. Write I=y I₀,
ht I=w. Assume the short row taking y lies strictly after a
multiplier drop on that leg. In particular the row is on the
ascent. Let a be the long multiplier product of height l, and
suppose every long multiplier jump is at most G<2.

Let W be the paired physical departure and O₂ the total output
of the core just below two, **including binary factors**. Write
L=O₂/W. By [Layers64](Layers64.md),

    b y=c+B L,      b=T'₂,    c=i₂ T₂.

Here b is odd of height zero and ht c=v. The physical departure
W is odd, so L retains all binary output of the core.

Use the marked short row calculation of [Parity126](Parity126.md).
From this row to the merge the equation is

    m₁ r=(n/d) y⁹+S₁,

with m₁ of height zero, S₁ odd of upper height w−1−v and n,d odd
positive coprime integers. The path payment entering that row has
height at least eight and is a power of the same prime as y.
Dividing by y⁸ and multiplying by the remaining extras gives
ht d≤8v. Also ht(n/d)=w−1−9v by ht r=8+w.

With t=T' and T the theta defects, use the integer polynomial

    F(X)=t n X⁹−m₁ I₀ T d X+t S₁ d.

The exact identity t r=I T+M a S gives F(y)=d m₁ M a S.
Both S and d are odd. All theta rows lie above the cut and each
contributes its entire binary output to O₂. These contributions
alone give

    ν₂(L) ≥ ν₂(M a m) > ν₂(M a m₁) = ν₂(F(y)).

The strict inequality holds because the short multiplier product
m includes at least one even factor strictly before the marked row.
This uses the physical output before any cancellation of common
labels or removal of factors of negligible logarithmic height.

The substantial long multiplier payments all cross below two by
endpoint filling and G<2. The aggregate omitted factors have
height zero by the small-payment estimates of Distance66. Removing
W loses at most G of this long mass, even if its row pays several
targets. Thus gcd(L,a) has lower height l−G. This is a lower
bound from shared physical factors, with no coprimality assumption.

The integer lemma now gives

    l−G ≤ ht |b⁹ F(c/b)| ≤ ht d+w−1 ≤ 8v+w−1.             (1)

For the middle inequality the leading term has height
ht d+w−1−9v+9v, the linear term ht d+w−1−v+v and the constant
term at most ht d+w−1−v. In particular when w=1, **no positive
long output mass can remain outside W** under these hypotheses.
At the five-sixths boundary l=2 and G≤4/3, a contradiction.

## Extend the preceding placement argument

Take 0<h<11/29, e=1+h, and suppose a row reaches 7−h. We explain
the numerical change from Boundary131, which used h<3/8.
The common-jump exclusion of Common130 still applies. The two
transfer comparisons use 5e<8, and the long-input cases use
h<1/2, (4−5h)/3>h and 3h−1/4<1. The long placement with
w or q reaching one uses 2h<1. All these conditions hold.
The accompanying checker repeats the linear implications with
the wider interval.

In the short placement with w or q reaching one we still have

    l≤2,    k>q,    k≤d,    j≤p,    l+d+j≤4,
    l≥4+j−3e+2w+q,    l+p+k≥4.

Every long jump is at most G=j+p+w by Four128. If q≥1 then
G≤2h<1, so l≤1. Since l≥2−3h>1/2, a long jump must reach
one half. Hence j+p+w≥1/2, giving j≥1/2−h. Consequently

    l+j≥2+2j−3h≥3−5h>1,    d<3.

Since l+d≥4−p>2, the common list must contain a jump g≥2.
Every other common jump is below one by d<3. The cut below
one therefore requires l+d−g≤1. But g≤4w+2q by Conic118,
and j≤3h−1−2w−(q−1) gives

    l+d−g ≥ 4−p−4w−2q ≥ 2−h−3w−(q−1)
           ≥ 2−h−3(3h−1)/2 > 1.

This excludes q≥1 throughout the wider interval.

## Finish the short case

Thus w≥1 and the physical return supplies I. The short drop
f≥4 precedes its row by the descent and ascent division. Put
η=3h−1. The short-placement bounds give

    l≥2−η+j+2(w−1)+q,    2(w−1)≤η,    G≤j+1+h<2.

Apply (1), with v≤w−1. It follows that

    1−η−h+2(w−1) ≤ l−G ≤ 9(w−1),
    1−h ≤ η+7(w−1) ≤ 9η/2.

This forces 29h≥11, a contradiction. Together with the earlier
exclusion for heights at least seven, the resulting bound is
(7−11/29)/16=12/29.

Run `uv run --with z3-solver --with sympy python check_complement132.py`
and compare with [complement132.log](complement132.log). The checks
cover the numerical implications and polynomial identity. They
do not establish the analytic cut hypotheses or constitute a
formal proof. The lemma also applies elsewhere if the strict
binary valuation and common physical divisor can both be proved.
