# Exact restrictions on small prefix deficits

This note refines the prefix recurrence used in
[FixedAbundancy](FixedAbundancy.md).  The main point is that the smallest
integer deficits cannot form an arbitrary sequence.  For unitary perfect
numbers, deficit one occurs only at the very beginning, and after the
binary block the two-adic valuation of every positive deficit is known
exactly.

Order all full prime powers of a unitary perfect number as

    X_1 < X_2 < ... < X_m.

Before processing row `i`, put

    B_i = 2 product_(j<i) X_j,
    N_i = product_(j<i) (X_j+1),
    D_i = B_i-N_i.

Every proper prefix has `D_i>0`, while `D_(m+1)=0`.  The exact recurrence
is

    D_(i+1) = D_i X_i-N_i.                                      (1)

## The quadratic transition and repeated deficits

Write

    d=D_i,  f=D_(i+1),  g=D_(i+2),  x=X_i,  y=X_(i+1).

Eliminating `N_i` from two copies of (1) gives

    f y = d x^2+(d-f)x+g-f.                                    (2)

This is the square identity underlying the conditional argument in
FixedAbundancy, but integrality already gives useful unconditional
restrictions.

If `f=g`, equation (2) factors as

    f y = x(d x+d-f).                                           (3)

The full powers `x` and `y` have distinct prime bases, so they are
coprime.  Therefore

    D_(i+1)=D_(i+2)=f   implies   X_i | f.                       (4)

In particular, once `X_i>f`, two consecutive deficits cannot be equal.
No two consecutive deficits equal to one can occur after the first row.

There is a second exact restriction when `d=f`.  Equation (2) becomes

    d y = d x^2+g-d.

Consequently `d|g` and

    y = x^2+g/d-1.                                              (5)

The choice `g=d` would repeat the prime base of `x`, so it is impossible.
If `x` is odd, the choice `g=2d` gives `y=x^2+1`, which is two modulo
eight and larger than two.  It cannot be a prime power.  Hence

    d=f and X_i odd   imply   g>=3d.                             (6)

Thus an equal pair of deficits either already contains the preceding
full power by (4), or is followed by a factor-of-three jump when the
current row is odd.

## Deficit one is an initial phenomenon

Let `2^a` be the binary full power.  The integer `B_i` is even.  Once an
odd row has been processed, `N_i` is also even, and hence `D_i` is even.
Before any odd row is processed there are only two possibilities.

* At the empty prefix, `D_1=1`.
* If the binary block is the first row, then

      D_2 = 2^(a+1)-(2^a+1)=2^a-1.

It follows that

    D_i=1 only for i=1,

apart from `D_2=1` when `a=1` and the binary block is first.  In
particular, the apparent dangerous case of a long `D=1` run in the general
fixed-abundancy recurrence does not occur for unitary perfect numbers.

## Exact valuation after the binary block

Let

    c_i = sum_(j<i, X_j odd) v_2(X_j+1).

If the binary block has already been processed, then

    v_2(B_i)=a+1,       v_2(N_i)=c_i.

At a proper prefix there is an odd row still missing.  The complete
two-adic identity is

    sum_(X_j odd) v_2(X_j+1)=a+1,

so `c_i<a+1`.  The two terms in `D_i=B_i-N_i` have different valuations,
and therefore

    v_2(D_i)=c_i.                                               (7)

Every subsequent row is odd and strictly increases `c_i`.  This has two
immediate consequences.

1. Positive deficits after the binary block have strictly increasing
   two-adic valuations.
2. For any fixed `K`, the number of positive prefixes after the binary
   block with `D_i<=K` is at most `floor(log_2 K)+1`.  If `c` units have
   already accumulated when the binary block is processed, the sharper
   bound is `max(0,floor(log_2 K)-c+1)`.

Before the binary block, `v_2(B_i)=1`.  Once `c_i>=2`, the same unequal
valuation argument gives

    v_2(D_i)=1.                                                 (8)

Thus the pre-binary positive deficits after two binary units have been
spent are all two modulo four.  They also cannot repeat consecutively
whenever they are smaller than the preceding full power, by (4).

## Height during a bounded-deficit interval

Suppose three consecutive positive deficits in (2) are at most `K` and
`x>=4K`.  Directly from (2),

    x^2/(2K) <= y <= 2K x^2.                                   (9)

In binary logarithms this is

    |log y-2 log x| <= log(2K).                                (10)

Hence a bounded-deficit interval is a near-squaring interval.  Its deficit
word has additional rigidity.  Equal adjacent symbols are excluded by
(4) once the preceding power exceeds `K`, deficit one is absent, and the
part after the binary row has length at most logarithmic in `K` by (7).

These observations can be inserted before the radical estimates in
FixedAbundancy.  They isolate the genuine dangerous part of the height
argument.  It lies before the binary block, where the available deficits
are two modulo four and the rows can still grow by near-squaring.

## Limitation

For a good row in FixedAbundancy the available bound on `D_i` grows like
`2^(epsilon S_i)`, rather than remaining fixed.  Equations (4), (7), and
(10) reduce the possible deficit words, but do not by themselves improve
the asymptotic coefficient in that theorem.  A further step would need to
count the nonrepeating values `D_i == 2 mod 4` before the binary block, or
to combine their quadratic transitions with the rational `abc` estimate.
