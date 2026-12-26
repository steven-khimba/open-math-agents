# A first fork or a long chain of distinct large primes

Let n be unitary perfect, e_v=ν_v(n), H_v=log(v^e_v), and draw
v→w for odd prime w dividing v^e_v+1. A fork has at least two
distinct odd recipients. An odd prime p is simple if e_p=1.
Use natural logs. The estimates below have no cap on size, path
lengths, incoming multiplicities or numbers of suppliers.

**First-fork estimate.** Fix a positive integer L. From each odd
non-Mersenne prime q with e_q≥E, follow the unique odd edge until
the first fork or L steps, whichever comes first. For E sufficiently
large depending on L, there is no earlier dead end. Every step
before stopping is of the form

    v → w,             v^e_v+1 = 2w,                            (1)

with w a prime. In particular a split at w causes no loss of the
conclusion. It can have an arbitrary number of other suppliers.

Let Q_L consist of the starts for which L steps are completed,
including those that first hit a fork exactly at step L. Then

    L Σ_{q∈Q_L} (H_q−L log 2)
        ≤ (E−1)/(E−2) · log rad(n).                              (2)

Thus if a set of these high-exponent non-Mersenne starts carries
a fixed positive fraction of log rad(n) in full log height, almost
all its height must reach forks within a bounded number of steps,
with the bound depending on the permitted missing fraction.
This uses classical Schinzel–Tijdeman and does not use abc or
Vojta. The forks here count distinct targets. Neither of the
two payments at a fork is asserted to be large.

## Excluding all proper prime powers at once

We use the [Schinzel–Tijdeman theorem as stated by Bennett and
Dahmen, introduction p. 172](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=2).
For a fixed squarefree integral polynomial of degree at least three,
the equation f(x)=y^b has finitely many integer solutions with
y>1 and variable integer b≥2. The same holds for rational
coefficients. On each admissible class x=c+Dt, where D clears the
denominators, f(c) is integral and f(c+Dt) has integral coefficients.
There are only finitely many classes, and the substitution preserves
the degree and simplicity of the roots.

At any non-Mersenne odd base v having at most one odd output prime,
e_v must be a power of two. In fact write e_v=2^j m with m odd,
x=v^(2^j). The integer x+1 has an odd prime factor also when j>0,
since x≡1 modulo 8. If m≥3 then (x^m+1)/(x+1)>m is odd. If it
used only the single odd prime of x+1, its valuation there would
equal the valuation of m by lifting, impossible. The strict lower
bound follows already from x^(m−2)(x−1)+1>m.

Suppose (1) fails at a first bad step on a sequence with e_q→∞.
Fix the step index i<L by extraction, with the initial vertex
indexed by zero. Every previous step has the stated form. Unless
already stopped at a fork, e_q is a power of two tending to infinity.
Thus q^e_q≡1 modulo arbitrarily large fixed powers of two. Each
successful step divides the modulus by at most two, and raising
the resulting prime to any positive exponent preserves the
congruence to one. Hence all later vertices through i are 1 modulo
four, so are non-Mersenne. At the initial row the exponent is even,
and at later rows the base is 1 modulo four. Thus every binary cost
through i is exactly one copy. All the full powers tend to infinity,
since each transition loses at most log 2 of height. In particular
a dead end is impossible.

Each exponent through i is now a power of two. Pass to a subsequence
where each is fixed or tends to infinity. Let u be the last base
whose exponent tends to infinity. Set z=u^(e_u/4), which is an
integer tending to infinity. The odd output at the bad step equals
F(z), where F starts as (Z^4+1)/2 and is followed, in order, by
the maps W↦(W^m+1)/2 with the fixed exponents m of the remaining
rows through i. This is a fixed rational polynomial of degree at
least four with no repeated root. Indeed a derivative zero can
only arise when the starting argument or an intermediate argument
is zero. After that stage the output is 1/2 and all later values
are positive real. Thus the final value cannot be zero there.
By Schinzel–Tijdeman the output cannot be a proper prime power
along this sequence. This proves (1).

## Charging the radical even when starts overlap

A step ending at w determines its predecessor uniquely among all
steps of type (1), by the prime-power factorisation of 2w−1.
Every reached base w at step i between 1 and L satisfies

    log w ≥ H_q−i log 2 ≥ H_q−L log 2 =: D_q.

No path repeats. A first repetition would, by unique predecessors,
force a return to q, but D_q>log q for large E. For each q in Q_L
charge D_q to each of the L bases reached.

At a fixed charged base w there is at most one start at each
distance. Any two starts lie one after the other on the same
backwards trace. If q precedes q' then log q'≥D_q and hence

    D_q' ≥ E D_q−L log 2 ≥ (E−1)D_q

for E sufficiently large. The charges therefore sum to at most
(E−1)/(E−2) times the largest, itself at most log w. Sum over w
to prove (2). The same proof works with L on the left replaced
inside the sum by the actual number of completed steps per start.

## Allow a bounded odd remainder, with genuine mergers

Fix positive integers B,L. Take any set S of odd starting primes q
with q,e_q≥E and oddpart(q+1)>B. Follow an odd payment w^b if the
entire odd remainder after deleting it is at most B. Stop at the
first row with no such payment or after L steps. Write l_q for
the actual number of steps. As E tends to infinity, uniformly,

    Σ_{q∈S} l_q H_q ≤ (2+o(1)) log rad(n).                        (3)

Every step taken has b=1 and v^e_v+1=Cw with C bounded in terms
of B,L alone. Every earlier stop has odd remainder above B after
deleting any one recipient. In particular it is a fork. The
restriction oddpart(q+1)>B omits a set with summable reciprocal
weight, since q+1=2^t c with c≤B on that set. Here B is fixed
before E grows.

### The transition equations

We give details because a bounded odd remainder alone does not
initially bound the binary factor. On sequences with E→∞, argue
one step at a time, extracting constant data from finite sets.
At the first row e_q→∞. If a step is taken, e_q is a power of
two for large E. To see the general test, write e_v=2^j m with
m odd and x=v^(2^j). If oddpart(x+1)>B, then the principal
recipient must divide x+1. For m≥3 the odd quotient
R=(x^m+1)/(x+1) contributes at most the m-part of this recipient
by lifting, so the remainder is at least R/m>B for v sufficiently
large, uniformly in m≥3. This is impossible. The test applies at
q by hypothesis for j=0 and by x≡1 mod 8 for j>0. Thus the first
binary factor is two and the multiplier C is bounded.

Inductively each reached prime after q tends to infinity and tends
2-adically to a fixed **positive rational** unit after extraction.
At such a prime v the binary factor in v^e_v+1 is bounded. For even
e_v it is two, and for odd e_v it is the binary factor of v+1,
bounded since the rational limit is not −1. Hence oddpart(x+1)>B
in the general test and every continued exponent is a power of two.
Also a row with no continuation has odd output above B, including
at the initial row since e_q grows. The continuing payment grows
without bound and is unique, since two choices would force each
to be at most B.

For any prospective first payment of multiplicity b≥2, repeat
the quartic argument above with (W^m+1)/C replacing each division
by two, including the first division after the last unbounded
exponent. The multipliers so far are fixed after extraction and
positive, so exactly the same derivative test and finiteness
theorem apply. Thus b=1. The next prime tends 2-adically to a
positive rational unit. For a fixed exponent this follows by
substitution and division by C. For a growing power of two,
the odd base raised to this power tends 2-adically to one by
repeated squaring, giving limit 2/C. This includes the initial
step and completes the induction. If uniform boundedness of C
failed at a fixed index these extractions would contradict its
divergence. Write C_* for a common bound.

### Only one repeated predecessor per destination

Take the union of the traversed edges. For large E each destination
y has at most one incoming supplier of exponent greater than one
**in this union**. Suppose otherwise on a sequence and choose a
shortest traversed prefix ending at y with positive length. In
particular y cannot have appeared earlier as a destination there.
Extract indices and constants as before, and write y=F(z) with
z=u^(e_u/4) after the last unbounded exponent. As before F starts
with (Z^4+1)/C and continues with fixed maps (W^m+1)/C.

For an incoming supplier x of exponent f>1, we have

    x^f = D F(z)−1,       D≤C_*.

Fix D by extraction. The polynomial D F(Z)−1 must have a repeated
root, since otherwise the same variable-exponent finiteness theorem
applies. At this root some input to one of the maps defining F is
zero, by the chain rule. Write R(Z) for that input polynomial,
including R(Z)=Z for the first map. The remaining composition G
therefore has D G(0)=1 and

    D F(Z)−1 = R(Z) V(Z)       with V in ℚ[Z].

At z the value R(z) is either a prime on the prefix or a positive
power of the base u. These primes grow because all starts exceed
E and every transition loses at most log C_* in height. Clearing
the fixed denominators of V shows that this earlier base must be
x. Its unique principal recipient is y, so it must be the immediate
predecessor on the chosen prefix. This applies to every repeated
incoming supplier, proving uniqueness. In a contradiction sequence
with two such suppliers one can extract both D values at once.

### Summing when paths overlap

Let U be the set of suppliers on traversed edges and give each
actual traversal from start q weight H_q. For 0≤i≤L write F_i(v)
for the sum of these weights on departures from v during steps
1 through i, counting occurrences. Then

    F_i(v) ≤ [v∈S] H_v + Σ_{u→v} F_(i−1)(u),       F_0(v)=0,

with the formula for i≥1. For every traversed u→v one has
H_u=log(Cv−1)≤log v+log C_*=(1+o(1))log v uniformly. At most
e_v such edges enter v, and at most C_* since each multiplier
determines a unique previous prime power. Thus at a marked start
the incoming sum costs only o(H_v) if F_(i−1)(u)≤(1+o(1)) H_u,
using e_v≥E. At all other suppliers it costs at most (1+o(1)) H_v.
Induction for the fixed L proves this bound on F_L. It allows
repeated visits and gives

    Σ l_q H_q ≤ (1+o(1)) Σ_{v∈U} H_v.

Simple suppliers in U cost at most log rad(n). Repeated suppliers
have distinct destinations by the previous argument and cost at
most (1+o(1)) log rad(n) by H_u≤log v+log C_*. This proves (3).

## Many disjoint paths forced in one abundance band

Put A(T)=Σ_{odd v, v^e_v≥T} log(1+v^(−e_v)). If A(T)≥δ>0
along a sequence with T→∞, there is a band [X,2X) with X≥T,
h=log X and b=log h, and a set Q of non-Mersenne primes with

    exp(h/b^5) ≤ q ≤ exp(h/b),         |Q| > exp(h/b^5),
    Σ_{q∈Q} 1/q ≥ 2 log b−O(1).

Every q has at least X^(1−2/b) distinct simple suppliers in this
band and therefore e_q≥X^(1−2/b). For each fixed L, simultaneously
for all q, choose a different simple fork p in the band paying q.
Follow q to the first fork, stopping after L steps if none occurred.
All the resulting paths starting at the chosen p are vertex-disjoint.
Every vertex after q has log prime base ≥H_q−L log 2.

Thus for any fixed L, either more than half of Q reach a second
fork (counting p as the first) before L steps from q, or at least
half give L distinct additional large primes each. By disjointness
the latter cost at least L Σ(H_q−L log 2) in log rad(n), summed
over those long paths. The same dichotomy holds by total H_q
weight in place of number. One can also let L increase sufficiently
slowly with X, by diagonal choice, retaining L=o(log X).

To prove the band assertion use the [dense-band argument](CommonSupply.md#a-necessary-condition-for-abundance-at-large-powers).
Higher powers contribute O(T^(−1/2)), and bands with fewer than
X/(h b²) simple primes have total reciprocal cost O(1/log log T).
Take any remaining dense band. In the indicated interval of q the
primes have reciprocal sum 4 log b+o(1) by Mertens. Delete simple
suppliers hitting any q there with fewer than X^(1−2/b) suppliers.
This costs at most X^(1−1/b) suppliers in the band. If the deficient
q have reciprocal sum S, the [two-residue upper sieve](../uniform1052/Suppliers.md#a-uniform-sieve)
bounds the surviving count by O(X exp(−S)/h+√X), since the upper
limit on q lies below its cutoff. Thus S≤2 log b+O(1). Removing
Mersenne primes costs o(1) by a geometric series. The resulting
sum exceeds one eventually, giving the cardinality bound.

There are at most X^(1/b) initial q. For each, the simple suppliers
p with no second odd target have p+1=2^t q^j, allowing only O(h²)
choices. Thus greedy selection gives distinct initial forks p.
Every vertex after q exceeds 2X by its log lower bound. If two
of the continuations meet, trace (1) backwards until reaching an
initial q. This would either identify two distinct starts or place
one after another, which the size separation prohibits. This proves
disjointness, including the first subsequent forks themselves.

The same band can omit all q with oddpart(q+1)≤B for any fixed
B, again at cost o(1). Thus (3) also applies to the whole selected
set. If its total full log height is at least c log rad(n), then
for each fixed B and ε>0, choosing L>3/(c ε) forces a fraction
at least 1−ε by that height to encounter odd remainder above B
before L steps. This last assertion permits mergers.

## Local checks and limitations

Exact polynomial gcd calculations for the initial quartic followed
by up to three maps with m in {1,2,4} found simple roots in all
40 cases. With up to two further steps and multipliers in {2,4,6},
all 273 compositions had simple roots. Of the 1,638 polynomials
D F−1 for D in {2,4,6,8,10,12}, the 190 with a repeated root each
had an input polynomial as a factor. The weighted charge inequality
was checked on 35,838 synthetic chains with lengths through seven and exponents chosen
from 1,E,E+1 for 3≤E≤13. The checks concern the local calculations,
not the asymptotic statements.

This strengthens the collision alternative in [UnaryReturnBudget](UnaryReturnBudget.md)
for large-exponent non-Mersenne starts with a single odd output
prime. It complements [RepeatedForks](RepeatedForks.md), which
controls weights on paths under different hypotheses. Here the
new forks can have very small second payments and the radical can
grow arbitrarily quickly relative to the selected starts. Fixed
abundance limits are also untouched. No finiteness claim follows.
