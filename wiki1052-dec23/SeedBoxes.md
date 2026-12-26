# Two nearby Mersenne indices and the cost of reusing an exponent

Let Y=2^a+1. Select at most one power X of each odd prime with X dividing Y. Count the rows

    X = 2(2^i−1)(2^j−1)−1,    i<j primes,    j−i≤H,

choosing one representation per row. Write W for their total i+j. This includes simple seed primes with exactly two distinct Mersenne children and successor twice their product. Only primality of the indices is used, not primality of the Mersenne numbers. Logs are binary.

**Uniform result.** Fix δ>0. Whenever oddpart(a)≥a^δ, with L=log a, l=log L and L≤H≤L²,

    W ≪_δ a H² l³/L⁴.                                            (1)

For prime a the factor l³ can be replaced by l². Thus even a family concentrated on exceptional primes a cannot carry a positive fraction of the available bits in such pairs with gaps o(L²/l). For smaller H one can use H=L in the bound. [PatternSpacing](PatternSpacing.md) and [AggregateSpacing](AggregateSpacing.md) had a cutoff o(L) without primality of the indices.

**Average result.** For all but o(A/log A) primes a in [A,2A], there are no such pairs with gaps ≤A^(1/3), and the combined weight of all pairs with gaps ≤√A is o(A). A sparse exceptional set remains possible. The last part below treats general rows and composite a with a power saving.

## A local bound independent of primality

Let m be odd, D=ord_m(2), and solve

    2^(−i)+2^(−j) ≡ 1 mod m.

In any box of B consecutive integers in each coordinate, with 2·4^(B−1)<m, there are **at most two** ordered solutions. Reflect and translate the coordinates so the equation reads u·2^x+v·2^y ≡ 1 with u,v units and 0≤x,y<B. All first coordinates of distinct solutions are different, and likewise all second coordinates, since the nonzero differences of the powers have magnitude less than m.

Suppose three solutions occur, sorted by x. The determinant of the points (2^x,2^y,1) is zero modulo m. Its absolute value is at most 2·4^(B−1) by taking adjacent differences, hence it is zero as an integer. The y coordinates must be monotone. For each adjacent pair the slope has 2-adic valuation min(y_h,y_(h+1))−x_h, since the difference of two distinct powers of 2 has valuation the smaller exponent. For decreasing y these valuations strictly decrease. For increasing y equality forces y₁−x₁=y₂−x₂. Thus the first two points are proportional, and the congruence with constant 1 forces 2^x₁ ≡ 2^x₂, impossible. This proof includes composite m.

For B comparable to log m satisfying the displayed condition, D≥B. In the strip 0≤i<D and 1≤j−i≤H the number of ordered solutions is therefore

    O((D/B)(1+H/B)).                                             (2)

Indeed for each block of i the possible j lie in an interval of length at most B+H.

## From boxes to prime indices

Set d=ord_X(2)/2. This is integral and d divides a with odd quotient. Since 2^a ≡ −1, also X divides 2^d+1. The first order estimate of [PatternSpacing](PatternSpacing.md#first-order-estimate) gives i+j≪√(dH)+H. When the base p of X divides a, discard its row at total cost O((√(aH)+H) log a). For p not dividing a, 2d divides p−1 by Euler's theorem, and hence divides X−1. Expanding X−1=2^(i+1)(2^j−2^(j−i)−1) gives the box congruence for m=oddpart(d).

Take 0<η<min(δ/2,1/4). Rows with d<a^(1−η) cost at most O(a^(1−η)τ(a)) since each d contributes at most log(2^d+1)+O(d) by coprimality across bases and i+j≤log X+2. This is negligible by the elementary divisor bound. For remaining d, m≥a^(δ−η), so take B comparable to L. Put T=C√(dH) for a sufficiently large absolute constant. For each gap b there is at most one admissible i modulo D since 2^i≡1+2^(−b). If D>d^(1/4), the total weight for this d is at most

    O(TH(1+T/d^(1/4))),

negligible after summing over divisors. Otherwise (2) gives O_δ(DH/L²) pairs of residues i₀ and actual gaps b.

For each such pair sieve the two forms i₀+Dk and i₀+b+Dk over O(T/D) consecutive k. At odd primes not dividing Db there are two forbidden classes. By the [uniform two-residue upper sieve](../uniform1052/Suppliers.md#obtaining-the-medium-prime-factors) the number with both forms prime is

    O((T/D) l²/L²).

In detail, take N comparable to T/D≥d^(1/4) and sieve up to N^c for a small fixed c. Remove first the O(N^c+1) cases where a form could equal a sieving prime. The full product over odd primes is O(1/log² N) by Mertens. Omitting divisors of Db increases it by O(l²), using the primes through log(Db+2) and bounding the reciprocal sum of larger divisors by O(1). The O(√N) sieve remainder is absorbed. This is the ordinary Selberg upper bound for two classes, as in the [Princeton sieve notes](https://web.math.princeton.edu/~gyujino/Selbergsieve.pdf#page=3).

Multiplying by the box count and T gives O_δ(d H² l²/L⁴). Summing uses ∑_{d|a}d≤a∏_{p|a}(1−1/p)^(−1)≪a l, by the same small-prime cutoff. For prime a the sum is a+1. This proves (1).

## Counting across prime exponents

For prime a>3, d=1 would give X dividing 3, impossible for these pairs. Thus d=a. Each fixed pair determines X and therefore at most one such prime a. For a in [A,2A], the indices are at most T=C'√(AH) when H≤A. For A^(1/3)≤H≤√A the number of possible pairs is O(TH/log² A), using the prime upper bound through T and the uniform interval upper bound for j in (i,i+H]. The latter follows from the same sieve with one forbidden class. At H=A^(1/3) this is O(A/log² A). At H=√A the combined weight over all these primes is O(T² H/log² A)=O(A²/log² A). Thus at most O(A/(log A)^(3/2)) can have weight exceeding A/√log A. This proves both typical-prime statements.

## A general bound on the exceptional exponents

Fix k≥1 and 0<ε<1. Allow representations

    X w = U ∏_{h=1}^k (B_h 2^t_h−1) − 1,

with positive integer parameters, U≥2. Set H=1+max t_h−min t_h, Z=Uw∏B_h. For all but O_{k,ε}(A^(1−ε/3)) integers a in [A,2A], the sum of log X for the selected rows satisfying

    Z H^k ≤ A^(1−ε)                                              (3)

is at most A^(1−ε/3). This allows large coefficients, arbitrary odd parts of a and extra copies of the seed base through w. In particular with one child almost all the seed mass needs coefficient product above A^(1−ε) or another shape. This is an assertion about the mass of divisors of Y, with no distribution hypothesis on unitary perfect numbers.

To prove it, group H,Z in dyadic intervals with upper endpoints h,z, and group d similarly with upper endpoint D. For fixed h,z there are O_k(z(1+log z)^(k+1)) coefficient tuples by summing reciprocals, and O_k(h^(k−1)) choices of offsets from the minimum. Put J=h+log(2A). When D≥J, the minimum index and log X are both O_k(√(DJ)). Indeed apply the [precise obstruction in VariableBranching](VariableBranching.md#a-more-precise-obstruction) with exponent d, approximating the minimum index divided by d with denominator Δ≤floor√(d/J). As in PatternSpacing, the sum of errors |Δt_i−dn_i| is O_k(√(dJ)), and Δ times the logarithmic coefficient cost is also O_k(√(dJ)). When d/J is sufficiently large, these errors divided by d tend uniformly to zero as d/J grows, so the two size conditions (3) there hold. Failure of its inequality (2) bounds log X, and log X≥∑ t_i−k−log w−1 bounds the indices. For bounded d/J the trivial log X≤d+1 suffices.

Every representation determines X and d, and occurs for at most O(A/D) exponents a. Hence this block contributes in total

    O_k(A z h^(k−1) J (1+log A)^(k+1)).

For D<J instead bound the index and log X by O_k(D+log(2A)). The resulting factor (D+log(2A))²/D is O(J log²(2A)), which is also affordable. Summing all blocks under (3) costs at most A^(2−ε) times a fixed power of log A. Dividing by the claimed threshold proves the exceptional-set bound.

## Verification

[Lean](SeedBoxes.lean) checks the determinant combination, integer separation, valuation comparison and proportionality calculation ([axioms](SeedBoxes.log)). The [finite controls](check_seed_boxes.py) test 25,178 modular points including 224 two-point boxes, actual prime rows and the odd-multiple count for prime powers ([output](seed_boxes.log)). The pair 3,7 gives X=1777 with half-order 37, so the individual divisibility condition can genuinely hold. Run python3 check_seed_boxes.py with SymPy. The global bounds are written proofs and give no exclusion of arbitrary wide gaps or of exceptional exponents.
