# A quantitative side-factor inequality and more than four inputs

**Conditional written deduction.** Use the rational-point truncated
Vojta input of [HalfTransfer](HalfTransfer.md) and its model and
height conventions. Neither the external proof nor this application
has been independently verified. All logs are binary.

## Result for an arbitrary number of inputs

Keep the hypotheses and notation of [ThreeInputs](ThreeInputs.md),
including P≤CA, and use p=11/10. Select **any** collection of
individual payments from S-trees to S. Let L be the total log
weight of the payments not selected. Within each tree, if its
largest selected payment returns to its own root and has weight
at least H_s/3, set that one payment aside at both ends. Resolve
ties once. Call such roots marked. Set-asides do not count in L.

For each receiving root normalise the remaining selected arrivals
there to shares u_i of their sum. Define the effective number
(the Hill number of order p) by

    d = (Σ u_i^p)^(−10),

with d=0 for no arrivals. Equal inputs give their actual count.
If d≤4.59 at every unmarked receiver and d≤3.79 at every marked
receiver, then

    ||H||_(11/10) = O(P+1+J+M_out+L).                               (1)

Thus keeping all four largest still works, now with an explicit
exponent. At an unmarked receiver shares (0.4,0.15,0.15,0.15,0.15)
allow all five, and 0.8 plus one hundred shares of 0.002 allow all
101. Five equal shares fail this test.

There is also a version without a restriction on d. For each
receiver let h be its remaining selected incoming sum and set
c=4.59 or 3.79 as appropriate. Define

    loss = h max(0,1−(c/d)^(1/11)),

taking zero for empty input. Add the p-norm of these losses to
the right of (1). In particular one may select everything and
take L=0. This charges only the excess dispersion of the arrivals.
For five equal arrivals at an unmarked receiver the loss is
1−(4.59/5)^(1/11), about 0.775% of their sum, compared with 20%
for discarding the fifth. The implicit constants differ, so this
is a comparison of the input charges only. The loss can approach
the entire sum for very many equal arrivals.

## A transfer above one third

Consider a sequence of S-trees with H=H_s and

    D_S + log(2a+2) + j_s + o_s = o(H).                            (2)

Use limiting log sizes divided by H, passing to an ultrafilter.
Suppose one payment to r≠s has limiting share x>1/3. Write y for
the height of its sending row in these units. Then

    x ≤ y ≤ 1−x,         every side factor on its path ≤ 1−x−y.    (3)

The side factor is all output of the path vertex other than the
child payment being followed. The second assertion concerns the
maximum over the path, excluding the terminal row.

Indeed take W as in HalfTransfer on the path from s to this row.
The proximity of W to 1 at infinity is y by the same product
argument. Write γ for the limiting log size of the gcd cancelled
in W. Its height D=1−γ is its pole weight at s, and the zero
weight at r is at least x. The reduced numerator has radical log
at most D−x since log r=o(H). Thus abc gives

    D ≤ D−x + D−y,                 D ≥ x+y.

In particular y≤1−x. If a side factor of log size b>1−x−y
exists, define A,B,C,V,F,ε at that cut exactly as in HalfTransfer,
so ε is the sum of side log sizes strictly below the cut.
The old count for W,V is now at most 1−x+ε, because all factors
before cancellation have log sum 1 on the numerator side of W,
the payment to r saves x, and B costs at most ε. The proximity
of F to 1 is y+ε+b. Thus independence is impossible by the same
two-form argument. Also

    0 < h*(V) ≤ y+ε ≤ 1−b < x+y ≤ D.

Consequently k(W,V) would have degree d≥2 over k(W). Apply the
three-place argument with normalised curve heights D times degree
divided by d. With e_0,e_1,e_∞ as there, its necessary inequalities
are

    (x/D)/e_0 + (y/D)/e_1 + 1/e_∞ ≤ 2/d,
    e_0+e_1+e_∞ ≤ 2d+1,          1 ≤ e_i ≤ d.

Both x/D and y/D exceed 1/3. For d≥4 Cauchy gives a strict
lower bound (1+2/√3)^2/(2d+1)>2/d. For d=2,3 the minimum
with both coefficients replaced by 1/3 is respectively 1 and
2/3, attained at (1,2,2) and (2,2,3) respectively, allowing
interchange of the first two entries. This proves (3).

Every other individual payment from this tree to S has limiting
share at most 1−2x. If from a preceding row or a diverging branch,
use (3) at that row or divergence, tracing back the extra inputs
and the bounded log abundance. If from the same row or below it,
use y−x≤1−2x instead. This conclusion needs no estimate for the
number of receivers.

Also, the path side factors have total normalised weight 1−y.
After excluding any m of them, the remaining weight is at least
1−y−m(1−x−y)≥1−x−m(1−2x) for m≥1. For example x=0.45
forces at least 0.05 of the root weight to remain after deleting
the five largest side factors.

## A sharper prefix inequality

Let x_i be the decreasing list of selected individual payment
fractions from one tree, before setting aside a possible return.
In any coordinatewise limit under (2), padding with zeros,

    x_i ≤ 1−Σ_{j≤i} x_j.                                            (4)

Retain the ancestors of the first i payments, including their
sending rows. Their minimum height is at least x_i in normalised
units, since path inputs cost o(H) and the product of abundance
factors is ≤2. The radical of the two products after internal
cancellation costs at most 1−Σ_{j≤i}x_j, as all i marked payments
have bases in S. Apply the difference estimate and abc of
[RadicalTail](RadicalTail.md) and let the abc error decrease.
This works also when payments share a row. In particular every
entry is at most half the mass still available before it.

## Numerical margin on the outgoing side

Put q=1/(2^p−1). A list with available mass R satisfying (4)
has p-power sum at most q R^p, since its prefixes are bounded
by those of R/2,R/4,... . If in addition each entry is ≤c, use
the greedy list taking min(c,remaining mass/2) at each step.
Indeed its prefix update t↦min(t+c,(t+R)/2) is increasing,
so it dominates every prefix. The power bound follows by the
positive-part integration in ThreeInputs.

At a marked source let x be the set-aside fraction. The residual
power sum is ≤q(1−x)^p. At an unmarked source with largest
fraction x≤1/3 use the greedy list with R=1,c=1/3. For x>1/3
it is a transfer to a different prime, so by (3) the remaining
list has R=1−x and cap c=1−2x. The endpoint x=1/2 leaves no
further positive limiting fractions.

On intervals n≤R/c≤n+1, n≥2 integral, the greedy bound including
the first term is

    x^p + (n−1)c^p + q(R−(n−1)c)^p.

It is convex in x and is maximised at an endpoint. At R/c=n the
same value is x^p+(n−2)c^p+q(2c)^p with c=1/(2n−1), x=(n−1)c.
The n=2 endpoint includes the case with all entries capped at
1/3. For R/c≥100 just use x^p≤(1/2)^p and bound the remaining
sum by (100/199)(1/199)^(p−1). The [rational check](check_effective_inputs.py)
gives the following strict margins ([output](effective_inputs.log)).

    unmarked sum ≤ 0.8585 < 0.8586 < 4.59^(1−p),
    marked coefficient q < 0.8745 < 0.875 < 3.79^(1−p).

No length bound is needed to pass to limits. The tail after k
entries contributes at most (1+o(1))^p (k+1)^(1−p), since total
outgoing mass is ≤H+j_s+1 by cancellation before normalising.

## From local margins to the network

Set R_s=H_s minus the marked payment if any. This is nonnegative
because a self payment is part of the root input. Write λ_s for
0.8586 or 0.875 as appropriate, c_s for the corresponding input
threshold, and E_s=D_S+log(2a+2)+j_s+o_s. There is a fixed K
so that whenever H_s>K E_s the outgoing residual p-power sum is
at most λ_s R_s^p and R_s≥H_s/3. Otherwise a contradicting
sequence with H_s/E_s tending to infinity would violate the
preceding strict margins or (4), after fixing the marking status
and extracting sorted limits. On all other trees H_s≤K E_s and
their total outgoing weight is at most Σ(K E_s+j_s+1).

By the size condition and the forest accounting of RadicalTail,
Σ E_s=O(J+M_out)+o(A). Put B₀=P+1+J+M_out+L, so Σ E_s=O(B₀)
by SharedFlow. Let w list all remaining individual selected edges.
The preceding bounds imply

    ||w||_p ≤ ||(λ_s^(1/p) R_s)||_p + O(B₀).

At target s let h_s be its remaining selected incoming sum.
Then 0≤h_s≤R_s and Σ(R_s−h_s)≤P+1+M_out+L by the external
input argument of ThreeInputs, since set-asides cancel exactly.
The definition of d gives

    ||(c_s^((1−p)/p) (h_s−loss_s))||_p ≤ ||w||_p.

Apply Minkowski to replace h_s−loss_s on the left by R_s at
cost O(B₀+||loss||_p). Both λ_s/c_s^(1−p) are bounded strictly
below one, so the resulting inequality bounds ||R||_p and then
||H||_p as claimed. This does not control a large population of
nearly equal incoming payments, or prove an upper bound on P.

[Lean](EffectiveInputs.lean) checks the side-factor arithmetic,
the degree exclusions and the final two rational margins
([axioms](EffectiveInputs.log)). The geometric and asymptotic
arguments are written, and the cap computation is checked separately
by exact rational bounds in Python.
