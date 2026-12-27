# The valuation content of the placement alternative

Use the notation and hypotheses of [Top64](Top64.md).  In particular
the two payments into the common row on base `p` are

    D=p^delta,       r=p^rho,

and

    lambda=D/r^2=p^(delta-2rho).

The placement argument proves

    d <= max(x,2u-1)                                             (1)

unless its denominator-cleared integer vanishes.  This note records
the full valuation information in the latter case and tests whether
the high powers of `p` improve (1).

## A quantitative valuation alternative

Let

    A=v_p(a),   M=v_p(m),   t=v_p(T),   t'=v_p(T').

The leg equations in Top64 give

    v_p(I)=v_p(R)=v_p(S)=0.                                     (2)

If (1) fails, equation (8) there is

    T' m R = T I lambda a S.                                    (3)

Taking the `p`-adic valuation gives the exact identity

    delta-2rho = t'+M-t-A.                                      (4)

Thus, before replacing all exceptional factors by `o(H)`, the general
placement conclusion is

    d <= max(x,2u-1),                                           (5)

or

    |delta-2rho| log p
       <= (t+t'+A+M) log p.                                    (6)

The physical input used in Top64 says that the `p`-parts of `a` and
`m` are unselected internal payments and are absorbed by the small
defect.  Together with `log T,log T'=o(H)`, (6) recovers

    (delta-2rho)log p=o(H),
    x=2u-1.                                                     (7)

Formula (4) is stronger than the normalised conclusion.  It identifies
the only possible source of a mismatch between the two exponents.

## Large base and high exponent regimes

Suppose first that the common base has macroscopic size

    log p >= gamma H                                             (8)

for some fixed `gamma>0` along a subsequence.  In the exceptional
branch Top64 proves `log a,log m=o(H)`, in addition to the defect
bounds.  None of the four integers `a,m,T,T'` can then be divisible
by `p` for sufficiently large examples.  Equation (4) gives

    delta=2rho,       D=r^2                                    (9)

exactly, not only in limiting logarithmic height.

If instead `log p=o(H)`, write `X=p^E` for the common full power.
The common row lies in the top cycle, so its normalised height is
bounded away from zero and bounded above by two.  Hence
`E log p` is comparable to `H`, and (7) gives

    delta=2rho+o(E).                                            (10)

Thus a high-exponent common prime is locked to the ratio two with
relative error tending to zero.  Valuation alone does not make the
error bounded.  For a fixed prime the integer triples

    rho=N,       delta=2N+c_N,       c_N=o(N)

have precisely the information in (10), with an arbitrary unbounded
sublinear error.  Any improvement here must use the supplier
equations, not merely the fact that both payments are powers of `p`.

## Why clearing the denominator gives no further power of `p`

Put

    e=delta-2rho,
    q=p^max(-e,0),       lambda_0=p^max(e,0).

The cleared version of equation (5) in Top64 is

    q T' J-I^2 T^2 lambda_0
       =l C (T I lambda_0 a S-T' m R q).                       (11)

The apparently large denominator `q` does not yield an extra lower
bound.  If `e>0`, the first term inside the right parenthesis has the
large `p`-valuation and the second has valuation `t'+M`.  Away from
the balanced range forced by (4), the parenthesis therefore has
valuation exactly `t'+M`.  If `e<0`, the second term contains `q` and
the parenthesis has valuation exactly `t+A`.  In either direction it
is a `p`-adic unit after removing the already known contamination.

The same phenomenon occurs on the left of (11).  The large power of
`p` lies in only one of its two terms.  It prevents cancellation to
zero unless (4) holds, but it does not force the nonzero integer to be
divisible by an additional power of `p`.  Its Archimedean lower bound
is still only one after the known factors are removed.  Consequently
the comparison with `l C` gives exactly the threshold
`max(x,2u-1)` in (5), not a smaller one.

This obstruction is elementary.  A difference `p^n A-B` with `B` a
`p`-adic unit can equal one.  A high valuation in just one summand
cannot by itself provide an Archimedean saving.

## Consequence for the exceptional placement

Combining Top64 with (4) sharpens its exceptional alternative to

    s=1/2,   d=1/2,   b=0,   x=2u-1,
    delta-2rho=t'+M-t-A.                                      (12)

If the base is macroscopic, append the exact equation `D=r^2`.
If the exponent is unbounded, append the relative exponent lock
`delta=2rho+o(E)`.

These are genuine arithmetic restrictions on the exceptional
placement, but they do not exclude it.  To improve (5) one needs new
information on the residues of the additive leg terms `R,S`, or on
the suppliers of `D` and `r`.  The common-prime valuation by itself is
exhausted by (4).
