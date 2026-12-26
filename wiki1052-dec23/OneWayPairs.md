# A one-way payment or twenty billion returning pairs

Let n be unitary perfect, a=ν₂(n)≥7 and e_p=ν_p(n). Call an odd
prime p simple when e_p=1. Put p in W if some odd r dividing p+1
has p not dividing r^e_r+1. This definition permits indirect returns.

**Dichotomy.** At least one of the following holds.

* Σ_{p∈W} 1/p > 1/1000.
* There are more than 20,000,000,000 distinct simple primes
  p>20,000,000,000 of the form p=2r−1 with r prime and
  p dividing r^e_r+1. More than ten billion of the corresponding
  split primes r have e_r>800,000. In particular n>10^(8·10^16).

This removes the power-of-two order hypothesis in the
[earlier argument](DyadicReciprocity.md) at the cost of a size
alternative. It gives no upper bound for n.

## Classifying and charging all returns

The equation ∏(q^e_q+1)=2n permits only one incoming copy of a
simple p. Outside W, either p is Mersenne or p+1=2^t r^h with a
unique odd prime r and p dividing r^e_r+1. For t≥2, p≡3 mod 4 and
quadratic reciprocity gives (r/p)=(p/r)(−1/r)=1 since p≡−1 mod r.
This contradicts r^e_r≡−1 mod p. Hence t=1. Also e_r≥h and equality
is impossible since r^h+1<p. Thus r has another supplier.

Use natural logarithms. Relative to the product ∏_{odd primes q}
(1+q^(−2))=12/π², every simple prime contributes log R(p) with
R(p)=p(p+1)/(p²+1), bounded above by 1/p. Every exponent at least
three loses at least

    L(r)=1/(r²+1)−1/r³

by the elementary log bounds. Missing primes can be ignored in
an upper bound. Group the returning simple p=2r^h−1 by r. The
reciprocal sum for h≥k is at most

    T(r,k) = [r^k/(2r^k−1)] / [r^(k−1)(r−1)]

by a geometric series.

* For r=3,7,31 the base itself cannot be simple if the group
  is nonempty. The whole group fits within log R(r). For 7 and
  31 use T(r,1). For 3, the primes 5 and 17 require respectively
  ν₂(e_3)=1 and 3 by their orders 4 and 16. Use log R(5)+T(3,3).
* For every other r≥5, any terms h≥2 force e_r≥3. Their entire
  contribution is covered by L(r), since
  r²T(r,2)≤(25/49)(5/4)<25/26−1/5≤r²L(r).
* The h=1 term requires p dividing 2^e_r+1 since 2r≡1 mod p.
  Thus 2 has even order modulo p. Sum 1/p over all such candidate
  pairs, allowing incompatible choices. Save 0.0032 from the
  included candidate p=37. If absent from the returning group,
  omit its full 1/37. If present, log R(37)≤R(37)−1<1/37−0.0007.
  Here e_19≥3 since 37 divides neither 19+1 nor 19²+1, and h=2 gives
  721=7·103. Hence L(19)−T(19,3)>0.0025 is still available.

The Mersenne primes of index below 20 are 3,7,31,127,8191,131071
and 524287 (11 gives 23·89). Higher indices cost at most 2^(−18)
in total. Put C=(12/3.14159²) times the seven R factors.

## Finite sum and uniform bound past the cutoff

Set B=20,000,000,000. The [segmented sieve](check_large_pairs.cpp)
finds 24,356,949 candidate pairs below B after excluding r=3,7,31.
The reciprocal sum rounded upwards term by term to multiples of
10^(−15) is P=0.128998627246927. Indeed r>3 requires r≡1 mod 3,
so r=6k+1 and p=12k+1. Strike proper multiples of every prime
5≤q≤√B in either progression. Reject when 2 raised to the odd
part of p−1 is 1 modulo p. The [second sieve](crosscheck_pairs.cpp)
instead marks ordinary odd integers in two intervals.

For any interval of length u above B the number of candidate
pairs is at most Du+E, with D=0.007045 and E=10,451,000.
Here are details of the explicit Selberg bound. Use squarefree
d≤20000 coprime to 6, including 1. Put

    w(d)=2^ω(d), f(d)=w(d)/d, g(d)=∏_{q|d} 2/(q−2),
    G=Σ g(d), λ_d=μ(d) Σ_{d|k} g(k)/(G f(d)),

with all sums restricted to this set. For k in the progression
parameter interval, square the sum of λ_d over d dividing
(6k+1)(12k+1). This majorises the indicator since λ_1=1.
For m=lcm(d,e), the Chinese remainder theorem gives w(m) classes,
each counted with error at most one. The main coefficient of u/12 is

    Σ λ_d λ_e f(lcm(d,e))
      = Σ_j (Σ_{j|d} λ_d f(d))²/g(j) = 1/G.

Indeed 1/f(gcd(d,e))=Σ_{j|gcd(d,e)}1/g(j), and Möbius inversion
gives the inner sum μ(j)g(j)/G. The error is at most
(Σ |λ_d| w(d))²=(Σ_d d Σ_{d|k} g(k)/G)².
The [rational check](check_pair_bound.py) rounds each g down for
the denominator and up for the numerator, verifying both constants.

If there are at most B actual returning pairs above B, partial
summation bounds their reciprocal contribution by

    ∫₀^∞ min(B, Du+E)/(B+u)² du ≤ D log(1+1/D)+E/B
                                  < 4.97 D+E/B.

## Closing the comparison

Suppose Σ_W 1/p≤0.001. The odd rows have binary valuations
summing to a+1, so if a<20 there are at most 20 such pairs,
contributing at most 20/B above B. Otherwise suppose at most B
pairs occur above B and use the sieve bound. In either case

    2/(1+2^(−a)) ≤ C exp(P+2^(−18)−0.0032+0.001+tail).

The [exact comparisons](pair_bound.log) contradict this at a=7
and a=20 respectively, hence throughout both ranges by monotonicity.
They use exp(x)≤1+x+x²/(2(1−x/3)) for 0≤x<3.

Finally every such p with e_r≤800000 divides the product of
2^j+1 for 1≤j≤800000. Its binary log is below Σ(j+1)<34·10^10.
Each p exceeds 2^34. Thus fewer than ten billion can have those
exponents. The other r exceed 10^10 and are distinct, giving
the asserted size bound.

## How much can these simple primes supply back?

For any fixed r let H be the sum of h over returning simple primes
outside W with p=2r^h−1. For e=e_r, raising 2r^h≡1 modulo p to
the eth power gives p dividing 2^e−(−1)^h. Multiplying distinct p
within each parity gives r raised to the sum of its h values at
most 2^e. Indeed a nonempty class has ∏r^h < ∏p ≤ 2^e+1,
so integrality gives ∏r^h ≤ 2^e even for odd h. Thus
H log r≤2e log 2. At r=3, quadratic reciprocity gives (3/p)=−1
as p≡1 mod 4 and p≡−1 mod 3. Consequently ν₂(e)=ν₂(p−1)−1
=ν₂(3^h−1), equal to 1 for odd h and at least 3 for even h.
Only one parity occurs and H log 3≤e log 2.

In particular, at every r at least the fraction 1−log 4/log 5
of the required copies comes from outside these returning simple
primes. At r>10^10 the fraction exceeds 93.9%. Those other
suppliers could themselves be repeated primes.

There is also a matching outgoing estimate. In a nonempty group
write P for the product of its m simple primes. Then r^e+1=2PC
with C odd. Indeed if r≡3 mod 4, reciprocity gives (r/p)=−1,
so e is even since −1 is a square modulo p. Otherwise r≡1 mod 4
already gives the claimed binary valuation. None of the m primes
can divide C because their incoming valuations are one. Multiplying
the abundance factors for the group and r gives

    1 < 2^(m+1) C / r^(e−H) < 2.

As the h are distinct, m(m+1)/2≤H≤e. At each of the ten billion
large bases above, this gives

    log C > (e−H) log r − (√(2e)+1) log 2 > 0.939 e log r,

using H/e≤log 4/log(10^10) and e>800000. Thus each group must
send over 93.9% of its base row's log height to other odd primes.
The estimates sum by valuation accounting, even when recipients
overlap. They do not prevent different groups supplying each other.

## Replay

    g++ -O3 -std=c++17 check_large_pairs.cpp -o /tmp/check_large_pairs
    /tmp/check_large_pairs > large_pairs.log
    g++ -O3 -std=c++17 crosscheck_pairs.cpp -o /tmp/crosscheck_pairs
    /tmp/crosscheck_pairs | diff - large_pairs.log
    python3 check_pair_bound.py
