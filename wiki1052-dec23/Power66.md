# The shared-power congruence in the placement problem

Use the notation of [Top64](Top64.md).  Put

    G=l C,       K=N+l,
    D=p^delta,   r=p^rho,

where `p` is the base of the merge row.  The splitter and common-path
equations give the exact identity

    K=G y z-Q D r.                                               (1)

The first payments `y,z` go to bases different from `p`, so both are
`p`-adic units.  This note extracts the consequence of (1), then
checks whether the nested moduli `r|D` strengthen the general
placement inequality.

## The common offset has exactly the common multiplier valuation

Write

    g=v_p(G).

The height of the first term in (1) at `p` is `g log p`.  It is at
most

    log G=(d+o(1))H <= (1/2+o(1))H,                             (2)

because `b+d+s=1` and `s>=1/2`.  The second term has `p`-adic
logarithmic valuation at least

    log(D r)=(1+x+u+o(1))H >= (3/2-o(1))H.                     (3)

The two valuations are therefore unequal for all sufficiently large
examples.  There is no cancellation, and

    v_p(K)=v_p(G)=g.                                            (4)

This remains true if `Q` contains the unused power `L` of the same
base.  That only raises the valuation of the second term.

Equation (4) fills a gap left by a bare valuation of the offset
identity in [Offsets65](Offsets65.md).  In particular the final sum in
its equation (16) does not have arbitrary valuation.  Substitution of
(4) and the exceptional relation from [Place65](Place65.md) shows that
its valuation is exactly `g+v_p(a)`.  This is consistent with the
valuation of its first summand, so it supplies no new contradiction to
the already excluded exceptional branch.

## A bound for the p-part of the common side

Let

    gamma_p=(g log p)/H,       ell=log l/H,
    q=log Q/H=1-u-x.

The peak ordering on the common segment gives, exactly as in the
localisation argument of Offsets65,

    log(N+l)/H <= max(q,ell)+o(1).                              (5)

Indeed a summand of `N` based before the peak uses at most the whole
extra product `Q`, while a summand based after the peak uses at most
the whole multiplier product `l`.  The wrong type of factor on each
side has aggregate logarithm `o(H)`.

Since `p^g` divides the positive integer `K=N+l`, (4) and (5) give

    gamma_p <= max(1-u-x,ell).                                 (6)

This is a genuine placement inequality which is invisible after all
factors of `G` are combined into the single height `d`.

Near the balanced line `x=2u-1`, it becomes

    gamma_p <= max(2-3u,ell)+o(1).                              (7)

For example, suppose the common multiplier is asymptotically
`p`-primary and the preceding common-path multiplier is negligible,

    gamma_p=d+o(1),       ell=o(1).                             (8)

Then (7) and the ordinary bound in Top64 give

    d <= min(2u-1,2-3u)+o(1) <= 1/5+o(1).                      (9)

The last maximum occurs at `u=3/5`.  Thus a common side made mostly
from further copies of the merge prime cannot approach the half-height
placement boundary.  More generally (6) bounds just that prime-power
part, without assumptions on the remaining factors of `G`.

## The two residue equations are not independent

The two leg equations imply

    P y == -R  (mod D),       I z == -S  (mod r).               (10)

The common composition identities also give

    P K == -G R z  (mod D),
    I K == -G S y  (mod r).                                    (11)

It is tempting to combine (11) as two approximations to `K/G` at the
nested powers `D` and `r`.  There is no Chinese-remainder gain.  Since
`r|D`, reduce the first congruence modulo `r` and multiply it by `I`.
Using (10) gives

    I P K == G R S  (mod r).

Multiplying the second congruence by `P` and using (10) gives the same
congruence.  Thus the two conditions in (11) coincide modulo the
smaller power.  They are algebraic consequences of the two leg
residues, rather than independent restrictions.

The next `p`-adic digit is measured by the integer `J` of Theta64.
The existing bound for `J` is exactly what produces
`max(x,2u-1)` in Top64.  Rewriting it as a nested-power congruence does
not reduce its height.

## Stability at the ordinary placement boundary

For completeness, put

    M=max(x,2u-1),       Delta=M-d.

Clear the denominator of `lambda=D/r^2` as in Place65.  Equation (5)
of Theta64 then says that a nonzero integer `W` satisfies

    log |W|/H <= Delta+o(1).                                   (12)

The zero case is precisely the exceptional placement, now excluded by
[Summary65](Summary65.md).  If `D/r^2` has a macroscopic positive or
negative height, the valuation table in Place65 says that `W`, after
removing the already known defect and leg contamination, is a
`p`-adic unit.  Neither (10) nor (11) makes it divisible by `r`.

Consequently equality or near equality in the ordinary bound permits
a nonzero integer of subexponential height, even the value one.  A
shared high prime power in only one summand cannot rule this out.  The
unconditional new information is (6).  Improving the full bound on
`d`, rather than only its `p`-part, requires control of the non-`p`
factors of `G` or an independent residue condition on `J`.
