# A sparse set of exponents for small contributions outside fixed primes

All logarithms are binary. Fix a set S consisting of 2 and r≥1 fixed
odd primes. Write [x] for the part of x coprime to every member of S.
For a positive integer a set Y=2^a+1 and choose independently

    X_q=q^e(q),    e(q)≥v_q(Y)    for each prime q dividing Y.
    H_q=[X_q+1],   E=Σ log H_q.

Let N(A,T) count integers 1≤a≤A for which **some** such choice has
E≤T. Put L=log A.

**Claim.** There is a constant c depending only on S such that for
every fixed ε>0, uniformly for 0≤T≤L² and large A,

    log(1+N(A,T)) ≤ √(2r T log(cL)) + O_{S,ε}(L^ε).              (1)

In particular, for any fixed C>0 there are at most

    2^((√(2r C)+o(1)) √(log A · log log A))

indices a≤A with ∏H_q≤a^C. For any fixed δ in (0,1), at most
A^(√(1−δ)+o(1)) indices up to A, a≥4, can have

    E ≤ (1−δ)(log a)²/(2r log log a).                            (2)

Use eventual monotonicity in a for the second deduction. Both statements
hold for prime exponents too, as the exceptional count is o(A/log A).
For S={2,3} the only deep input to (1) is Matveev's theorem.
Section 4 gains a further divisor-count factor for almost all a.

**Relevance to #1052.** Taking the minimum powers gives ∏H_q=[σ*(Y)].
In a unitary perfect n take a=v₂(n)>0 and the actual powers in n.
Then Y divides n/2^a and ∏H_q divides [n/(2^a Y)] by cancelling the
binary row in ∏(X_p+1)=2n. Splitting is arbitrary, including at primes
outside S. The useful restriction is on which rows supply the factors.
In fact the whole quotient [n/(2^a Y)] already has at least a−o(a)
bits by elementary reasoning. The primes of Y each supply at most
two powers of 2 and there are o(a) such primes by the factorial bound.
The fixed odd primes in S supply O_S(1) powers of 2 by parity and
factorisation. All remaining odd rows together supply a−o(a) powers
of 2, and their product of abundance factors 1+1/X_p is at most 2.
This proves the assertion about the quotient but gives no lower bound
for the contribution from the particular rows over Y to primes outside S.

The result leaves open both a sparse infinite set of exponents and
solutions with large E. Neither finiteness nor the uniform linear exponent
in the [divisor-sum draft](../output/pdf/UnitarySums.tex) follows.

## 1. Counting one exact order

Write d=K m with K a power of two and m odd. Let Q(d) consist of all
primes q with ord_q(2)=2d. Then q≥2d+1 and q divides 2^d+1. For
this section the minimum e(q) is v_q(2^d+1). Denote the cost on this
group by E_d=Σ log H_q. For any fixed integer k≥1 consider d≤A with
ω(m)≤k and a choice with E_d≤T. Their number is at most

    2^(√(2r T log(c_k L)) + O_{S,k}(log L)).                      (3)

Here and below c_k depends on S and k. The idea is to specify d by
one successor. Early successors have few possible exponents on S.
A low total cost guarantees that some early successor also has a
small remaining factor. We count the two pieces together.

### Controlling extra powers

Every t_q=v₂(X_q+1) is 1 or 2. Indeed q cannot be 7 modulo 8, since
2 would have odd order, and no power of another odd residue is 7
modulo 8. Uniformly for sufficiently large q and e=e(q)≥2,

    log X_q ≪_S log H_q.                                         (4)

For S={2,3}, the 3-part is 1 for e even and at most (q+1)e for e
odd by lifting. This proves (4). Here is the fixed-set argument from
[SplitRadical](SplitRadical.md) in detail.

**Lemma 1.** For any q in an exact-order group and e≥1,

    (q^e+1)/H_q ≪_S q^(5/4) e.

**Proof.** The factor at 2 is at most 4. For each odd ℓ in S dividing
q^e+1 the base q is a unit at ℓ. Thus ord_ℓ(q)=2f with f|e,
e/f odd and 2f|ℓ−1. By lifting, the valuation is v_ℓ(q^f+1)+v_ℓ(e).
The first term is v_ℓ(q−α) for a simple ℓ-adic root α of Z^f+1
lifting q modulo ℓ. In detail the derivative f q^(f−1) is a unit,
so Hensel lifting gives the root, and the quotient of Z^f+1 by Z−α
at Z=q reduces to this nonzero derivative. For each ℓ there are
only finitely many possible f and roots. Fix an extension of the
ℓ-adic absolute value to the algebraic closure of the rationals
and take the algebraic root representing this lift. Apply [Schlickewei's theorem, Bilu 2.3](https://arxiv.org/pdf/0907.2098#page=4)
to (q,1) with forms X,Y at infinity and X−αY,Y at the contributing
places, allowing each of finitely many sets and root choices. If
the product P of the initial prime powers exceeds q^(5/4), the
product of the absolute form values is q/P<q^(−1/4). This uses
|ℓ|_ℓ=1/ℓ, and the maximum norm of (q,1) is q. Both forms at each
place are independent since their determinant is one. Each proper
rational linear subspace contains at most one (q,1). Consequently
P≪_S q^(5/4) after absorbing finitely many exceptional q and the
finitely many root choices for each. The extra factors from lifting
multiply to at most e, proving Lemma 1.

Taking logarithms gives (4) uniformly since
log(e)/(e log q) tends to zero uniformly in e≥2.

### How large can the first few rows be?

Write l=log d. We can discard bounded d and all d with l²<T at a
cost O_S,k(1)+2^√T in (3). Assume henceforth E_d≤T≤l². Put

    F=Φ_{2d}(2)=∏_{j|rad(m)} (2^(d/j)+1)^μ(j),   N=φ(2d),
    V=u ∏_{q in Q(d)} X_q / F.

**Lemma 2.** F/u=∏_{q in Q(d)} q^v_q(2^d+1), where u is 1
or the largest odd prime factor of d.

**Proof.** The expression for F follows by inversion from
2^d+1=∏_{v|m} Φ_{2Kv}(2). For any odd prime q of order f for 2,
terms contributing to v_q(Φ_{2d}(2)) in the inversion of 2^(2d)−1
have indices divisible by f, so the valuation vanishes unless f|2d.
Write M=2d/f. By lifting, the valuation is

    Σ_{h|M} μ(M/h) (v_q(2^f−1)+v_q(h)).

For M=1 this equals v_q(2^d+1) since 2^d≡−1 modulo q. For M>1
the constant term cancels. Expand v_q(h)=Σ_{j≥1, q^j|h} 1.
For each j with q^j|M the inner sum becomes Σ_{v|M/q^j} μ(v),
which is 1 if M=q^j and 0 otherwise. In the sole nonzero case
2d=f q^j with f|q−1, forcing q to be the largest prime factor of
2d. This permits just one exceptional prime, once. F is odd,
finishing the proof.

Thus V is an integer with log V≪_S E_d by (4). We have N≥(2/3)^k d,
log F=N+O(1) by summing log(1+2^(−h)) over distinct h, and
s=|Q(d)|=O_S(d/l) since each X_q≥2d+1. Order the rows by increasing
log X_i. As in [PrimeReturn](PrimeReturn.md), put

    R=u ∏(X_i+1)/(2^N V),      A_i=∏_{j≤i}(1+1/X_j).

Initially R/A_s=F/2^N. In addition to row events at heights log X_i,
insert correction events at h=d/j multiplying R by
(1+2^(−h))^(−μ(j)). Use only events below η_k d, where
η_k=1/(4·3^k). Initially v₂(R)≤2s−N. Processing at most 2^k
corrections below the cutoff changes this by at most 2^k η_k d≤N/4,
so it remains negative. This matters because corrections have both
signs.

At any prefix with i rows processed, let z be the next event height
capped at η_k d, and W the sum of all heights processed. Then

    0 < |R/A_i−1| ≪ (s+1) 2^(−z).

Nonvanishing follows from v₂(A_i)≥0. For the upper bound expand the
ratio as the product of the unprocessed corrections with the original
signs and the remaining row factors. The reciprocal sum for rows is
at most s/(2d+1), and the correction heights are distinct integers.
Apply [Matveev's real product bound, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
over the rationals to the primes in S and one rational coefficient

    u ∏H_q / (V A_i) times the corrections already applied.

Omit unit bases and zero exponents. The exponents are O_S(d) by
∑log X_q=O_S(d), and the coefficient has log height O_S(l²+W).
Indeed the unreduced numerator and denominator of each processed
factor have log size at most twice its height. The other contributions
are log u≤l, log V≪_S E_d and E_d≤l². All bases are positive rationals.
Matveev gives log |R/A_i−1| ≥ −C_S l(l²+W) since the number of
bases is bounded in terms of S and all but one have fixed height.
The single-base case also follows directly by comparing its nonzero
integer power to 1. Comparing with the upper bound and absorbing
log(s+1)=O(l) gives z≤C'_S l(l²+W).

There are no ties between a row and a correction since X_i is odd
and exceeds 1. An event at the cutoff is left unprocessed. After j
events we have l²+W≤l²(1+C'_S l)^j by induction, so the next capped
height is at most l²(1+C'_S l)^(j+1). Before row i there are at most
i−1+2^k events. If fewer than b rows occur below the cutoff, the
cutoff itself follows at most b−1+2^k events. Thus for each b≥1
and c_k sufficiently large, either

    η_k d ≤ (c_k l)^(b+2^k+3),                                      (5)

or the first b rows exist below the cutoff and

    log X_i ≤ (c_k l)^(i+2^k+3)     (1≤i≤b).                     (6)

### Specifying d by a row

Let g=log(c_k L), α=r g and b=max(1,ceil(√(2T/α))). Inequality
(5) accounts for at most 2^(√(2αT)+O_{S,k}(g)) indices as r≥1.
In (6), the tuple consisting of H_i, t_i and the r valuations at the
odd primes in S determines X_i+1. Unique factorisation recovers q_i,
and hence d=ord_{q_i}(2)/2. The r valuations have at most
2^(α i+O_{S,k}(g)) possible tuples by (6). At some i≤b,

    log H_i + α i ≤ T/b + α(b+1)/2 ≤ √(2αT)+α.

The first inequality is averaging, the second is rounding up the
minimiser, also valid at T=0. Thus for each position the number of
encodings is at most 2^(√(2αT)+O_{S,k}(g)). There are only O(1+L)
positions. This proves (3), including arbitrary extra powers.

## 2. Why many distinct odd factors cannot spoil the count

For a=K m as above, all groups with d=K v, v|m, occur disjointly
in Y. Their actual powers satisfy the minimum condition for d and
their costs sum to E. In particular at most T groups have positive
cost, since each nontrivial H_q is an integer ≥2.

For E≤T≤L² we claim ω(m)≪_{S,β} L^β for **every** fixed β>0.
Fix k sufficiently large depending on r,β. Test every subset of
k distinct prime divisors of m using d equal to K times their
squarefree product. If K>L^5 then every correction height is ≥K.
If instead all k primes exceed L^5, every correction height except
possibly K exceeds L^5. In either case, in a zero-cost group the
first row has log X_1≤L^5 or d≪_{S,k} L^5. Indeed before that
height there is at most one correction, and the next-height bound
starting with l² gives O_{S,k}(L^4) after at most one event. The
cutoff η_k d may intervene first, giving the second alternative.
Consequently these zero-cost indices number O_{S,k}(L^(5r)+L^5)
by the encoding with H_1=1.

When K≤L^5, test the small primes separately. Any k of them give
d≤L^(5(k+1)). By (3) with this smaller upper limit and T=0 there
are only (log L)^O_{S,k}(1) zero-cost possibilities. We never need
to test a mixture of small and large primes. Within each tested
collection distinct subsets give distinct d. If there are w primes
in the collection, then binom(w,k)≪_{S,k} L^(5r)+L². Taking
k>5r/β proves the claim. Separating the scales avoids a dependence
on 2^k in the exponent of L.

## 3. Combining groups without losing the leading constant

For each odd prime p|m use its whole power p^v_p(m). If w=ω(m) is
1, 2 or 3 take the single block consisting of all these powers.
For w≥4 partition the powers into pairs, with one triple if w is
odd. Write b for the number of blocks and d_B for K times the
product of the powers in block B. There exists a partition with

    b Σ_B E_(d_B) ≤ T.                                            (7)

Indeed in a uniformly permuted partition, for even w a fixed pair
appears with probability 1/(w−1)≤1/b. For odd w a fixed pair
appears with probability (w−3)/(w(w−1)), a fixed triple with
probability 1/binom(w,3), both at most 1/b. All possible blocks
give distinct exact orders. Apply linearity of expectation to
their nonnegative costs. For w≤3 the assertion is immediate.

Count by K, b and the ordered integers t_B=ceil(E_(d_B)). There
are at most (L+1) choices of K, and each t_B≤L²+1. Apply (3)
with k=3 to each block (one may cap t_B at L²). Given the list
of d_B and K, we recover a=K ∏(d_B/K). Overcounting incompatible
lists is harmless. By Cauchy–Schwarz and (7),

    Σ_B √t_B ≤ √(b Σ_B t_B) ≤ √(T+b²) ≤ √T+b.

The resulting log count is at most √(2r T log(c_3 L)) plus
O_S((1+b) log L), including the counts of parameter lists.
This error is O_{S,ε}(L^ε) by Section 2 with β=ε/2. Powers of
two contribute at most 1+L further indices. This proves (1).

## 4. A larger lower bound for almost all integers

Let a=K m as above. Outside a set of natural density zero,

    E ≥ (1−o(1)) Σ_{v|m} log²(Kv) / (2r log log a)
      ≥ (1−o(1)) τ(m) log² a / (8r log log a).                   (8)

Indeed the mean of log(Kv) over v|m is (log a+log K)/2 by pairing
divisors. In particular E≥(log a)^(2+ln 2−o(1)) on a set of density
one, since τ(m)≥2^ω(m) and ω(m)∼ln ln a there by the
[Hardy–Ramanujan theorem, Ford's notes](https://ford126.web.illinois.edu/Anatomy_lectnotes.pdf#page=17).
Here ln means the natural logarithm.

To verify uniformity, consider d in [D,2D] with 2^ω(oddpart d)≤
(log d)^0.9. Put l₀=log D and use k=⌈0.9 log(l₀+1)⌉ in Section 1.
Then 2^k=O(l₀^0.9) and N≥(2/3)^k d≫d/l₀^0.6, still much larger
than s=O_S(d/l₀). The next-height constant in Section 1 can be taken
independent of k. The omitted correction heights are distinct, so
their absolute reciprocal sum is at most 2·2^(−z), and the height
of processed corrections is at most twice their summed heights.
The exponents in Matveev's bound are O_S(d) independently of k.
In (5) taking logarithms costs an additional log(1/η_k)=O(k+1).
Thus the log count from (3) on this interval is bounded by

    √(2r T log(c(l₀+1))) + O_S((2^k+1) log(l₀+1)),

with c independent of k. The error is o(l₀). For each fixed δ>0
less than one, at most D^(√(1−δ)+o(1)) indices in this interval
admit E_d≤(1−δ) log² d/(2r log log d) under the displayed
restriction on ω. Consequently these bad indices have a convergent
sum of reciprocals, by summing dyadic intervals.

Fix also 0<γ<1/2. For almost all a, 2^ω(m)≤(log a)^0.8 by
Hardy–Ramanujan, so every d=Kv≥a^γ with v|m satisfies the required
restriction for large a. Almost all a avoid all bad divisors d≥a^γ.
Indeed, above any fixed cutoff R the upper density of integers
divisible by such a bad d is at most the tail sum of reciprocals
over d>R, tending to zero. The finitely many d≤R cannot be ≥a^γ
eventually. Sum the good bounds using log log d≤log log a.
The discarded terms log² d sum to at most γ² τ(m) log² a,
at most 4γ² times the full sum. Let δ and γ decrease to zero.
Equivalently each fixed relative loss fails on a set of density zero,
and a diagonal choice of cutoffs gives (8) on a single density-one set.

## Scope of verification

[Lean checks](SparseOrders.lean) cover uniqueness from an encoded
row given the order map, the averaging inequality, rounding for
positive b near the optimum, selection from a family with bounded
block frequencies, and the Cauchy–Schwarz step
([axioms](SparseOrders.log)). [Exact tests](check_sparse_orders.py)
cover 442 group occurrences through a=150, with minimum and increased
powers, including 50 imprimitive factors. They check 226 processed
corrections against the dyadic sign bound. They also enumerate
partitions for 4 through 11 prime factors ([output](sparse_orders.log)).
A separate internal review of (1) found no contradiction and requested
more detail in Lemmas 1 and 2 and the induction for (5)–(6), now
included. The full proof, including Section 4, remains written
mathematics awaiting expert review. No priority claim is made.
