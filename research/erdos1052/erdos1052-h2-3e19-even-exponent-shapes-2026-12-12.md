# Even binary exponents for the sole repeated component 3¹⁹

**Update.** The [completed 4 modulo 8 replay](erdos1052-h2-3e19-4mod8-replay-2026-12-12.md)
excludes the entire phase-two branch, including composite odd
indices. The earlier conditional bounds below record the route to
the calculation. The remaining even cases have a pure power of two
as binary exponent.

Let \(N\) be unitary perfect with \(3^{19}\) its only repeated odd
component. Write \(A=v_2(N)=km\), with \(k=2^t\) and \(m\) odd.
Using the existing prime-power layer obstruction, the possible even
exponents satisfy
\[
k\ge8\ \Longrightarrow\ m=1,\qquad
k=4\ \Longrightarrow\ m\text{ is prime}.
\]
The seed prime 5 excludes \(k=2\), since the repeated core already
supplies 5. The remaining even cases therefore have \(A=2^t\) or
\(A=4\ell\) for an odd prime \(\ell\).
[Pure prime-power layer obstruction](erdos1052-pure-prime-square.md#consequences-for-transfer-and-the-k2-branch)

## Cyclotomic layer abundance

The [fixed closure](erdos1052-h2-3e19-forced-terminal-2026-12-10.md)
leaves total abundance strictly below \(T=3^{14}/2^{22}\) and 14
copies of 3 for the binary forest. It forces terminal 17 and
fills the supplies at 7 and 31. For even \(A\), the binary seed
has no factor 3 and every prime dividing it is simple. Its
cyclotomic factors
\[
F_d=\Phi_{2d}(2^k)=\prod_{c\mid d}(1+2^{kc})^{\mu(d/c)}
\qquad(d\mid m)
\]
therefore have disjoint simple roots and descendant forests.
If \(K_d\) and \(J_d\) count the dyadic cost and copies of 3
supplied by the layer, its abundance is
\[
\rho_d=\frac{2^{K_d}3^{J_d}}{F_d}
       =\frac{2^{K_d-k\phi(d)}3^{J_d}}{R_d},\qquad
R_d=\prod_{c\mid d}(1+2^{-kc})^{\mu(d/c)}.
\]
The charges sum to 14. For \(d>1\) a prime power, the existing
obstruction gives \(J_d>0\) at \(k\ge4\).
[Layer budget identity](erdos1052-compressed-suppliers.md#the-budget-of-a-layer)

## Dyadic part at least eight

For \(k\ge8\), the sum of \(2^{-kc}\) over all positive odd \(c\)
is below \(1/255\). Applying the geometric product bound to
the numerator and denominator separately gives
\(254/255\le R_d\le255/254\). Intersecting the resulting bounds
for \(2^{K_d-k\phi(d)}3^{J_d}\) with \(\rho_d\in[1,T)\) leaves
only charges 0, 2, 7, 12 and 14. The corresponding scaled values
are \(1,9/8,2187/2048,3^{12}/2^{19},T\).

Two layers paying two copies each would have combined abundance
greater than \(T\). The only remaining positive charge
partitions are \(14\), \(7+7\) and \(2+12\).
Terminal 17 is present in a charged layer and is not a seed
root, because \(\operatorname{ord}_{17}(2)=8\) whereas the seed
orders have 2-adic valuation \(t+1\ge4\). Its parent is at least
67, since the first possible parent \(2\cdot17-1=33\) is
composite. The two vertices contribute at least
\((18/17)(68/67)\), exceeding the upper abundance of a
seven-copy layer. The factor \(18/17\) alone exceeds the
upper abundance of a twelve-copy layer.

In a two-copy layer, terminal 17 would spend the entire charge.
Every other terminal in that layer is an uncharged Mersenne
prime with odd index at least seven. The abundance of the
upward path from 17 is at most \((18/17)(68/66)=12/11\) by the
parent lower bound and telescoping. The excess path contributions
from all other terminals sum to at most
\(8/[3(2^7-2)]=4/189\), so the product of their path bounds is
at most \(189/185\). The whole abundance is below
\((9/8)(254/255)\), the lower bound for a two-copy layer.

Thus a single layer supplies all 14 copies. It is the initial
layer, whose factor \(2^k+1\) is 2 modulo 3 and therefore has
a prime root congruent to 2 modulo 3. If \(m>1\), one of its
prime divisors would index a second charged layer. Hence \(m=1\).

## Dyadic part four

The initial layer is exactly terminal 17, leaving 12 copies
of 3 and abundance below \(W=T/(18/17)=9034497/8388608\).
For any prime index \(\ell\mid m\), its normalized seed factor
is \(R_\ell=(1+16^{-\ell})/(17/16)\). Bounding \(R_\ell\) and
intersecting with \(\rho_\ell\in[1,W)\) leaves charge 0, 5 or
12. The prime-power layer obstruction excludes zero.

The verified collision ledgers and terminal-17 ladder exclude
every odd prime index below 353. Seventeen additional certificates
use listed seed or successor factors as discovery inputs. The
ordinary replay proves each used factor prime, checks the modular
seed condition and replays the successor collision. For index
251, a path from the 302-digit root \((2^{1004}+1)/17\) reaches
17, whose supply is already filled by the binary seed.
[Additional certificates](../../experiments/reports/h2_3e19_phase2_factor_collisions.json) ·
[FactorDB successor entry](https://factordb.com/index.php?id=1100000000291991241)

A five-copy layer
would therefore have abundance in
\[
[4131/4096-2^{-128},\,4131/4096).
\]
The exact abundance is \((4131/4096)/(1+16^{-\ell})\). The
exact replay excludes the interval with charge at most five,
omitting the fixed closure and 17. It visits 2,662 states and
its largest horizon is 428,888,961,391. Thus the first layer
for every prime divisor of \(m\) would spend all 12 available
copies. A second prime or higher prime power of the first
would require another charged layer. Finally \(m=1\) gives
\(A=4\), below the fixed closure's dyadic cost. This leaves
\(m=\ell\) with one twelve-copy layer.

~~~sh
python3 -B experiments/h2_3e19_layer_charges.py
~~~

The twelve-copy interval at phase two is still open. The
[cap-13 approach](erdos1052-h2-3e19-charge-replay-2026-12-12.md)
would bound all even exponents with \(k\ge8\) and exclude
all odd exponents, leaving this phase-two prime-index branch.

The native phase-two replay removes the isolated terminal 17
before generating prefixes, and requires abundance in
\([W/(1+2^{-148}),W)\) with a total charge of at most 12.
The verified prime-index exclusions give \(A\ge4\cdot353=1412\).
The running search uses the weaker lower bound 148 from the
indices through 31. The earlier supply bounds apply to
the remaining forest after subtracting the two copies supplied
by 17. This replay is in progress.

~~~sh
python3 -B experiments/h2_3e19_charge_replay.py \
  --native .cache_hargrave/h2-charge/native-wheel --phase-two \
  --cap 12 --minimum-a 148 --tight-tail --known-supply \
  --horizon 4722366482869645213695 \
  --refine-horizon 1496577676626844588240573268701473812127674924007423 \
  --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-phase2 --chunk-size 100
~~~

## Phase-two indices that require multiple seed roots

Let $A=4\ell$ and $Q_\ell=(16^\ell+1)/17$. If $Q_\ell$ is
prime it is a simple seed root. A congruence
$16^\ell\equiv-18\pmod p$ for a prime $p\ne17$ forces $p$ into
its successor, since $17(Q_\ell+1)=16^\ell+18$. For $p=17$
the corresponding test uses modulus $17^2$. The following
paths end at a prime whose supply is already filled.

| Residue of $\ell$ | Forced successor path |
|---|---|
| $3\bmod5$ | $11$ |
| $4\bmod9$ | $73\to37\to19\to5$ |
| $2\bmod17$ | $137\to23$ |
| $18\bmod29$ | $59\to5$ |
| $28\bmod33$ | $67\to17$ |
| $33\bmod34$ | $17$ |
| $26\bmod41$ | $83\to7$ |

The [replay](../../experiments/h2_3e19_phase2_quotient_residues.py)
checks each period, residue, prime and edge. The union covers
$3241/6400$ of the reduced residues modulo 20,010,870 by the
Chinese remainder theorem. Thus in those classes any candidate
needs at least two distinct roots of $Q_\ell$. The root 17 is
separate because $\ell\ne17$ and the binary seed supplies
only one copy of 17. Any other root has order $8\ell$ for 2,
and hence is $1\bmod16\ell$ by the quadratic character of 2.
The [Lean seed-order proof](../../experiments/UniformBound.lean)
proves this directly for every prime divisor of $Q_\ell$ when
$\ell$ is an odd prime other than 17. The order argument
uses the same finite-field method as
[the Beal cyclotomic lemma](https://wiki.lefttosolve.com/d/2431477).
Lean also proves that at least one root is $17\bmod32$.
Indeed, $Q_\ell\equiv17\pmod{32}$ and each root is either
1 or 17 modulo 32. That root cannot start with four bare
cost-one edges, since each such edge doubles its child's
predecessor and would give $q\equiv1\pmod{32}$.
In particular, at the first unresolved index $\ell=353$,
the quotient must have at least two distinct roots, each at
least $16\cdot353+1=5649$.

For the finite range $353\le\ell<1000$, base 3 is a Fermat
compositeness witness for all 98 quotients. A candidate at
any of those indices therefore requires at least two
distinct roots of $Q_\ell$.

~~~sh
python3 -B experiments/h2_3e19_phase2_quotient_residues.py --index-range 353 1000
~~~

## Every noninitial seed root has a child above 4095

If a root $q$ of $Q_\ell$ has no child above 4095, write
$q=2D-1$. The factor 2 has valuation one because
$q\equiv1\pmod{16\ell}$. The odd factors of $D$ are free
endpoints of the 4095-prefix and a power of 3 that fits its
remaining charge. Enumeration over 11,632 phase-two prefixes
gives 26,923 distinct candidates after the root's size and
modulo-16 restrictions. Factoring the odd parts of $q-1$
and checking $2^{4\ell}\equiv-1\pmod q$ leaves 45 pairs
$(\ell,q)$ and no uncertified index factorisations.

The exact abundance-gap replay excludes 44 pairs after reserving
each root and its entire forced subtree. The residual forest
omits those vertices and spends only its remaining copies of 3.
The last pair is $(421,6737)$, whose forced subtree is
$6737\to1123\to281\to47$ and supplies three copies of 3.
Together with terminal 17 this reserves five copies. The native
replay of the remaining forest, with cap nine and the earlier
supply bounds reduced by five, closes all 497 prefixes in
1,210,549 visits. This excludes index 421 entirely, since
6737 is a prime divisor of $Q_{421}$ and every completion
must include it. The same argument excludes every index
represented by the 44 other pairs. A seed root at any
remaining phase-two index must have a child above 4095.

If it has exactly one large descendant $p$, then
$q=2Dp-1$ and $p=2^hF-1$. Here $DF\le
S=8892252457982273569201$ by the same enumeration, since the
two sets of small children are disjoint. The root congruence
requires $2^hDF\equiv D+1\pmod8$. For $D\not\equiv7\pmod8$
this forces $h\le2$, so $q<8S$ and $\ell<S/2$. For
$\ell\ge S/2$, the one-descendant case requires
$D\equiv p\equiv7\pmod8$.

~~~sh
python3 -B experiments/h2_3e19_phase2_small_children.py --verify-subtrees
python3 -B experiments/h2_3e19_phase2_small_children.py \
  --native-421 .cache_hargrave/h2-charge/native-first-unresolved \
  --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-phase2-index-421
~~~

## A sole large descendant must have dyadic cost at least nine

Enumerating disjoint allocations to $D$ and $F$ at costs
$1\le h\le8$ gives 242,640 distinct root-and-child pairs before
the order test. The test leaves 895 index, root and child rows
with complete index factorisations. Reserving the exact forced
subtrees closes 893 by the abundance-gap replay. The remaining
native replays close index 189671 with root 15173681 in 199,988
visits, and index 10526941 with root 168431057 in 19,013 visits.
In both cases the reserved roots above 4095 need a smaller
reserved child, so they cannot reappear in the residual forest.

For all 45 pairs from the small-child replay and all 895
rows from the one-descendant replay, the root primality
and divisibility in $Q_\ell$ are certified. Together the
two replays exclude **940 distinct prime indices**. The
smallest six are 421, 36637, 54139, 106979, 135571 and
189671.

Thus a phase-two seed root with exactly one large descendant
has $h\ge9$ and $D\equiv p\equiv7\pmod8$. For a fixed prime
index $\ell$, the remaining costs can be tested using
$2^hDF\equiv D+1\pmod\ell$ and $h\le4\ell-24$ from the
dyadic cost of the fixed closure, terminal 17 and root $q$.
The finite replay tests all allowed costs from three up, and
returns no pairs at indices 353, 389, 419 and 421. At each
of the three still unresolved indices 353, 389 and 419,
every seed root therefore has at least two descendants
above 4095. The separate compositeness check forces at
least two roots, so each candidate needs at least six
distinct vertices above 4095.

~~~sh
python3 -B experiments/h2_3e19_phase2_one_descendant.py --max-cost 8 --verify-subtrees
python3 -B experiments/h2_3e19_phase2_one_descendant.py --index 353 389 419 421
~~~

The two separate native checks use the same script with
`--native`, `--case INDEX ROOT`, and distinct checkpoint directories.

## Joint bound on the phase-two prefixes

The [joint prefix replay](../../experiments/h2_3e19_phase2_joint_prefixes.py)
applies the disjoint path-start budget to all 11,632 phase-two
prefixes. It retains 3,678 prefixes, all containing 47 and 53.
The only sets through 127, after removing terminal 17, are
$\{47,53,71\}$, $\{47,53,71,107\}$, $\{47,53,71,107,127\}$,
$\{47,53,71,127\}$ and $\{47,53,107,127\}$. Every set supplies
at least six copies of 3 through 107, or eight with terminal
17 included. Screening the Mersenne starts and their first
three possible parent steps reduces the list to 3,267.
Applying the same parent bound to the other path starts
reduces it to 2,264. For a fixed odd part, if the first
possible start is $p$, the next is at least $2p+1$ and its
whole path contributes at most $1+1/p$. Thus bounding the
path from $p$ suffices for that odd part.

The unrestricted phase-two search runs with the joint upper
bound on the tail, a lower exponent $A=1412$ and the
independently checked supply bounds through $2^{96}$.
The [screened unrestricted replay](../../experiments/h2_3e19_phase2_unrestricted.py)
reuses exact matching closed checkpoints for 267 of the
2,264 prefixes and searches the other 1,997.

## Bounds from the number of large primes

The ordered tail cut used for ordinary abundance in the
[Erdős 470 proof](https://github.com/lefttosolve2/open-math-agents/commit/8068edd46ac7962f12cd7c30fafccd0eefcbdcf3)
transfers to unitary abundance with factors $(1+1/p)$.
For indices 353, 389 and 419, choose two of the required
seed trees and three high vertices in each. A tree with two
high children at the root has lower bounds $(P,P,2P^2-1)$,
where $P=4096$. With only one high child there is a chain
with lower bounds $(P,2P-1,4P-3)$. For a cap of $k$ high
vertices, the remaining $k-6$ positions have lower bound
$P$. Sort the bounds from each shape pair and take the
first distinct primes meeting them to bound the possible
abundance from above.

The corrected native search, with the earlier coarse form
of these growth bounds and only the three supply bounds
through $2^{38}$, $2^{50}$ and $2^{64}$, gives

| Cap on primes above 4095 | Prefixes | Visits | Unresolved |
|---:|---:|---:|---:|
| 6 | 3,026 | 278,921 | 0 |
| 7 | 3,822 | 653,174 | 0 |
| 8 | 4,627 | 1,429,056 | 0 |
| 9 | 5,427 | 2,928,528 | 0 |
| 10 | 6,223 | 5,612,230 | 0 |
| 11 | 7,011 | 10,121,772 | 0 |

The cap-ten and cap-eleven proofs extend to every remaining
prime index. The first ten or eleven distinct primes above
4095 bound growth without assumptions on the seed trees,
leaving respectively 7,840 and 8,649 prefixes. Each traversal
in the table tests every tree shape from its input prefixes.
The extra 1,617 cap-ten prefixes close in 1,954 visits, and
the extra 1,638 cap-eleven prefixes close in 1,910 visits.
Neither replay leaves unresolved states. Every remaining
phase-two candidate therefore needs at least twelve primes
above 4095.

~~~sh
python3 -B experiments/h2_3e19_phase2_vertex_cap.py \
  --native .cache_hargrave/h2-charge/native-inclusive-window \
  --vertex-cap 11 --all-tree-shapes
~~~

The [new R2 forest reduction](https://github.com/lefttosolve2/open-math-agents/commit/a6d4442311caff4a8474803e5356cd0542f6752f)
also gives a bound in the opposite direction. In the
subforest of primes at least $M$, each internal prime is
at least the product of its high children. Multiplying
these inequalities gives a product of high leaves at most
the product of high roots, hence at most $Q_\ell$. If
$R$ is the number of high roots, the number of nonlargest
children in this forest is therefore at most
$\lfloor\log_M Q_\ell\rfloor-R$. This separates high
branching from the remaining question about the length
and arithmetic of the unary chains.

## Large seed roots at the first open indices

The [phase-two progression sieve](../../experiments/h2_3e19_phase2_seed_floor.cpp)
checks each possible prime $q=16\ell k+1$ below the cutoff
by evaluating $2^{4\ell}$ modulo $q$. It discards multiples
of small primes, all below the smallest possible seed divisor.
It returns no divisors below $2^{42}$ at indices 353, 389 and
419. A Python control agrees on each of five progressions
through $2^{20}$ and recovers the forced divisor 6737 at
index 421.

~~~sh
c++ -O3 -std=c++17 experiments/h2_3e19_phase2_seed_floor.cpp \
  -o .cache_hargrave/h2-charge/native-phase2-seed-floor
for ell in 353 389 419; do
  .cache_hargrave/h2-charge/native-phase2-seed-floor "$ell" 0 42
done
~~~

The compositeness certificates imply that a candidate at any
of the three open indices needs at least two vertices above
this seed-root floor. The native search can reserve those
positions while bounding the growth of the remaining forest.
For $k$ slots left, $m$ of them reserved above $L$, and next
prime at least $p$, the reciprocal of the growth factor is at
least $1-(k-m)/p-m/L$. If only the reserved slots remain, the
next prime is at least $L$. The cap-twelve replay with these
obligations closes all 7,840 prefixes in 5,646,425 visits
with the conservative floor $2^{40}$. A candidate at any
of these three indices needs at least thirteen primes
above 4095.

~~~sh
python3 -B experiments/h2_3e19_phase2_vertex_cap.py \
  --native .cache_hargrave/h2-charge/native-late-vertices \
  --vertex-cap 12 --late-vertices 1099511627776 2
~~~

The largest root in a hypothetical phase-two completion
with at most twelve high vertices is above $2^{234}$.
Every seed root has a high child, the seed trees are disjoint,
and therefore there are at most six roots. Their product
$Q_\ell$ exceeds $2^{4\ell-5}\ge2^{1407}$. Deleting the
largest root preserves its children and all the earlier
supply obligations through $2^{64}$. This reduces the
twelve-vertex question to a replay with cap eleven in
which the lower abundance endpoint is divided by
$1+2^{-234}$. The cap-eleven replay closes all 8,649
prefixes in 10,123,682 visits. The same root-size bound
applies when there are at most thirteen high vertices,
since there are still at most six roots. The cap-twelve
replay with the widened interval closes all 9,438
prefixes in 17,252,540 visits. Neither replay leaves
unresolved states. Every remaining phase-two candidate
needs at least fourteen primes above 4095. For a cap of
fourteen high vertices there may be seven seed roots. Their
product exceeds $2^{1407}$, so the largest exceeds $2^{201}$.
The cap-thirteen replay allowing that root loss closes all
10,093 prefixes in 27,968,795 visits. The unrestricted
minimum is therefore fifteen primes above 4095.

~~~sh
python3 -B experiments/h2_3e19_phase2_vertex_cap.py \
  --native .cache_hargrave/h2-charge/native-inclusive-window \
  --vertex-cap 12 --all-tree-shapes --root-loss-power 234 \
  --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-phase2-cap12-after-root-deletion
~~~

For $\ell\ge2^{207}$ the cap-thirteen replay forces at least fourteen
large primes other than the seed roots. In increasing order
the roots satisfy $q_i\ge16\ell i+1$, and their number is
at most $4\ell$ since their product is $Q_\ell<2^{4\ell}$.
For $2^t\le\ell<2^{t+1}$, the sum of their reciprocals is
at most $(t+4)/(16\cdot2^t)$ by grouping the harmonic sum
into dyadic intervals. For $t\ge207$ this is below $2^{-203}$,
so removing all root rows loses a factor at most
$1/(1-2^{-203})<1+2^{-201}$. All roots are above $2^{64}$,
and their removal preserves the earlier supply obligations.

For $\ell\ge2^{67}$ the reciprocal sum is at most
$71/2^{71}$, so the total root loss is below $1+2^{-64}$.
The cap-twelve replay with this wider interval leaves one
numerical state in prefix 3629. It has used all twelve
large-vertex slots and all twelve copies of 3. Its numerator
is $2^{204}3^{12}$ and its denominator consists of six free
endpoints. Every deleted seed root pays exactly one dyadic
unit and must consume at least one endpoint. There can be
at most six deleted roots, so $4\ell\le204+23+6$, which
gives $\ell\le58$. This eliminates the last state in the
case under consideration and forces at least thirteen large
nonroot primes already for $\ell\ge2^{67}$.

The threshold improves to $\ell\ge2^{60}$ using the endpoint
budget. Each eligible prefix has at most ten free endpoints
and unused copies of 3 in total. Each later vertex raises
that total by at most one. A remaining forest with at most
twelve large vertices therefore has at most 22 resources
for the deleted roots. As $q_i\ge16\ell i+1$, their reciprocal
sum is below $H_{22}/2^{64}< (15/16)2^{-62}$ and the total
loss is below $1+2^{-62}$. The cap-twelve replay at that
loss reuses 8,038 prefixes closed in the wider interval and
replays the other 1,400. It finds seven saturated residual
states, all of which give $\ell\le67$ when the deleted roots
are restored with the endpoint and dyadic budgets.

~~~sh
python3 -B experiments/h2_3e19_phase2_vertex_cap.py \
  --native .cache_hargrave/h2-charge/native-mersenne-capture \
  --vertex-cap 12 --all-tree-shapes --root-loss-power 64 \
  --prefix-range 3600 3800 --record-vertices .cache_hargrave/h2-charge/phase2-loss64-tails.txt
~~~

## Bare cost-one paths at the first open indices

Suppose all high vertices in a seed tree form one path.
Allow the bottom prime $p=2^hD-1$ to have small children
and to supply copies of 3, but take each higher row to
have successor exactly twice its one child. After $k$ such
edges the root is $q=2^k(p-1)+1$. Hence $\ell\mid p-1$,
and the full dyadic payment gives $h+k\le4\ell-23$.

The [bare-path replay](../../experiments/h2_3e19_phase2_bare_chain.py)
checks 108,110 possible bottom odd parts $D$. It solves
$2^{h-1}D\equiv1\pmod\ell$, uses the first forced composite
row modulo each small prime to bound $k$, and tests the
remaining roots directly against $Q_\ell$. It performs 1,653,
1,802 and 1,845 seed-division checks at indices 353, 389 and
419 respectively. All three tests return zero.

An exact replay also excludes paths with one exceptional
bare edge of cost $e\ge2$. If $x$ is the prime below that
edge, its parent is $y=2^e x-1$ and $v_2(y-1)=1$. At
least three cost-one edges must follow it on the route
to the root. The resulting four consecutive primes in the
sequence $1+2^j(y-1)$ force $y\equiv1\pmod{15}$.
The root condition also gives $y\equiv1\pmod\ell$.
The [single-jump replay](../../experiments/h2_3e19_phase2_single_jump.cpp)
uses $2^{e-1}x\equiv1\pmod{15\ell}$ to find the possible
jump costs. It runs 650,106, 720,527 and 779,734
seed-division checks at 353, 389 and 419, with zero
surviving trees. An independent Python enumeration agrees
on all 81 tests in the control sample.

Consequently, a seed tree with at most five high vertices
at those indices must fork or have a row above the bottom
with another odd successor factor. A bare path would need
at least two exceptional edges and three further cost-one
edges above the highest of them, so at least six high vertices.

~~~sh
python3 -B experiments/h2_3e19_phase2_bare_chain.py 353 389 419
c++ -O3 -std=c++17 experiments/h2_3e19_phase2_single_jump.cpp \
  $(pkg-config --cflags --libs gmpxx) -o .cache_hargrave/h2-charge/native-phase2-single-jump
python3 -B experiments/h2_3e19_phase2_bare_chain.py \
  --single-jump-native .cache_hargrave/h2-charge/native-phase2-single-jump 353 389 419
~~~

## Connection to the R2 completion test

Desk note #2464619 points to R2.H2, which fixes an odd powerful
core $c$, takes $b=2^ac$ and its unitary divisor sum $u$, and
tests a set $S$ of distinct odd primes coprime to $b$ using
\[
u\prod_{p\in S}(1+p)=(2b)\prod_{p\in S}p.
\]
For $n=b\prod_{p\in S}p$, the disjoint prime supports make the
left side the unitary divisor sum of $n$. Thus the balance
itself gives a unitary perfect number with that core. The
converse direction, including the prime support bound and
the four-prime minimum for $a\ge5$, is the reduction's
decomposition theorem.
[Upstream R2 reduction](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/Erdos1052.erdos_1052.R2.lean)

For an odd prime outside $b$, the valuation of the left side
is one if the prime belongs to $S$, and zero otherwise. A prime
supplied by $u$ or by a selected successor is forced. Two
supplies to that prime contradict the completion equation.
Conversely, a selected prime must have a supplier, either $u$
or a successor at another selected prime. A successor edge
points to a smaller prime, since an odd prime divisor of
$q+1$ is at most $(q+1)/2<q$ for odd prime $q$.
This gives the forest used by the collision replays directly
from the R2 equation. In Lean, `mem_iff_seedClosure` proves that
$p\in S$ exactly when $p$ is reached from a prime divisor of
$u$ by following successor factors outside $2b$. If a selected
prime were missing from the closure, the largest such prime
would need a larger selected supplier, which already belongs
to the closure. The theorem `no_completion_of_reached_collision`
then rules out the balance whenever two distinct reached rows
supply the same prime outside $2b$. Both theorems check with
only Lean's standard axioms.
[CompletionForest.lean](../../experiments/CompletionForest.lean)

Bounding $a$ for the sole repeated component $3^{19}$ would
therefore prove the $c=3^{19}$ instance of R2.H2. R2.H2 still
requires the other fixed cores, and R2.H1 supplies the uniform
bound on which cores have to be considered.

## The first fork below a single seed root

Suppose the whole quotient is a single prime root
\(Q_a=(16^a+1)/17\) with \(a=\ell\). Count depth from zero at
that root. As long as its descendants form a single path, the next
vertex is the odd part of the current prime plus one. The four
successive dyadic costs are \(1,1,1,5\), giving the successive
odd offsets \(1,9,13,15,1\) in the numerators
\(2^{4a-H}+b\) over 17. Here \(H\) is the dyadic cost so far.
The fourth odd part is exactly \(Q_{a-2}\). Each odd part
is 1 modulo 3 since \(Q_a\equiv1\pmod3\) and all four costs are
odd. Its odd factors therefore have multiplicity one in a candidate.
All these odd parts exceed 241 during the first two blocks.

If \(\ell\equiv2\pmod3\), then \(3\mid\ell-2\).
If \(\ell\equiv1\pmod3\), then \(3\mid\ell-4\).
For either odd multiple \(m\) of 3, \(16^3+1=17\cdot241\) divides
\(16^m+1\). Thus 241 divides the fourth or eighth odd part,
respectively. The preceding prime cannot appear, because it would
force the simple prime 241, whose successor \(242=2\cdot11^2\)
oversupplies 11. Consequently the first branching vertex lies at
depth at most two or six, respectively. It has at least two distinct
odd children. Its size exceeds \(Q_\ell/4\) in the first case
and \(Q_\ell/1024\) in the second.

The certified residue table for the alternative of multiple seed roots
now covers 23 classes. Its covered fraction of the reduced residues is
\(72702036303792849328248692887/132597874185207989193932800000\),
about 54.83%. This is coverage of the index classes for which a
single root is impossible. [Residue certificates](../../experiments/h2_3e19_phase2_quotient_residues.py)

## What the endpoint product modulo 1024 detects

The complete endpoint product must satisfy \(17D\equiv1\pmod{1024}\).
For a unary extension of cost \(h\) the new endpoint is
\(2^h x-1\). From bottom to top the costs \((1,1,5,1,1,1)\)
send every odd starting residue to \(17^{-1}\pmod{1024}\).
A reverse finite-state search also tracks the cumulative cost modulo
eight and enforces coprimality with \(3\cdot5\cdot7\cdot17\) on
every added row. It merges the available endpoints and unused copies
of 3 in one row. All 2,264 screened prefixes have modular continuations.
Of these, 1,788 use the merge directly and 476 use one extra
Mersenne prime leaf. That optional leaf preserves the strict upper
abundance bound. Adding multiples of 24 to the merge cost makes
the subsequent growth arbitrarily small without changing the tested
residues. Primality of the extensions, the lower abundance bound
and the exact seed equation still constrain actual forests.
[Unary residue replay](../../experiments/h2_3e19_phase2_unary_residues.py)

## At least five leaves above 4095

Call a prime above 4095 a high leaf if all its children lie at or
below 4095. This includes Mersenne primes. Construct the forest in
increasing prime order. A high row consumes a leaf slot exactly when
it takes no high child. Once added, its status as a leaf is permanent.

Let \(s\) be the number of unused slots and \(e\) the number of free
high endpoints. The remaining rows can be partitioned into at most
\(s+e\) paths. Each row having a high child chooses one such child.
Every path then starts at a new leaf or above a distinct existing high
endpoint. If the next prime is \(p\), the path growth is at most
\((p+1)/(p-1)\) by telescoping since each parent is at least twice
its child minus one. For current abundance \(R<L=W/(1+2^{-1412})\),
Bernoulli's inequality gives
\[
  1-2(s+e)/(p+1)\le ((p-1)/(p+1))^{s+e}\le R/L.
\]
Thus \(p\le 2(s+e)L/(L-R)-1\). This finite ceiling is recalculated
after each row, allowing arbitrarily long paths, arbitrary remaining
3-charge and arbitrary subsets of small endpoints on each row.

The native replay starts on all 11,632 raw prefixes. For a cap of
four leaves it visits 4,594,190 states with zero entries into the
target interval. With the optional tighter resource bound disabled,
the one- and two-leaf native runs agree with the Python recurrence
on all raw prefixes at 14,778 and 64,509 visits respectively.
The three-leaf native run with that bound disabled closes in 530,654
visits. This proves at least five high leaves for the phase-two family.

~~~sh
python3 -B experiments/h2_3e19_phase2_high_leaves.py --leaf-cap 4 \
  --native .cache_hargrave/h2-charge/native-high-leaves \
  --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-high-leaves --jobs 2
~~~

The five leaves already occur through \(B=2^{96}\). Indeed, truncate
a putative solution at \(B\) and suppose there are at most four high
leaves below that cutoff. There are then at most four free high
endpoints, since each has a different high leaf below it (possibly
itself). The number of free small endpoints plus unused copies of 3
is at most ten, the maximum across the original 11,632 prefixes.
The standard tail bound with 14 resources therefore applies. Divide
the lower target by
\[
 ((B+2)/B)^{14}(2^{97}-2)/(2^{97}-6).
\]
The truncated forest must meet this relaxed target. Replaying with
the additional option `--through-power 96` gives 11,632 starting
prefixes, 4,594,190 visits and zero unresolved states. The search
allows rows above the truncation point as well, so it contains every
truncated candidate. All children of a retained row are smaller, hence
truncation preserves its leaf status.

For \(r\) seed roots and \(d_p\) high children of a high vertex \(p\),
counting edges gives \(r+\sum_p\max(d_p-1,0)\ge5\). In particular,
a single root requires at least four units of branching, where a
binary fork contributes one and a ternary fork contributes two.

## Leaves that consume a small endpoint or a copy of 3

A non-Mersenne high leaf has an odd factor in its successor.
Each such row consumes at least one unused copy of 3 or one free
small endpoint. Each resource can be spent only once, so the raw
prefix bound of ten limits the number of these leaves to ten.
The Mersenne leaves can be treated separately with no cap.

For next prime at least \(p\), a new Mersenne path starting at
\(2^h-1\) has reciprocal abundance at least \(1-2/2^h\).
Only one such path can start at each exponent. Summing over
\(h\ge\lceil\log_2(p+1)\rceil\) costs at most \(4/(p+1)\).
Thus the same finite next-prime ceiling applies with \(s+e+2\)
in place of \(s+e\), where \(s\) now counts unused non-Mersenne
leaf slots and \(e\) includes every free high endpoint. The search
permits further Mersenne starts even after every slot is used.

The native replay excluding at most one non-Mersenne high leaf
visited 392,408 states over all 11,632 starting prefixes with
the optional resource refinement disabled. No state attained
the required interval. Hence at least two of the high leaves
consume small endpoints or copies of 3.
[Leaf replay](../../experiments/h2_3e19_phase2_high_leaves.py)

The separate Python recurrence on all raw prefixes visits 392,579
states. Disabling both the general ceiling and the general reach test
in a native control build reproduces those 392,579 visits exactly.
The extra 171 states in this control also give zero interval entries.

## Restoring a deleted set of roots

Write \(D\) for the residual endpoint product, \(c\) for the unused
copies of 3, \(K\) for the residual dyadic cost and \(r\) for the
number of deleted roots. A necessary condition for exact restoration is
\[
  4\ell=K+23+r,\qquad
  D3^c\equiv1\pmod{8\ell},\qquad D3^c\equiv9\pmod{16}.
\]
In fact the roots partition the endpoints and the unused copies of 3
among their odd successor parts \((q+1)/2\). Each is 1 modulo
\(8\ell\). An odd number of roots are 17 modulo 32, so an odd number
of those successor parts are 9 modulo 16 and the others are 1.
Every root consumes a distinct high endpoint by the earlier small-child
exclusion. In particular at most twelve roots can be removed if the
residual forest has at most twelve large primes.

For roots \(q_i=1+16\ell a_i\), coprimality with 105 restricts the
distinct positive multipliers \(a_i\). For each of the 48 units modulo
105 take the first twelve admissible multipliers. The largest sum of
their reciprocals is \(10099/4368\). Thus for
\(\ell\ge41,650,048,202,211,209\) the reciprocal sum of the roots
is below \(1/(2^{58}+1)\). Their combined abundance is below
\(1+2^{-58}\). The roots exceed \(2^{50}\), so the supply conditions
through that cutoff survive deletion.

## Stronger leaf restrictions

The five-slot replay completed over all 11,632 raw prefixes with
31,760,626 visits and zero unresolved states. Every candidate therefore
has at least **six high leaves**. In the single-root case this requires
at least five units of branching among high vertices.

The replay allowing arbitrarily many Mersenne leaves and at most
two non-Mersenne leaves completed in 10,148,819 visits on all 11,632
raw prefixes with zero unresolved states. Thus at least **three**
high leaves must consume a small endpoint or a copy of 3.

The five-leaf location bound improves from \(2^{96}\) to \(2^{66}\).
Truncation at \(2^{64}\) left four interval hits in the same 250-prefix
chunk. The other 11,382 prefixes close for every narrower interval.
Replaying the 250 at \(2^{66}\) closed all of them in 697,375 visits.
This bound applies to five of the six required leaves.

~~~sh
python3 -B experiments/h2_3e19_phase2_high_leaves.py --leaf-cap 5 \
  --native .cache_hargrave/h2-charge/native-high-leaves \
  --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-high-leaves
python3 -B experiments/h2_3e19_phase2_high_leaves.py --leaf-cap 2 --free-mersenne \
  --native .cache_hargrave/h2-charge/native-free-mersenne \
  --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-high-leaves
python3 -B experiments/h2_3e19_phase2_high_leaves.py --leaf-cap 4 --through-power 66 \
  --reuse-through-power 64 --native .cache_hargrave/h2-charge/native-high-leaves \
  --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-high-leaves
~~~

## Bounding the index by the number of large nonroots

**If there are at most twelve nonroot primes above 4095, then
\(\ell\le99,671\).** The following argument applies for every fixed
cap \(n\) on their number. It uses no upper bound on the sizes of
these primes.

Take the complete prefix through 4095 with free endpoint product
\(D\), remaining charge \(c\), and dyadic cost \(K\). The earlier
small-child exclusion ensures that each of the \(r\) roots has a
distinct high child, so \(r\le n\). Each root pays one dyadic unit.
Sort the high nonroot dyadic costs as \(h_1\le\cdots\le h_m\),
where \(m\le n\). Put \(S_j=\sum_{i\le j}h_i\). Then
\[
  4\ell=23+K+r+S_m.
\]

Write the roots as integer expressions by substituting the high
nonroot rows recursively. Each row has form
\(2^h3^b\prod x_i-1\). Across the forest each free low endpoint
is used exactly once, and the sum of the remaining charges is \(c\).
For \(j<m\), replace the dyadic multipliers of the last \(m-j\)
nonroots by zero, leaving the other rows intact. Call the resulting
root product \(P_j\). Every substitution preserves the product modulo
\(2^{h_{j+1}}\), including in a tie. Hence
\[
  2^{h_{j+1}}\mid17P_j-1
\]
by the exact seed equation. The right side cannot vanish for an
integer \(P_j\).

A replaced row evaluates to \(-1\). Every retained row remains odd
and nonzero, and the absolute value of its product term before
subtracting one is at least two. Subtraction therefore costs at
most a factor of \(3/2\) in absolute value. A root costs at most
three including its dyadic multiplier. Multiplying the row bounds
and allowing factors from discarded subtrees only enlarges the bound,
so
\[
  2^{h_{j+1}}\le 17D3^{c+n+j}2^{S_j-j}+1.
\]
Write \(b(x)=\lfloor\log_2 x\rfloor+1\). As \(S_j\ge j\),
one may use \(U_0=0\) and
\[
  U_{j+1}=2U_j+b(17D3^{c+n+j})-j.
\]
Then \(S_m\le U_n\) for the caps below. In general the recurrence
is increasing for \(0\le j<n\) because \(3^n>2^j\).
Maximising \(\lfloor(23+K+n+U_n)/4\rfloor\) over the 11,632 raw
prefixes gives the following bounds. Direct summation of the recurrence
with weights \(2^{n-1-j}\) reproduces each bound on every prefix.

| Maximum high nonroots | Maximum prime index |
|---:|---:|
| 12 | 99,671 |
| 13 | 202,087 |
| 14 | 411,049 |
| 15 | 833,200 |
| 20 | 28,759,463 |

[Arithmetic replay](../../experiments/h2_3e19_phase2_root_loss.py)

The earlier deletion replay at loss \(1+2^{-58}\), keeping only
supply conditions through \(2^{50}\), checked 9,438 prefixes in
17,250,026 visits. Of its 46 interval hits, 43 exhaust every slot
and three leave one slot. Applying the same substitution to the
remaining slot and the dyadic budget to the saturated cases gives
a maximum index of 131, below 353. These counts refer to the
root-deleted interval. The bound from the full prefix above supersedes
the large-index threshold from that replay.

## Seven high nonroots through 2^64

The same loss-58 replay has a second interpretation. Truncate the
complete forest at \(B=2^{64}\), retaining any seed roots below that
cutoff. Suppose at most twelve vertices in \((4095,B]\) remain.
There are at most 22 resources since the initial bound is ten and
each row adds at most one. The tail factor is at most
\[
 ((B+2)/B)^{22}(2^{65}-2)/(2^{65}-6)<1+2^{-58}.
\]
The retained forest obeys the supply requirements through \(2^{50}\)
and therefore lies in the interval of the loss-58 replay. This use
of the replay relies only on its numerical interval, vertex cap
and supply requirements. It uses no root-deletion hypotheses.

The raw records have the following counts. A root must be a free
endpoint above 4095 congruent to 1 modulo 16. Of the 46 records,
42 have twelve high vertices and zero such endpoints, one has
twelve and one such endpoint, and three have eleven and zero.
All 46 thus contain at least eleven high nonroots. If instead at
least thirteen high vertices are retained, every retained root
has a distinct retained high child, giving at least seven nonroots.
This proves the stated bound in either case.

The first high vertex is a leaf. It is below \(2^{26}\) by applying
the ten-resource tail bound to the largest raw prefix abundance.
The same leaf replay used above, with finite cutoffs, gives

| Maximum leaves tested | Cutoff | Visits | Unresolved |
|---:|---:|---:|---:|
| 1 | \(2^{38}\) | 14,778 | 0 |
| 2 | \(2^{52}\) | 64,509 | 0 |
| 3 | \(2^{62}\) | 530,579 | 0 |

All leaf tests used the 11,632 original raw prefixes. Every high
leaf is a nonroot. Since \(2^h\mid p+1\), an odd prime below
\(2^t\) has cost at most \(t\). Thus the first seven sorted costs
are bounded termwise by \((26,38,52,62,64,64,64)\).
In the index recurrence take the minimum of each such bound and
the increment previously allowed. Maximising again over all prefixes
gives the following conditional ceilings.

| Maximum high nonroots | Upper bound on the index |
|---:|---:|
| 12 | 3,767 |
| 13 | 7,559 |
| 14 | 15,177 |
| 15 | 30,448 |
| 20 | 990,631 |

To reproduce the interval records, run the cap-twelve replay with
the following options, using the same binary for both calls.

~~~sh
python3 -B experiments/h2_3e19_phase2_vertex_cap.py --vertex-cap 12 \
  --all-tree-shapes --root-loss-power 58 --supply-through-power 50 \
  --native .cache_hargrave/h2-charge/native-mersenne-capture \
  --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-phase2-cap12-loss58-supply50
python3 -B experiments/h2_3e19_phase2_vertex_cap.py --vertex-cap 12 \
  --all-tree-shapes --root-loss-power 58 --supply-through-power 50 \
  --native .cache_hargrave/h2-charge/native-mersenne-capture \
  --reuse-wider-power 58 --reuse-wider-dir .cache_hargrave/h2-charge/checkpoint-phase2-cap12-loss58-supply50 \
  --record-vertices .cache_hargrave/h2-charge/restore58.txt
python3 -B experiments/h2_3e19_phase2_root_loss.py .cache_hargrave/h2-charge/restore58.txt
~~~

## Nine high nonroots through 2^80 and eleven in total

Truncate the forest through \(B=2^{80}\). Suppose at most eight
high nonroots occur through this cutoff. Each retained root has a
distinct high child, hence there are at most sixteen high vertices.
In the retained forest every free high endpoint is above a distinct
high leaf (possibly itself), and every such leaf is a nonroot.
Thus at most eight high endpoints are free. The earlier bound of
ten on free small endpoints plus unused copies of 3 still applies.
Divide the lower target by
\[
 ((B+2)/B)^{18}(2^{81}-2)/(2^{81}-6)
\]
to cover all later growth. The supply requirements through
\(2^{38},2^{50},2^{64}\) are preserved.

During increasing enumeration, roots already encountered must still
be free endpoints at least \(16\cdot353+1\) and congruent to
1 modulo 16. Subtracting at most eight such endpoints from the
number of high vertices already selected gives a lower bound on
the nonroot count. The truncated replay prunes when this exceeds
eight. It permits extra rows beyond the truncation point and does
not enforce the final dyadic sum on a truncated forest.

All 2,264 screened prefixes closed in 22,901,597 visits, with no
unresolved states and no refinements. Hence at least nine high
nonroots occur through the cutoff.

~~~sh
python3 -B experiments/h2_3e19_phase2_unrestricted.py \
  --native .cache_hargrave/h2-charge/native-truncated-nonroots \
  --nonroot-cap 8 --through-power 80 \
  --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-nonroot8-80 --jobs 2
~~~

The first nine sorted costs now sum to at most
\(26+38+52+62+64+64+64+80+80=530\). Across the 11,632 raw prefixes
the maximum \(K\) is 54 and the maximum \(17D3^c\) is
\(151168291785698650676417\), denoted by \(M\).
If there are at most ten high nonroots, the tenth cost, when present,
is at most \(530+b(M3^{19})-9=629\).
Thus \(4\ell\le23+54+10+530+629=1246\), giving
\(\ell\le311\), contrary to \(\ell\ge353\).
Every candidate needs **at least eleven high nonroots**.

More generally, an independent upper bound for the sum at cap \(n\ge9\)
is
\[
  530\cdot2^{n-9}+\sum_{j=9}^{n-1}
  2^{n-1-j}\bigl(b(M3^{n+j})-j\bigr).
\]
This and the per-prefix recurrence give identical index ceilings.

| Maximum high nonroots | Index ceiling |
|---:|---:|
| 10 | 311 |
| 11 | 627 |
| 12 | 1,261 |
| 13 | 2,531 |
| 14 | 5,081 |
| 15 | 10,192 |
| 20 | 330,151 |

## Excluding eleven high nonroots by counting small seed trees

The preceding ceiling for eleven high nonroots is 627. Consider the
forest through \(2^{64}\), counting high primes from 4096 upwards.
If at most nine high nonroots occur there, the loss-58 records force
at least thirteen high vertices, hence at least four seed roots at
or below this cutoff. Their descendant trees are disjoint and every
descendant also lies below the cutoff.

Give a root weight one per high descendant, one per free small
endpoint consumed by its tree, and one per copy of 3 spent by its
tree above 4095. The root itself is omitted. Across these four trees
the weight is at most \(9+10=19\). Some root has weight at most four.
Each root has at least one high descendant.

The [small-tree enumeration](../../experiments/h2_3e19_phase2_light_roots.py)
assigns a submultiset of the prefix resources to this tree. For a
forest of zero high descendants the only product is that of its
assigned resources. Otherwise choose a high child, split the resources
and the vertex count between its tree and the remaining forest, and
multiply their products. To construct a nonroot tree with child
product \(d\), try every prime \(2^h d-1\) in the high range. The
root itself must be \(q=2d-1\), with \(16\ell\mid q-1\) and
\(16^\ell\equiv-1\pmod q\). This covers all branchings and even
allows duplicate high primes across subtrees, which only adds cases.

For one through four high descendants the enumeration checks
1,668, 1,064, 117 and 10 prime root allocations, respectively,
after the modulo-16 restriction. None satisfies the seed test at any
of the 44 prime indices from 353 through 627. Thus at least ten high
nonroots occur through \(2^{64}\) under the eleven-nonroot hypothesis.

The first ten sorted costs sum to at most
\(26+38+52+62+6\cdot64=562\). The eleventh is at most
\(562+b(M3^{21})-10=663\). Hence
\(4\ell\le23+54+11+562+663=1313<1412\).
This excludes eleven high nonroots.

~~~sh
python3 -B experiments/h2_3e19_phase2_light_roots.py --weight 4 --max-index 627
~~~

## Distinct prime rows and the next index ceiling

The [cost packing replay](../../experiments/h2_3e19_phase2_cost_packing.py)
uses the nine established size cutoffs in order. At a cutoff \(2^t\),
any row whose cost exceeds \(t-12\) has odd successor part below
4096. It is necessarily a high leaf, so its odd part is the product
of a subset of the free small endpoints and unused copies of 3.
Generate all these rows, discarding only candidates that fail a
strong probable-prime test. Relax the resource constraints by
permitting reuse of their inputs, but keep the primes distinct.

Choose the highest-cost remaining eligible row at each increasing
cutoff, using a fresh placeholder of cost \(t-12\) if there is no
better row. This is an upper bound by exchange. If a desired row
is already allocated to a later slot, swap the displaced row into
that later slot, whose size bound is at least as large. Any row that
falls below the cost threshold of its new slot can instead use that
slot's placeholder. When a desired row is unallocated, replacing the
current row only increases the objective. This bounds the sum of the
nine smallest costs since the nine primes in increasing size order
form an admissible choice before relaxation.

The maximum sum is 472. Applying the remaining dyadic recurrence
separately at each prefix gives ceilings of 555, 1,117, 2,243 and
4,505 at caps 11, 12, 13 and 14 respectively. The eleven-nonroot
proof above uses the weaker ceiling 627 and is independent of this
extra enumeration.

## Excluding twelve high nonroots

Suppose there are twelve high nonroots. The nine-location recurrence
gives \(\ell\le1261\). If at most ten of the nonroots lie below
\(2^{64}\), the loss-58 inventory forces at least three retained
roots. Their disjoint trees have total weight at most \(10+10=20\).
One has weight at most six.

For one through six high descendants the light-root replay checks
32,670, 71,111, 39,069, 6,986, 450 and 9 allocations respectively
after the primality and modulo-16 filters. None of the 150,295
allocations passes the seed test at any of the 135 prime indices in
the range. This leaves at least eleven nonroots below the cutoff.

For \(p=2^h d-1<2^{64}\) with odd \(d\) and \(h\ge62\), the only
possibilities \((h,d)=(62,1),(62,3),(63,1),(64,1)\) are divisible
by 3, 11, 7 and 3 respectively. Therefore
\(S_{11}\le26+38+52+62+7\cdot61=605\).
The next cost is at most \(605+b(M3^{23})-11=708\), so
\[
4\ell\le23+54+12+605+708=1402<1412.
\]
Thus every remaining phase-two candidate has **at least thirteen
high nonroots**. This uses finite computations and the written
recurrence, with no assertion of Lean verification.

~~~sh
python3 -B experiments/h2_3e19_phase2_light_roots.py --weight 6 --max-index 1261
~~~

## A necessary cost condition for thirteen

If twelve high nonroots lie below \(2^{64}\), distinct-row packing
gives \(S_{12}\le586\) and the prefix-wise index ceiling for
thirteen is 335. Hence the only cases needing further study have
at most eleven nonroots below that cutoff.

Suppose exactly eleven lie there. Write \(L\) for the dyadic cost
of the retained forest including its small prefix and any retained
roots, excluding the fixed 23 units. For retained denominator \(D'\)
and unused charge \(c'\), abundance at least one implies
\(3^{c'}D'\le2^L3^{12}\). There are at most two further nonroots
and at most thirteen further roots. By the same substitution proof,
the first missing nonroot cost is at most
\(L+b(17\cdot3^{25})=L+44\), and the second at most
\(L+(L+44)+b(17\cdot3^{26})-1=2L+89\).
Consequently \(4\ell\le4L+169\). Even \(L=309\) gives only 1405,
so \(L\ge310\) is necessary. The 46 loss-58 records have maximum
\(L=285\). This forces at least thirteen retained vertices in the
eleven-nonroot case. This condition alone does not exclude thirteen.

~~~sh
python3 -B experiments/h2_3e19_phase2_cost_packing.py --powers 26 38 52 62 64 64 64 64 64 64 64 64
~~~

## Excluding thirteen by packing the remaining endpoint products

Suppose there are thirteen high nonroots in total. The nine-location
recurrence gives \(\ell\le2531\). Let \(s\) be the number of free
small endpoints plus unspent copies of 3 at 4095. For all 300 prime
indices from 353 through 2531, the [native tree replay](../../experiments/h2_3e19_phase2_light_native.cpp)
with [these input pools](../../experiments/h2_3e19_phase2_thirteen.py)
excludes every retained seed root of weight at most six, and also
every one of weight seven when \(s\ge9\).

The enumeration retains probable primes and only discards definite
composites. Each recursive split puts equal copies of 3 assigned to
the first tree before those assigned to the remaining forest. This
chooses a representative of every multiset split. For a first child
with minimum possible value \(p_0\), the remaining product need only
be generated up to the current product bound divided by \(p_0\).
At the top the bound is \(2^{63}\) because the root is twice the
product minus one. For one through seven high descendants the replay
tests 37,971, 99,226, 74,565, 24,109, 4,029, 306 and 13 allocations
respectively (240,219 in total). Zero pass. With the earlier
weight-four pools through index 627 the native counts separately
match all four Python counts.

Let \(k\) count the high nonroots below \(2^{64}\). Packing has
already excluded \(k\ge12\). If \(k\le10\), the loss-58 inventory
forces at least three retained roots. They require at least 21 units
of weight, exceeding \(k+s\le20\).

For \(k=11\) the preceding cost condition forces \(L\ge310\) and
at least two retained roots. Remove two of their entire trees. If
\(s\le8\), the remaining weight is at most \(11+8-14=5\). If
\(s\ge9\), it is at most \(11+10-16=5\). Here weight counts all
remaining high nonroots, all remaining original small endpoints and
all remaining original copies of 3, whether consumed later or free.

Each remaining free endpoint represents a disjoint tree. A further
seed root, if present, would require weight at least seven. Every
other component of weight one is either a small endpoint or a
Mersenne prime. The possible high Mersenne exponents below the cutoff
are 61, 31, 19, 17 and 13, each available only once. Unused copies
of 3 have weight one and contribute nothing to the denominator.
Each component of weight at least two contributes less than
\(2^{64}\) to the denominator. For zero, one or two such components,
the remaining product has binary logarithm bounded above by
\[
  \max(61+31+19+17+13,\ 64+61+31+19,\ 128+61)=189.
\]
Restoring the two removed roots gives \(D'<2^{317}\). At most five
copies of 3 are unused. The retained abundance consequently satisfies
\[
  2^L < W D'/3^7 < W2^{317}/3^7 < 2^{310},
\]
contradicting the cost condition. This proves **at least fourteen
high nonroots** in the remaining family. It is independent of the
longer native searches for truncated nonroot counts. It does not
give an absolute bound on the number of nonroots.

~~~sh
c++ -O3 -std=c++17 -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib \
  experiments/h2_3e19_phase2_light_native.cpp -lgmp -o .cache_hargrave/h2-charge/native-light
python3 -B experiments/h2_3e19_phase2_thirteen.py > .cache_hargrave/h2-charge/thirteen.in
.cache_hargrave/h2-charge/native-light < .cache_hargrave/h2-charge/thirteen.in
~~~

## Extending the 46 records without any vertex cap

The [continuation replay](../../experiments/h2_3e19_phase2_continuation.py)
starts from each of the 46 loss-58 records. All twelve copies of 3
are spent in every record. It allows new rows even below the largest
retained prime. This matters when deleting a set of seed roots.

Let \(a\) be the current abundance, \(T=W/(1+2^{-1412})\), and
\(g=1-a/T\). A continuation must supply reciprocal loss at least
\(g\). Its least new prime \(p\) must exceed \(a/(W-a)\). Partition
the new rows into paths by choosing one new child at each row that
has any new children. A path beginning at \(p\) has reciprocal loss
at most \(2/(p+1)\), by telescoping the growth \(x\mapsto2x-1\).
Losses add as an upper bound because all reciprocal factors are in
\([0,1]\). A path start either consumes a nonempty subset of retained
endpoints, disjoint from all other starts, or is a Mersenne prime.
For each subset with product \(d\), screen successive \(2^h d-1\)
using only compositeness witnesses. After eight rejections use the
next untested value as a lower bound. Maximise the resulting path
bounds over disjoint subsets. All Mersenne starts from exponent
\(u\) onwards together cost at most \(4/2^u\).

When this bound is inconclusive, enumerate the next row. With \(e\)
free endpoints, necessarily \(p+1\le (2e+4)/g\). Recurse in increasing
order on the newly added rows. The depth guard raises an error and
never certifies a case. All 46 records close in 196 visits, depth
at most four. The 31 with endpoints below \(2^{64}\) also close
directly when all later primes must exceed that cutoff.

## A resource bound independent of forest size

At any cutoff \(B>4095\) the number of free endpoints plus unused
copies of 3 is at most ten plus the number of Mersenne primes in
\((4095,B]\). A row spending any resource replaces at least one
resource by just one endpoint. Only Mersenne primes add to the
count. For \(2^{62}<B<2^{89}-1\) this gives at most fifteen
resources, since the only intervening Mersenne exponents below 89
are 13, 17, 19, 31 and 61. The omitted paths above \(B\) therefore
have combined reciprocal loss at most
\[
  30/B+4/2^{89}.
\]
At \(B=30\cdot2^{58}+2^{35}=8646911318911090688\) this is strictly
less than \(1/(2^{58}+1)\). The retained forest satisfies the
loss-58 interval and the supply conditions through \(2^{50}\).
With at most twelve high vertices it would be covered by the 46
records, all of which have just been excluded. Thus **the thirteenth
high vertex lies below \(2^{63}\)** regardless of the total size.

For \(B=2^{64},2^{66},2^{70}\), truncate and then remove the \(k\)
retained seed roots. Suppose at most twelve high nonroots remain.
Then \(k\le12\). The forest after deletion still has at most fifteen
resources by the same accounting. Each removed root consumes a
distinct high endpoint, leaving at most \(15-k\) resources for
paths starting above \(B\). The roots have no parents, so each
costs just \(1/(q+1)\) in reciprocal loss. For each reduced residue
of \(\ell\) modulo 105 take the first \(k\) positive integers \(i\)
with \(\gcd(16\ell i+1,105)=1\). An upper bound for total loss is
\[
  (30-2k)/B+4/2^{89}+\sum_i 1/(16\ell i).
\]
The replay checks when this is below \(1/(2^{58}+1)\) uniformly in
the residue and \(k\). At those indices every root exceeds
\(2^{50}\), so the supply conditions survive deletion. The continuation
replay allows the removed roots in any order relative to the retained
primes. This proves at least thirteen high **nonroots** through the
indicated cutoffs.

| Cutoff | Sufficient lower bound on the prime index |
|---:|---:|
| \(2^{64}\) | 49,152,329,973,540,045 |
| \(2^{66}\) | 42,649,649,440,412,028 |
| \(2^{70}\) | 41,711,148,595,229,320 |

~~~sh
python3 -B experiments/h2_3e19_phase2_continuation.py .cache_hargrave/h2-charge/restore58.txt
~~~

## A cost recurrence with no assumed bound on the number of roots

The truncated replay through \(2^{96}\) now rules out at most ten
high nonroots in 72,323,924 visits over 2,264 screened prefixes,
with zero unresolved or refined cases. It uses the same argument
as the eight-nonroot replay with twenty resources. The additional
necessary root test strips powers of two and primes through 31 from
\(q-1\). The remainder is an odd multiple of \(\ell\), so raising
16 to this remainder must give \(-1\) modulo \(q\).

For any number \(n\) of high nonroots, zero the last \(n-j\) dyadic
multipliers as in the earlier substitution argument. If the next
cost is at least three, a root using neither a retained nonroot nor
an original prefix resource evaluates to \(2(\pm1)-1\), hence to
1 or \(-3\). It must equal 1 since substitution preserves its
residue 1 modulo 8. At most \(j+10\) roots can use a retained
nonroot or an original resource by disjointness. Consequently
\[
 S_{j+1}\le 2S_j+b(M3^{10+2j})-j
          \le 2S_j+94+11j/5.
\]
The first bound also holds trivially when the next cost is one or
two. The second uses \(M<2^{78}\) and \(3^5<2^8\).
Adding \(94+11(j+1)/5\) to \(S_j\) gives a quantity that at most
doubles per step. Since \(4\ell\le77+n+S_n\), for every \(k\le n\)
\[
 4\ell < (S_k+94+11(k+1)/5)2^{n-k}.
\]
Distinct-row packing gives \(S_{11}\le655\) unconditionally and
\(S_{13}\le638\) at the first large-index threshold above. Thus
\(4\ell<776\cdot2^{n-11}\) always and
\(4\ell<763\cdot2^{n-13}\) at that threshold. In particular
**at least 61 high nonroots** are needed there, since at \(n=60\)
the latter would imply \(\ell<26,845,675,903,778,816\).
These inequalities force the nonroot count to grow with the index.
They leave open the possibility of unbounded growth of both.

~~~sh
python3 -B experiments/h2_3e19_phase2_unrestricted.py --native .cache_hargrave/h2-charge/native-seed-order \
  --nonroot-cap 10 --through-power 96 --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-nonroot10-96 --jobs 2
python3 -B experiments/h2_3e19_phase2_cost_packing.py --powers 26 38 52 62 64 64 64 80 80 96 96
python3 -B experiments/h2_3e19_phase2_cost_packing.py --powers 26 38 52 62 64 64 64 64 64 64 64 64 64
~~~

## Fractional cover for unrestricted continuations

The [path-cover replay](../../experiments/h2_3e19_phase2_path_cover.cpp)
tests entire forests without a cap on the number of vertices. The
following inequality applies independently at every visited state.
For abundance \(a<T\), set \(g=1-a/T\). The reciprocal loss of the
remaining product must be at least \(g\). A path starting at \(p\)
and continuing with a parent \(kp-1\) has loss at most
\[
  \frac{1}{p+1}+\frac p{p+1}\frac{2}{kp}
  =\frac{1+2/k}{p+1}.
\]
The same bound works if the path ends at \(p\). Test even
multipliers 2 through 14 for compositeness of the putative parent,
using the first unexcluded multiplier, or 16 when all fail.

Give every free endpoint a nonnegative price, and all unused copies
of 3 a common nonnegative price per copy. A start using existing
inputs must be paid for by their total price. Distinct starts in
the same continuation consume disjoint inputs. A Mersenne start
has no inputs, so its bound is added separately. The sum of prices
and the Mersenne allowance therefore bounds the total reciprocal
loss, regardless of later mergers or path lengths.

The machine check uses \(U=2^{32}\), \(F=\lceil U/g\rceil\),
\(R\) available inputs including copies of 3, and
\(P=\lfloor(2R+4)F/U\rfloor\). The least next prime is at most
\(P\) by the path bound. Generate starts through successor
\(H=4P\). Initially each input gets \(\lceil 2F/H\rceil\)
and the Mersenne allowance gets twice this amount. This pays for
every start beyond \(H\), using the geometric sum over powers of
two for the Mersenne starts.

Process smaller starts in descending order of prime. Increase the
prices of the consumed inputs equally, rounding up, whenever their
sum falls short of \(\lceil F(1+2/k)/(p+1)\rceil\). A demand at
least \(U\) can immediately disable pruning. A Mersenne start
increases the separate allowance. If the total remains below
\(U\), all possible starts at least this large have been covered,
and a completion with this least new prime is impossible. Otherwise
branch on this row if permitted by the supply and size bounds.
Only increases are made, so previously covered starts stay covered
while the total is below the threshold. Cases reaching the target,
exceeding 60 endpoints or needing a horizon wider than 512 bits
are reported as unresolved. No such guard is an exclusion.

For a positive control, undo one, two or three largest rows of
each loss-58 record, and set the target to the recorded abundance.
The [control script](../../experiments/h2_3e19_phase2_path_controls.py)
recovered hits on all 138 inputs in 11,895 visits. On the first 25
pending prefixes of the earlier screened run, the original replay
took 10,466,770 visits. The path cover without the parent screen
took 2,440,762 and the strengthened cover took 1,233,808. All three
left zero unresolved states. The GMP and single-word implementations
of the strengthened candidate generation agreed on all 25 counts.
The single-word implementation uses double-width intermediates for
products and shifts, and only narrows them after comparison with the
horizon. Larger horizons use GMP throughout.

The reversed replay started with 441 of 2,264 screened prefixes
matched to earlier checkpoints. Its single-prefix results can be
audited by input and binary digest independently of processing order.
The [coverage audit](../../experiments/h2_3e19_phase2_coverage.py)
returns failure whenever any screened prefix remains unverified.

~~~sh
d=.cache_hargrave/h2-charge
c++ -O3 -std=c++17 -Wall -Wextra -isystem /opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib \
  experiments/h2_3e19_phase2_path_cover.cpp -lgmpxx -lgmp -o "$d/native-cover3"
python3 -B experiments/h2_3e19_phase2_path_controls.py "$d/native-cover3" "$d/restore58.txt"
python3 -B experiments/h2_3e19_phase2_unrestricted.py --native "$d/native-cover3" \
  --checkpoint-dir "$d/checkpoint-cover3" --jobs 3 --chunk-size 1 --reverse \
  --reuse-native "$d/native-inclusive-window" --reuse-full "$d/checkpoint-phase2-inclusive-1412" \
  --reuse-joint "$d/checkpoint-phase2-inclusive-joint" \
  --reuse-screened "$d/checkpoint-phase2-screened-unrestricted" --reuse-screened-native "$d/native-mersenne-capture"
python3 -B experiments/h2_3e19_phase2_coverage.py "$d"
~~~

## Through-64 replays and a stronger uniform inequality

The exact truncation at \(2^{64}\) with at most ten nonroots closed
in 49,276,279 visits. The separate replay with at most eleven
nonroots and retained cost \(L\ge310\) closed in 20,681,973 visits.
Each used all 2,264 screened prefixes, with zero unresolved states.
The relaxed lower endpoint uses the same tail inequality as before,
with ten initial resources plus the nonroot cap. Every retained root
needs a distinct high child. Since at least thirteen high vertices
are retained, at cap \(m\) we need at least \(13-m\) high endpoints
at the end. Only a new nonroot can increase their number, since
a root consumes a high endpoint. Count any current high endpoint
passing the necessary seed-order test as a potential root, giving
a lower bound on nonroots already used. When this reaches the cap,
only roots can be appended. For the second replay bound each further
nonroot cost by 61 and allow up to eleven further roots of cost one.
The old loss-58 inventory already excludes any shorter truncation
under either test's hypotheses.

Write \(n\) for the total number of high nonroots. If the next
substituted cost is at least four, each modified root is still
1 modulo 16. Writing it as \(2d-1\), we have \(d\equiv1\pmod8\).
Either \(d=1\) and the root contributes one, or \(|d|\ge7\), so
\(|2d-1|\le(15/7)|d|\). This replaces the previous factor three.
When the next cost is smaller than four the upper estimates below
already dominate it.

There are two cases for the starting cost \(X_0\). For a positive
rational define \(b(x)=1+\lfloor\log_2 x\rfloor\).

* Exactly eleven nonroots below the cutoff. Take \(X_0=309\),
  bounding the entire retained cost, and \(k=11\). At least two
  roots are already retained. Their free endpoints cannot be used
  again, leaving at most thirteen of the fifteen resources available.
  After including the \(i\) smallest further nonroot costs, at most
  \(13+i\) new roots can be nontrivial under substitution. Since
  \(3^{c'}D'\le2^L3^{12}\), use
  \(a_i=b(17\cdot3^{12+i}(15/7)^{13+i})-i\).
  Then \(4\ell\le X_{n-11}+23+n-2\).
* At least twelve nonroots below the cutoff. Take \(X_0=586\),
  bounding the twelve smallest costs by distinct-row packing, and
  \(k=12\). The earlier ten-resource argument gives
  \(a_i=b(M3^{12+i}(15/7)^{22+i})-12-i\).
  Then \(4\ell\le X_{n-12}+77+n\).

In either case set \(X_{i+1}=2X_i+a_i\) by the substitution bound.
The integer being bounded is nonzero and the extra one in
\(|17P-1|\le17|P|+1\) is covered since the strict upper power of
two for the integer \(17|P|\) is at least one larger.

Since \((45/14)^{10}<2^{17}\), we may replace \(a_{10t+j}\) by
\(a_j+17t\) for \(0\le j<10\). Summing those terms with weights
\(2^{-i-1}\) gives a geometric series. After scaling back, the
omitted series from \(i=n-k\) onward covers the additive final
costs, since each enlarged term at position \(i\) is at least
\(23+11-2+i\) or \(77+12+i\), respectively. The resulting
coefficients of \(2^{n-12}\) are \(713470/1023\) and
\(712451/1023\). Hence in all cases
\[
                  4\ell<698\cdot2^{n-12}.
\]
For a given \(n\) one can cap the root counts in the two formulas
at \(n-2\) and \(n\), respectively. Direct iteration gives
\(\ell\le691,1388,2784,44628\) for \(n=14,15,16,20\)
respectively. [Exact arithmetic](../../experiments/h2_3e19_phase2_uniform_cost.py)

~~~sh
d=.cache_hargrave/h2-charge
python3 -B experiments/h2_3e19_phase2_unrestricted.py --nonroot-cap 10 --through-power 64 \
  --native "$d/native-through64" --checkpoint-dir "$d/checkpoint-nonroot10-64" --jobs 2
python3 -B experiments/h2_3e19_phase2_unrestricted.py --nonroot-cap 11 --through-power 64 --heavy-eleven \
  --native "$d/native-heavy11" --checkpoint-dir "$d/checkpoint-heavy11" --jobs 2
python3 -B experiments/h2_3e19_phase2_uniform_cost.py
~~~
