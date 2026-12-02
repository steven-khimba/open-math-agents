# Three-row primitive suppliers with `v2(p+1)>=2`

Let the residual bases be exactly the distinct odd primes `p,q,r`.  Assume the simple
high-cost row `q` has unique immediate supplier `p^e`, where `e>=3`
is odd, `q` does not divide `p+1`, and `v_q(p^e+1)=1`.  Use the
standard residual closure under odd successor factors.  Put

    d=v2(p+1)>=2,  H=(p^e+1)/(p+1),
    p+1=2^d r^a,  H=q r^b,

where `a,b>=0`.  These forms follow because `r` is the only residual
base other than `p,q` and `p` divides neither successor factor.

## The supports cannot overlap

If `a,b>0`, then `r|gcd(p+1,H)=gcd(p+1,e)`.  For every divisor
`t>1` of odd `e`, a primitive divisor of `p^(2t)-1` divides `H` and
has order `2t`.  It cannot be `r`, whose order for `p` is 2, so it
must be `q`.  Distinct `t` require distinct orders, hence `e` is
prime and `r=e`.  LTE now gives `v_e(H)=v_e(e)=1`, so `H=e q`.

But `d>=2` gives `p=-1 mod 4`.  Substitution in the alternating
quotient gives `H=e mod 4`.  On the other hand, `q=-1 mod 4` gives
`e q=-e mod 4`.  Since `e` is odd these are unequal.  Contradiction.
Thus

    a*b=0.                                         (1)

In words: either `p+1` is a power of two, or `H=q` is prime.

## The prime-quotient branch

Assume `a>0,b=0`, so `H=q`.  Factorisation of the plus quotient
forces `e` to be prime.  Also `H=e mod 4` and `q=-1 mod 4`, hence
`e=-1 mod 4`.  Since `q=1 mod p`, base `p` does not divide `q+1`.
Therefore

    q+1=2^c r^t                                  (2)

where `c=v2(q+1)>=2` and `t>=0`.  Let the third row be `r^f`.  It receives `a`
copies from `p+1` and `t` from `q+1`, so `f>=a+t`.  Base `q` is
already saturated by `p^e+1`; consequently

    r^f+1=2^z p^k,        0<=k<=e,               (3)

where `z=v2(r^f+1)>=1`.

### A nonterminal third row is impossible

Suppose `k>0`.  If `f` is even then `z=1`.  Reduction of (3) modulo
`r^a` gives `1=2(-1)^k`.  Thus `k` is odd and `r^a|3`, so
`r=3,a=1`.  Now `p=3*2^d-1`.  For `d>=3`, reducing (3) modulo 8
gives `2=6`, impossible.  For `d=2`, `p=11`, but `ord_11(3)=5`,
so 11 cannot divide `3^f+1`.  This eliminates even `f`.

If `f` is odd, divisibility by `r+1` and `p>r+1` force `r+1=2^z`.
Modulo `r^a`, (3) becomes `1=(r+1)(-1)^k`.  Odd `k` is impossible,
while even `k` forces `a=1`.  Hence `p=2^d r-1`.  From
`p|r^f+1` and `r=2^(-d) mod p` one gets

    2^(d f)=-1 mod p.                              (4)

For `d>=3`, `p=7 mod 8`; 2 is then a quadratic residue and its
order divides the odd number `(p-1)/2`, contradicting (4).  For
`d=2`, the Mersenne prime `r` is 3 modulo 4, so `p=3 mod 8` and
`v2(p-1)=1`.  Equation (4), with `d f` having 2-adic valuation one,
would require `v2(ord_p(2))=2`, again impossible.  Thus odd `f` is
also eliminated whenever `k>0`.

### The only surviving shape has two terminal simple rows

If `k=0`, equation (3) is a power of two.  An even `f` gives a
number greater than 2 with exact 2-adic valuation one; an odd
`f>1` leaves the nontrivial odd quotient `(r^f+1)/(r+1)`.  Hence
`f=1` and `r+1` is a power of two.  Since `f>=a+t`, necessarily
`a=1,t=0`.  Thus the whole prime-quotient branch reduces to

    p+1=2^d r,       r+1=2^z,
    H_e=q,           q+1=2^c,
    f=1,             T=p^e,                         (5)

where `e` is prime and `e=-1 mod 4`.  Here `c>d`: for `e>=3`,
`q=H_e>p`, while `p=2^d r-1>2^d-1`; hence the Mersenne value
`q=2^c-1` has exponent larger than `d`.  Consequently `q=-1 mod 2^d`;
combined with `H=e mod 2^d`, this gives `e=-1 mod 2^d`.

Thus both `q` and `r` are terminal simple Mersenne primes.  This is a
narrow exceptional family, not an exclusion.  It necessarily has
`d>=3`.  Indeed, if `d=2`, then `p=4r-1`.  For a Mersenne prime
`r>3`, its exponent is odd, so `r=1 mod 3` and `p` is a composite
multiple of 3.  The remaining `r=3` gives `p=11`.  Here `q=H_e` and
`q+1=2^c` imply

    11^e+13=12*2^c.                                (6)

Since `q>p`, its Mersenne exponent `c` is an odd prime.  Reduction of
`q=H_e` modulo 12 gives `e=7 mod 12`.  Also `H_e=1 mod 11`; and
`p=11=1 mod 5` makes its odd alternating quotient `H_e=1 mod 5`.
Thus `c=1 mod 10` and `c=1 mod 4`, hence `c=1 mod 20`.  Modulo 13,
the left side of (6) is 2.  For the three
possible residues `c=1,21,41 mod 60`, the right side is respectively
11, 8, or 7 modulo 13, a contradiction.

In particular exponent `e=3` is impossible: `e=-1 mod 2^d` already
forces `d=2`, which has just been excluded.  The other unresolved case
from (1) is `a=0`, where `p` itself is Mersenne.

## Conclusion

For three residual bases and `v2(p+1)>=2`, every primitive repeated
supplier is forced into one of two Mersenne-dominated families:

1. `p+1` is a power of two; or
2. `p+1=2^d r` and the other two rows `q,r` are terminal simple
   Mersenne primes as in (5).

All configurations with overlapping third-base support, and all
prime-quotient configurations with a repeated third row, are excluded.
The [terminal-family argument](erdos1052-terminal-mersenne-sieve.md)
now also excludes alternative 2 globally. The Mersenne-supplier alternative 1 is also excluded by the [completed reduction](erdos1052-k3-mersenne-supplier.md) and its [small-exponent check](erdos1052-k3-simple-mersenne-small.md).
