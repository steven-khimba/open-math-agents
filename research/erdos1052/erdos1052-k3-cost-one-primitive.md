# Three-row cost-one primitive supplier

Assume the only residual bases are `p,q,r`.  The simple high-cost row
`q` has unique immediate supplier `p^e`, where `e>=3` is odd,
`v2(p+1)=1`, `q` does not divide `p+1`, and `v_q(p^e+1)=1`.
Use the standard residual-decomposition closure: every odd successor
factor of a residual row is received at a residual base, because the
binary-group bases are already supplied to their exact capacities.
Then the only local ledger is

    (p,e,q,r,f,T) = (5,3,7,3,2,25).

Put `H=(p^e+1)/(p+1)`.  Since `p=1 mod 4`, `H=1 mod 4`.
As `q=3 mod 4`, `H/q=3 mod 4`.  With only one other base, every odd
factor of both `(p+1)/2` and `H/q` has base `r`; hence `r=3 mod 4`
and `r` divides both.  Substitution `p=-1` in the alternating sum gives

    gcd(p+1,H)=gcd(p+1,e),

so `r|e`.

For every divisor `t>1` of odd `e`, Zsigmondy gives a primitive divisor
of `p^(2t)-1`.  It divides `p^t+1`, hence `H`, and has order `2t`.
It cannot be `r`, whose order is 2 because `r|p+1`; it must be `q`.
Distinct `t` cannot use the same `q`, so `e` has only one divisor above
1.  Thus `e` is prime and `r=e`.  There is no exceptional Zsigmondy
case: `p` is odd and `2t>=6` (the exponent-six exception has base 2).

Write `p+1=2e^a`, `a>=1`.  LTE gives `v_e(H)=1`, so

    p^e+1 = 2 e^(a+1) q.                         (1)

Expanding `p=-1+2e^a` and using primality of `e` gives
`q=H/e=1 mod e^a`.  Also `H=1 mod p`, so `q=e^(-1) mod p`; since
`e+1<p`, neither `e` nor `p` divides `q+1`.  Thus

    q+1=2^c.                                      (2)

Let the third row be `e^f`.  It receives `a+1` copies from (1), so
`f>=a+1`.  Its odd successor factors can only be `p`: base `q` is
already filled to exponent one by (1).  Hence, for `1<=k<=e`,

    e^f+1 = 2^z p^k.                              (3)

Here `k>=1`: since `f>=a+1>=2`, the odd quotient remaining after
removing the exact power of two from `e^f+1` is greater than one.

If `f` is even, `z=1`.  Modulo `e^a`, (3) says
`1=2(-1)^k`.  Even `k` is impossible; odd `k` forces `e^a|3`, hence
`e=3,a=1,p=5`.  Since odd `k<=3`, `k=3` would give `3^f=249`, while
`k=1` gives `3^f=9`.  Therefore `k=1,f=2`, and (1) gives `q=7`.

If `f` is odd, divisibility by `e+1` and `p>e+1` force `e+1=2^z`.
Modulo `e^a`, (3) becomes `1=(e+1)(-1)^k`.  Odd `k` is impossible;
even `k` forces `a=1`.  Thus `p=2e-1=5 mod 8`.  But `p|e^f+1` and
`e=(p+1)/2` imply `2^f=-1 mod p`.  Since `f` is odd, `ord_p(2)` has
2-adic valuation 1.  Euler's criterion for prime `p=5 mod 8` makes 2
a quadratic nonresidue and forces that order to have 2-adic valuation
2, a contradiction.

Finally, `5^3+1=2*3^2*7`, `7+1=2^3`, and `3^2+1=2*5`.
The deficits give `T=25`; costs sum to 5 and
`(126/125)(8/7)(10/9)=32/25`.  Thus this branch reduces to the exact
transfer-25 ledger.  The [binary completion argument](erdos1052-transfer-25-residual-ledger.md), using the existing unrestricted split-layer certificate, excludes this particular ledger.  Consequently no actual unitary perfect number occurs in the three-row, cost-one primitive-supplier branch.  This does not exclude transfer 25 with other residual ledgers.
