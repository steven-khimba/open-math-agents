# The zero-offset branch of the exceptional placement

Continue [Dyadic65](Dyadic65.md) with w=0, so u=s=1/2,
x=b=0 and d=1/2. All quantities of height zero below are
positive numbers with log o(H) unless otherwise stated. For
rationals called small, both numerator and denominator have
log o(H). The two legs have negligible multipliers and extras.
All remaining substantial input and side output are on the
common segment from X to Z, counting both ends. We show that
this is impossible.

## Two positive series

Use h=IT/T', B=S/m and v=l C a m/T' as in Norm65.
Now h,B,λ are small. We have

    r=h+v B=h+B+(P I B/T') Q,     D=λ r²,
    P y=a λ (r²−h B),            I z=m(r−B).

Substitution into l C y z=Q D r+N+l yields

    N+l=(λ T/P)(h²+v B(h+B))=α Q+β,                          (1)

for small positive rationals α,β. Indeed after removing the
factor λ T'/(P I) the difference is
v(r²−h B)(r−B)−(v−1)r³=h³+v h B(h+B).
Both Q and l C have height 1/2.

Consider the common rows from X through Z in forward order.
Use extras U_i and multipliers c_i, taking U_X=L and c_Z=C.
Their products are Q and l C respectively. If X=Z use one
row with these conventions. Let k be the peak index. Then

    N+l=Σ_i (∏_{j<i} c_j)(∏_{j>i} U_j).

The rows strictly before k have negligible total multipliers
and those strictly after k have negligible total extras by
Layers64. Split the sum as

    F=Σ_{i≤k} (∏_{j<i} c_j)/(∏_{j≤i} U_j),
    G=Σ_{i>k} (∏_{j>i} U_j)/(∏_{j≥i} c_j).

Read G in reverse order, appending c_k as a final denominator
factor with no associated term. Thus F and G have nested
denominators and numerators of negligible height. By (1),

    F+κ G=α+O(2^(−H/2+o(H))),       κ=P I/(a m),             (2)

since (N+l)/Q=F+(l C/Q)G and l C/Q=κ+T'/(a m Q).

## The F list cannot consist of one jump

Use ranked limiting masses of the factors in the denominators,
extracting relative orders as in Fork63. Each list totals 1/2.
Vanishing factors have negligible total log weight by the same
small-input and small-cut estimates. These estimates apply
because every row has a selected incoming and outgoing payment
of weight at least 1−o(1) on the top cycle. Residual payments
internal to the two-path configuration have negligible combined
weight by the defect T'. All significant inputs therefore fill
their sources and all significant outputs fill their targets.

Suppose a single extra U at row Y accounts for 1/2. Then
Q/U has log o(H), so U is a small positive rational times
r−(h+B). If Y=X, U and r are powers of the same prime.
Their ratio is small, impossible since the resulting linear
equation has small coefficients and nonzero constant term.
If Y follows X, let D_Y be its selected incoming payment.
It has height 3/2 by telescoping from D r, since all earlier
extras and multipliers have negligible total log height. Thus
D_Y/U³ is a small rational by the common prime base. Composition
from X up to but excluding Y gives

    D_Y=A r³+B_0

with A,B_0 small positive rationals. This would equal a small
positive rational times (r−h−B)³. The polynomial difference
has a nonzero constant term, and after clearing denominators
all coefficients have log absolute size o(H) or vanish.
The elementary root bound contradicts the height 1/2 of r.

## Interlacing

For a jump of size f in F with preceding mass p, and size g
in G with preceding mass b, truncate immediately before them.
The tails are positive of respective heights −p−f and −b−g,
except for the absent tail at the appended factor. We claim

    min(p+f,b+g,1/2) ≤ p+b.                                  (3)

Otherwise the difference of the partial sum F_0+κ G_0 from α
is exponentially smaller than the rational separation bound
with denominator height p+b. It must vanish. Then positivity
and (2) force p+f=1/2, and b+g=1/2 as well (automatic for
the appended factor). This last coincidence needs a qualification:
when both jumps are terminal, (3) will only be used below if
a separate argument rules out equality of partial sums.

That equality is impossible. The F prefix denominator D_0
divides Q and the G prefix denominator J_0 divides l C.
Their gcd divides T'=l C a m−P Q I, so has log o(H).
The reduced F prefix denominator still has height p: for a
nonempty prefix, its numerator plus D_0 D r is the product
of its preceding row multipliers times the next incoming
payment. That payment is supported at a prime distinct from
every prefix prime. Thus cancellation costs only o(H).
If F_0=α−κ G_0, the reduced denominator also divides J_0
times a small integer and must have height zero. But a terminal
F jump has p>0 by the one-jump exclusion. This proves (3).

Neither list can have a substantial jump with zero preceding
mass. If one did, take the first jump in the other list above
a sufficiently small positive threshold. Its preceding mass
is smaller than the given jump by the vanishing-tail property.
This violates (3). Each list is therefore infinite in the
limit. At any dyadic t≤1/4 the mass strictly below t in each
list is at most t, by the cut argument of Fork63 applied to
the remaining inputs and outputs. A side output from Z uses
only the residual factor C, not either selected edge.
Each interval [t,2t) contains at most one jump per list since
there are smaller positive jumps. A jump strictly between t
and 2t would leave mass strictly less than t below t on its
list, whose first jump ≥t must then exceed t. Compare it to
the first jump ≥t on the other list in (3) to get a contradiction.
Hence both lists consist exactly of 1/4,1/8,1/16,... by summation.

## Matching and the final contradiction

Use [Matching63](Matching63.md) at t=1/4 with the two-path
configuration as selected set. All rows of limiting height
above 1/2 are already selected by the two layer paths
and Top64. For each good cut h between t/2 and t, with t=1/2,1/4,...,
the residual input entries of size ≤t/2 have total t and
enter the selected set from below h, up to o(1). Indeed every
substantial constituent fills its source and has weight ≤t/2.
The small-input estimate handles the remaining constituents
and finite sublists give exhaustion. The corresponding outputs
go below h and exhaust the reverse cut by balance. If the
entry 1/4 on either side split into two substantial payments,
an additional constituent would cross a good cut just below
1/4 already exhausted by the smaller tail. Inputs cannot be
entirely vanishing by the small-input bound. For outputs the
same bound handles targets above an arbitrarily small cut and
at most twice its height can go below it. Thus each 1/4 entry
is one payment up to negligible mass.

Fix a good l strictly between 1/8 and 1/4. Among unselected
rows above l, the maximum second input tends to zero: otherwise
one of two substantial upward inputs crosses a fixed exhausted
cut strictly between its source and target of limiting height
at most 1/2. Therefore item 3 of EntropyGap gives aggregate
nonlargest input η=o(1). Apply [Physical65](Physical65.md)
to the supplier of the 1/4 input. A lower exit would cross l
with weight ≥l−η to an unselected target, impossible. The
trace begins at a selected output of weight ≥1/4−η−o(1)
by the endpoint inequality, hence at the unique 1/4 output.
All trace heights tend uniformly to 1/4 and the trace multiplier
and extra products have negligible log height by the same lemma.
Write
r_* and z_* for the respective input and output. Let I_* and
M_* denote the negligible extra and multiplier products on
the trace. Then

    W_*=P Q I I_*/r_*,    V_*=l C a m M_*/z_*

are integers of height 1/4 with positive difference E_*=V_*−W_*
of log o(H) by multiplying the row abundances, as in Matching63.

Truncate before the two 1/4 jumps and use the same D_0,J_0
notation. We have D_0|W_* and J_0|V_* because the removed
payments are in the omitted jumps. Both preceding masses
p,b are positive and at most 1/4. The difference
F_0+κ G_0−α is nonzero by the reduced denominator argument
above. Multiply by a small common denominator and write it
as A/D_0+B'/J_0 with integer numerators, putting the constant
on the G side. Equation (2) and the tail bounds give

    0<|A J_0+B' D_0|≤2^o(H),

since p+b≤min(p+1/4,b+1/4,1/2). Inequality (3) gives the
reverse comparison, so max(p,b)=1/4.
If b=1/4 multiply by V_*/J_0 and reduce modulo D_0. It follows
that A E_* is congruent to a signed integer of log absolute
size o(H) modulo D_0. For p=1/4 the symmetric argument gives
the same statement for B' modulo J_0 with the opposite sign.
Thus one of the unscaled partial sums is within 2^(−qH+o(H))
of a small rational, where q>0 is its prefix denominator height.

This is impossible by the positive-series argument in
[Exclude63](Exclude63.md). Each such prefix contains at least
two substantial jumps, since no substantial jump has zero
preceding mass. Truncating before the earlier of two, at
preceding mass e and jump size f, leaves an error of height
−e−f>−q. Its distance to the small rational has that same
height, violating the rational lower bound of height −e−o(1).

This excludes w=0 and hence the entire exceptional case of Top64.
It does not exclude the ordinary placement inequality (6).
