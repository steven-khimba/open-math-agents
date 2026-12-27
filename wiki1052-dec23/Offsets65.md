# The exceptional identity saturates the common offset

Use the notation of [Top64](Top64.md) in its exceptional case

    s=1/2,     d=1/2,     b=0,     x=2u-1,                  (1)

where `1/2<=u<=2/3`, and assume its exact identity

    T' m R = T I lambda a S,     lambda=D/r^2.              (2)

Put

    G=l C,       K=N+l.

Thus `log G/H=1/2+o(1)`.  This note derives a second exact identity
from (2).  Its main consequence is

    log K/H = 1/2+o(1).                                      (3)

The upper bound used in Top64 is therefore always sharp in the
exceptional case.  Refining that upper bound along the two sides of the
peak gives the further dichotomy

    u=1/2,   or   log C=o(H) and log l/H=1/2+o(1).            (4)

This does not yet exclude the exceptional case.  It forces all of its
remaining freedom to an endpoint or to complete concentration of the
common-segment multiplier budget after the peak.

## Relative defects

Introduce the positive rational quantities

    delta=R/(aD),          epsilon=S/(m r),
    rho=T'/(G a m),       kappa=K/(D r),
    c=G a m/(P I).

The two leg equations say

    P y=aD(1-delta),       I z=m r(1-epsilon).                (5)

The splitter and common-segment equations give

    G y z=D r(Q+kappa).

Multiplying this by `P I` and using (5) yields

    c(1-delta)(1-epsilon)=Q+kappa.                            (6)

The definitions of the two integer defects give

    c-Q=rho,

and the standard defect relation (3) of Theta64 gives

    rho-epsilon = I T/(G a m r)>0.                            (7)

After cancelling `a m D` in (2), and then substituting the displayed
forms of `T` and `T'`, one obtains

    delta=epsilon(1-epsilon/rho).                             (8)

Substitution of (8) into (6) is particularly clean.  It gives

    kappa/c
      = ((rho-epsilon)(rho-epsilon+epsilon^2))/rho.           (9)

Every quantity in (9) is positive, so there is no cancellation hidden
in the next size comparison.

Clearing all the rational denominators in (9) gives the equivalent
integer identity

    P T' m r^2 K
      = D T (G a S^2 + I T m r).                              (10)

Identity (10) is useful for exact divisibility checks.  Identity (9) is
better for logarithmic heights.

## The offset must have full half height

In the exceptional case the known sizes give

    log rho/H=-1/2+o(1),       log epsilon/H=-1/2+o(1).

Equation (7), with `log I/H=u-1/2`, `log G/H=1/2` and
`log r/H=u`, gives

    log(rho-epsilon)/H=-1+o(1).                              (11)

Both summands in `rho-epsilon+epsilon^2` are positive and have
normalised log `-1+o(1)`.  Therefore (9) gives

    log(kappa/c)/H=-3/2+o(1).                                (12)

Also

    log c/H
      =1/2-(2u-1)-(u-1/2)+o(1)
      =2-3u+o(1).

Since `kappa=K/(D r)` and `log(D r)/H=3u+o(1)`, equations
(12) and the last display prove (3).

This calculation can also be viewed as an exact rational-spacing
phenomenon.  The two relative defects `rho` and `epsilon`, each of
height `-H/2`, are forced by (7) to be only `2^(-H+o(H))` apart.
The positive product in (9) then uses the whole permitted height of
the common additive offset.

## Locating the saturated mass

Write

    ell=log l/H,       gamma=log C/H,       q=log Q/H.

Then

    ell+gamma=1/2,       q=2-3u.                            (13)

The peak splitting already used in Top64 sharpens its estimate on `N`
to

    log(N+l)/H <= max(q,ell)+o(1).                            (14)

Here is the direct check.  In the composition formula for `N`, each
summand is a product of common-path multipliers before one row and
common-path extra factors after it.  Before the peak the aggregate
multiplier log is `o(H)`.  After the peak the aggregate extra-factor
log is `o(H)`.  A summand based before the peak therefore has height at
most `qH+o(H)`, and one based after the peak has height at most
`ell H+o(H)`.  The number of rows contributes only `o(H)` to the log
of their sum.  The separate term `l` has height `ell H`.

Combining (3), (13), and (14) forces

    max(2-3u,ell)=1/2.                                       (15)

If `u>1/2`, the first entry is strictly below one half.  Hence
`ell=1/2`, and (13) gives `gamma=0`.  This proves (4).  At the other
endpoint `u=1/2`, one has `x=0` and the products `P,R,I,S` all have
subexponential logarithmic height.

## Valuation audit

There is no additional contradiction at the prime two.  The integers
`K,T,T',P,D,r,I,S` are odd.  Theta64 already gives
`v_2(a)=v_2(m)`.  Since `G` is even, the first summand in the
parentheses in (10) has larger two-adic valuation than `m`, while the
second has valuation exactly `v_2(m)`.  Thus both sides of (10) have
exactly the same two-adic valuation, with no possible cancellation.

For the common odd base `p` of `D` and `r`, (10) gives the exact test

    v_p(K)=v_p(D)-2v_p(r)+v_p(T)-v_p(T')-v_p(m)
           +v_p(G a S^2+I T m r).                            (16)

The first difference is `v_p(lambda)` and is subexponential in log
height by Top64.  The separate coefficient and defect valuations
outside the final parenthesis are likewise subexponential.  The
valuation of the sum in the final parenthesis is not controlled, since
its two terms can be congruent to high `p`-adic precision.  Consequently
(16) does not by itself contradict (1).  A successful p-adic closure
would need an independent macroscopic lower bound for the `p`-part of
`K`, or control of the possible cancellation in that final valuation.
Neither follows from the three path equations alone.

The useful new restriction is therefore the offset saturation (3) and
its physical localisation (4), rather than a bare valuation
contradiction.
