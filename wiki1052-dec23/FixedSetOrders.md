# A fixed set above one third forces an exceptional exponent or one-way payments

Use natural logs. Fix a finite prime set S containing 2. Write
E=Σ_{r∈S} e_r log r for its log height in a unitary perfect n,
A=a log 2 for the binary part, B for the odd part of E at
r≡3 mod 4, and S₊={r∈S : r≡1 mod 4}. Absent exponents are zero.
Take E→∞. Let W be the log sum of the simple non-Mersenne primes
outside S supplied by S which have at least one odd recipient
that does not return directly. Write W₂ for the portion supplied
by 2 and C for their combined log payment to 2 and the r≡3 mod 4
in S (all W rows, not just W₂). We allow W to be large.

For r∈S₊ put H_r=e_r log r. Call an odd prime ℓ suitable for r if

    ord_r(2) | ord_ℓ(2).

For odd e_r let L_r be the largest ℓ^ν_ℓ(e_r) over suitable ℓ
dividing e_r, default 1. Put L_r=∞ for even e_r. Then

    log n ≥ 3E − W − C − Σ_{r∈S₊} H_r/L_r − o(E).                 (1)

Here C≤W+O(1). In particular if W=o(E) and log n≤(3−δ)E
for a fixed δ>0, at least one r∈S₊ has both

    H_r ≥ δ E/(2|S₊|),           L_r ≤ 2/δ.                       (2)

Indeed the terms with L_r>2/δ sum to at most δE/2. With the
o(E) error one can assert H_r≥(δ/2−o(1))E/|S₊| by that argument.
For the displayed exact threshold, take the largest possible
1/L_r strictly below δ/2. It is separated from δ/2 because
the L_r are integers or infinite. If S₊ is empty the hypothesised
shortfall is impossible.

For each fixed r the allowed positive exponents in (2) have
**natural density zero as integers**. By Wiertelak's theorem
as stated in [Moree, Theorem 1](https://arxiv.org/pdf/math/0407421#page=1),
the suitable primes have positive relative prime density, so
their reciprocals diverge. Integers avoiding all suitable primes
above 2/δ have upper density at most the product of (1−1/ℓ)
over any finite subset of them by the Chinese remainder theorem.
These products tend to zero. This statement concerns the integers,
not the unknown distribution of exponents of unitary perfect numbers.

## The Mersenne obstruction

A large simple Mersenne prime q=2^k−1 supplied by r∈S₊ requires
e_r odd since −1 is a nonsquare modulo q. Thus (r/q)=−1 and
(q/r)=−1 by quadratic reciprocity. Put d=ord_q(r)/2. Then
d|e_r and d divides 2^(k−1)−1. If a suitable ℓ divides d,
then ord_r(2)|ord_ℓ(2)|k−1, hence q≡1 mod r, impossible.
So for each suitable ℓ|e_r every such q divides

    r^(e_r/ℓ^ν_ℓ(e_r))+1.

In fact the whole product of suitable prime powers can be removed
simultaneously. The total log weight M₊ of these simple Mersennes
from S₊ is at most Σ H_r/L_r+O_S(1).

## Accounting with arbitrary W

Follow [SquareCascade](SquareCascade.md). Let M be the log weight
of simple Mersennes supplied by S outside S, and Q the repeated
outside primes supplied by S. By the radical and gcd estimates
of [ReturnCopies](ReturnCopies.md), and its bound for the
remaining simple returns,

    Σ_Q log q=E−M−W+o(E),       M≤min(A,E−A)+o(E).

As there, suppose log n=O(E) when testing a violation. Let D count
all copies beyond two on Q and the height of all outside rows not
in Q or the marked Mersenne and W sets. Then

    log n = 3E−M−W+D+o(E),        D≥0.

The demand at 2 and the 3 mod 4 primes gives
A+B≤M+C+D+o(E), by the same odd-exponent estimate as in
SquareCascade. Since M≤A+o(E) and M≤B+M₊+o(E), we have 2M≤A+B+M₊+o(E). Substitution
gives (1). The only Mersenne prime possibly supplied by 2 is 3.

## A separate obstruction at the binary source

Let ρ=∏_{t∈S₊}(1−t^(−ν_t(a))), including the empty product.
We also have

    log n ≥ (5/2+ρ/2) E − W − W₂ − o(E).                          (3)

Indeed [the order count](TwoStepCut.md#exact-count-up-to-a-uniform-lower-order-term)
at r=2 gives ρA+o(E) log weight of seed copies q with every
t∈S₊ dividing ord_q(2)/2. Removing repeated copies costs o(E)
by abc, and removing fixed bases costs O_S(1) from the radical.
Such q cannot send any copies to S₊ since q≡1 mod t. After
omitting the W₂ primes, the Mersenne 3 and negligible simple
returns, the remaining marked seeds in Q weigh at least
ρA−W₂−o(E).

Each such odd-exponent seed costs at least log q in D. Each
even-exponent one pays only log 2 to S, since no prime congruent
to 3 modulo 4 divides its successor. In the total demand E+O(1)
at S, these even rows therefore leave a deficit of their log
base weight up to o(E): the Mersennes and W rows pay at most
M+W+O(1), the other Q rows pay at most their log base weight
plus o(E) by SquareCascade (3), and payments within S are o(E).
The deficit must be covered by rows outside all three marked
sets. Their height is counted separately in D. Hence
D≥ρA−W₂−o(E). Now M−ρA≤min(A,E−A)−ρA≤(1−ρ)E/2,
proving (3).

For S={2,5}, for example, W=o(E) and 5|a give log n≥(2.9−o(1))E.
If the ratio instead tends to 5/2 for this S, then 5∤a eventually,
and e_5 is eventually odd with no prime factor ℓ for which
4 divides ord_ℓ(2). Indeed A∼H_5∼E/2 and M∼E/2 force
M₊∼H_5, so even one such factor is impossible. In particular
every prime ℓ≡5 mod 8 is excluded from e_5.


[Local checks](check_two_step_cut.py) test the intersection identities,
the forbidden transfers on the five known examples, and the Mersenne
order condition ([log](two_step_cut.log)). The asymptotic deductions
are written proofs.

## Quantitative sparsity from separate order components

A stronger version of (2) uses the maximal prime-power divisors
u of d₀=ord_r(2), meaning u=p^ν_p(d₀) for p|d₀. Write k=ω(d₀).
For every such u let δ₂(u)>0 be the relative prime density for
u|ord_ℓ(2). If W=o(E) and log n≤(3−δ)E with δ fixed positive,
there is an r∈S₊ of height at least δE/(2|S₊|) such that e_r
is odd and for some component u it has **no** prime factor
ℓ>4k/δ satisfying u|ord_ℓ(2).

Indeed (1)'s proof gives M₊≥δE−o(E). Take rows r where the
simple Mersenne weight is at least δH_r/2. The others have
combined weight at most δ(E−A)/2. As M₊≤A+o(E), the selected
rows have combined height at least (δ/2+δ²/2)E−o(E), so one
has the claimed height. If every component had a witness ℓ
as above in e_r, choose one per component. Any half-order d
of a Mersenne output must omit at least one of the chosen
primes, or else every component divides the index minus one
and q≡1 mod r. Thus all such primes divide the union of the k
shorter outputs r^(e_r/ℓ^ν_ℓ(e_r))+1. Their combined log weight
is at most δH_r/4+O_r(1), a contradiction.

For fixed r the count of candidate exponents through X is therefore

    O_{r,δ}(X/(log X)^γ),       γ=min_{u} δ₂(u)>0.

To verify this count fix a component. By partial summation of the
error in [Moree, Theorem 1](https://arxiv.org/pdf/math/0407421#page=1),
the excluded prime reciprocal sum through X is δ₂(u) log log X+O(1).
The reciprocal sum of allowed integers through X is bounded by the
Euler product over allowed primes, hence O((log X)^(1−δ₂(u))).
Sum log n over the allowed integers n≤X by expanding over prime
powers dividing n. For each complementary integer m the sum of
log p over p^j≤X/m is O(X/m) by Chebyshev. Divide by half log X
above √X and count smaller integers trivially. Finally sum over
the fixed list of components.

For r=5 there is one component, u=4. Its density is 5/12
([Moree, Table 2](https://arxiv.org/pdf/math/0407421#page=8)).
Thus the candidate exponent count is O_δ(X/(log X)^(5/12)).
