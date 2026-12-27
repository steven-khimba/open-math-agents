# A two-defect restriction on a large descending side

This note isolates the exact gain available from the two integer defects
used in [Fork63](Fork63.md) and [Matching63](Matching63.md).  It applies to
one physical side payment followed by one physical return payment.  Under
a unit total side-output budget, it rules out such a unary return when the
initial side is larger than three quarters of the main scale.

## The abstract two-defect identity

Let `H` tend to infinity.  Suppose positive integers `V,W` satisfy

    T=V-W>0,
    log V=log W=H+o(H),
    log T=o(H).

Let `z|V` be a selected side payment and `r|W` a selected return payment.
Suppose the rows between them compress to

    I z = M r-B,       I,M,B>0,                                (1)

and that

    V'=V M/z,       W'=W I/r

are integers with a second positive defect

    T'=V'-W'>0,       log T'=o(H).                              (2)

Assume also that `W'` has logarithmic height bounded below by a
positive multiple of `H`.  This is automatic in the application below,
where `u<=1/2+o(1)`, since `I>=1` gives
`log W'>=(1-u)H+o(H)`.  Positivity of `T'` then gives the same lower
bound for `V'`.

The orientation in (1) is the same as the matched-path equation in
Matching63.  Multiplying (2) by `zr` and using (1) gives the exact positive
identity

    T' z r = M r T + W B.                                      (3)

Write the limiting logarithmic sizes, after extraction, as

    s=log z/H,   u=log r/H,   mu=log M/H,
    iota=log I/H,   beta=log B/H.

The small second defect and the exponential lower bound force the two
augmented products to have the same leading height.  Hence

    mu-iota=s-u.                                                (4)

Since both terms on the right of (3) are positive, each is no larger than
the left side.  Comparing logarithmic heights gives

    mu<=s,
    1+beta<=s+u.                                                (5)

In particular

    s+u>=1.                                                     (6)

This last restriction is invisible in a single product-defect identity.
It comes from the positive additive numerator `B` in the path equation.
There is no cancellation available in (3).

## Using the unit side-output budget

Assume now that the total side-output height available on the selected
descending system is `H+o(H)`.  Suppose `z` is one of those side factors
and every factor in `M` is drawn from the remaining side outputs.  Powers
of two have total `o(H)` in the entropy-equality regime and can be absorbed
in the error.  Then

    mu<=1-s.                                                     (7)

Since `iota>=0`, equations (4) and (7) imply

    u>=2s-1.                                                     (8)

Together with (6), every unary two-defect return satisfies

    u >= max(1-s, 2s-1).                                       (9)

Assume additionally u≤1/2, as holds in the special setting
of [Pair62](Pair62.md). Then (9) gives s≤3/4. At equality
u=1/2, mu=1/4 and iota=0. This is conditional on both the
extra-input restriction and the additional budget (7). For a
general descending path, M uses outputs of new rows, which need
not divide V/z. In particular (7) cannot simply be assumed for
the paths in [Layers64](Layers64.md). The bound s≤3/4 does
not follow for general cycles.
