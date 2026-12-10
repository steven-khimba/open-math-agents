# The least even origin cannot saturate the width-nine primitive layers

In the [two-repeat width-nine fixed core](erdos1052-width9-two-three-repeats.md),
let `p<q` be the repeated bases. Suppose `p` reaches `q` and
`e=2^t m` with `t≥1` and `m` odd.

**Claim.** If `p` sends directly to `q`, then `τ(m)≤3`.
If the reach is indirect, then `τ(m)≤2`.

For each divisor `d` of `m`, Bang–Zsigmondy gives a distinct
prime at which `p` has order `2^(t+1)d`. It divides `p^e+1`.
The source is odd and the order is at least four, so there is no
exception. Any prime emitted by the even row is 1 modulo 4.
If the even row supplies `q` and all three simple rows, every
fixed row has dyadic cost one. This violates the existing core
cost bound and proves the direct claim.

In the indirect case all immediate recipients are simple.
Suppose `τ(m)=3`. The three primitive primes fill the three
simple slots. The only possible odd recipient of the row at
`q` is now `p`. The least row and all simple rows have cost
one, so the cost bound forces `q^f` to be high and `f` odd.
Because only `p` is available, the distinct higher primitive
orders force `f` prime and `2f | p−1`. Its guaranteed
higher-order recipient `p` cannot be in the baseline `q+1`.
Thus `p≥7` and `q=2^k−1`.

Exactly one simple prime `s₀` lies at order `2^(t+1)`;
the other two are allocated to higher orders. Every odd prime
factor of `p^(2^t)+1` has that lowest order. The simple valuation
cap gives `p^(2^t)+1=2s₀`. Since
`s₀+1=(p^(2^t)+3)/2` and `p≥7`, the simple row cannot
supply `p`. It must supply `q`, and its dyadic cost is one,
so for some `b≥1`,

    p^(2^t)+3 = 4q^b.                                      (1)

If `t≥2`, the order gives `s₀≡1 mod 8`, so
`q^b=(s₀+1)/2≡1 mod 4`. Since `q` is Mersenne, `b`
is even. Factoring (1) as a difference of two odd squares equal
to 3 then forces `p^(2^(t−1))=1`, impossible.

If `t=1`, then `p²+3<4q²` since `p<q`, so (1) forces
`b=1`. Substituting `q=2^k−1` gives the
[Ramanujan–Nagell equation](https://projecteuclid.org/journals/arkiv-for-matematik/volume-4/issue-5/The-diophantine-equation-2nx27/10.1007/BF02591625.pdf)
`p²+7=2^(k+2)`. Its complete solution list and `p≥7`
leave `(p,q)=(11,31)` and `(181,8191)`.
For `p=11`, the only eligible odd prime exponent is 5,
but `31^5+1≡2 mod 11`. For `p=181`, the eligible
exponents are 3 and 5. The first gives `8191³+1≡140 mod 181`.
For the second, `(8191^5+1)/(8191+1)` is divisible by 11,
contradicting the singleton output at `q`.

The same proof excludes any indirect even case in which `p`
fills all three simple slots and its lowest primitive layer has
only one odd prime divisor. Unsaturated cases and the multiple-factor
lowest layer remain open.
