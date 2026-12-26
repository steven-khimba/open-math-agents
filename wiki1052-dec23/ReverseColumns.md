# A uniform bound for any fixed number of frequent primes

Use the return paths in [EndpointInterval](EndpointInterval.md).
For a unitary perfect n start at an arbitrary prime p dividing n,
put N=ν_p(n) log p and use binary logs. Take any paths back to p
with nonempty odd interiors, distinct bases across and within
interiors and no internal p. Every edge carries all copies of its
target in the preceding full power plus one. Write H=h log p for
the last payment of p^h on a path. Sum the logs of the ratios of
full interior powers to incoming payments to get J. Put

    B = N + 1_{p=2} − ∑H + 2J.

Fix 0<δ<1/2. Suppose at most k odd primes r≠p up to N^δ have
at least N^(1/2−δ) different simple odd suppliers, where a simple
prime occurs once in n. Set l=k+1_{p odd}. For each **fixed**
l≥1 there is c>0 depending on l such that for large N

    B ≫_{l,δ} √N (log N)^(1/(2l+2)) 2^(c√(log log N)).            (1)

If one of the l available odd primes is fixed, the factor
2^(c√(log log N)) can be replaced by (log N)^γ for some γ>0
depending also on that prime. This includes any fixed odd p.
For l=0 the earlier bound B ≫ √(N log N) applies.

In particular for paths from 2 the earlier near-equality case is
excluded for **every fixed positive k**. In the one-prime case
the fourth root of log N gains a factor growing faster than every
fixed power of log log N. This does not exclude large B. If
k varies, neither the constants nor the starting point in (1)
are uniform in k.

The first new step proves the covering estimate of
[EndpointCover](EndpointCover.md) for all finite alphabets. The
second uses that estimate even inside very short intervals. The
only logarithmic forms input is [Matveev's real product bound,
Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7).
The covering estimates themselves are elementary.

## 1. Read the transition matrix by columns

Let S be any fixed finite set of odd primes, possibly empty.
Letters o are all positive even integers supported on {2}∪S.
Read a word upwards from the last odd prime. Each letter sends
the current prime x to ox−1. For a modulus M use its units as
states. Let T_σ(x,y) sum o^(−σ) over letters with ox−1=y
modulo M, where 0<σ≤1. This is a finite matrix and its entries
are continuous near 1 by convergence of the finite Euler product.

Put D=lcm(r−1 : r∈S), with empty lcm 1. Choose any prime q
dividing 2^D+1. Then q is odd and outside S. Take M=q∏_{r∈S} r.
At σ=1 the sum in column y is exactly

    0 if y=−1 modulo q,     1 otherwise.                          (2)

Indeed q never divides o. At r∈S with y=−1 modulo r, the
exponent of r in o must be positive, with total weight 1/(r−1),
and the source residue x can be any of r−1 units. At the other
r the exponent must vanish and the source residue is unique.
These counts multiply by the Chinese remainder theorem. The
sum of 2^(−i) for i≥1 is one. This argument counts all letters,
including arbitrarily large ones.

### Every column can reach a zero column in reverse

Take a reverse step from y to any x with T₁(x,y)>0. Unless the
column is already zero, there is some choice of letter o and
source residues on S. Replacing o by 2^D o leaves these residues
valid and negates the resulting source modulo q. The choices on
S depend only on the current residues on S, so for a whole set
A of reachable residues modulo q sharing the same S coordinates,
we can use the same o and the same new S coordinates throughout.
The next reachable set then includes

    { ±a(t+1) : t∈A },    a=o^(−1) modulo q.

After one step we have a nonempty symmetric set A of nonzero
residues. If it misses −1, the displayed symmetric set is strictly
larger. Otherwise equality of cardinalities would imply A+1
is symmetric, so A is closed under t ↦ −t−2 as well as negation.
It would be closed under translation by 2, hence all of the prime
field, impossible. Thus −1 is reached in at most q steps.

In the transposed matrix this is a substochastic walk with a
positive chance of losing mass from every state by step q+1.
Consequently the maximum column sum of T₁^(q+1) is strictly
less than one. The same holds for some σ<1 by continuity.
Summing powers in blocks shows that

    ∑ admissible words w (∏_{o in w} o)^(−σ) ≤ C.                  (3)

Here admissible means realisable starting at some unit with all
iterates units. Counting each possible start separately only
increases the sum. The [Lean proof](ReverseColumns.lean) covers
the strict increase and the translation argument.

### Uniformity under changes of primes

For any fixed l there are σ<1, C and M₀ such that for every S
of size at most l there is a modulus M≤M₀ giving (3) with those
constants. To see this, fix a core S₀. Keep its modulus and
strict block contraction at some σ<1. Extra primes all larger
than M change the matrix in maximum row sum norm by at most

    (∑_{o on the core} o^(−σ)) (∏_{r extra}(1−r^(−σ))^(−1)−1).

With at most l extra primes this tends to zero uniformly as
their minimum grows. Finite dimensional continuity preserves
a strict block bound with at least half the old margin, and
the norms of the finitely many shorter powers stay bounded.
Thus (3) holds uniformly for all extensions by primes above
a threshold depending on the core and l.

Start at the empty core. If any remaining prime is at most
the threshold, adjoin one such prime and repeat. There are
finitely many children at every node and depth at most l.
Take maxima of the finitely many σ, C and moduli. Increasing
σ only decreases the weighted sums. This proves uniformity.
In particular no distribution theorem on primitive roots is
required.

## 2. Applying the estimate to actual paths

Let L→∞ with L=o(log N) and suppose B≤c₁√(NL) with c₁ small
as in [EndpointInterval](EndpointInterval.md#a-bound-on-the-weight-carried-by-any-one-u).
Keep its collection of simple paths of total H≥N/2, each
H≤√(14NL), with whole inputs and all remaining output factors
≤2^L. Omit paths meeting a base ≤max(M₀,2^L), then paths
having any remaining odd output prime other than p outside the
frequent list. Disjointness bounds the cost by

    O((M₀+2^L+2^L N^(1/2−δ))√(NL))=o(N).

The global list together with p if odd is an alphabet S of at
most l odd primes. Pad with unused odd primes if needed. Let
r be its smallest prime and w=log r. All reversed words are
admissible modulo the M obtained above.

Recall the endpoint coordinates from [EndpointCover](EndpointCover.md).
Along a path with interior primes Q₁,...,Q_s, write

    Q_i+1=o_i Q_(i+1) for i<s,      Q_s+1=u p^h.

Start P=1, R=2 and update (P,R) ↦ (Po,R+Po) at each o in
forward order. Set z=P u p^h/R. Then Q₁−1=P u p^h−R and

    Q_s+1=z x,   x=R/P=f_(o_{s−1}) ∘ ... ∘ f_(o₁)(2),
    f_o(t)=1+t/o,       1<x≤2.

For fixed z, distinct paths have distinct Q_s+1. Each such
integer is a power of 2 times a product of the l odd bases.
Fix the exponents of all odd bases except r. This costs
O_l(L^(l−1)) choices since u≤2^L, and if p is odd then
|h log p−log z|≤L+1. The exponent j of r lies in an interval
of length at most (L+1)/w. For each j the binary exponent is
unique by the half-open interval for x. Thus we need to count j
for which jw modulo 1 lies in a fixed translate of the set of
log x modulo 1.

## 3. Covering a small interval

For a reversed word prefix with product m the composed map is
t ↦ b+t/m. The number of prefixes with m≤D is O_l(D^σ) by (3).
Allow the point for stopping at each prefix. All next letters
with mo>D give a single interval of length 2/D since their
images lie between b+1/m and b+1/m+2/D. Hence O_l(D^σ)
intervals of length 2/D cover the full coordinate set, as in
[the earlier cover](EndpointCover.md#a-uniform-cover-for-the-coordinate).
The same bound works for the inner part remaining after a prefix,
because every subword is admissible from some state.

We need a local form. Suppose 0<η<1/4, m₀≥2 and m₀η≤1/4.
In an interval of length at most 2m₀η the coordinate set can be
covered by at most

    O_l(m₀^σ) · (2+lU)^(C_l(1+U/w)),    U=1+log(1/η),             (4)

intervals of length 2η. The same holds up to absolute factors
for log coordinates and arcs since log and its inverse are
Lipschitz on the ranges used. Here C_l is independent of η,w.

Indeed put D=1/(m₀η). Count prefixes of product m≤D whose
image of [1,2] meets the specified interval. At any fixed length
and fixed ordered list of odd parts of the letters, their image
intervals have disjoint interiors. At the first differing binary
exponent, [1+1/o,1+2/o] has disjoint interior from the other
interval because the letters differ by a factor at least two.
Common outer maps preserve this. Each interval has length ≥1/D,
so at most an absolute number meet the specified interval.
Lengths are ≤U and there are at most U/w odd prime copies.
Recording the length, then a position and prime for each copy,
bounds the prefix count by (2+lU)^O(1+U/w).

Allow stopping at such a prefix. All next letters with mo>1/η
fit in one interval of length 2η. For D<mo≤1/η, the letter o
has at most (1+U)^(l+1) choices by its exponents. Each remaining
inner word is covered by the global bound with scale 1/(moη),
at cost O_l(m₀^σ) intervals after scaling. This proves (4),
including all lengths, by using the first crossing of D.

## 4. A rotation even when the points cluster

We claim the count of j at fixed z and fixed other exponents is

    ≪_l L 2^(−c₂√(log L))                                        (5)

for some c₂>0. Put V=log L and choose a sufficiently small fixed
ε>0 depending on l. If w≥2^(ε√V), the length of the interval
for j suffices. Otherwise put α=w−floor(w) and Q=floor(√L).
By pigeonhole and fraction reduction there exist coprime integers
b,d with 1≤d≤Q, 0≤b≤d and 0<η=|dα−b|≤1/Q.

If d≥2^(ε√V), in each block of d consecutive j the points jα
are within 1/Q of a translated grid of mesh 1/d. Use the global
cover at scale d. Each arc of length O(1/d) contains O(1) points,
so we get O_l((L/d+1)d^σ), sufficient for (5).

If d<2^(ε√V), use [Matveev's theorem](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
on r/2^floor(w) and 2, with exponents d and −b. The product
differs from 1 by unique factorisation, and its distance from
1 is comparable to η. The log heights are O(w) and O(1), so

    U=1+log(1/η) ≪ w(1+log d).

Separate j by residue modulo d. Use blocks of m₀=floor(L^(1/4))
successive indices in each progression, allowing an incomplete
final block. Their points on the circle have spacing η on an arc
of length at most m₀η≤1/4 for large L. Apply (4) to that arc.
Every interval in the cover contains O(1) points. The logarithm
of the factor multiplying O_l(m₀^σ) in (4) is at most

    O_l((1+log d) log(2+lU))
        ≤ O_l(ε² V) + o_l(V)

for fixed ε, since log w and log d are ≤ε√V. Choose ε so the
factor is at most L^((1−σ)/8) for large L. The number of
blocks is O(L/m₀+d), hence the count is O_l(L^(1−(1−σ)/8)).
This implies (5). In particular extremely close approximations
by fractions with small denominators do not invalidate (5).

For any fixed available odd base, vary its exponent instead of
the smallest one. Its fixed w gives log d ≫_w log L by the same
Matveev estimate. The global grid count alone gives O(L^(1−γ₀))
for some 0<γ₀<1. No local estimate is needed in this case.

## 5. Summing the classes

At fixed order 2d of p modulo Q₁, different classes z have
H separated by at least (log N)/4 and H≤√(14NL)/(e/d).
These are the [spacing and collision estimates](EndpointInterval.md#a-bound-on-the-weight-carried-by-any-one-u)
for the retained whole paths. Summing over the positive integers
e/d gives O(NL/log N) total H per unit of class multiplicity.
By (5) the multiplicity is O_l(L^l 2^(−c₂√(log L))). At least
N/3 weight survived. Therefore

    L^(l+1) ≫_l (log N) 2^(c₂√(log L)).

Taking L=(log N)^(1/(l+1)) 2^(c₃√(log log N)) contradicts
this for 0<c₃<c₂/(l+1)^(3/2). Since L=o(log N), the only
assumption to reject is B≤c₁√(NL), proving (1).
For a fixed base replace the multiplicity by O(L^(l−γ₀)).
The same comparison with L a small multiple of
(log N)^(1/(l+1−γ₀)) proves the asserted power gain.

## Consequence for the unrestricted question

Along any sequence at 2 with B≤√a (log a)^o(1), where a=ν₂(n),
arbitrarily many frequent primes are necessary. More precisely,
for a fixed k≥1 even the scale √a (log a)^(1/(2k+2))
times any fixed power of log log a forces at least k+1 such
primes eventually. The older five-prime cutoffs no longer enter
this implication. The argument does not bound B from above or
control a growing number of frequent primes uniformly.

## Verification

Run `bash check_reverse_columns.sh` and
`python3 check_reverse_columns.py`. The [Lean output](ReverseColumns.log)
checks the finite-field expansion. [Exact tests](check_reverse_columns.py)
check column sums by summing periodic tails, reachability of zero
columns, symmetric subset expansion and separation of coordinate
intervals ([output](reverse_columns.log)). The matrix argument,
covers and asymptotic deductions are written proofs.
