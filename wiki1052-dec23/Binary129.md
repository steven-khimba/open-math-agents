# An odd transfer error and the five-sixths bound

**Draft result under entropy equality.** Every incoming row extra
has height at most **5/12** in original units. Since the total
input mass is 1/2, this limits the largest share to **5/6**.
The new step keeps the powers of two in the physical output of a
cut. They matter even though their limiting log height is zero.

This is a continuation of [Four128](Four128.md), with the same
notation and units. It is not a proof of finiteness for Erdős 1052.

## The range 0<h<1/3

Assume a long input of height 7−h in sixteenth units. As before
e=1+h, y is the return below two, ht y=1+v. The earlier cases
extend as follows.

* The comparison giving a unique f and the truncation inequalities
  use 3e<4. When w or q reaches one the argument of Four128 applies
  through its final strict estimate v+3h<1+v. In particular with
  short f, k>q follows from 4−3e>0 and then j≤p. With long f,
  g≥2 gives w≥1 and the unused output below two is at most 2h.
* When p or s reaches one, common jumps are below two since
  4w+2q≤4h. Thus d≤2. The norm still gives k≤d and
  k≥(4−5h)/3>7/9. In the case s≥1, the other branch of the norm
  is at most 4h+4e<7−h, so in fact k≥(7−5h)/3. A long f would
  require 4+d≤3+7h by Residue119 (E), impossible for h<1/3.
  The short f contradiction there uses only 2h<1.
* For p≥1 and short f the second sign test in Four128 applies
  with j≥1−h>2/3, d>7/9. In particular d+j>1, l<3 and the
  unused capacity below two is at most 2−d−j<1. The last two
  residue tests require p−j<1, p−d<1 and 3h<1, all strict.

It remains to treat p≥1 and long f. Here the estimate (E) with
the norm no longer suffices.

## Place the two smaller departures

Since f≤j+p+w, the full short mass j satisfies j≥3−h. We have
l+d≤1+h and d>7/9, so l<1. The short comparison at the first
reverse jump g≥2 gives g≤l+p+w+k, as in Quarter121. Therefore

    f+g≤6+2h,   j≤4−d,   l+f<8−e+p,   l+k+f<8.

The departure W₈ belongs to f since the other nonshort mass totals
at most 4−j<2 and j<4. As in Sign127, V=W₄ belongs to g since
the rest of the short mass is ≤j−2<2. Every other substantial
side payment crosses below two. The unused capacity is at most
f+g−6≤2h<1, so W=W₂ belongs to the selected rows. It cannot
belong to the long path because the total nonshort mass outside
W₈ and the common multipliers is ≤4−j−d<1. It is either short
or common.

## Do not multiply by the terminal factor

Split the long multipliers at f as in Sign127, with α the product
after f. Write α=X mᵧ a₁ where X is the product strictly between
f and the row taking y, mᵧ runs from that row through the last
row before the mark, and a₁ includes the mark and the remaining
rows. The y row follows f by the descent and ascent division and
precedes the mark since y divides P₀. Both mᵧ and a₁ have height
zero. Thus ht X=l. The retained offset Rₜ is odd and

    Rₜ ≡ X Rᵧ    (mod y),     ht Rᵧ≤p−1−v,

where Rᵧ is the odd offset of the segment with multiplier mᵧ.

Use the transfer error with one fewer even factor than in Sign127,

    D=α P₀ H−t² Rₜ,     N=t(α P₀ K+T Rₜ),     E=D S−N m I.

The formula of Spread117 gives

    α P₀ H=α P₀ Q I J₀+(α/a₁) P₀ Q I t R₁+α t M m R₀,

where J₀ is the integer from Floor75. Every term is an even
integer since α/a₁ includes mᵧ. Hence D and E are odd, using
odd S and even m. The positive long tail still dominates by the
two strict bounds above, so ht E=j+w+p−f.

In the decomposition R₀=F Rₜ+Rₚ Pₜ the factor Pₜ contains y.
Since F α M m=t+P Q I, reduction modulo y now gives D≡0.
Consequently

    E ≡ −t T Rᵧ I (X m)                                  (mod y).

## Opposite parity after clearing the residue

Keep the physical powers of two. Put ht W=1+u and J=i₂, B=B₂.
Then J W≡−B and T'₄ V≡m₄ T₄ modulo y as before.

If W is short, use X m=W V Z for an integer Z. This gives

    J T'₄ E ≡ t T Rᵧ I B m₄ T₄ Z                         (mod y).

The left side is odd and the right side is even since m₄ is even.
The respective upper heights are v+j+w+p−f and l+j−3+p+w−1.
Both are below 1+v by l+j≤4−d and p+w≤1+h.

If W is common, write O₄/(W X m)=n/c in lowest terms, where
O₄ is the full physical output just below four. The numerator has
height 3−u−l−j and the denominator height zero by matching the
substantial payments. Moreover n is even and c odd. Indeed every
power of two in X m belongs to a selected row above this cut and
crosses to the binary target. The f row also contributes a power
of two, omitted from X m, and W is odd. This proves the valuation
claim before any matching of odd factors.

As O₄≡T₄, multiplication by J yields

    n B E ≡ t T Rᵧ I c J T₄                              (mod y).

The left side is even and the right side odd. Their respective
upper heights are 3+v+w+p−f and p−1+w, both below 1+v.
In either case separation forces equality of integers of opposite
parity. This excludes the last placement and gives
(7−1/3)/16=5/12.

Run `uv run --with z3-solver --with sympy python check_binary129.py`.
The [log](binary129.log) records the linear implications and
algebraic checks. Independent review is needed for the physical
matching, parity assumptions and limiting arguments. At h=1/3
the initial product comparison can tie, so this argument alone
does not exclude equality at five sixths.
