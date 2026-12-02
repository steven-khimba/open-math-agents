# New bounds for the reverse Mersenne equation

Assume the surviving repeated-third-row branch
\[
r=2^z-1,\qquad p=2^d-1,\qquad
H_f(r):=\frac{r^f+1}{r+1}=p^v,
\]
where `d,z,f` are odd primes, `v` is odd, and the previous reduction
has established `d >= 3z-2` (in fact `d >= 32z+1` without the later factor checks), as well as
`f = -1 mod 2^z`.

## The Nagell--Ljunggren exponent divides `r-1`

If `v>1`, apply Proposition 1 of Bennett--Levin,
[*The Nagell--Ljunggren equation via Runge's
method*](https://arxiv.org/pdf/1312.4037), to
\[
x=-r,\quad y=p,\quad n=f,\quad q=v.
\]
The only known negative-base exception in their list has `r=19`, so
it is not this Mersenne branch. Proposition 1 says that `x` has a
prime divisor congruent to `1 mod v`. Since the only prime divisor of
`x=-r` is `r`,
\[
v\mid r-1.
\]
As `v` is odd,
\[
v\mid 2^{z-1}-1,\qquad v\le 2^{z-1}-1. \tag{1}
\]
For `v=1`, the upper bound in (1) is automatic.
In that special case, reducing `H_f(r)=p` modulo `r` also gives
`p=1 mod r`, so `ord_r(2)=z` implies `z | d-1`. This recovers a
weaker linear separation already subsumed by (5), but may be useful
in a later congruence sieve.

## A third-order 2-adic restriction on `f`

Put `X=2^z`, so `r=X-1`. Since `p^v = -1 mod 2^d`, one has
`2^d | H_f(r)+1`. Expanding with `r=-1+X` gives
\[
H_f(r)+1=f+1-\binom f2X+\binom f3X^2-\binom f4X^3+\cdots. \tag{2}
\]
Modulo `X`, (2) first recovers `f=-1 mod X`; write `f=-1+Xu`.
Since `d >= 3z-2`, divide (2) by `X` and reduce modulo
`X^2/4 = 2^(2z-2)`. Every term beginning with the fourth binomial
term contains `X^3` before division and therefore vanishes. Substituting
`f=-1+Xu` in the three retained terms gives
\[
\frac{H_f(r)+1}{X}
\equiv u-1-X+\frac{3uX}{2}=0\pmod {X^2/4}. \tag{2a}
\]
Here the omitted terms arising inside the first three summands all
contain `X^2` times a 2-adic integer, hence are also zero modulo
`X^2/4`. The odd number `1+3X/2` is invertible, and its inverse modulo
`X^2/4` is `1-3X/2`, because their product differs from one by
`-9X^2/4`. Hence
\[
u=1-X/2\pmod {X^2/4},
\]
and therefore
\[
f=-1+X-X^2/2\pmod {X^3/4}. \tag{3}
\]
The least positive representative in (3) is
\[
L=X^3/4-X^2/2+X-1.
\]
Thus
\[
f\ge L=2^{3z-2}-2^{2z-1}+2^z-1. \tag{4}
\]

## Exponential separation of the Mersenne indices

Because `r>2^(z-1)` and `r+1=2^z`,
\[
p^v=\frac{r^f+1}{r+1}>2^{(z-1)f-z}.
\]
On the other hand `p^v<2^{dv}`. Combining this with (1) and (4),
\[
d>\frac{(z-1)L-z}{2^{z-1}-1}.
\]
The exact identity
\[
L=(2^{z-1}-1)(2^{2z-1}+2)+1
\]
turns the right side into
\[
(z-1)(2^{2z-1}+2)-\frac1{2^{z-1}-1}.
\]
Since `d` is an integer,
\[
\boxed{d\ge (z-1)(2^{2z-1}+2)}. \tag{5}
\]
This applies to both `v=1` and `v>1`. It is a necessary bound, not a
contradiction.

Using the independently established `z >= 7,340,033`, (4) makes `f`
at least a 6,628,710-digit number, while (5) makes the Mersenne index
`d` itself at least a 4,419,147-digit number. These digit statements
are descriptive consequences only; they do not prove nonexistence.

## An additional valuation balance when `v>1`

Let `ell` be the least prime divisor of `v`. Reducing the alternating
quotient modulo `v` gives `p^v=1 mod v`. Therefore
`ord_ell(p)` divides both `v` and `ell-1`. Minimality of `ell` gives
`gcd(v,ell-1)=1`, hence `p=1 mod ell`. Since also `ell | r-1`, LTE in
\[
p^v-1=r\frac{r^{f-1}-1}{r+1}
\]
and cancellation through `ord_ell(2)` yields
\[
\nu_\ell(d-1)+\nu_\ell(v)
=\nu_\ell(z-1)+\nu_\ell(f-1). \tag{6}
\]
This is exact but does not by itself contradict the surviving
hypotheses.

Subsequent work combines the elementary bound with a published two-logarithm theorem to [exclude this branch](erdos1052-repeated-mersenne-exclusion.md).
