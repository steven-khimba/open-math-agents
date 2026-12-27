# A soft minimum for cycles with several large sides

Use binary logarithms.  Consider a direct physical cycle of distinct
odd full powers

    X_i=U_iD_i,                 0<=i<k,
    X_i+1=C_iD_(i+1),          indices modulo k,                (1)

where the selected payment into row `i` is `D_i`.  No restriction is
put on the even side multipliers `C_i`.  Put

    x_i=log X_i,     u_i=log U_i,     d_i=log D_i,
    U=sum_i u_i,     eta=sum_i log(1+1/X_i).

Then

    U >= -log(sum_i 2^(-x_i))-eta
      >= min_i x_i-log k-eta.                                  (2)

Thus the total residual input around a cycle is at least its soft
minimum full height.  This is independent of the number and sizes of
the side outputs.  It is the exact degree-one version of the rotated
parity resultant in [Split63](Split63.md), with no coefficient-norm
loss at each row.  The underlying size obstruction is not new.  It is
also a refinement of the coarse rational-spacing bound (5) in
[Cycle61](Cycle61.md).  The new point below is its localisation to a
bounded set of ascent targets.

## Exact expansion

Rotate the indices so that the starting row is zero and leave the
closing equation `k-1 -> 0` unused.  Multiplying the other equations
by the destination extras gives

    C_i X_(i+1)=U_(i+1)(X_i+1),       0<=i<k-1.                 (3)

Compose these affine equations.  Since `D_0` divides both `X_0` and
`X_(k-1)+1`, it divides the positive integer

    N_0=(product_(i<k-1) C_i)(X_(k-1)+1)
          -(product_(1<=j<k) U_j)X_0.                          (4)

The expansion of `N_0` has exactly `k` positive monomials.  Index a
monomial by the vertex `r` at which the expansion changes from a
prefix of `C` factors to a suffix of `U` factors.  The endpoint cases
are the product of all nonstarting `U` factors and the product of all
nonclosing `C` factors.

From (1),

    log C_i=d_i-d_(i+1)+u_i+alpha_i,
    alpha_i=log(1+1/X_i).                                      (5)

Consequently the monomial indexed by `r` has logarithm

    d_0+U-x_r+sum_(0<=i<r) alpha_i.                            (6)

There is no estimate here.  The large side factors telescope exactly.
As `D_0<=N_0`, (6) gives

    1 <= sum_r 2^(U-x_r+sum_(i<r) alpha_i)
      <= 2^(U+eta) sum_r 2^(-x_r),                             (7)

which proves (2).  The same proof works after every rotation, although
the final inequality is cyclically symmetric.

For comparison, the product identity in Cycle61 directly gives the
slightly stronger exact inequality

    U >= -log(product_i(1+1/X_i)-1).                            (8)

Indeed `product C_i-product U_i` is a positive integer.  Inequality
(2) follows since

    product_i(1+1/X_i)-1
       <= product_i(1+1/X_i) sum_i 1/X_i.

Thus the monomial expansion does not create a new global spacing
loss.  Its benefit is that it shows explicitly why any number of large
side factors disappear and makes the ascent charge transparent.

## Consequence for a bounded number of clean ascents

Consider cycles at a scale `H` tending to infinity.  Suppose

    min_i x_i >= mH-o(H),       log k=o(H)                     (9)

for a fixed `m>0`.  Since every full power is exponentially large,
`eta=o(H)`, and (2) yields

    sum_i u_i >= mH-o(H).                                     (10)

Let `R` be a set of at most `r` destination rows which carries all
but `o(H)` of this residual input.  If the edge entering each row in
`R` has side loss `log C_(i-1)=o(H)`, then (5), in its destination
form, says

    u_i=x_i-x_(i-1)+log C_(i-1)-alpha_(i-1).                  (11)

Hence these rows are ascending merges up to `o(H)`, and

    max_(i in R) (x_i-x_(i-1)) >= (m/r)H-o(H).                (12)

More generally (12) has the total logarithmic side loss on the edges
entering `R`, divided by `r`, subtracted from its right hand side.

In the normalisation of [HighPath63](HighPath63.md), the minimum row
on the return cycle has height `1-o(1)`.  Therefore a cycle whose
residual input is concentrated on at most `r` clean ascending merges
has a rise of at least `1/r-o(1)`.  In particular, boundedly many
ascending merges cannot approximate the half-height return by rises
which all tend to zero.  The alternative is an unbounded number of
ascending merges or macroscopic side loss on one of their entering
edges.

## The parity restriction at two ascents

For the three-level case 1,s,2 with the two ascending
selected payments filling their sources and the hypotheses of
[Weighted62](Weighted62.md), the stronger weighted bound
excludes the entire interval 1<s<2. The size calculation above
alone does not achieve this. The weighted result cannot suppress
arbitrary large intervening side outputs.
