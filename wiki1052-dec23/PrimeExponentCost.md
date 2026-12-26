# A uniform sieve for prime exponents across different bases

For an odd prime r and an odd integer p>1 put

    c = r if r divides p+1, and 1 otherwise,
    A = (p^r+1)/((p+1)c),    U(p,r) = ∏_{q^f || A} oddpart(q+1)^f.

All logs below are binary. The following bounds hold independently
of the geometric inputs used elsewhere.

* For fixed α,δ>0 with α+4δ<1, for all but o(X/log X) primes
  r in [X,2X), **every** odd p with 1<p≤2^(X^δ) satisfies
  U(p,r)>X^α. This uses Matveev's theorem.
* With only α+2δ<1 the same conclusion holds with at most two
  exceptional bases per remaining prime r, by elementary arguments.
* In a unitary perfect n, using [the notation of DiffuseBranches](DiffuseBranches.md),
  the product of U(p,r) over every odd nonseed p with odd e_p
  and every distinct prime r dividing e_p is at most ZW. Thus
  the estimates apply simultaneously even if recipients coincide.

The exceptional set of exponents is uniform over bases. The bound
counts exceptional primes r by their ordinary density among primes.
No distribution hypothesis about exponents in unitary perfect numbers
is known that would let us discard those r.

## Paying for every copy

For any odd prime q and f≥1 let t=ν₂(q+1). The valuation of q^f+1
is at most t by parity and factorisation. Convexity yields

    oddpart(q^f+1) ≥ (q^f+1)/2^t ≥ ((q+1)/2^t)^f.

Indeed q^f+1≥2^((1−f))(q+1)^f and (t−1)(f−1)≥0.
Outside R each copy of q in the odd outputs from nonseeds contributes
q to Z, at least oddpart(q+1). In R there are exactly e_q copies
and W covers all of them by the inequality. The factors A are
divisors of distinct cyclotomic factors Φ_{2r}(p) of p^e_p+1.
This proves the product assertion. It also permits replacing the
minimum with a square root in [CyclotomicMixed (3)](CyclotomicMixed.md)
by the full (2d+2)/2^k_d, and likewise for the pairs there.
When combining estimates use disjoint cyclotomic factors only.

## A finite sieve

The integer A exceeds one since (p^r+1)/(p+1)>r for p≥3,r≥3
(use (3/4)3^(r−1)>r). All its primes have order 2r for p by
the geometric sum and lifting at r. Write q=2^t u−1 with u odd.
Then r divides 2^(t−1)u−1, which is positive since q>1.

Given Y,T≥1 discard every r in [X,2X) dividing a positive
2^(t−1)u−1 with 1≤t≤T and odd 1≤u≤Y. There are at most

    O(Y T (T+log(2Y))/log X)

discards by multiplying the integers and taking logs. For every
remaining r with U(p,r)≤Y, all q in A have t>T. Consequently
A≡±1 modulo 2^(floor(T)+1).

## Elementary separation

Let h=ν₂(r−1) and take integer T≥2. Restrict to 1<p≤P with
log(P+1)+h≤T. Suppose U≤Y and r survives the sieve.

If p≡1 modulo 4 and c=1, then ν₂(A−1)=ν₂(p−1)+h−1 by
F_r(p)−1=p(p^(r−1)−1)/(p+1), where F_r(p)=cA.
This lies between 2 and T. If p≡3 modulo 4 and c=r,
then ν₂(A−1)=ν₂(p+1)+h−1 by the expansion of F_r at −1
in [CyclotomicMixed](CyclotomicMixed.md#adding-pairs-of-prime-power-divisors).
Both contradict the congruence. In the two other classes if h≥2
we have ν₂(A−1)=h, using the same two identities. Thus only
h=1 and two classes remain.

Within either class all A agree modulo four, hence have the same
sign modulo 2^(T+1). For two distinct bases p,x there, the odd
divided difference of F_r gives ν₂(A(p)−A(x))=ν₂(p−x)≤T,
impossible. At most one base per class survives. If P+1<X the
class c=r is absent. Taking P=2^(X^δ), Y=X^α and
T=ceil(log(P+1)+log(2X)) proves the elementary assertion.

## Removing the last two bases for a smaller range

Use the [real multiplicative form of Matveev's theorem, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7).
Let k be the least t among the primes of A, m=Ω(A), and
S=Σ_{q^f || A} f ν₂(q+1). Set B=(p+1)cU. Then

    0 < 1−p^r/(B 2^S) ≤ (m+1) 2^(−k).

Indeed (p^r+1)/(B 2^S) is the product of (1−1/(q+1))^f
and the additional error 1/(B 2^S) is at most 2^(−k).
Also m≤r log p and S≤2r log p since q+1≤q².
Apply Matveev over the rationals to p, B, 2 with exponents
r, −1, −S. The product differs from one by the strict inequality.
Its distance from one is at least

    2^(−C log p · log B · log(2r log p))

for an absolute C. No independence of the three integers is needed.
Thus for p≤2^(X^δ) and U≤X^α, k=O_{α,δ}(X^(2δ) log X).
Use this upper bound as T in the finite sieve. The discarded
count is O_{α,δ}(X^(α+4δ) log X), proving the claim.

## Finite illustration and limitations

For X=100000, Y=15 and T=32, the exact sieve discards 8 of
8392 primes. For every remaining prime it certifies U≥17 for
all odd 1<p≤32767 with at most one exception per r, since
h≤17 and c=1. The proof for this finite range uses no Matveev
constant. These parameters illustrate the sieve and do not test
whether any such exponents occur in a unitary perfect number.

[Tests](check_prime_exponent_cost.py) and [output](prime_exponent_cost.log)
check finite products, differences, the ledger and sieve counts.
This is a written proof without independent review. The bound on
log U is logarithmic in r, well below a fixed fraction of r log p.
