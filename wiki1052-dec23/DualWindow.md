# An abundance window with a separate weight at each scale

Let n be unitary perfect, a=ν₂(n) and X_p=p^ν_p(n) for each odd
prime divisor. A simple prime has exponent one. All logarithms are natural. Write
A(T)=Σ_{X_p≥T} log(1+1/X_p). Uniformly for sufficiently large T,

    A(T)−A(T²)       ≤ log 2 − 443/10000,
    A(T)−A(T^2.13)   ≤ log 2 − 13/10000,
    A(T)−A(T^2.134)  ≤ log 2 − 1/10000.                            (1)

These improve [WeightedWindow](WeightedWindow.md). They use classical
prime distribution results and an average Brun–Titchmarsh theorem,
with no abc or Vojta hypothesis. This is a written argument.

Two consequences of the last bound are as follows.

* For sufficiently large a the log abundance from odd powers
  below (40000(a+1))^(1/2.134) is at least 1/20000. Indeed there
  are at most a+1 odd powers by the binary valuation identity.
  At that threshold T, A(T^2.134)≤1/40000, while the total odd
  log abundance is log 2−log(1+2^(−a)).
* If T→∞, a→∞ and the odd log abundance below T tends to zero,
  the odd primes having at least T^2.134 distinct exponent-one
  odd suppliers have reciprocal sum ≥log log T−O(1). Use
  [CommonSupply (3)](CommonSupply.md#a-global-bound-using-only-primes-with-many-distinct-suppliers)
  at M=T^2.134, since A(M) stays bounded away from zero.

## An average estimate uniform over subsets

Write π(x;q,−1) for the number of primes p≤x with q|p+1.
For **any** subset F of primes q≤x, as x→∞,

    Σ_{q in F} (log q) π(x;q,−1) / x
       ≤ c Σ_{q in F} log q / ((q−1)log x) + o(1),    c=3.97.       (2)

For q≤√x the coefficient can be taken to be one. Indeed up to
√x/(log x)^B use Bombieri–Vinogradov in prime-counting form,
with B sufficiently large. The remaining strip to √x costs o(1)
by ordinary Brun–Titchmarsh and Mertens. These are the classical
inputs used in [WindowLoss](WindowLoss.md#large-factors-of-a-shifted-prime).

Here are details on the quantifiers for larger q. Use
[Fouvry and Radziwiłł, Corollary 1.6, p. 6](https://arxiv.org/pdf/1811.08672#page=6)
with a=−1 in their notation. For **fixed** 1/2<θ<1, the inequality

    π(x;q,−1) ≤ c x / (φ(q) log x)

fails on at most O_θ(x^θ/log^5 x) moduli in [x^θ,2x^θ].
Indeed 4−2/53<3.97, leaving room for their positive error parameter.
We do not presume a uniform implied constant as θ varies.

Fix 0<η<0.005. For θ between 1/2 and 1−η, sum over primes in
[x^θ,2x^θ] the quantities

    (log q) (π(x;q,−1)/x − c/((q−1)log x))_+,

and multiply the sum by log x. The result tends to zero pointwise
in the interior, by the exceptional count and π(x;q,−1)≤x/q+1.
It is bounded uniformly by O_η(1) by ordinary Brun–Titchmarsh and
Σ_{y≤q≤2y} log q/q=O(1). Dominated convergence therefore bounds
the integral by o_η(1). Every prime from 2√x to x^(1−η) occurs for
a θ-interval of length log 2/log x. The missing bottom strip costs
o(1) by ordinary Brun–Titchmarsh. Thus even the sum of all positive
errors in this range is o_η(1).

Finally q>x^(1−η) costs O(η)+o_η(1) on the left. Indeed write
p=mq−1, m even, m≤2x^η. Use the
[prime-pair upper sieve](WeightedWindow.md#removing-the-top-end)
there with the same z=x^0.49 and upper limit 2x^η in the sum over
m. Its main term counts at most (2η/0.49²+o(1)) x/log x pairs.
The total error is x^(0.98+η+o(1)) and each pair costs at most
log x/x. Let η decrease after taking the upper limit. This proves
(2) uniformly even for F chosen using the exceptional moduli.


## Charging missing primes at both ends

Fix 2≤b≤2.134 and t₀=8/5. Let D be the set of primes in [T,T^b]
that are absent or have exponent other than one. Put u_q=log q/log T,
and x=T^t with t₀≤t≤b. We claim uniformly in this interval that

    R(t) ≤ Σ_{p∈D, p≤x} log p/x
          + 4 Σ_{q∈D, q≤x} u_q/(t q) + o(1),                       (3)

    R(t) = 1/2 − c(1/t−1/2)    for t≤2,
           1 − 1/t             for t≥2.

Start from Σ_{p≤x prime} log(p+1)=x+o(x). Copies beyond the
first of each prime factor cost o(x) in total. For q^j≤√x, j≥2,
use Brun–Titchmarsh and convergence of Σ log q/φ(q^j), and above
√x count multiples using (x+1)/q^j and the vanishing series tail.
By (2) and Mertens the first copies of factors q<T cost at most
(1−R(t)+o(1))x, using coefficient one below √x and c above.

For q≥T dividing p+1 one has p≥T for large T since q is odd and
p+1 even. For p in D charge at most log(p+1), giving the first
term of (3) after replacing log(p+1) by log p at negligible cost.
For p simple and q in D use (2), enlarging c to 4 and replacing
q−1 by q. If both are simple, the unitary identity allows at most
one supplier p per q. Those q≤x^(1−η) therefore cost o_η(x).
The rest cost O(η)x+o_η(x) by the same prime-pair sieve as before.
Let η decrease to zero. This proves (3).

## A weight making the two charges add to one

Set w(t)=(1+4(t/b)^5)/5. For 1≤u≤b we have the exact identity

    w(u) + 4u ∫_u^b w(t) dt/t² = 1.                               (4)

Integrate (3) against w(t) dt/t. A missing prime p with u=u_p
costs in the first term at most

    ∫_u^b w(t) log p T^(−t) dt/t ≤ (w(u)+O(1/log T))/p.

Substitute v=(t−u)log T, use u/t≤1 and bounded derivative of w,
then integrate against exp(−v). Extending the lower endpoint to u
when u<t₀ only increases the integral. The second charge for that
same prime is at most (1−w(u))/p by (4). Since Σ_D 1/p=O(1),

    Σ_D 1/p ≥ I(b)−o(1),      I(b)=∫_(8/5)^b R(t) w(t) dt/t.       (5)

Mertens now gives A(T)−A(T^b)≤log b−I(b)+o(1). A possible endpoint
prime costs o(1). The contribution of all higher powers ≥T is
O(1/√T) by separating bases at √T. For an interval [h,k] on which
R(t)=A−B/t its integral in (5) equals

    [A log(k/h)+B(1/k−1/h)
     +((4A/5)(k^5−h^5)−B(k^4−h^4))/b^5]/5.

[Exact rational bounds](check_dual_window.py) give I(b)−log(b/2)
strictly larger than each stated gap in (1). The
[output](dual_window.log) records the margins. The calculations
check the numerical step and finite first-copy accounting only. In particular no effective starting
threshold or global upper bound on a follows. Abundance can still
be distributed over a longer interval or concentrated at fixed powers.
