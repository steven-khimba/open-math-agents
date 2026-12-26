# Many small bases force substantial discarded weight

Assume [Tail11](Tail11.md) with its stated height input. Keep any one
supplier at each target, including 2. Let m count the odd prime bases,
L = ln m and T = log₂ m. Use natural logarithms except for payment
weights and T. Write

    B = Σ_v [min(1,O_v/T) + min(1,(I_v+b_v)/T)].

For fixed 0<δ<1, uniformly for ln L ≤ M ≤ L^(1−δ), we have

    #{odd p | n : p ≤ m exp(M)} ≪_δ (M/ln L) B + O(m/L).           (1)

Here p counts prime bases regardless of exponent. Thus if a positive
fraction lie below m exp(M), the discarded payments must carry

    ≫_δ m L ln L / M

bits, even after ignoring payments internal to any o(m ln L/M)
vertices. Indeed deleting such payments changes B by at most twice
the number of vertices involved, and B is at most twice the discarded
weight divided by T plus 1/T. Constants in lower bounds also depend
on the stipulated positive fraction.

In particular, if some selection has discarded weight o(m ln m)
outside payments internal to o(m) vertices, then for **every** fixed
A>0, only o(m) bases can be below m(ln m)^A. This strengthens the
conclusion that almost every row is simple. For instance the same
small-budget hypothesis contradicts a median odd base bounded by
m times any fixed power of ln m. No such concentration is known here
for an unrestricted family.

## From kept edges to chains

Take d=ceil(6M/(δ ln L)) and k=d+1. By Tail11 the total number of
repeated vertices is O(B+√m), since an odd repeated vertex of height
below T has base below √m. Start with the odd simple vertices in
[m/L³, m exp(M)]. At most O(B) have no kept output, as then
O_v ≥ log₂(v+1) ≥ T/2. Of the rest, choose one kept output each.
These choices are injective on their targets. At most O(B+√m+m/L³)
choices have a repeated target, target 2 or target below m/L³.
Every other target is in the starting set since an odd prime dividing
p+1 for odd p is at most (p+1)/2.

Delete the unsuccessful starting vertices and their predecessors
through distance d−1. By injectivity this loses at most
O(d(B+√m+m/L³)) starts. Each survivor yields

    p_i = a_i p_(i+1) − 1,      0 ≤ i < d,

with all k primes in the interval and a_i even integers ≥2. The
product P of the multipliers satisfies

    P = (p_0/p_d) ∏_(i<d)(1+1/p_i) ≤ 2 exp(M) L³ ≤ exp(5M).

The omitted small bases, repeated vertices and d-fold error besides
dB cost O(m/L). It remains to count these chains.

## Sieve uniform in the number of primes

Fix the multipliers. In x=p_d the forms p_i=A_i x−C_i have
1≤A_i≤P and 0≤C_i<A_i, by backward substitution. The roots
C_i/A_i strictly increase as i decreases, since the recursion adds
1/A_i to the next root. Moreover x≤N=m exp(M)/P+1. Form the
nonzero integer Δ from all leading coefficients and pairwise
determinants by multiplication. Then ln |Δ| ≪ k² M ≪ L³.
For primes ℓ>L⁵ not dividing Δ, exactly k residues are forbidden.

Set z=exp(L/(100k)), D=m^(1/8), and use just the good primes
L⁵<ℓ≤z. Here ln z/ln L tends to infinity uniformly, while all
the desired prime values are greater than z. The elementary
Selberg upper bound gives

    count ≤ 2N ∏_(good ℓ)(1−k/ℓ) + O(D⁴).                         (2)

To verify the uniformity, for squarefree r on these primes set
g(r)=∏_(ℓ|r) k/ℓ and h(r)=∏_(ℓ|r) k/(ℓ−k). Let G=Σ_(r≤D) h(r).
Using the unrestricted weights h, the mean of ln r is at most
k Σ_(ℓ≤z) ln ℓ/ℓ ≤ L/50 for large m by Mertens. Thus G is at least
half the unrestricted product. For the quadratic sieve weights take

    λ_r g(r) = Σ_(r|s, s≤D) μ(s/r) μ(s) h(s)/G.

Then λ_1=1 and |λ_r|≤1/g(r). Squaring the divisor sum over r whose
prime factors all forbid the current x majorises the surviving
indicator. The main quadratic form is

    Σ_(r,s) λ_r λ_s g(lcm(r,s))
      = Σ_t (Σ_(t|r) λ_r g(r))² / h(t) = 1/G

by the divisor expansion of 1/g(gcd(r,s)) and inversion. The
residue counting error for each pair including the weights is at
most k^ω(lcm(r,s))/(g(r)g(s)) ≤ rs, proving (2).

The sum of 1/ℓ over omitted divisors of Δ above L⁵ is O(L^−2).
By Mertens the product in (2) is at most (C k ln L/L)^k with
absolute C. The total reciprocal weight of the multiplier lists
is bounded, with σ=d/(5M), by

    Σ_(P≤exp(5M)) 1/P ≤ exp(5Mσ) (Σ_(a≥2) a^(−1−σ))^d
                        ≤ (5e M/d)^d.

Consequently their number is at most exp(5M)(5e M/d)^d = exp(o(L))
uniformly for fixed δ. The summed error in (2) is m^(1/2+o(1)).
As N≤2m exp(M)/P, the summed main term is at most

    4m exp(M) (C' M ln L/L)^d ≤ 4m exp(−2M)

for large m. Indeed C' M ln L/L ≤ L^(−δ/2) and d≥6M/(δ ln L).
This proves (1).

## Audit of the input

The initial version of Tail11 claimed that every odd source costs
at least one bit. This fails for n=60 when 3→2 is kept. The entire
successor 4 goes to 2, and the missing input I₂ is one, cancelling
the unit correction. Here is a repair that leaves (1) intact.

Every step costs either zero or at least one bit, since the first
term is the log of a positive integer and the second is either the
log of a positive integer or |I₂−1| with I₂ integral. An odd source
can have zero cost only when going to 2 and X_u+1=2^a. It cannot
then have been preceded by a binary source, since X_u=2^a−1 is
coprime to 2^a+1. There are no consecutive binary sources. Thus
each run of zero steps has length at most two and any walk of cost
L₀ has length at most 3L₀+2. Moreover that odd zero-cost source
must be simple. An even exponent would give X_u+1≡2 modulo 8,
and an odd exponent greater than one would give an odd quotient
(X_u+1)/(u+1)>1. A walk with three repeated occurrences therefore
has L₀≥1, as required to absorb additive constants.

The pruning proof uses indegree one throughout the retained
subgraph, since every selected parent of a retained vertex is
retained. Trees entered from it cannot rejoin it. When a cycle
with only one or two marks is traversed twice, counting budgets
with multiplicity at most two suffices after clipping. The
moving-mark calculation in Tail11 uses two distinct positive
shifts, since composing a second nonempty segment strictly
increases the shifted constant after normalising the leading
coefficient to one. These checks assume the stated height
inequality and do not verify its external proof.

I reran `python3 check_tail11.py` and reproduced 1,017,393 marked
graphs, 245,213 surviving cycles, 1,071,440 branches and 55 supplier
selections. The updated script also detects the zero-cost odd step at 60 and checks that its source is simple and has no binary parent.
