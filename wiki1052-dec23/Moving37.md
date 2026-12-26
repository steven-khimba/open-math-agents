# A fixed reciprocal cost for paid primes when 4 divides the binary exponent

Let n be unitary perfect, a=ν₂(n) positive and divisible by four.
Use the [maximal odd chains](Gaps32.md) from the chain decomposition of
[lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
A head x is paid when (x+1)/2 is composite. Let S be the set of all
distinct odd primes dividing x+1 at paid heads.

**Unconditionally,**

    Σ_{p∈S} 1/p > 1/64.

In particular, at bounded cardinality s there is a paid prime below
64s, even if the allowed primes vary with n. By [Unconditional36](Unconditional36.md)
there are therefore at least two distinct paid primes for all sufficiently
large solutions with 4 dividing a. The reciprocal bound itself uses
only elementary estimates. It leaves open a mixture of fixed and
moving primes.

All logarithms in this note are natural. Suppose the sum is at most
1/64, so every p in S is at least 64. Write Y=2^a+1. Telescoping
each chain x,…,y with y=1+2^h(x−1) gives

    Y ∏_heads (x+1)_odd = ∏_ends y,
    A_x = 2^h(x+1)/y < (x+1)/(x−1),       log A_x < 2/(x−1).

The product of all A_x and the binary factor 1+2^(−a) is two.
The binary factor costs at most log(17/16)<0.061.

Every odd end base r outside S must divide Y. Indeed the only other
possible supply is a single head 2r−1. If this were the sole supply
then r itself would be a full block, contradicting maximality of
the chain headed by 2r−1. Conversely a head 2r−1 for r odd prime
requires an end with that base by the product identity. For r dividing
Y the order of 2 modulo r is divisible by 8. Therefore r≡1 modulo 8,
so 2 is a quadratic residue and its order divides (r−1)/2. Hence
r≡1 modulo 16.

## Heads with controlled odd part

Sum first over all heads x+1=2^t d, t≥1, d>1 odd supported on S.
This includes any free head whose odd prime belongs to S. Summing
over all such integers, including those absent, costs at most

    (128/63) (∏_{p∈S} (1−1/p)^(−1) − 1)
      ≤ (128/63) (exp(1/63)−1) < 0.034.

Indeed 2/(x−1) ≤ (128/63) 2^(−t)/d, and the log of the Euler
product is at most Σ 1/(p−1)≤1/63.

If x+1=2^t then t is prime. An even t>2 is excluded by factoring
2^t−1 into coprime odd factors. If t has a proper odd prime divisor
l, put b=2^(t/l). For b−1 and (b^l−1)/(b−1) to be powers of the
same odd prime that prime must divide l, and lifting gives order one
in the quotient, which exceeds l. A head 3 can only end at 3 or 5
before encountering 9, which repeats the base 3. A head 7 can only
end at 7,13 or 25 before encountering 49. All these end bases are
excluded by the preceding support and congruence restrictions. Thus
t≥5, and these heads cost at most

    1/15 + 1/63 + (1024/1023) Σ_{t odd, t≥11} 2^(1−t) < 0.084.

## Free heads with r outside S

It remains to consider x=2r−1, r prime and r≡1 modulo 16.
If x is a proper power, it is at least 97. Indeed the only
possibility below 97 with r≥17 and r≡1 modulo 16 is r=17,
and 33 is not a prime power. Bound the total cost by summing
over odd bases b≥3 and exponents d with b^d≥97, d≥2. With
d_b=5,3,3,3 for b=3,5,7,9 and d_b=2 thereafter, the cost is at most

    (97/96) Σ_b 2/(b^(d_b−1)(b−1)) < 0.17.

The first four terms inside the sum total less than 0.043. For
b≥11 use 2/(b−1)², whose sum over odd b is at most 0.02+0.1
by integration.

When x is prime, reduction modulo three forces r≡1 modulo three,
so r=48k+1. Each pair costs at most 1/(48k). Put B=10^14.
For r≤B set M=385 and keep only residues i=1,…,M with
gcd((48i+1)(96i+1),M)=1. Both primes exceed all prime factors
of M. There are 135 allowed residues and the bound is

    Σ_allowed 1/(48i) + 135/(48M) (1+log(B/(48M))) < 0.220.

Here the first sum is below 0.048583 and later residue blocks
are bounded by the harmonic sum.

## An explicit tail for the prime pairs

We give details of the [Selberg calculation](OneWayPairs.md#finite-sum-and-uniform-bound-past-the-cutoff)
for this progression with varying cutoff. Let N(X) count such pairs
with B<r≤X. Put z=X^0.32. For squarefree d≤z coprime to six define

    w(d)=2^ω(d),    f(d)=w(d)/d,    g(d)=∏_{p|d} 2/(p−2),
    G=Σ_d g(d),     λ_d=μ(d) Σ_{d|k} g(k)/(G f(d)),

where k has the same restrictions as d. In particular λ_1=1.
Also |λ_d|≤1 since each k=dm in its sum contributes g(d)g(m)
and all indices em for e dividing d occur in G, disjointly over m,
with total g-weight g(m)g(d)/f(d).

For X beyond B the primes under consideration need not all exceed z.
For fixed X first omit the pairs with r≤z, at most z of them.
For the others, square the sum of λ_d over d dividing
(48k+1)(96k+1). This majorises the pair indicator. For the least
common multiple m of two indices the congruence has w(m) roots
modulo m, since each prime above three gives two distinct roots.
On the whole interval the count in those classes is at most its
main term plus w(m), and at least its main term minus w(m).
The main coefficient for this square is

    Σ_{d,e} λ_d λ_e f(lcm(d,e))
      = Σ_j (Σ_{j|d} λ_d f(d))²/g(j) = 1/G.

Indeed 1/f(gcd(d,e))=Σ_{j|gcd(d,e)} 1/g(j), and the inner sum
is μ(j)g(j)/G by Möbius inversion. The absolute error is at most
(Σ_{d≤z} τ(d))² ≤ z²(1+log z)².

To bound G below, group integers n≤z coprime to six by radical.
The local sum Σ_{i≥1}(i+1)/p^i is at most 2/(p−2). Hence

    G ≥ Σ_{n≤z,(n,6)=1} τ(n)/n ≥ (log z)²/18.

For the last inequality write A(t)=Σ_{m≤t,(m,6)=1} 1/m.
The jth eligible m is ≤3j. If there are J such integers through
t≥1, then t≤3J+2 and A(t)≥1+log((J+1)/2)/3≥log(t)/3.
Summing A(z/m)/m over eligible m gives at least
(1/3)∫₁^z A(t) dt/t, as claimed.

We obtain

    N(X) ≤ z + 18X/(48(log z)²) + z²(1+log z)².

The exceptional z term also ensures validity for arbitrarily large
X with the fixed lower cutoff B. Partial summation bounds the
remaining cost by (B/(B−1)) ∫_B^∞ N(X) dX/X² < 0.119.
The following arithmetic checks reproduce both pair estimates.

```python
from math import gcd, log
M, B = 385, 10**14
good = [i for i in range(1, M+1) if gcd((48*i+1)*(96*i+1), M) == 1]
assert len(good) == 135
front = sum(1/(48*i) for i in good)
assert front < .048583
assert front + 135/(48*M)*(1+log(B/(48*M))) < .220
c = .32
d = 1-2*c
L = log(B)
A = 1+c*L
tail = B**(c-1)/(1-c) + 18/(48*c*c*L)
tail += B**(-d)*(A*A/d + 2*c*A/d**2 + 2*c*c/d**3)
assert tail*B/(B-1) < .119
```

Combining the bounds gives log 2 below
0.061+0.034+0.084+0.17+0.220+0.119=0.688, a contradiction.
