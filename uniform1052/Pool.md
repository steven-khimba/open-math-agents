# Many incoming primes in the same closed set

This addresses concentration in the [cut bound](Cuts.md). It uses the rational coordinates behind the [forward closure argument](../research/erdos1052/erdos1052-fermat-forward-closure-abundance-charge-new.md), now on the full physical graph. All logarithms below are natural unless a base is given.

## A shared budget with multiplicities

For the odd vertices of a unitary perfect n let X_i=i^f_i, M_ij=v_j(X_i+1), c_i=v₂(X_i+1), and T=diag(f)−M. Define the rational vector z by Tz=c, write h_i for the reduced denominator of z_i, and put E_i=z_i log 2−log i. Then

    TE = (log(1+1/X_i))_i,        E_i > 0.

Indeed T applied to the vector of log primes gives entries c_i log 2−log(1+1/X_i)>0. At a negative minimum of the ratios of coordinates to log primes, a vector would have a negative image coordinate. This proves inverse positivity and invertibility as in the [cut elimination argument](README.md). Strict positivity of E follows from the displayed equation and nonnegative M.

For any set S closed under odd successors, the restricted vector z solves the subsystem on S, so its denominators divide det T_S. Write u_i for the copies of i supplied from outside S, including the binary vertex. Summing the equations gives exactly

    ∑_{i∈S} u_i E_i = ∑_{i∈S} log(1+1/X_i) < log 2.            (1)

Thus the budget is shared even if all the paths meet. It also holds for a union of disjoint closed sets. It need not bound the sum of input counts over nested sets.

## Counting many input bases

Among q in [Q,2Q) with u_q≥m≥1 in one closed set, the number with h_q≤K is

    O(K² + K√(Q/m)).                                           (2)

Indeed E_q>ε costs at most log 2/(mε) bases by (1). For a fixed denominator d≤K the numerator has O(d) choices since log q ranges over an interval of length log 2 and ε≤1. For a fixed fraction the possible q lie in an interval of length ≤2Qε. The resulting bound is O(K²(1+Qε)+1/(mε)). **Using a common denominator** H instead gives O(H(1+Qε)+1/(mε)), since only one grid is needed.

Optimising ε gives (2) and the common-denominator bound O(H+√(HQ/m)). In particular N distinct such inputs force H ≫ min(N,mN²/Q). These statements allow arbitrary additional input bases and internal cycles.

## A restriction across the entire graph

Use X=2^b for large integer b, and consider the primes in

    J = (exp(b^0.1), exp(b^0.9)].

Their reciprocal sum is (0.8+o(1))log b by Mertens. A prime q in J dividing n is called small-denominator here if h_q≤√q/(log q)^4. Partition those primes by their strongly connected component (SCC) in the odd graph. Treat absent primes separately. No bound on n in terms of b is imposed.

**Claim.** Apart from simple rows p in [X,2X) of total reciprocal weight O(1/(b(log b)^6)), every small-denominator q in J dividing p+1 belongs to the same SCC as p.

Take the full forward closure of q. A supplier p outside the SCC with an edge to q is outside this closure, since otherwise q could reach p. Thus the number of such suppliers is at most log 2/E_q by (1). Put ε=exp(−b^0.95). For E_q>ε the total number of rows lost over all q in J is at most exp(b^0.9+b^0.95) log 2, negligible compared to X/b².

For E_q≤ε, count all possible small-denominator q in each doubling interval [Q,2Q) meeting J. The spacing count above gives O(Q/(log Q)^8) since Qε=o(1). Their combined reciprocal sum over J is O(b^(−0.7)). To translate this to a summable loss of simple primes, use a single progression sieve for p=qk−1. For k≤2X/q the prime condition excludes one residue modulo every small prime except q. The [quadratic sieve calculation](Suppliers.md) with one forbidden residue, omitting q at bounded cost, gives O(X/(qb)) such primes uniformly since q=X^o(1). Thus this deletion costs O(b^(−1.7)) in reciprocal weight. This proves the claim.

## Concentration or large denominators

For each b take the SCC with the largest reciprocal mass of small-denominator primes in J, if any. Write W for the total mass of absent and small-denominator primes in J, and W₁ for the largest component mass (zero if there is none). Then either

    W−W₁ < 18 log log b,                                      (3)

or **all** simple rows in the band together weigh O(1/(b(log b)^6)).

Indeed after the preceding deletion a row can use only its own component's small-denominator primes and no absent primes. If W₁>2W/3, partition the rows into those in that component and the rest. The two classes exclude respectively mass W−W₁ and at least W₁. Otherwise group the components into at most three classes each of mass at most 2W/3. To see this, if one component has mass in [W/3,2W/3], take it alone and put the rest together. Otherwise collect components until W/3 is reached, keeping the remainder together, or take all if the threshold is never reached. Components of weight zero can be assigned arbitrarily. Each class excludes mass at least W/3.

When (3) fails each class therefore excludes primes of mass at least 6 log log b. Sieve p for primality and also forbid −1 at those excluded primes. All are below X^o(1) and the [same two-residue upper sieve](Suppliers.md) costs O(1/b) for primality times at most exp(−6 log log b) for the extra residues. The uniform error O(X^(−1/2)) in reciprocal weight is harmless. This proves the alternative.

Consequently any nonvanishing tail of simple reciprocal mass needs arbitrarily large bands in which, up to O(log log b) reciprocal weight, every prime in J either has a denominator above √q/(log q)^4 or belongs to one SCC. For example, if the full odd determinant is below exp(0.4 b^0.1), all present primes in J have small denominators for large b. In that case the one component must contain almost all of the window's prime reciprocal mass on such bands. The argument does not bound that determinant or the size of the component. It does not exclude a limiting abundance built entirely from fixed rows.

## Verification

[Exact replay](pool_check.py) checks (1) after cancellation of logs via rational identities on every closed set of the five examples, including consistency of z with the full graph and divisibility by the determinant. [Results](pool_check.log) cover 56 nonempty closed sets. [Pool.lean](Pool.lean) isolates summation and the exceptional-set inequality. The asymptotic and sieve arguments are on paper.
