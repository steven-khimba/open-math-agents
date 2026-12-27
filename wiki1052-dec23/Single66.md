# Placements with only one substantial extra product

Use the ordinary placement left by [Summary65](Summary65.md), with the
notation of [Top64](Top64.md).  Put

    p=x,       i=u-1/2,       q=1-u-x.

These are the normalised logarithmic masses of `P,I,Q`, and

    p+i+q=1/2.                                                (1)

This note treats the cases in which only one of the three masses is
positive.  Two of the three cases are already impossible.  The sole
survivor is

    p=1/2,       i=q=0.                                      (2)

In that survivor the exact path equations give a quartic relation in
the common-base payment `r`.  The quartic is useful as a diagnostic,
but its leading cancellation is exactly the old integer-defect
identity.  Thus a root bound alone does not close (2).  The [replacement bound](Spread71.md) forces at least two substantial row extras in `P`.

The later draft [Incoming74](Incoming74.md) also excludes (2) under entropy equality. The analysis below records the earlier reduction.

## The mass-simplex reduction

If only `I` is substantial, (1) gives `i=1/2`, hence `u=1`.  This is
excluded by the strict upper bound `u<1` in Top64.

If only `Q` is substantial, then `q=1/2`, so `x=0` and `u=1/2`.
This is precisely the boundary excluded by
[Boundary65](Boundary65.md) and [Both65](Both65.md), as assembled in
Summary65.

Consequently (2) is the only one-product placement not already
excluded.  In this case

    log D/H=3/2,        log r/H=1/2,
    log P/H=1/2,        log I/H=log Q/H=o(1).                (3)

Write

    c=s-1/2,       G=l C.

The three side-multiplier masses are

    b+c+d=1/2,                                               (4)

where `b=log a/H`, `c=log m/H`, and `d=log G/H`.

## The dominant product must split

The earlier application of Pair62 here is withdrawn. Its budget
outside the closing output can be large on a descending path.
[Spread71](Spread71.md) gives a separate bound of 23/48 for
each row extra and at least 1/64 for the second largest, allowing
the descending multipliers. These are row extras, each possibly
composed of several payments.

## An exact quartic

Put

    K=N+l,       B=S/m,       lambda=D/r^3.

The numerator and denominator of `lambda` have logarithmic height
`o(H)`, because `D` and `r` are powers of the same prime and their
limiting log ratio is three.  The short-leg and long-leg equations are

    z=m(r-B)/I,       y=(a lambda r^3-R)/P.                   (6)

The splitter and common-segment equations combine to

    G y z=Q D r+K=Q lambda r^4+K.                            (7)

Substituting (6) into (7), and using

    T'=G a m-P Q I,

gives the exact polynomial relation

    (lambda T'/(P I)) r^4
      -(G a lambda S/(P I)) r^3
      -(G m R/(P I)) r
      +(G R S/(P I))-K=0.                                   (8)

After clearing the displayed denominators this is an integer
polynomial of degree at most four.  All its rational coefficients are
formed from physical path products and the two small defects.

The two leg offsets attain their natural upper heights in (2).  Indeed
the positive relation

    T' r=I T+G a S                                           (9)

forces

    log S/H=c+o(1).

Likewise the equivalent form below, together with
`log K/H<=1/2+o(1)`, forces

    log R/H=b+1/2+o(1).                                     (10)

Thus `B=S/m` has value of height zero, but its reduced numerator and
denominator need not have subexponential height.  Treating `B` as a
small rational would be an unjustified step.

## Why the first polynomial attempt is dependent

The two highest terms of (8) both have height `3H/2+o(H)`.  They do
not produce an independent root bound.  Factoring them and applying
(9) gives

    (lambda r^3/(P I))(T' r-G a S)=T D/P.

Consequently (8) reduces exactly to

    P I K=I T D-G m R(r-B).                                 (11)

This is the same elimination content as equation (4) of Theta64.  In
particular, the apparent quartic has a leading-coefficient ratio of
height `H/2`, exactly the permitted height of `r`.  The elementary
root bound is therefore sharp and gives no contradiction.

Equation (11) also proves (10).  Its first term has height
`3H/2+o(H)`, whereas the left side has height at most
`H+o(H)`.  Positivity forces the second term to have the same leading
height.  Equation (6) gives `log(r-B)/H=1/2+o(1)`, since
`log z/H=s=c+1/2` and `log m/H=c`.  Using (4) then gives
`log R/H=b+1/2+o(1)`.

## The remaining polynomial target

Any successful bounded-degree argument for (2) must supply a second
representation independent of (9) and (11).  A sufficient input would
be one of the following.

1. A small-height rational representation of the descending offset
   `B=S/m`.
2. A second polynomial expression for `R` obtained by isolating two
   of the macroscopic jumps forced by (5).
3. A nontrivial common divisor between a long-leg prefix denominator
   and one of the two terms in (11), beyond the small internal-payment
   overlap already absorbed by `T'`.

The first is not presently available because both `S` and `m` have
height `cH+o(H)`.  The quartic calculation shows precisely where a
proof that silently treats their quotient as a small rational would
fail.  The second option is the most promising.  Spread71 supplies two
macroscopic long-leg jumps, but their order and the side-multiplier
mass between them remain unrestricted.

Therefore every placement supported on only `I` or only `Q` is gone,
and the only `P`-supported placement is forced to have a genuinely
multi-jump long leg.  Excluding that multi-jump configuration remains
part of the ordinary-placement gap in Summary65.
