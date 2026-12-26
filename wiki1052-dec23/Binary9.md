# Identifying equal residues beyond bounded supplier rank

This note replaces the input patterns of [Binary8](Binary8.md)
by a partition according to **outgoing** payments. The two
counts can be very different. No bound on the number of independent
supplier patterns, seeds, or high returns is needed.

Here is one consequence. In a unitary perfect number n put
a=ν₂(n) and t_v=ν₂(v^e_v+1) for each odd prime v with e_v=ν_v(n).
Choose 3≤T≤a. Call all odd rows with t_v<T low and the others
high. Count **all** low rows, including those first reached
through high rows.

**Bounded threshold.** Suppose every nonzero payment to an odd
target is an integer multiple of a share with reduced denominator
at most K at that target. More precisely the common denominator
r_w at each target, defined below, must be at most K. Suppose
also every simple directed path among low rows has at most d
edges. If b is the number of distinct low payment values t_v,
then for large T

    b ≫_{K,d} (log log T)^(1/J),        J=1+K+…+K^d.

For an acyclic low graph the stronger bound b≫_{K,d} log log T
holds. In particular with bounded K,d,b the threshold T itself
is bounded. There is no assumption on a, the size of n, the
number of suppliers across the graph, or outdegree even among
low rows. Cycles are allowed. The sizes of the b values may
vary. Bounding each individual fractional denominator by a fixed
constant suffices, using their least common multiple as K.

The first sections give different comparisons based on identifying
equal residues. They include an elementary bound without a sieve
and a determinant test on only the rows reached before the first
high return. The [sieve argument](#sieve-and-closure-on-all-low-rows)
and [sink count](#bounded-simple-paths-allow-cycles-and-arbitrary-outdegree)
give the main result without any residue partition.

## Incoming packets and outgoing types

Set X_v=v^e_v. For every odd target w let g_w be the gcd of e_w
and the multiplicities ν_w(X_u+1) over **all** suppliers u,
including 2. Thus

    x_w=w^g_w,      r_w=e_w/g_w,      b_uw=ν_w(X_u+1)/g_w

are integral. In particular X_w=x_w^r_w. For the residue
argument it also suffices to take the gcd over just the binary
and low suppliers. The global gcd is used in the sieve argument.

At low v let k_v count outgoing copies to high rows, with
multiplicity. Each high q has odd exponent and q≡−1 modulo 2^T.
Consequently

    x_v^r_v + 1 ≡ 2^t_v (−1)^k_v ∏_{w low} x_w^b_vw
                                                  modulo 2^(T+t_v).  (1)

Suppose 4 does not divide r_v on low rows. Partition them into
classes so that the following data are identical within each class.

* The exact r_v and t_v, the parity of k_v, and x_v modulo 4.
* For each class B, the integer sum Σ_{w∈B} b_vw.

Write A(v) for the class of v. Take U to be the subspace of
vectors over the two-element field constant on every class.
Let M_vw=b_vw modulo two if r_v is even and 0 otherwise.
Then M preserves U. Assume

    I−M is injective on the quotient by U.                         (2)

This holds when the subgraph on even-r_v vertices with odd b_vw
is acyclic, since M is then nilpotent. It also holds if I−M is
invertible on the original space. The latter follows since its
restriction to the invariant subspace is then bijective.

**Residue lemma.** Within each class all x_v agree modulo 2^T.

Suppose they agree modulo 2^j with 2≤j<T. Choose one odd
representative value c_A per class and put
z_v=(x_v−c_A)/2^j modulo two. For odd r_v, subtracting (1)
at two vertices in the class shows that their powers agree
modulo 2^(j+1), hence the vertices' x values agree to that
precision as well. If r_v is even then t_v=1 and r_v/2 is odd.
In the difference of the left sides, after dividing by 2^(j+1)
and reducing modulo two, we get the difference of the two z
entries. The quadratic and higher terms vanish since 2j≥j+2.
On the right the constant terms agree by the class data, and
the corresponding difference is the difference of the entries
of Mz. The precision in (1) suffices even at j=T−1. This gives
(I−M)z in U, so z lies in U. Induct from the prescribed residues
modulo four.

For an acyclic low graph with depth at most d, internal outdegree
at most B, r_v≤K and at most b distinct t_v values, a bounded number of classes always
suffices. Starting at the bottom, record the displayed labels
and the multiset of pairs (child type, b_vw). Each b_vw≤r_w≤K.
There are finitely many choices recursively through d levels.
Repeated subgraphs and shared children require no extra labels.
The same reasoning applies to a graph restricted to low rows
reachable before the first high row, since no outgoing low
edge from that set is lost.

**Bounded depth allows all denominators.** Count depth in edges.
For the recursive classes of the last paragraph put
h=max(0, floor(log₂ K)−1). Within each class the x_v agree
modulo 2^P for

    P = T−(d+1)h,

whenever P≥2, even if some r_v are divisible by four. Indeed
two rows of the same type with child values matching modulo
2^j have matching r-th powers modulo 2^(j+t_v), for j≤T.
Their x values agree modulo four by construction. Lifting
therefore loses exactly ν₂(r) places on extracting the common
power when the values differ. Since t_v≥1, the net loss is
at most h at each level, starting at j=T at the bottom.
For fixed d,K this changes T by only a constant. Use P in
place of T in the residue bounds below for this extension.
The high rows still have their original threshold T.

## Two elementary consequences

Let s be the number of classes. The x_v are powers of distinct
primes, so at most s of them are below 2^T. The same holds for
X_v. In particular if N=log₂ n, the number of low rows is at
most s+N/T.

When the classes cover all low rows, one has

    T ≤ log₂(1+log₂(a+2)) + O_s(1).                                (3)

Here is a useful uniform gap. For at most s odd prime powers
from n the product of 1+1/X is strictly below two, since
the binary row is omitted. Its deficit is at least

    δ_s = 1 / (2 (4 max(1,s))^(2^s)).

In fact order the powers increasingly. For a prefix with product
of denominators V, its deficit is at least 1/V by integrality.
If the next power is ≥4sV, the remaining increase is at most
2s/(4sV), by telescoping the abundance factors. Otherwise V
increases to at most 4sV². Iteration proves the gap, also for
the empty list.

Use as prefix the low rows with x_v<2^T. Each other low class
has distinct x_v≥2^T in a single residue class. All high bases
q occupy the single class −1 modulo 2^T, starting at 2^T−1.
There are at most a+1 odd rows since Σ t_v=a+1. The sum of
reciprocals 1/X_v over the omitted odd powers is therefore
at most 2(s+1)(1+ln(a+2))2^(−T), by the harmonic sum. Include
also 2^(−a) and telescope as above to bound δ_s. This proves (3).

## A smaller determinant on the low graph

This version may use only the reachable low graph from 2 and
the restricted gcd. Let n_A count the rows of class A. Write
B_AB for the common sum of b_vw to class B at a vertex of A,
and f_A=Σ_{v∈A} b_2v. Every seed is low, since a high prime
is 7 modulo 8 and 2 has odd order there. We have

    n_B r_B ≥ f_B + Σ_A n_A B_AB.

Take any seed p. Put R=p^g_p and f'_A=f_A−[A=A(p)].
Use the equations in one variable per class

    y_A^r_A = 2^t_A (−1)^k_A ∏_B y_B^B_AB − 1.                     (4)

Let Δ be the order of the subgroup of ⊕_A ℤ/r_Aℤ generated
by f' and the rows of B. In particular Δ≤∏_A r_A. Then

    T ≤ Δ (1 + log₂ R + Σ_{v retained} log₂(2^t_v+1)).              (5)

For clarity the class sizes may diverge. The preceding inequality
on n_B r_B states that the matrix B_AB/r_B has weighted column
sums at most one with weights n_A, with deficits at the binary
inputs before the one packet is removed. Diagonal conjugation
by these weights gives the contracting matrix of
[Binary7](Binary7.md#cycles-without-deleting-internal-edges),
since every class is reachable. Thus the monic reductions (4)
give a free integral algebra with basis exponents below r_A.
As in [Binary8](Binary8.md#invariant-part-of-the-multiplication-matrix),
keep its Δ-dimensional zero grade for multiplication by

    R ∏_A y_A^f'_A − 1.

Choosing one representative x_v per class solves (4) modulo
2^T by (1) and the residue lemma. Evaluation of the multiplication
matrix has a left null vector modulo 2^T with entry one on the
constant monomial, since R times the indicated product equals
2^a+1 modulo 2^T. Thus its determinant is divisible by 2^T.
It is nonzero by algebraic integrality and R>1.

On any complex joint diagonal tuple write L_A=log₂ max(1,|y_A|).
Multiply the inequalities

    r_A L_A ≤ log₂(2^t_A+1)+Σ_B B_AB L_B

by n_A and sum. Cancellation bounds Σ f'_A L_A by
Σ n_A log₂(2^t_A+1). The determinant estimate follows by
multiplying the eigenvalue bounds on the restricted block.
The order of the supplier fraction group of the original
vertices does not enter (5).

For bounded s, r_v, t_v and ν₂(a), (5) gives T=O(√N).
Indeed choose the small-order seed from [Binary8](Binary8.md#consequences-at-all-automatic-cuts).
Its full binary input has log bounded by a constant times the
number of seeds, all retained. The bound s+N/T now gives
T=O(s+N/T). This excludes a gap above bounded low payments
ending at T≫√a in the sense T/√a→∞ under N=O(a), even when
the other low rows outside the reachable set are unrestricted.

## Sieve and closure on all low rows

Use the global g_v and all low rows. Suppose r_v≤K at every
target, including high targets. For the sieve we need only a
bound d on the number of edges in a strictly descending path
of low primes with g_v=1. These are edges from a larger base to
a smaller one. Neither a partition nor an outdegree bound is
needed. We claim, for Y≥3 and some c_K>0,

    Σ_{v low, g_v=1, v≥Y} 1/v ≪_{K,d} (log Y)^(−c_K).             (S)

Induct on descending height, the maximum length of such a path
from v. On a dyadic interval Z≤v<2Z, fix the exponent
e=e_v=r_v≤K. For primes l≤Z^κ in the progression

    l ≡ 1 modulo 2^max(2,1+ν₂(e)),

exclude the finitely many divisors of e. Here κ is a small
absolute constant. Each remaining l has a nonzero root class
of x^e≡−1 modulo l by cyclicity. It lifts to exactly one class
modulo l², by the nonzero derivative. An exact first-power
hit l∥v^e+1 forces l to be a low target because it is 1 modulo
four. It also forces g_l=1. Since l<v, that target has strictly
lower descending height.

Let E comprise the low g=1 primes in this n of strictly smaller
descending height than the current level. At height zero take
E empty. Inductively Σ_{l∈E}1/l is bounded uniformly in n.
At every sieve prime l≤Z^κ forbid the zero class modulo l.
At each progression prime as above outside E, also forbid
the chosen root class **except its single lift** modulo l².
All candidate v avoid these classes. The forbidden density is

    h(l)=2/l−1/l² at the enhanced primes, and 1/l otherwise.

This gives a count O_{K,d}(Z/(log Z)^(1+c_K)). To spell out
the sieve, use the squared divisor weights of
[Order5](Order5.md#the-sieve-with-every-root) on squarefree
indices D≤z=Z^(1/16), now with the forbidden set at each
prime read modulo l². For completeness set f(l)=h(l)/(1−h(l))
and extend both functions multiplicatively on the squarefree
support of primes through Z^κ. Write F=Σ_{D≤z}f(D). Under
the unrestricted product weights f(D), the mean log D is
Σ h(l) log l≤2 Σ_{l≤Z^κ} (log l)/l. Choose κ small enough
that this is at most (log z)/2 for large Z. Then
F≥(1/2)∏(1−h(l))^(−1) by Markov's inequality.

Use weights determined by Σ_{D≤z, u|D} λ_D h(D)=μ(u) f(u)/F
on this support. Inversion gives λ₁=1 and |λ_D|≤1/h(D)≤D.
Squaring the sum of λ_D over simultaneous forbidden hits gives
an upper bound for the indicator of surviving candidates. The
main term is Z/F by

    h(lcm(D,E')) = h(D) h(E') Σ_{u|gcd(D,E')} 1/f(u).

The interval-counting error before the weights for each pair
D,E' is at most lcm(D,E')² by the Chinese remainder theorem,
so the total error is O(z⁸). Finally the extra factor at an
enhanced prime in ∏(1−h(l)) is precisely 1−1/l. Removing E
costs a bounded factor. The fixed progression reciprocal estimate
in [Order5](Order5.md#prime-distribution-needed-for-the-targets)
and Mertens' estimate now give the claimed count, for instance
with c_K half the smallest reciprocal totient of the finitely
many moduli. Summing dyadically proves (S) at this height and
completes the induction. This uses only the fixed-modulus case
of the prime number theorem in arithmetic progressions.

### The high bases can be added in increasing order

The preceding claim and the convergent sum of 1/v² bound
the Euler product over all packets x_v=v^g_v except possibly
the high v with g_v=1. For the latter we have

    Σ_{q high, g_q=1} 1/q ≪_{K,d} 2^(−T)                          (6)

for sufficiently large T depending on K,d. This step uses the
actual divisibility, not an independence assumption on the primes.

For such q, e_q≤K is odd. At each odd p dividing q+1, lifting
gives ν_p(q^e_q+1)=ν_p(q+1)+ν_p(e_q), a multiple of g_p.
Thus

    q+1 = 2^t_q M/b,

where b divides e_q, and M is a product of packets p^g_p
on primes p<q. For an initial segment ending at Q in the
increasing list of these exceptional high bases, sum the
reciprocals using q≥(q+1)/2. The triple (t_q,M,b)
determines q, so enlarging the summation gives

    Σ_{q≤Q high, g_q=1} 1/q
        ≤ 2 Σ_{j≥T} 2^(−j) Σ_{b≤K} b
              · ∏_{p<Q} (1−p^(−g_p))^(−1)
        ≤ C_{K,d} 2^(−T) exp(2 Σ_{q<Q high, g_q=1} 1/q).

Only primes of n enter the product. If an initial sum first
exceeded one, its strict predecessor sum would be at most one,
a contradiction for large T. This proves (6). In particular
the entire reciprocal sum of high full powers is O_{K,d}(2^(−T)),
since the rest have e≥2 and base at least 2^T−1.

## Bounded simple paths allow cycles and arbitrary outdegree

Now suppose every simple path in the low graph has length at
most d. Under the hypotheses on r this implies the descending
condition used in (S). Each odd target w has at most K suppliers
since each pays at least x_w=w^g_w. On an odd arrow v→w,

    X_v ≥ (X_v+1)/2 ≥ x_w ≥ X_w^(1/K).

Thus every low row which reaches a high one has

    X_v ≥ (2^T−1)^(1/K^(d+1)).

Use a shortest such path, with at most d low-to-low edges.
The sum of reciprocals of these X_v is O_{K,d}(T^(−c_K)).
For exponent one use (S), and for higher powers use the bound
O(Y^(−1/2)) on the sum of reciprocals of distinct prime powers
≥Y with exponent at least two, splitting the bases at √Y.

Call the other low vertices closed here. Every odd edge leaving
a closed vertex ends at another closed vertex. Each such vertex
can reach a sink strongly connected component of the closed
graph in at most d steps. Reverse balls of radius d have size
at most J=1+K+…+K^d, by the bound on suppliers. In particular
each sink component has at most J vertices, and at most J closed
vertices can have paths to any fixed vertex of it. One may
choose one representative of each sink component, since a
simple directed path to that representative has length at most d.

In the acyclic case a sink is a single odd power X=2^t−1.
There are at most b possible sinks, where b counts distinct
low values of t. Thus at most Jb closed vertices occur.

In the cyclic case a sink component of size j≤J satisfies the
exact simultaneous system

    x_v^r_v = 2^t_v ∏_{w in component} x_w^b_vw − 1.

All r_v and b_vw are at most K. At least one vertex has
incoming supply from outside the component, counting 2 as
outside. Otherwise all its full powers together would be
supplied by the component, but each row pays strictly less
than X_v to odd targets in total product. Thus the matrix
b_vw/r_w has column sums at most one with a deficit reached
backwards from every column, by strong connectivity. The weighted
monic reduction of [Binary7](Binary7.md#contraction-and-an-integral-basis)
bounds the number of complex solutions by ∏ r_v≤K^j. Indeed
the quotient algebra is spanned by that many monomials, and
distinct solutions give independent evaluation maps by polynomial
interpolation.

For fixed j there are at most K^j (K+1)^(j²) b^j labelled
systems. The ordered tuples of x_v from different actual
components are distinct since the prime bases are distinct.
Hence at most O_{K,d}(b^J) closed vertices occur.

### Comparing the abundance gap

Let s be the count of closed vertices. Their product of
abundance factors has deficit at least δ_s as above. All
other factors increase it by at most twice their reciprocal
sum, which is O_{K,d}(T^(−c_K)) by (S), (6), the path bound
and 2^(−a)≤2^(−T). Consequently

    2^s log(4 max(1,s)) ≫_{K,d} log T,

so s≫_{K,d} log log T. Comparing with the two upper bounds
proves the claims for cyclic and acyclic low graphs.

The same gap argument can instead use boundedly many residue
classes from (2) if descending paths of low g=1 primes are
bounded. In that case take as prefix the low rows with x_v<2^T
and apply (S) above this threshold, without any condition on
the lengths of other simple paths.

The argument leaves open unbounded reduced denominators, long
paths and arbitrarily many distinct low payments. It does not
settle finiteness.

## Finite checks

In-memory exact checks with Python, SymPy and NetworkX on the five
known examples covered 20 eligible threshold cuts, of which 14 had
a cycle in the low graph. They tested the size bound along paths,
the sink equations and input deficit on 52 sink components,
the bound of J times their count on 174 closed vertices in all,
188 congruences (1) and four high-base lifting decompositions.
Only two examples have a≥3. A separate check for exponents
1 through 32 and eligible primes below 600 verified the unique
lift of one chosen root in 1,347 cases. The counting and sieve
arguments are written proofs and go beyond those tests.
