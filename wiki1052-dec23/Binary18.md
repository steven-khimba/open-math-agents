# Removing all rows with a small odd output from the binary budget

Write a=ν₂(n) for a unitary perfect n, X_v=v^e_v for its odd full
powers, t_v=ν₂(X_v+1), d_v=(X_v+1)/2^t_v. Logs are binary.
Put L=log a, D=2^(L^0.48). Let B comprise odd rows branching to
at least two odd targets or paying at least nine binary units.
Write B* for the members of B with d_v>D.

**Incoming payments for small outputs.** Among rows with d_v≤D,
the following estimate holds without any bound on log n, branching
or multiplicities:

    Σ_{d_v≤D} t_v ≤ Σ_{v∈B*} log d_v + O(a/L^0.01).               (1)

More precisely, apart from the stated error, each such row is
paid through a disjoint string of whole powers from an individual
outgoing packet of a row in B*. The bound uses the prime-distribution
inputs of [SeedPathMass](SeedPathMass.md) and rational abc.
The geometric merger argument is not used for (1).

**Removing those rows altogether.** With the additional conditional
inputs and proposed arguments of [Binary16](Binary16.md),

    a ≪ 1 + Σ_{v∈B*} log X_v.                                     (2)

A refinement below keeps only selected incoming payments and
a log radical on B*. Thus a family must have Ω(a) total height
on branching or high rows with odd parts exceeding every fixed
power of log a, even if the remaining high rows pay almost all
of a+1. The bound does not exclude large outputs there.

## A sharper seed estimate

Use the disjoint paths of [SeedPathMass](SeedPathMass.md), from
a whole seed P (full power supplied entirely by Y=2^a+1) down
through whole unary steps of cost at most eight, to an arbitrary
terminal X=2^t d−1 with d≤D. We claim

    Σ log P ≪ a/L^0.01.                                            (3)

The earlier bound works for each fixed power of L in place of D.
Here two refinements are needed. We use simultaneous spacing when
the run length varies, and a lower bound for the least common
multiple of shifted primitive-root primes.

By [EightSteps](EightSteps.md#a-uniform-height-estimate-on-each-path)
each top has log P≪t+log d+1. There are at most D a^0.4 rows
with t≤a^0.4, since t,d determine X. They cost a^(0.8+o(1))
in all. On the remaining paths the reverse word has bounded
prefix and suffix, with h ones in between, and total cost
s=h+O(1). As in [SeedPathMass, section 1](SeedPathMass.md#1-one-long-run-and-a-small-coefficient),
[DenseDivisibility](DenseDivisibility.md) gives h≤L^A for
some fixed A, since log d≤L^0.48 and t≤a+1. Thus

    P = 2^T d−C,     T=t+s,     C odd,      2^s≤C<2^(s+1).

The one-dimensional order bound in [SeedPathMass, section 2](SeedPathMass.md#2-a-bound-on-each-payment)
gives

    log P ≪ √(mW)+W,        W=s+log d+2,      2m=ord_P(2),    m|a.

Here log P∼t uniformly. In particular P has log at most
√a times a fixed power of L.

### Small and intermediate run lengths

Take h<L^0.99. Discard tops on bases dividing a. There are
at most L and their total log is negligible. On the other
tops the order 2m divides P−1, since it is prime to the base
of P and divides its totient. Also m≥a^(0.8−o(1)). For two
tops let G be the odd part of gcd(m,m'). Then

    log G ≥ (0.6−o(1))L,

because gcd(m,m')≥mm'/a and ν₂(m)≤ν₂(C+1)≤s+1=o(L).
If T'≥T then

    G | 2^(T'−T)d'(C+1) − d(C'+1).                                (4)

When nonzero this gives spacing T'−T≫L by the coefficient
bounds.

For h<L^0.49 fix the entire word. There are O(L^0.49)
choices since only the run length is unbounded. Equality to
zero in (4) would give T'=T,d'=d and the same top. For each
word both T and log P are O(√(a L^0.49)). Using the spacing,
the contribution is O(a L^(2·0.49−1)) plus a negligible
O(√a L^2).

For L^0.49≤h<L^0.99 fix only the bounded prefix and suffix.
The update C↦2^u C+1 starting at 1 gives

    C+1 = α 2^h−γ,      α>0,     γ≥0,

for fixed integers α,γ. Indeed a suffix of cost b has map
C↦2^b C+E with 0≤E<2^b, giving γ=2^b−E−1.
If γ=0, equality to zero in (4) forces T'−h'=T−h and d'=d
by oddness, hence identical t,d and identical terminal, excluded.
Otherwise the valuation of C+1 is fixed for large h. Equality
forces T'=T and

    α(d' 2^h−d 2^h') = γ(d'−d).

The right side is smaller in magnitude than 2^min(h,h'),
so d'=d and h'=h. Again the paths coincide. Thus the
spacing holds across all lengths in this range. There are
boundedly many prefix-suffix pairs, and T,log P≪√(a L^0.99).
This costs O(a/L^0.01) in all.

### A large least common multiple

Let x be large and Q consist of the odd primes q≤x for
which 2 has order q−1. We claim

    log lcm_{q∈Q}(q−1) ≫ x^0.49.                                  (5)

Use natural logs in this paragraph. By the base-2 Artin
density input of [ArtinForest](ArtinForest.md#inputs-and-provenance),

    Σ_{q∈Q} ln(q−1) = (𝔄+o(1))x,       𝔄>0.37.

Count the contribution of odd prime powers m=l^j≤x^0.49
to this sum, each with weight ln l. A prime q in Q is never
1 modulo eight. For odd m, the weighted prime count of
q≡1 modulo m but not 1 modulo eight is therefore an upper
bound. The cyclotomic estimate in [DenseDivisibility (3)](DenseDivisibility.md#most-p1-have-a-divisor-in-l)
gives

    Σ_{q≤x, q≡1 mod m, q≢1 mod 8} ln q
         = 3x/(4φ(m)) + O(√x (ln x)²).

Use conductors m and 8m. The proof there applies directly to
these conductors since the cyclotomic discriminant bound and
degree-one splitting test hold for arbitrary conductors, and
here there are at most two ramified primes. Small q≤x/(ln x)^2
contribute o(x) to the original sum. For the others divide
by (1−o(1))ln x. Using

    Σ_{l^j≤z} (ln l)/φ(l^j) = ln z + O(1)

by Mertens and the convergent higher powers, the contribution
is at most (0.3675+o(1))x. The summed errors are o(x)
since 0.49<1/2. The powers of two contribute o(x) as
ν₂(q−1)≤2 for q in Q. Thus larger prime powers account
for ≫x. Each such m divides at most x^0.51 integers q−1
in range. Summing its ln l once in the lcm proves (5).

### Long runs

Take h≥L^0.99, dyadically H≤h<2H. Fix the two bounded words
and d. For every primitive-root prime q≤H/2 the run input
is 1 modulo q: otherwise there would be two entries divisible
by q in the run of whole powers. Its input has form
2^(b+t)d−C₀ with b,C₀ fixed by the prefix. Thus for two
distinct terminals every such q not dividing d has

    q−1 | t'−t.

Primes dividing d may be dropped in (5) at log cost at most
log d≤L^0.48 since q−1<q. As 0.99·0.49>0.48 this leaves
spacing at least 2^(c H^0.49) for a fixed c>0. The number
of choices for d is at most 2^(L^0.48). Both t and log P
are O(√(a H)). Summing the resulting bounds

    O(2^(L^0.48) (√(aH) + aH 2^(−c H^0.49)))

over dyadic H≤L^A gives o(a/L). This completes (3).

## Tracing back from every small-output row

For d≤D and t≤a^0.4 the total binary cost is a^(0.8+o(1))
at most. For t>a^0.4 start at X=2^t d−1 and move backwards
through any sole supplier outside B, including its full power
when it supplies the whole target. Every full power encountered
is simple for sufficiently large a. Indeed the starting row
and every initial reverse segment have

    P=2^(s+t)d−C,       s≤L^A,       log C≤s+1.

The bound for s follows from the same one-run and dense
divisibility argument, which did not use any seed assumption.
If P were a proper power, rational abc on P+C=2^(s+t)d
would contradict log rad(P C 2d)≤(1/2+o(1))log P.
For coprimality first divide all three terms by gcd(P,C)≤d,
losing o(log P) in height since P is odd and the common
divisor divides 2^(s+t)d.

Thus the backward process is unique, stopping at a supplier
in B or at 2. Different large-t terminals give disjoint paths
since the intermediate rows are unary and outside B. The paths
reaching 2 have total binary cost O(a/L^0.01) by (3), since
their top is a whole seed and t≤log P+1. All other paths have
a top P supplied by a row in B*. Indeed a row with d_v≤D
cannot pay P≥2^(a^0.4)−1. The packets are distinct factors of
the corresponding odd outputs. Since t≤log P+1, the total
loss of one per path can be avoided by observing
t≤log P whenever the path has at least one reverse step or
d>1. In the remaining case P=2^t−1, and
t−log P=O(2^(−t)). Even a+1 such losses are negligible.
This proves (1).

## Combining the bounds

For rows with d≤D and t≤a^0.4 the sum of full log heights
is also at most a^(0.8+o(1)). On all the large-t rows with
d≤D it is at most (1+o(1))Σ t, by log d≤L^0.48. Thus (1)
and Binary16 give (2).

For a more local version keep from B* only the following costs.
At each p in B* include log p if it receives any packet from
an odd row outside B. Also include the log of every packet
entering p directly from 2 or through an unbroken path from
2 of unsplit unary rows outside B. Then the sum of these
costs is ≫a. To prove this, count each payment of Y by following
its whole unsplit unary path until first entering B, a split
or a sink. A direct payment to any stop is allowed. The
initial payment log is O(log y) in terms of its final packet
y by EightSteps. Stops in B* are covered explicitly; bounded
sinks and small-t stops in B outside B* have total incoming
log o(a). A large-t stop in B outside B* has only the whole
seed paths already bounded by (3). For split stops outside
B use the full split height bound of Binary16. Its right side
only needs the log radical of B reached by an arc from such
a split. Small-t members outside B* cost o(a), and the large-t
members outside B* cannot be reached by such an arc, since
all the powers on their reverse paths outside B are simple.
This proves the local claim. In particular transfers entirely
between B rows incur no direct cost in this version.

The general case of sizable incoming packets at the remaining
rows, or a substantial log radical on those reached from splits,
is open. The estimates are written deductions with the external
inputs cited above.

## Finite controls

For x=1000,10000,100000 the direct order test with SymPy found
67,470,3603 primes in Q respectively, and the integer lcm of
their q−1 had 220,1743,15776 bits. A separate integer replay
of every prefix and suffix with at most two steps through eight
and h in {0,1,2,7,23,61} verified all 31,974 identities
C+1=α2^h−γ. These do not test the asymptotic or geometric inputs.
