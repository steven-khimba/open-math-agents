# A sixteenth on the long leg and two parity restrictions

Assume entropy equality as in [Top64](Top64.md). Then

    x ≥ 1/16.

Indeed if x<1/16 then w<x by [Lift70](Lift70.md). Every
individual input jump on either leg is strictly below 1/16,
so x+w≤1/16 by [Distance66](Distance66.md). Thus 2w<x+w≤1/16
contradicting [Floor75](Floor75.md).

More generally, if 1/16≤x<1/8 then x+w≤1/8 and q≥3/8.
At most one long input jump in this range has size ≥1/16. If x+w>1/16 then there is such a jump, and it
contains a physical payment ≥1/16 by the same cut argument
on individual payments. Here w<1/16 since w<x.

## Both preceding masses

Let h=max(x,2w), K=N+l and k=ht K. In reverse order
through the output multipliers the following bounds hold.

* Before any long jump f>x the preceding mass is ≥1/2−x−k.
* Before any short jump g>h the preceding mass is ≥1/2−h−k.

They also hold for the respective full masses. When d≤q
the two bounds are at least w and min(w,x−w), respectively.

For the first bound observe that J in Floor75 is actually
an integer: D/r is integral, even when λ=D/r² is fractional.
By (4) there, J+T' R/a has height x+k−1/2. Before a jump
f>x with preceding mass p the tail has height x−p−f<−p.
The prefix has odd numerator over its even full multiplier
denominator, as only the last retained term in reverse order
has odd numerator after clearing. The interval is nonempty
by the negligible terminal multiplier. Thus after scaling
by odd T' and adding J its absolute value is at least the
reciprocal of that denominator. This proves the bound.

For the second, (1) of Floor75 gives J+T I λ S/m upper
height x+k−1/2. Multiply through by the odd denominator of
λ, of height h−x. The truncated expression again cannot
vanish by parity, since T I and the numerator of λ are odd.
Its omitted tail has height h−p−g<−p. This proves the
second assertion. For full masses use the same parity test
with no tail.

## The merge extra in the lower range

Suppose x<1/8. Put ℓ=ht L for the extra at the merge X,
so X=L D r. Then

    2ℓ+min(x,2w) ≤ 1/8.

Indeed h<1/8 and d≤h. A quarter output must occur on one
leg. Comparing the prefix before it to the full opposite
leg as in Floor75 gives opposite mass ≥1/4−h>1/8:
exact equality of the prefixes would force x=2w and zero
preceding masses by (3) there, impossible by the long bound
above since w>0 in that case. Each leg therefore has a jump
≥1/8. The masses before the first such jumps total ≤1/8.
The two parity bounds yield 1−x−h−2k≤1/8.

The common series for K in Zero65 has each term of upper
height max(q−ℓ,d): before or at the peak the preceding
multipliers are negligible and the extras omit L, and after
the peak the following extras are negligible. If k≤d<1/8
the preceding inequality fails. Thus k≤q−ℓ, giving the
claim on substitution.
