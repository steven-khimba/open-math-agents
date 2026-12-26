# A second paid prime must contribute when four divides a

With T the set of distinct odd primes dividing x+1 at paid heads
of a unitary perfect n, write a=ν₂(n). Use the
[chain notation](Support37.md) from [lania980 and OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
For 4|a we obtain the following computer-assisted bound, without
abc or geometric hypotheses. For every odd prime q,

    Σ_{r∈T, r≠q} 1/r ≥ 1/200000.                                 (1)

Consequently at bounded cardinality M at least two paid primes
are bounded by 200000 M. By [Orders37](Orders37.md) a third is
required for all sufficiently large n in this class. All logs
below are natural.

Suppose the sum is smaller. By [Reciprocal37](Reciprocal37.md)
q belongs to T and 1/q≥1/13−1/200000, so q is 3,5,7,11 or 13.
Every other paid prime exceeds 200000. Every end base outside T
divides 2^a+1 and has order of 2 divisible by eight, so is 1 mod
16. Recall that log abundance of a chain with head x and end
y=1+2^h(x−1) is log(2^h(x+1)/y)<2/(x−1).

## Heads with x+1=2^t q^k

For x<8192 enumerate all these heads with t≥1, k≥0. The ranges
t≤13, k≤7 suffice since 2·3^8>8192. Follow the recurrence until
the first term that is not a prime power or repeats a prime base.
The [exhaustive check](check38.py) stops on every head and all
terms examined are below 2^64. The largest candidate base before
stopping is 131041. Thus a possible end base must equal q or
pass the order test above. Choose at most one segment per head,
requiring disjoint prime bases. If q itself is an end of exponent
e on a chosen segment then the total k paid by all chosen heads
cannot exceed e. Omitting further constraints only increases
the upper bound. [Exact rational maxima](check38.log) give a
product at most 2048/1205, of log below 0.531.

For k≤7 and x≥8192 the first t contributes at most 2/8191
and the rest decrease by at least a factor two each time. For
k≥8 use 2/(x−1)≤1.001·2^(1−t)/3^k. The combined log cost is
at most 32/8191+1.001·3/3^8<0.0044.

## Other heads

Heads with x+1=2^t v where v odd is supported on T and has a
prime divisor other than q cost in total less than

    2.001·(3/2)·(exp(2/200000)−1) < 0.00004.

Indeed sum 2/(2^t v−2) over t≥1, sum the geometric series for
powers of q and use the Euler product for the remaining factors.

The only outstanding heads have form 2r−1 with r prime outside
T and hence r≡1 mod 16. For a proper power x=b^d, b prime,
d is a power of two and x≡1 mod 32 as in Reciprocal37.
For squares b=16j±1 the first three j give no possibilities.
The only primes there are 17,31,47 and their (b²+1)/2 are
145,481,1105, all composite. The cost is at most
(4/224) Σ_{j≥4} j^(−2)<0.0051. For d≥4 the bases 3 and 5
require d≥8 by reduction modulo 32. The same geometric estimate
as in Reciprocal37 gives at most

    (625/624)(3^(−7)+(5/2)(5^(−8)+7^(−4)+7^(−3)/3)) < 0.004.

The remaining prime pairs cost below 0.142 by the calculation
below. When a≥12 the binary singleton adds at most 1/4096,
making the entire log abundance below 0.687<log 2. For a=4,8
the only seed is respectively 17,257, giving 33,513 as candidate
free heads, neither a prime power. Drop the entire free estimate
for r outside T and add at most 1/16 for the singleton. This
also gives a contradiction.

## The prime-pair constant

For primes r and 2r−1 with r≡1 mod 16, necessarily r=48i+1
by reduction modulo three. Sum 1/(48i). The [sieve](pairs38.py)
through B=10^9 strikes proper multiples of every integer coprime
to six from 5 through √(2B) on both progressions. This suffices
since neither progression has factors two or three. The [rounded
upper sum](pairs38.log) is below 0.029.

For N(X) counting B<r≤X, apply the Selberg weights in
[Moving37](Moving37.md#an-explicit-tail-for-the-prime-pairs).
For B≤X≤exp(40) use z=20000, so every pair survives. The sharper
error computation of [OneWayPairs](OneWayPairs.md#finite-sum-and-uniform-bound-past-the-cutoff)
gives

    N(X) ≤ X/(48G) + (Σ_{d≤z} d Σ_{d|k} g(k)/G)²
         ≤ 0.001762 X + 10451000.

Indeed the absolute remainder is at most (Σ |λ_d| w(d))²,
giving this expression by substitution. The script rounds g
down for the denominator and up for the numerator.

For X≥exp(40) take z=X^0.38. The error in Moving37 can now be
bounded by (0.18 z (1+log z))². Indeed summing τ over integers
coprime to six by the hyperbola method gives at most

    (2z/3)(1+(log z)/6) + 2√z

since at most t/3+1 integers through t are coprime to six and
the jth is at least 3j−2, giving reciprocal sum ≤1+(log t)/3
by integration. This suffices for log z≥15.2. Hence

    N(X) ≤ z + 18X/(48(log z)²) + (0.18 z (1+log z))².

Integrating N(X)/X² from exp(40) to infinity costs less than
0.06784 by elementary integration as in the script. Thus the
whole sum is bounded above by

    0.029 + B/(B−1) [0.001762(40−log B)+10451000/B+0.06784]
      < 0.142,

by partial summation, as used above.
