# Five-simple escape prime: peak exclusion and a two-shift abc ledger

All logarithms below are binary.  Let `n` be unitary perfect, let
`a=v_2(n)>=10`, and assume that the simple odd primes are

    {3,5,7,13,q},       q>=67.

The row at 5 already supplies the unique copy of 3, so `3` does not divide
`q+1`.  In the branch considered here, assume more strongly that every odd
prime divisor of `q+1` is a repeated base.  Put

    t = v_2(q+1),       D=(q+1)/2^t,
    e_r=v_r(n)  (r|D),  E_D=product_(r|D) e_r,
    H_D=max_(r|D) r^e_r,

with `H_D=1` if `D=1`.

Thus every `e_r>=2` and the payment balance gives `v_r(D)<=e_r`.

## 1. The escaping simple row is never the largest row

Since `v_q(n)=1`, exactly one row `Y` supplies `q`, and it supplies one
copy.  If `Y` is odd, then `Y+1=kq` with even `k`.  None of
`3,5,7,13,q` can be this row, so `Y` is repeated and

    Y >= 2q-1.                                                   (1)

If the binary row supplies `q`, write `2^a+1=kq`, with odd `k`.  The case
`k=1` is impossible: primality of `q=2^a+1` forces `a` to be a power of
two, hence `a` is even, and then `3|(q+1)`, duplicating the copy of 3
already supplied by 5.  Therefore `k>=3` and

    2^a >= 3q-1.                                                  (2)

Consequently `q^1` is not the largest full prime-power row.  This is
unconditional and uses neither abc nor the stronger hypothesis on `D`.

## 2. Converting the repeated successor into a joint bound

The elementary upper bound needed below is

    log rad(D) <= (1/2) log(E_D) log(H_D).                         (3)

Indeed

    log rad(D)=sum_(r|D) log r
              <= log(H_D) sum_(r|D) 1/e_r
              <= (omega(D)/2) log(H_D),

and `omega(D)<=log(E_D)` because every `e_r>=2`.  Notice also the exact
physical side-product bounds

    product_(r|D) r^e_r >= max(D,rad(D)^2).                       (4)

Now assume the rational abc inequality in the form

    (1-eta) log z <= log rad(xyz)+Z

for coprime positive `x+y=z`, with fixed `eta>0` and constant `Z`.

### Binary supplier

Write `2^a+1=kq`; as above `k>=3` is odd.  From

    2^a+(k+1)=k(q+1)=k 2^t D

and `k+1<2^a`, comparison of 2-adic valuations gives

    t=v_2(k+1).

Putting `c=(k+1)/2^t`, division by `2^t` gives the coprime abc equation

    2^(a-t)+c=kD.                                                 (5)

Equations (3) and (5) imply

    (1-eta)(a-t)
      <= 1+Z+log rad(kc)+(1/2)log(E_D)log(H_D).                    (6)

Thus a seed cofactor `k` of subexponential radical forces a large joint
quantity `log(E_D) log(H_D)`.  In particular the repeated part of `q+1`
cannot simultaneously have bounded exponent product and modest row height.

### Odd repeated supplier

Write the unique supplier as `Y=b^e`, where `e>=2`, and

    b^e+1=kq,             k even.

Let `f=v_b(D)`, taking `f=0` when `b` does not divide `D`.  Since
`b^e>=2q-1`, we have `q+1<b^e`, hence `f<e`.  Moreover

    gcd(b^e,k+1)=b^f.                                             (7)

To see (7), use `kq=b^e+1`: below level `e`, the congruence
`kq=1 mod b^e` says that `k+1` and `q+1` have the same `b`-adic
valuation.  The latter is `f<e`.

The eliminated two-shift equation is

    b^e+(k+1)=k(q+1)=k 2^t D.                                    (8)

Divide (8) by the common gcd `b^f` and apply abc.  Put `delta=1` when
`f=0` and `delta=0` when `f>0`.  If `f>0`, the radical of `D` already
contains `b`; if `f=0`, the first term of the abc equation contributes
one additional `b`.  Using (3) therefore gives the sharper uniform bound

    ((1-eta)(e-f)-delta) log b
      <= 1+Z+log rad(k(k+1))
         +(1/2)log(E_D)log(H_D).                                  (9)

The [cycle valuation bound](CycleValuation.md) improves f<e to
3f<e whenever f>0. It also gives a≥3t+1 in the binary
case. Thus the loss from the common divisor in either
equation is below one third of the original exponent.
The same note derives stronger restrictions on the product
of the recipient powers in the small-cofactor regime.

## Verification scope

`check_five_growth.py` exhaustively checks the exact valuation,
gcd and parity identities used above for small prime-power suppliers and
binary seed factors.  The abc inequalities are deductions from the stated
external input, not computational claims.
