# Five incoming payments without the side-factor hypothesis

**Proposed conditional theorem.** Assume the rational-point truncated
Vojta input of [HalfTransfer](HalfTransfer.md) and the setting of
[EffectiveInputs](EffectiveInputs.md), in particular P≤CA and the
size condition on S. Write L₅ for the total log weight beyond the
five largest individual arrivals per receiver from S-trees. Then

    ||H||_p = O(P+1+J+M_out+L₅),       p=1001/1000.                  (1)

This removes both 5% hypotheses in [FiveBranches](FiveBranches.md).
The exponent is closer to one. The argument below uses its geometric
deductions, which have not been independently verified. All logs
are binary.

## A bound on the next payment

Rank the selected payments in one source tree by decreasing weight,
with ties fixed and zeros appended. Consider limiting fractions x_j
in a tree satisfying the small-error condition (2) of EffectiveInputs.
Use the same ultrafilter and normalised heights as in FiveBranches.
For a fixed i≥2 put

    y=x_{i−1},   x=x_i,   w=x_{i+1},   t=1−Σ_{j≤i}x_j.

Assume one of the first i−1 payments goes to a different root and
has share at least y. Then

    w ≤ max(t−x, 2t−y).                                               (2)

In fact if x>t/2 and y>t, the sum of **all** later shares strictly
larger than t−x is at most 2t−y.

To prove this, recall x≤t and w≤t/2 by the prefix inequality.
Thus only x>t/2 and y>t need consideration. Use the union of the
first i paths, with product W as in FiveBranches. The segment added
at step i is nonempty. Its terminal row has height h in [x,t].
Indeed the minimum height of the union is at most t by abc applied
to W, the old union has minimum at least y, and the minimum on the
new segment equals its terminal height up to negligible input and
abundance errors. The sum B of normalised side logs on the new
segment satisfies B≥y−t by (2) of FiveBranches.

At any transition on the new segment let b be its side log and
ε the sum of the side logs **strictly below** it. We claim

    b>t−x   implies   ε≥y−t.                                         (3)

Otherwise cut off just the suffix starting at the child of this
transition. Let F be the product on the remaining union. Its
proximity to 1 at infinity is at least

    min(y,h+ε+b) ≥ min(y,x+ε+b) > t+ε.

The bound uses the height of the parent at the cut, obtained by
multiplication along the suffix including the parent. Now
F=W(1−V) where the backward expansion on the removed suffix
gives numerator cost at most ε for V and all denominator factors
already occur in the uncancelled numerator of W. Thus the old
count for W,V is at most t+ε. The independent case contradicts
the displayed strict inequality by the two forms in HalfTransfer.
For the dependent case the degree argument of FiveBranches applies
unchanged. Explicitly, 0<h*(V)≤h+ε≤x+t<D=h*(W) since the
suffix is contained in the new segment, which has height at most
x+t. The three-place inequality is for W alone and still excludes
degree at least two. This proves (3). The argument allows a
transition chosen separately in each example.

Read side factors upwards from the terminal row. There is a bottom
portion with total limiting weight at least y−t containing no
factor of limiting weight greater than t−x. More precisely, for
fixed 0<η<y−t take the shortest bottom portion with weight at
least y−t−η. It exists since B≥y−t. Its largest factor has
limiting weight at most t−x by (3), since even the last included
factor has strictly less than y−t−η below it before passage to
the limit.

The bottom portion uses disjoint parts of the output after
removing the first i payments. A side factor either pays directly
or feeds an off-path subtree. The latter has total exit log
equal to its incoming log plus the subtree's extra inputs and
log abundance. Over disjoint subtrees the error is o(1) in these
units. Thus no later payment of limiting share greater than t−x
can be inside the bottom portion. All such payments together use
at most t−(y−t−η) of the root budget, first for any finite list
and then by taking its supremum. Let η decrease to zero. This
proves the stronger assertion, and (2) follows.

## Power sums for five columns

Set p=1001/1000 and q=1/(2^p−1). Use the same three classes as
in FiveBranches. For an unmarked source the largest payment goes
to a different root. Empty lists require no estimate. Let x,y,z,w,v
now denote the first five shares. Impose decreasing order,
nonnegativity, the prefix bounds, and 2x+y≤1 from EffectiveInputs.
Apply (2) at ranks three and four to give

    x+y+2z+w≤1      or    2x+3y+2z+w≤2,
    x+y+z+2w+v≤1    or    2x+2y+3z+2w+v≤2.

These constraints give an outgoing power sum below 0.998390,
whereas the coefficient for five equal incoming shares is
5^(1−p)>0.998390.

For a marked source set aside its leading self payment at both
ends. Divide by the remaining share R≥1/2. If the leading residual
fraction a is at most 0.4, use the greedy cap, giving
0.4^p+q·0.6^p<0.99857. If a≥0.4 and it goes to a different root,
apply (2) at original rank three. In residual coordinates a,b,c
this says a+2b+c≤1 or 3a+2b+c≤2. The residual prefix bounds
apply because we removed precisely the first entry. The outgoing
coefficient is again below 0.99857, whereas 4^(1−p)>0.99857.
If the second payment is also a self payment and at least 40%
of the residual height, use the separate class from FiveBranches.
Its outgoing coefficient q is below 0.99864 and its incoming
coefficient is at least 0.4^p+3·0.2^p>0.99864.

The weighted norm argument at the end of FiveBranches now gives
(1) with no exceptions based on side factors. For clarity, each
source has a strict margin between its outgoing upper coefficient
and the incoming lower coefficient used at that same root. Except
on trees whose height is bounded by a fixed multiple of the local
error, a fixed intermediate coefficient bounds the outgoing sum
by that coefficient times the residual height to power p, by
subsequence contradiction. The error trees cost O(P+1+J+M_out)
in total. At each target the remaining heights differ from the
incoming sums by nonnegative deficits totalling at most
P+1+M_out+L₅. Minkowski and the strict coefficient ratios bound
the residual norm, and setting aside a self payment loses at most
a factor three outside error trees.

## Verification of the numerical margins

For either list length let v denote the last entry and R the
remaining allowance. For R≤2v use qR^p. In the intervals
(k+1)v≤R≤(k+2)v for 1≤k≤23 use k v^p+q(R−kv)^p by the greedy
cap bound. For R≥25v use R^p·25^(1−p), since each remaining
entry is at most R/25. These convex bounds plus the listed powers
are maximised at vertices for each interval and choice of the
disjunctions.

[The calculation](check_five_inputs.py) clips the simplex using
integer homogeneous coordinates. It encloses every thousandth root
by integer powers, using floating point only to propose the initial
bracket. [An independent vertex enumeration](audit_five_inputs.py)
uses signed minors of all candidate active systems and checks
equality of the vertex sets. The [exact checks](five_inputs.log)
agree on 2,770 five-coordinate and 446 three-coordinate vertex
occurrences. The largest unmarked bound occurs at
(7/20,3/10,3/20,1/10,1/20), with upper bound 0.998389329.
The five-input lower coefficient exceeds 0.998391856.

[Lean](FiveInputs.lean) checks only the local arithmetic of the
suffix cut and case reductions ([axioms](FiveInputs.log)). The
numerical checks do not certify the geometric proof. This result
still charges L₅ and has no general upper bound on P.
