# Repeated powers on long chains with arbitrary step sizes

Take disjoint chains of odd prime powers on distinct prime bases. Read
each chain upwards, with every step sending x to 2^t x−1 for an
arbitrary positive integer t. A chain may have one entry. Use binary
logs and call log x the height of x. Let k be the number of chains,
m the number of vertices and A the sum of step costs t.

**Uniform result.** Set J=log(4+A). In all chains combined, after
setting aside at most **four vertices per chain**, the remaining
proper powers have total height

    ≤ 2A + O(J⁵/log(2+J)).                                          (1)

The four allowed omissions are the bottom, one odd proper power
and one square of each parity of cumulative step cost. The bottom
is a separate allowance only when it is a nonsquare proper power.
The number of proper powers including all omissions is

    ≤ 4k + 2k log(1+A/k) + O(J/log(2+J)).                           (2)

There is no bound on the exponents here. If we count only the
proper powers with exponent ≤E, E≥3, replace J throughout by
log(4+min(A,E)). No cut is needed at vertices with higher exponent.
For this version there is also a completely elementary replacement
of the error in (1) by O(E (log(2E))²) using a different choice
of the omitted odd proper power.

For a unitary perfect n, use any collection of disjoint pure chains
and A≤ν₂(n)+1. Thus m comparable to ν₂(n) and k=o(m) force
all but o(m) of the vertices to be primes. More generally, if
the collection has total height much greater than ν₂(n), in the
sense of a ratio tending to infinity, almost all that height lies
on primes or on at most four vertices per chain. If only z entries
have exponent above E, add z to the count of possible interruptions
of prime runs in (2) with the smaller J. In particular with r the
resulting bound on proper powers, there is a contiguous prime block
of length at least (m−r)/(k+r) when m>r.

The new gap estimate below strengthens the comparable-height
argument in [FixedPaths §6](FixedPaths.md#6-consecutive-prime-rows)
to arbitrarily separate heights. It uses just classical real
linear forms in logarithms, without abc, ERH or Artin density.

## 1. Square spacing

If x<y occur in order on one chain and the intervening cost is S,
then by composing the steps

    y=2^S x−B,                0<B<2^S.                              (3)

Suppose both are squares and S is even. The preceding square
below 2^S x is smaller by 2·2^(S/2)√x−1. Since 2^(S/2)√x is an
integer and B<2^S, this gives 2^(S/2)≥2√x, and S≥log x+2.
Also y>2^S(x−1)>x².

Separate the squares by the parity of cumulative cost, counting
the bottom at zero. Within each class remove the last square.
Every other square charges its height to the interval up to the
next square in that class. These intervals are disjoint within
each class, so the total charge is at most 2A. If the total cost
of a chain is a₀ and there are l nonfinal squares in one class,
their heights at least double, starting above 1. Thus 2^l−1≤a₀.
Sum over chains and apply concavity to get 2k log(1+A/k)
nonfinal squares. This proof works equally well with any selected
subset of squares.

## 2. Two odd proper powers force a very large gap

By [the lifting argument](FixedPowerArms.md#2-small-bases-on-a-pure-path)
a nonbottom odd proper power is (2^h−1)^e for a Mersenne prime
base and odd e≥3. Indeed if an odd prime divides the base plus
one it must be the only odd prime of the successor. Lifting then
bounds the quotient of successor by base plus one by e, which
is too small. Here h itself is prime.

Take any two such powers in order,

    x=(2^u−1)^f,      y=(2^v−1)^e,        x<y,

and let L=log(4+log y). The indices u and v are distinct. We claim

    min(u,v) ≤ 10 log(4+max(e,f)),                               (4)
    log x ≪ L⁴,                  log x ≪ (log(4+max(e,f)))⁴.       (5)

First put F=max(e,f). Suppose both indices exceed 10 log(4+F).
Then (1−2^(−u))^f and (1−2^(−v))^e lie in (0.99,1). Since
1−1/x<y/(2^S x)<1, the leading exponents agree, ve=S+uf.
Consequently

    0 < (1−2^(−u))^f − (1−2^(−v))^e < 2^(−uf).

Put z=f 2^(−u), w=e 2^(−v). The elementary bound

    l d − (l d)²/2 ≤ 1−(1−d)^l ≤ l d       (0≤d≤1)

shows first that z/2<w<2z. Indeed the difference tolerance
2^(−uf) is below z/100. This implies 2^|u−v|≤2F. On the other
hand z and w differ by at least 2^(−max(u,v)), since e and f
are odd. This is at least 2^(−u)/(2F), exceeding
(z²+w²)/2+2^(−uf) by our lower bound on u. This proves (4)
without any hypothesis comparing log x and log y.

For (5) take k₀=min(u,v), k₁=max(u,v). We first have k₀≪L
by (4). The ratio in (3) and the near-power-of-two formula
at the larger index give

    |(2^k₀−1)^g 2^(−j)−1| ≪ 1/x + F 2^(−k₁)                       (6)

for g the exponent at k₀ and some integer j=O(log y) in
absolute value. More explicitly if k₁=v use j=ve−S, and if
k₁=u use j=uf+S. The first case follows by dividing the
normalised upper power by y/(2^S x)>1−1/x. In the second
case multiply the normalised lower power by that same ratio.

Use [Matveev's estimate in Bugeaud, Theorem 2.2](https://ocu-omu.repo.nii.ac.jp/record/2010686/files/00306126-55-2-315.pdf#page=6)
as in FixedPaths. For the two rational bases in (6) the log
absolute value is at least −O(k₀ L). The expression is nonzero
by oddness. Hence either log x≪L² or k₁≪L². In the latter
case apply the same bound to the three rational bases in

    0 < |(2^v−1)^e (2^u−1)^(−f) 2^(−S) − 1| < 1/x.

This gives log x≪uvL≪L⁴, as claimed.

To replace L by O(log(4+F)), it suffices to show log y is at
most polynomial in F. This follows at once if v=k₀. Otherwise
log x=O(F log(4+F)). If F 2^(−v)≥1/2 we are done. If it is
smaller, the integer j=ve−S satisfies 2^j<2x and 2^j>x−1
by (3). Since x is odd and greater than one, 2^j≥x+1.
Moreover 2^j−x≤2^j F 2^(−v) by y<2^S x. Thus
v≤log(2xF), and log y=O(F² log(4+F)). This proves (5).

## 3. Summing without a factor for the number of paths

For each chain keep the list of nonbottom nonsquare proper
powers, optionally restricted to exponent ≤E. Set aside the
last member of each nonempty list. Every earlier member x has
a later y in the list. Since log y≤log x+A by (3), the first
bound of (5) gives

    log x ≪ (log(4+log x+A))⁴ ≪ (log(4+A))⁴.

For the last implication, if log x>A then log x is bounded
absolutely by the first inequality. The other bound of (5)
gives the claimed replacement by the smaller J when applicable.

For each pair the smaller of u,v is O(J). In fact (4) gives
the E bound, and log y≤A+O((log(4+A))⁴) gives the A bound.
Every index is a distinct prime across the entire collection.
There are therefore O(J/log(2+J)) vertices with small index
by the elementary prime counting bound. In each list at most
one vertex has larger index. If it is nonfinal, charge it to
the final vertex, whose index must be small. These charges
are injective across chains. This proves the claimed total
count of nonfinal odd powers. Multiplying by the bound on
log x proves their contribution to (1).

For the elementary version using E only, set aside the unique
large-index member when present. By (4) the others have
index ≤10 log(4+E) and hence height O(E log(4+E)).
Counting even all integer indices gives the stated error.

These estimates bound interruptions by proper powers. They
allow chains consisting entirely of primes, and cannot alone
establish finiteness.

## Finite controls

For every odd square root from 3 through 99,999 I iterated the
reverse map x ↦ oddpart(x+1) until reaching 1. There were 9,983
occurrences of a smaller nontrivial square at even intervening
cost. All satisfied the square-spacing and height-doubling tests.
This test also allows composite roots.

For prime indices 2 through 100 and odd exponents 3 through 101
I compared all 750,000 increasing pairs of distinct indices,
allowing composite Mersenne bases. Nine pairs met the necessary
interval (3), all satisfying (4). These are tests of local
inequalities only. They do not verify the logarithmic forms
argument or assert that such pairs lie on actual chains.
