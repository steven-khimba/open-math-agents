# A uniform small-factor bound through arbitrary simple runs

Let d tend to infinity through primes, fix 0<η<1, and take

    d^(1+η) ≤ X ≤ d^(2+η/2).

Start with **all** primes p₀≤X congruent to 1 modulo d.
From each follow any sequence of primes satisfying

    p_{i+1} | p_i+1,          p_i ≥ d^(1+η).

Keep every row above this lower threshold, including the starting
row. Count a row separately for every start that reaches it.
There is at most one possible next prime above threshold, since
two such primes have product greater than X+1. There is no
restriction on the other factors or on the length of a run.
Write R for this multiset of rows and use natural logs.

**Unconditional estimate.** Uniformly in X in this range,

    lim_{δ↓0} limsup_{d→∞} (d/X)
        Σ_{p∈R} Σ_{q prime, q≤d^δ} ν_q(p+1) log q = 0.              (1)

Thus even arbitrarily many shared small recipients cannot take
a positive share of the natural log budget X/d. This counts all
copies, including powers of two. It does not impose a cap on
the number of times a prime is supplied.

For a unitary perfect n, let r have a large odd prime exponent
d and log r=d^o(1). Start at simple odd primes p dividing r^d+1
and follow any run of simple odd rows. For any fixed C, starting
primes p≤Cd² log r, while the path stays above d^(1+η), pay
o(d log r) altogether to all primes ≤d^o(1). Indeed the order
of r modulo p is 2d or 2. In the latter case the total cost
along the paths is at most log(r+1), by telescoping as below.
The others satisfy (1). The same proof works with any subset
of starts and early stopping. It leaves large starting primes
and continuation after crossing below the threshold open.

## A fixed list of multipliers

For a path of l edges read from x=p_l upward, the k=l+1
entries are

    F₀(x)=x,       F_i(x)=m_i F_{i−1}(x)−1,      m_i≥2.

We may sum over all integer multipliers, including odd ones.
Write F_i=A_i x−C_i and A=A_l=∏m_i. We have 0≤C_i<A_i
and C_i/A_i strictly increasing. In particular

    A≤2X/d^(1+η)<d,       x≤2X/A.

The root congruence F_l(x)≡1 modulo d determines x uniquely
modulo d. Optionally require Q|x+1, with Q a prime power
coprime to d and Q≤d^(η/4), or take Q=1. The progression
then has modulus dQ. Put L=log d,

    U=2X/(AdQ) ≥ d^(3η/4),     Z=d^(η/(1000k)).

For a prime p let ν(p) count the residue classes annihilating
the product of the k forms modulo p. Define

    S=∏_{p≤Z, p∤Q} (1−ν(p)/p)/(1−1/p)^k.

Uniformly for fixed k and all sufficiently large d, the number
of possibilities for x with all entries prime above threshold
is at most

    2U (C₀ k/(η L))^k S + O(d^(η/8)),                              (2)

with C₀ absolute. If any included ν(p)=p the count is zero.

Here are details of the upper sieve. Omit primes with ν=0.
For squarefree b supported on the remaining primes put
g(p)=ν(p)/p and h(p)=g(p)/(1−g(p)), extending multiplicatively.
Take D=d^(η/100). Sieve by the square of a divisor sum with
coefficients λ_b supported on b≤D and λ₁=1. The main quadratic
form after division by U is

    Σ_{b,c} λ_b λ_c g(lcm(b,c))
      = Σ_j h(j)^(−1) (Σ_{j|b} λ_b g(b))².

Choose the inner sums μ(j)h(j)/G with G=Σ_{j≤D}h(j), using
the Möbius function μ. Inversion gives λ₁=1 and |λ_b|≤1/g(b)≤b.
The main form is 1/G. The total progression rounding error is
O(D⁶), using at most bc classes per pair b,c. Without the
cutoff, the h-weighted mean of log j equals

    Σ_{p≤Z, p∤Q} g(p) log p ≤ (1+o(1)) k log Z.

Here g=0 on omitted primes. Markov's inequality retains at least
half the unrestricted product in G. The finite Euler product
and Mertens' estimate now give (2): omitting the prime of Q
costs at most a factor 2^k in the baseline product. All primes
in the desired paths exceed Z.

## Averaging the sieve factor

For fixed l and any fixed polytope Ω in [0,1]^l, uniformly
in the one prime omitted for Q, we have

    L^(−l) Σ_{(log m_i/L)∈Ω} S/A ≤ vol(Ω)+o(1).                    (3)

For l=0 use the empty tuple with mass one. For a fixed finite
list of primes harmonic weights give uniform independent
residues of all m_i, by summing over boxes and approximating
the polytope. At each prime the mean local factor is exactly
one. Indeed for uniform x and multipliers, conditional on
all previous forms nonzero, the next form is uniform because
its multiplier multiplies a nonzero residue. The survival
probability is therefore (1−1/p)^k. Omitting any one local
factor does not change this mean.

To justify the tail let Δ be the product of the multipliers and
the pairwise determinants of the forms. Its log absolute value
is O_k(L), and it never vanishes. For p>2k the local factor
is at most

    exp(O_k(1/p²)+O_k(1_{p|Δ}/p)).

Under the independent harmonic probability measures on
2≤m_i≤d, the product of these upper bounds over p>Y tends
to one in every fixed mean power as first d then Y tend to
infinity. We detail this because a factor growing with log log d
would spoil the small-factor conclusion.

Up to signs, Δ is a product of a bounded number of multipliers
and expressions 1+m_i+m_i m_{i−1}+⋯ obtained from consecutive
segments by expanding the recurrence for F. This follows by
subtracting a multiple of the earlier form from the later one.
For any one such nonconstant expression J and squarefree b,
conditional on all but its outer multiplier, b|J selects at most
one class modulo b (or none, since the constant is one).
For an individual multiplier the same bound holds. Thus

    Prob(b|J) ≪ 1/b + 1/L.

For Y<p≤L² expand ∏(1+C 1_{p|J}/p), with any fixed C>0.
The expectation of the nonconstant terms is at most

    O(∏_{p>Y}(1+C/p²)−1) + O_C((log L)^C/L).

Primes above L² contribute O_k(1/L) to the reciprocal sum
on Δ. Hölder's inequality over the fixed list of expressions
proves the asserted mean-power estimate. The full products have
bounded second moments by the same argument with fixed Y>2k.
Cauchy–Schwarz against the tail excess now proves (3), uniformly
in the omitted prime since the finite initial list has only
finitely many omissions.

## Short prefixes and unrestricted lengths

At each fixed depth l sum (2) over multipliers and prime
powers Q=q^v≤d^(η/4) for q≤d^δ, with weight log q and
0<δ<η/8. The main terms are at most

    O_{l,η}( X/(dL) Σ_{q≤d^δ} (log q)/(q−1) )
       ≪_{l,η} (δ+1/L) X/d

by (3) and Mertens' estimate. There are O_l(X L^l/d^(1+η))
lists by the product bound, using Σ1/A≤O_l(L^l).
Thus all rounding errors together are o(X/d).
For larger powers use, for each q, just its least power
exceeding d^(η/4) and allow log(X+1) total cost if it
divides x+1. The unsieved progression bound per list is
2X/(A d^(1+η/4))+1. Summing over q and lists again gives
o(X/d), uniformly for the indicated δ.

It remains to show that for every ε>0 some fixed depth K
leaves at most ε X/(dL) starts with paths longer than K,
for large d. A root has a unique path, and along any suffix
the product of all successor parts paid to primes below
threshold is at most twice the first prime of the suffix.
Indeed on a path of length l the product of those parts
is at most

    (p_l+1) ∏_{i<l} (p_i+1)/p_{i+1}
       = p₀ ∏_{i≤l}(1+1/p_i) ≤ 2p₀

for large d since p_i−1 at least doubles backwards. Thus the
cost of all the long paths will be O(ε X/d).

Partition the interval of possible (log p_i)/L into finitely
many consecutive bands of width at most ρ, going downwards
from 2+η/2 to 1+η. Take ρ>0 small enough that
2e C₀ρ/η<1/2, where e denotes Euler's number. Impose fixed
caps on the number of vertices in each band successively.
After all earlier caps have been imposed, the number j of
vertices in earlier bands is bounded by a fixed J. A violation
of a cap h in this band gives a prefix with j earlier vertices
and h+1 vertices in the band. In reverse order its first h
multipliers have product ≤2d^ρ by the same telescoping bound.
The log coordinates therefore belong for large d to a fixed
polytope of volume at most (2ρ)^h/h!, with all remaining j
coordinates unrestricted in [0,1].

Take Q=1 in (2) and use (3). For each j the limiting upper
bound for the number of such starts divided by X/(dL) is

    4 (C₀(h+j+1)/η)^(h+j+1) (2ρ)^h/h!.

For fixed J its sum over j≤J tends to zero as h tends to
infinity by h!≥(h/e)^h. The caps can thus be chosen one
band at a time to make the combined exceptional fraction
less than ε. This proves the depth assertion, and then (1)
by taking δ small after fixing K and ε.

The estimate is on the scale X/d, so it need not be small
compared with the weight of an arbitrarily sparse set of starts.
It contains no geometric or abc input.

**Finite controls.** Exhaustive residue enumeration for
p=2,3,5,7,11 and l from zero through four gave exactly
(p−1)^(l+1) surviving assignments in all 25 tests. For every
prime d from 5 through 149, all 290 prime starts in (d,d²]
congruent to one modulo d gave 157 path edges above d.
Exact factorisation checked uniqueness of the next row and
the product bound 2p₀ on every path. These checks do not
establish the limiting sieve estimates.
