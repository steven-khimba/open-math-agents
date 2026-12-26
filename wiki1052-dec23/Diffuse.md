# A size penalty for many small contributions

**Elementary written result.** Let n be unitary perfect, a=ν₂(n) and
m the number of distinct odd prime factors. Use binary logs. Let S
be the primes dividing 2^a+1, B the other odd primes supplied by
at least one member of S, and R the remaining odd primes of n.
Write s,k,r for their cardinalities, so m=s+k+r. Put

    N=m²/(a+1),    L=max(0,log N),    D=τ(oddpart(a)).

Here τ counts divisors. Then with absolute implied constants,

    log n ≥ 3a + (max(2s,k)+r)L − O(m log(2D(1+L)))                  (1)
          ≥ 3a + (2/3)m L − O(m log(2D(1+L))).

The simpler nonseed bound is 3a+(k+r)L−O(m). There is no abc,
Vojta, height cap, restriction on splitting or bound on exponents.
The gain comes from using one congruence per seed with exactly one
assigned child. The baseline uses the size identity of
[SeedWeights](SeedWeights.md) with a different allocation of costs.

### Consequences

For every fixed η>0, m≥a^(1/2+η) gives a gain of at least
(4η/3−o(1))m log a over 3a, since log D=o(log a). In particular
if log n=3a+o(a), then m=o(a/log a). The latter follows by
contradiction on any subsequence with m≥c a/log a for fixed c>0.

Write X_p=p^ν_p(n), t_p=ν₂(X_p+1) for odd p. If the primes with
t_p≤C log a together supply at least εa, for fixed positive C,ε,
then k+r≥(ε/C−o(1))a/log a whenever log n=O(a). Indeed the
seeds contribute at most 2s=O(a/log a). The simpler bound yields

    log n ≥ (3+ε/C−o(1))a.                                        (2)

The conclusion is automatic outside a sufficiently large fixed
linear cap. Thus at log n=3a+o(a) almost all the binary contribution
comes from primes with t_p/log a arbitrarily large, in the sense
of discarding each fixed cutoff. Combined with the conditional
[StrictReturn](StrictReturn.md), the maximum is still o(a) in that
regime. An unbounded number of intermediate contributions is possible
under both tests.

For the seeds themselves (1) implies that for every fixed C>0
at log n=3a+o(a) the primes ≤a^C dividing 2^a+1 contribute o(a)
in **first copies**, since each costs at most C log a. No claim
about repeated copies is needed.

## Assign exactly one copy

Draw p→q when q divides X_p+1. For each q in B choose one supplier
in S. For each q in R choose any odd supplier. Such a supplier
exists by the identity ∏_{p|n}(X_p+1)=2n, taking X₂=2^a.
For each odd p write J_p for its assigned primes, and set

    h_p=(X_p+1)/2^t_p,      U_p=h_p/∏_{q in J_p} q,
    b_q=(q+1)/2^t_q,        C_p=U_p ∏_{q in J_p} b_q.

These are positive integers. For even exponent t_q=1 and for odd
exponent t_q=ν₂(q+1). Only one copy of each q receives a discount,
even if many suppliers pay it. Put c=Σ_S t_p and
A=∏_{p odd in n}(1+1/X_p). The exact accounting is

    n A 2^c = 2^(3a+2) ∏_{p odd in n} C_p ∏_{q in B∪R} q/(q+1).      (3)

Indeed ∏ h_p = n A / 2^(2a+1) and Σ_{q in B∪R} t_q=a+1−c.
We have A≤2, c≤2s, since no prime 7 mod 8 divides 2^a+1
(the order of 2 would be odd). Every q/(q+1)≥1/2. Hence

    log n ≥ 3a + Σ log C_p − O(m).

## A finite bound for any cutoff

For an integer H≥1 let w count nonseeds with t_q≤H. Write w=uH+v
with 0≤v<H. Then

    n / 8^a ≥ 2^(1−c) (u!)^H (u+1)^v / (a+2).                     (5)

Indeed at most H distinct primes have the same b_q at this cutoff,
so the sorted list dominates 1 repeated H times, then 2 repeated
H times, and so forth. In (3) the product of q/(q+1) is at least
1/(m+1) by comparison with the telescoping product over 1,…,m.
Use m≤a+1 and A≤2. To eliminate c use c≤2s and s!≤2^a+1.
This permits a numerical cutoff test with no asymptotic constants.

## Packing the individual discounts

Assume N>1, the other case following at once. For x≥1 the number
of q in B∪R with b_q<N/x is at most 2m/√x. In fact at most
m/√x have t_q>(a+1)√x/m by the binary budget. The remaining
pairs (t_q,b_q) are distinct and their number is at most
((a+1)√x/m)(N/x)=m/√x. Summing the deficits (L−log b_q)⁺
by taking x=2^j, j≥0, gives total O(m). This proves the simpler
bound and separately gives

    Σ_{p∈S} log C_p ≥ k L−O(m),   Σ_{p∉S, odd} log C_p ≥ r L−O(m).

## Why a seed costs twice

We show Σ_{p∈S} (2L−log C_p)⁺ ≪ m log(2D(1+L)).
For seeds with two or more assigned primes just use two of the
individual deficits above. For the other seeds fix 1≤x≤N and
count those satisfying C_p<K=N²/x². Put d=ord_p(2)/2. Then
d divides a with odd quotient, p≡1 mod 2d and p divides 2^d+1.
There are D possible d. At most O(Dm/x) seeds have d<m/x
by multiplying the primes for each d. For the rest d≥m/x.

If J_p is empty, X_p+1=2^j C_p with j=t_p equal to 1 or 2.
Since X_p≡1 mod 2d, we have 2^(j−1) C_p≡1 mod d. For fixed
d,j this gives at most K/d+1 possibilities, each determining X_p.
This is O(m/x) since N≤m and x≤N.

If J_p consists only of q, write U=U_p, b=b_q, t=t_q. Discard
b<N/x and t>(a+1)√x/m at total cost O(m/√x) seeds, since the
assigned primes are distinct. Then U≤N/x, Ub<K and

    2^(j−1) U (2^t b−1) ≡ 1 mod d.                                 (4)

For fixed d,j,t put g=gcd(2^(j−1+t),d). A solution requires
gcd(2^(j−1)U,d)=1, and 2^(j−1)U≡−1 mod g. Thus if j=2,
d is odd and g=1. Otherwise U≡−1 mod g. For A₀≤U<2A₀ with
A₀ a power of two, there are at most A₀/g+1 choices of U, and
if the interval contributes then g≤2A₀+1. At fixed U there is
one residue class for b modulo d/g. This gives at most

    (A₀/g+1)(1+Kg/(A₀d)) ≪ A₀+K/d

pairs. In particular a large power of two in d causes no loss.
Summing the dyadic intervals gives O(N/x+(1+L)K/d) possibilities.
Each fixes X_p=2^j U (2^t b−1)−1. Since K/d≤N/x, summing over
d,j,t gives O(D(1+L)m/√x) seeds.

For integer i≥0 take x=2^i up to N. The number of deficits
exceeding 2i is bounded by the smaller of m and a constant times
D(1+L)m 2^(−i/2). Sum first up to 2 log(2D(1+L))+O(1) and
then sum the geometric tail. This proves the claimed total deficit.
Taking the better of the two lower bounds on the seed sum proves
(1), since 3 max(2s,k)≥2(s+k).

## Checks

[Lean](Diffuse.lean) checks the linear accounting, the 2/3 comparison
and three elementary local identities or inequalities ([output](DiffuseLean.log)).
[Integer controls](check_diffuse.py) test (3) on all five known examples
and the dyadic count on 10,800 parameter choices, including powers
of two ([output](diffuse_counts.log)). The counting proof is written, with
no assertion that those finite checks prove the general result.
