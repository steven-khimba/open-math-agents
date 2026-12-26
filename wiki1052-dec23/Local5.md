# Odd rows with small radical after a shift, and binary seeds

**Conditional deduction for Erdős 1052.** This uses the short
relative-curve argument of [Path4](Path4.md) and its external
inputs, without independent verification of those inputs. The
count uses the balanced circulation of [Entropy5](Entropy5.md).
Here the binary row is kept separate. All logarithms are binary.

Take a sequence of unitary perfect numbers with N = log n → ∞.
For each odd prime v of n put

    X_v = v^{e_v},   H_v = log X_v,   A_v = log(X_v+1),
    t_v = ν₂(X_v+1),   w_uv = ν_v(X_u+1) log v,
    a = ν₂(n),   L_v = ν_v(2^a+1) log v.

Thus Σ_v w_uv = A_u − t_u and L_v + Σ_u w_uv = H_v,
where sums here and below are over odd vertices unless indicated.
For any sets M of odd rows and S of binary seeds suppose

    Σ_{v∈M} log rad(v+1) = o(N),
    p∈S  ⇒  p | 2^a+1,   d_p = ord_p(2)/2 ≤ C H_p                     (1)

for fixed C. There is no order condition on M. For every fixed
0 < τ < 1 and integer K ≥ 1 define a set B of odd-to-odd edges
of positive weight by including an edge u→v if either

* H_v < τ H_u, or
* v ∈ M, e_v > K and w_uv < τ H_v.

Define R as the total weight of edges u→v outside B with
u,v ∈ M, v dividing u+1 and e_v > K. Then

    Σ_{u∈M} (A_u − t_u) + Σ_{p∈S} L_p ≤ Σ_{uv∈B} w_uv + R + o(N).     (2)

The right side charges a payment only once. The correction R is
zero for e_v ≤ K throughout M. It is o(N) whenever
Σ_{v∈M} log oddpart(v+1) = o(N), including mixtures of
near-binary rows and families with diverging minimum exponent.
Indeed for odd v dividing both u+1 and X_u+1, the exponent e_u
is odd and lifting gives ν_v(X_u+1) = ν_v(u+1) + ν_v(e_u).
The sum of log e_u is o(N), by bounding the contributions with
bounded exponent by O(ω(n)) and using log e = o(e) for the rest.
There is no bound on the number of marked rows, on splitting or on N/a.
The first term includes all odd departures from any family with
minimum exponent tending to infinity. It also covers bounded
exponents, for instance bases v with v+1 = b 2^h and log b
negligible compared with log v, or even v+1 of small radical
and large odd part. If M has bounded exponents one may take K
above that bound, leaving only the first type of edge.

## An initial coordinate with small radical

Here is the local extension used in the proof. Let T be a
positive integer of log comparable with a scale U → ∞ and
log rad(T) = o(U). Use the small field k at scale U as in
Path4. Start with a fixed-degree nonzero polynomial f ∈ k[Z]
strictly positive on the nonnegative axis of the real closure
of the ordered k. Follow distinct primes y₁,…,y_l of logs
comparable with U, at fixed length, where y₁ divides the
numerator of f(T) and each y_{i+1} divides 1+y_i^{b_i} for
fixed positive b_i. At the end, for every fixed b ≥ 1 and
any moving set Q of primes with Σ_{q∈Q} log q = o(U),

    Σ_{q∈Q} ν_q(1+y_l^b) log q = o(U).                               (3)

The same estimate holds for the numerator of f(T) at length
zero. In particular Q may contain the entire support of T.

To see this, replace the binary subdivisions in the short route
of Path4 by

    T_m = ∏_{r|T, r prime} r^{floor(ν_r(T)/m)}.

For each fixed m, T/T_m^m is positive with log at most
m log rad(T) = o(U). The same small-scalar relation holds for
T_m and any refinement T_{mj} raised to j. The initial line
with the two axes is saturated because its truncated cost is
o(U). At an algebraic step before any independent prime, the
curve and étale argument of Path4 gives a parameter z satisfying
z^j = c T_m for c ∈ k*. Dividing z by T_{mj} leaves an element
of k by the height of its j-th power. Thus the same subdivision
and Laurent factor argument applies. After an independent prime
appears, the relative curve proof concerns the newest independent
prime and is unchanged. At each step the nonconstant polynomial
factor giving an algebraic prime has no nonnegative zero and
is positive at the actual positive coordinate. Its next shift
is again strictly positive on the nonnegative axis. Consequently
the final shift is a polynomial of the newest independent prime
or a subdivision of T, with nonzero constant term.

For clarity, the last inference uses truncated counts alone.
On the saturated product include the reduced irreducible marks
of that polynomial together with all marks covering independent
coordinates. Each distinct non-axis mark of degree d in coordinate
Z contributes d log Z + o(U) to log canonical height and has
evaluated numerator of log at most this much. The axes cost
o(U) additional support because the prime coordinates were
covered and T_m has small radical. Equality therefore forces
each mark's numerator to have repeated part of log o(U), even
for a mark already used earlier. On Q the first copies cost
o(U) too. Restoring fixed multiplicities and small coefficients
proves (3). No assertion about a valuation at a composite T
is required.

## Short odd paths

By discarding rows of total height o(N) from M, arrange
log rad(v+1) ≤ ε_n H_v on M for some ε_n → 0. This follows
by choosing ε_n tending to zero more slowly than the ratio
in (1). Discarding these rows from the left can only shrink
the required edge set.

We can also discard seeds in S ∩ M at cost o(N). The sum of
L_p − log p over all seeds is o(N) by the saturated binary
line at 2^a with the mark −1 if a tends to infinity, and is
bounded if a is bounded. Among S ∩ M with bounded exponent and
log p → ∞, take T = 2^{d_p} and f = 1+Z. Its log scale d_p
is comparable with log p since p | 2^{d_p}+1. Apply (3) to
the single prime p with Q the support of p+1, an impossibility.
Hence for any fixed exponent bound only bounded primes occur
in this intersection. The sum of log p over exponents > D
is at most N/D, proving the assertion by letting D increase.

Fix an integer l ≥ 1 and η > 0. Consider an odd walk of one
to l edges starting in M or S, using no edge of B or R. It cannot
end at z ∈ M or at t_z ≥ η A_z while its starting height
tends to infinity.

Indeed take a contrary sequence and pass to fixed length with
each exponent fixed or diverging. All heights tend to infinity
by the first defining condition of B. If the endpoint exponent
diverges, its stopping proportion tends to zero, since
t_z ≤ log(z+1) for every odd z. Thus z ∈ M, and the final
payment is at least τ H_z. If the endpoint exponent is fixed,
then either log rad(z+1) = o(H_z) or ν₂(z+1) ≥ η H_z
eventually, using t_z = 1 for even exponent and t_z = ν₂(z+1)
for odd exponent.

Restart at the last diverging exponent strictly before z if
there is one. On this suffix all heights are comparable with
the starting scale U. The lower bounds follow from the first
condition defining B. The upper bounds follow from the bounded
later exponents and log v ≤ A_u along an edge u→v, or from
the final large payment when the endpoint exponent diverges.
Erase loops among the fixed-exponent vertices after the start,
keeping the final fixed-exponent vertex when applicable. This
preserves the divisibilities and, for a diverging endpoint,
the final payment. A return to the original starting prime
at the end is allowed.

Use one of three initial polynomials.

* At a diverging exponent start x, take T = X_x and f = 1+Z.
* At a fixed-exponent start x ∈ M, take T = x+1 and f equal
  to (Z−1)^{e_x}+1, divided by Z when e_x is odd. In the odd
  case the removed factor cannot supply a next prime of log
  comparable with U because log rad(T) = o(U). The quotient is
  strictly positive on the nonnegative axis, including its value
  e_x at zero when e_x is odd.
* At a fixed-exponent start p ∈ S, take T = 2^{d_p}, f = 1+Z
  and include p as the first prime of the chain. Erase any
  repetition in this enlarged fixed-exponent list, retaining
  the first occurrence and continuing from the last.

For a fixed-exponent endpoint use (3) at z with b = 1 and Q
the support of z+1 if z ∈ M, or Q = {2} for a large stopping
proportion. For a diverging endpoint use (3) on the preceding
shift with Q = {z}, since log z = o(U). When there is no
intermediate prime the length-zero estimate applies directly.
For a single edge from a fixed odd-exponent M start to a
diverging endpoint, exclusion of R ensures that z does
not divide the removed factor. The remaining polynomial itself
supplies at least τ H_z.
Thus every case contradicts (3).

## Disjoint segments

Balance the graph including vertex 2 by auxiliary edges from 2
to all vertices, including 2, of weight log(1+1/X_v). Their
total is one by unitary perfection. The balanced graph has
total edge mass N+2. Decompose into simple cycles as in
[Entropy5](Entropy5.md#counting-disjoint-segments).

On each cycle mark each odd-to-odd departure from M and the
first odd departure after an actual binary edge to a seed in S.
The latter exists unless the seed immediately pays 2. Such
exceptions cost at most Σ_{p∈S} t_p = o(N). Indeed no prime
p ≡ 7 mod 8 divides 2^a+1, by the quadratic character of 2,
so t_p ≤ 2 and the number of distinct primes of n is o(N).
The marked departures are disjoint since S and M are now
disjoint. Their total mass is the left side of (2) up to o(N).

From each departure take the odd edges through the first
subsequent visit to M or up to the last odd vertex before
returning to 2, whichever comes first. On cycles avoiding 2
a full cycle is allowed. The resulting segments are disjoint
within each cycle. Charge any segment crossing B or R to one
such edge.

Of the remaining segments, those with more than l odd edges
cost at most (N+2)/(l+1). The short-path exclusion shows that
a shorter segment with unbounded starting height must end in
an actual return to 2 with t_z < η A_z. These returns cost
at most η(N+1). Bounded starting heights give only bounded
mass for each fixed bound, since only finitely many prime
powers are available. Taking the upper limit after division
by N, then letting l increase and η decrease, proves (2).

## Consequences specific to the odd graph

Suppose first M has bounded exponents. Retain at most k odd
recipients per odd row for any fixed k. Those retained edges
with H_v < τ H_u cost at most kτN in total, since w_uv ≤ H_v.
Letting τ decrease in (2) shows the whole left side is bounded
by the omitted odd payments plus o(N). If M also has unbounded
exponents and R = o(N), the same holds when each odd recipient
in M with exponent > K also retains at most k suppliers, at
additional cost at most kτN before taking the limit.

There is a sharper entropy interpretation than counting all
suppliers including the binary target. Write

    I = Σ_{v odd, u any} w_uv log(H_v/w_uv),
    O = Σ_{u odd, v any} w_uv log(A_u/w_uv),

summing over positive edges and using w_{2v}=L_v, w_{u2}=t_u.
If R = o(N) and the left side of (2) is at least cN for a
fixed c > 0, then

    (O+I)/N → ∞.                                                      (4)

Indeed every first-type edge costs at least log(1/τ) per bit
in O, and every second-type edge at least that much in I.
Now let τ decrease. For bounded exponents in M one obtains
O/N → ∞ alone, since no second type is needed.

Let h_t be the Shannon entropy of the binary returns t_v/(a+1)
and h_L that of the binary injections L_v/log(2^a+1).
By the full incoming and outgoing entropy identity in Entropy5,

    O − I = (a+1)h_t − log(2^a+1) h_L + O(log(N+1)).

Also I ≤ Σ_v H_v log e_v since at most e_v suppliers can
pay v. In particular for N = O(a) with bounded odd exponents,
any positive fraction of N on the left of (2) forces

    h_t − h_L → ∞.

Thus a divergent entropy of the seed distribution alone would
not suffice. A positive contribution from repeated near-binary
rows requires more entropy at the binary returns in this regime.

## Finite accounting check

For a finite test take all subsets M and all the remaining
seeds as S on 6, 60, 90, 87360 and 146361946186458562560000.
Use K = 1,2, reciprocal τ in {1.01,1.25,1.5,2,3,5} and lengths
l from 1 through 20. Form the odd graph deleting B and the
edges counted by R. Let W be the vertices reachable from M ∪ S
in one to l steps. Whenever W misses M the finite cycle count
bounds the left side of (2) by

    Σ_{uv∈B} w_uv + R + Σ_{p∈S} t_p + Σ_{z∈W} t_z + (N+2)/(l+1).

An inline Python check with exact integer factorisations and
floating logarithms verified this inequality in all 97,027
eligible cases with tolerance 10⁻¹⁰. In 81,089 cases the terms
apart from B and R were insufficient by themselves. This tests
the finite counting implication only. Neither the asymptotic
input nor unrestricted finiteness follows from this test.
