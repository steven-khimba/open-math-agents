# The remaining five-sixths placement

Under the entropy-equality hypotheses, suppose a row has height
7−h in sixteenth units with 0<h<3/8. Then the draft forces the
physical return below two into the short input and the unique
multiplier jump f≥4 onto the short leg.

**At h=1/3**, corresponding to a five-sixths share, the necessary
parameters are

    w=1,   p+s=1/3,   q=0,   l=d=k=2,   f=4,   j=0.

The common output has one jump of two and the long jumps are all
strictly below two. This leaves an open case, not a strict upper
bound. In the whole interval the draft gives

    1/3≤h<3/8,   3−3h≤l≤2,   j+2(w−1)+q≤3h−1.

## Replace the strict product comparison

Use [Four128](Four128.md) notation with e=1+h. By
[Common130](Common130.md) some leg has a jump reaching four.
There cannot be two. With two such jumps the truncations of
Quarter121 have zero masses, k≤q and tail exponents at least
four. If a long jump is present, double-truncation parity and
separation contradict p+w+k≤e. If both jumps are short the
full-long estimate (F) below fails with l=d=0.

If f is long, the denominator exponent of the truncated transfer
is l+j+p+w≤4+e. The marked-row and full-short errors are strictly
smaller than the reciprocal denominator since

    l+j+p+w<8−e+p,    l+j+p+w+k≤4+e<8.

By parity the difference is nonzero. Thus f≤j+p+w and the long
error dominates strictly. The short jump g≥2 and inequality
g≤l+p+w+k follow as in Quarter121. In particular 2≤2(p+w)+q.

If f is short, the full long leg satisfies the improved (F) from
Transfer120,

    8≤2l+3e−2w−q+k.

Its derivation by the positive difference in Residue119 uses no
strict product comparison. If j+f−k≥8−e+p, then l+d+k≤e−p.
The right side of (F) is then at most 5e<8, impossible. Thus
the short tail dominates the marked-row error strictly. It is
also strictly larger than the correction at exponent eight,
since j+f−k<8−e+p≤8. This recovers f≤l+p+k and the negative
error used in Four128.

## Eliminate the two long input groups

When s≥1, the common jumps are below two by 4w+2q≤4h, so d≤2.
A long f is impossible by 2≤2(p+w)+q≤2h. For short f,
l≥4−p−k≥2−h>1 and j≤p+q. At a long jump g≥1 with preceding
mass u we have j+p+w≤2h<1 and u+p+w+k≤3+h<4.
Double-truncation separation and parity exclude this jump, in
conflict with the cut below one.

When p≥1 the same common cut gives d≤2. The norm in Conic118
forces d≥k≥(4−5h)/3>h. The alternative term has upper bound
3+4h+4h<7−h. This weaker lower bound d>h suffices throughout
the long placement of Binary129. In particular l≤1+h−d<1,
j≤4−d and j+w+p−f≤1+h−d<1. The two opposite-parity tests
there still apply.

For p≥1 and short f, use the second sign test of Four128 with
j≥1−h, l≥2 and d+j>1. Its one potentially non-strict estimate
is p+k+3−f−j<1 when W lies in the common product. In that case
a common jump reaches one, hence 4w+2q≥1 by Conic118. Therefore
p≤1+h−1/4 and

    p+k+3−f−j≤p+1−2j≤3h−1/4<1.

## The remaining inputs

If w or q reaches one and f is long, 2≤2(p+w)+q forces w≥1.
Apply the first sign test in Four128. When W is short the final
height bound is v+r+z+p+w−1≤v+2h since r+z≤h. Otherwise W
belongs to the retained long or common product since the mass
before f and on f apart from W₈ is at most 2h<1. Thus l+d≥1,
r≤h and the other bound is v+r+p+w−1≤v+2h as well.

Suppose f is short. Truncating the long series before a jump of
two as in Four128 gives l≤2 since e+p≤1+2h<2. Now k≥4−l−p>q,
so k≤d and j≤p. Every long jump is at most j+p+w by Four128.
The improved (F) also gives

    l≥4+j−3e+2w+q.

If q≥1 then j+p+w≤2h<1, hence l≤1. This in turn gives
j≤3h−1, so j+p+w≤4h−1<1/2. The cut below one half gives
l≤1/2, contradicting l≥2−3h>1/2. Thus w≥1. Substitution
yields the claimed range, and equality h=1/3 gives the displayed
parameters by the budget and (F). A common jump must reach two
because the long mass of two already exhausts the cut below two.
At equality the return y supplies I up to negligible factors.

[Linear checks](boundary131.log) use
`uv run --with z3-solver python check_boundary131.py`.
They verify the mass implications, conditional on the truncation,
cut and residue arguments. General finiteness remains open.
