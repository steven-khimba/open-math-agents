# The largest incoming row accounts for at most seven eighths

In the entropy-equality draft each incoming row extra has
height at most 7/16 in original units. The three input lists
have combined mass 1/2. This is a restriction on the hypothetical
limiting configuration and not a proof of finiteness.

Use sixteenth units. By Return93 and Distance66 it suffices to
consider a long extra of size 8−e with e≤1. We show e=1 and
give necessary conditions at equality. Use Spread117 notation,
so p+s+w+q=e, x=8−w−q and k≤max(q,d). In particular p<1
by Incoming74. Write t=T' and C=2e+p<3.

## Truncate twice

The signs and cube and product bounds of Spread76 apply here.
The correction from the marked row has upper height s−x≤−7.
There is a leg jump of size at least four. Otherwise the two
full series approximate the product to upper error height −7,
with denominator cost at most 4+C<7. Two such jumps are
impossible: if on different legs the two prefixes have zero
mass and their product error has upper height −4, again
impossible. If on one leg the other has negligible mass and
the same argument applies.

Denote the unique jump by f. Let l,j be the reverse prefix
masses before f on the long and short lists, taking the other
list in full. Thus l+j+d≤4. Use the expression from Transfer120

    D₀=(H−t²Y₀)Z₀−t(K+T Y₀)
      =(t² Z₀+t T)(Y*−Y₀) − (H*−H) Z₀
                         − (H*−t² Y*)(Z*−Z₀).

For any two truncations with preceding masses u,v the
denominator height is at most u+v+p+w. Here H*−H has upper
height −7 and H*−t²Y* has height k. The normalised series
tails at a drop g have height minus the preceding mass minus
g. This follows by the descent division as in Transfer120.
When using only the cut at four the product comparison forces
the omitted tail to have height at least −l−j−C>−7.

## If f is long

The term from Y*−Y₀ dominates since k−8<−l−j−C
(use k≤max(q,d), q≤1 and l+j≤4−d). Hence

    4≤f≤j+p+w,    j≥3,    l+d≤p+w.

In particular k≤1. The short list has a reverse jump g≥2.
Stop it before the first such jump, of preceding mass v.
Then v+g≤j≤4. The term from the short tail in D₀ now
has height k−v−g≥−4. The long tail has upper height −4.
If equality of these two error heights is possible then
k=l=0, f=4 and v+g=j=4. In all cases D₀ cannot vanish
by the parity argument below. For a strict short dominance
separation gives

    2≤g≤l+p+w+k ≤ 2(p+w)+q ≤ 2e.

In the possible tie the same bound follows since both terms
have upper height k−v−g. Thus e=1, p+w=1, q=s=0, l+d=1,
k=d, j=3, f=4 and g=2. The tie is therefore excluded.

## If f is short

The short error dominates. With the full long sum Y the
improved denominator of Transfer120 gives

    f≤l+p+k,   j≤p+q.

Suppose a reverse long jump g≥2 exists. Stop before its
first occurrence, with preceding mass u≤l−g. The denominator
bound u+j+p+w is now strictly below both error exponents.
Indeed

    j+p+w≤2p+q+w≤p+e<2≤g,
    u+p+w+k≤l−2+p+w+max(q,d)≤2+e<4≤f.

The error from H*−H is strictly smaller as well. This forces
D₀=0, impossible by parity. Thus every long jump is below
two, and l≤2 by the output cut.

## Parity for the double truncation

Whenever the long sum is stopped at a positive drop, its
retained Y₀ has the form of a reverse sum on the rows strictly
between that drop and the marked input row, divided also by
a₁ and the odd product P₀. If this interval is nonempty,
its offset is odd, so ν₂(Y₀)<−ν₂(a₁). If empty Y₀=0.
On the other hand

    H=Q I(J+t δ)+t M m R₀/P₀

has valuation exactly −ν₂(a₁), since J is integral and
δ=R₁/a₁ with R₁ odd and a₁ even. The short prefix Z₀
has negative valuation since it is nonempty and has odd
offset over an even multiplier product times odd I. The
terminal short multiplier has negligible height by endpoint
filling, ensuring nonemptiness. Therefore (H−t²Y₀)Z₀ has
strictly smaller valuation than t(K+T Y₀) in either case.

## The smaller common cut

Continue with short f. Formula (F) of Residue119 after dividing
by I as in Transfer120 gives

    8≤2l+3e−2w−q+k.

Its derivation still applies since k≤4 and x−s≥7. In particular
k≥1+2w+q>1, hence d≥k. Using l+j+d≤4 yields

    l≥4+j−3e+2w+q≥1+j+2w+q>1.

Since the entire long mass crosses below two, the common
list must have a jump of size at least two. Otherwise l+d≤2.
The common multiplier bound of Conic118, independent of
its other numerical restrictions, gives 2≤4w+2q. Therefore
l≥2+j, forcing e=1, l=2, j=0, k=d=2, 2w+q=1 and f=4.

Finally the long list has a jump g≥1 by the cut below one.
For the first such reverse jump, u+g≤2=f−k. The long error
in D₀ has height −u−g and dominates or ties the short error.
Parity and separation give g≤p+w. Hence g=1, p+w=1,
q=s=0 and p=w=1/2.

Both placements force e=1 and consequently the claimed bound.
The two equality configurations still require analysis.

## Consequence for the second row

Unless one of those equality configurations occurs, two rows
must carry extras of at least 1/16 each in original units.
Indeed if at most one row reaches one in sixteenth units,
the combined cut allowance for all other jumps is one.
The largest row must therefore reach seven, forcing equality.
In both exceptional configurations p+w=1, q=s=0. When
p,w<1 the cut below one is exhausted by the earlier long
extras and the short extras. The physical return below one
then belongs to one of these two groups. In the short-quarter
case it supplies a whole group of height 1/2. When w=1 a
single short row of height one is not excluded by this
argument.

The linear checks use
`uv run --with z3-solver python check_quarter121.py`.
They check implications assuming the analytic and arithmetic
inequalities. They do not verify the derivation of those
inequalities or the entropy-equality framework.
