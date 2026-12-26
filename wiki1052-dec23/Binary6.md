# A direct comparison with extra seed copies and partial terminal payments

This is an elementary extension of the signed substitution in
[BranchFlows, §3](BranchFlows.md). All binary seeds can now be used
at their **actual full exponents**, even when their inputs from 2
are incomplete. At the final step one can retain any number of
copies of a prime, including copies shared among several suppliers.
The intermediate odd payments still have to be whole. There is no
bound on the depth, branching, number of stops or size of n.

The extra difficulty is an exact equality of signed products.
In that case a strictly diagonally dominant integer matrix controls
the possible binary precision. A second test uses the first-order
terms, which have a common sign after normalisation.

## Setting and bound

Use binary logs. Let n be unitary perfect, a=ν₂(n), F=2^a+1 and
S the primes dividing F. Write X_v=v^e_v for the full power in n.
Set

    f_p=ν_p(F),     δ_p=e_p−f_p,     J=∏_{p∈S} p^δ_p,
    w=ν₂(a),        u=a/2^w.

Each δ_p is nonnegative by the defining product identity. Start
a forest with one root at each p in S, of value X_p. At each
internal row v, including the roots, choose a decomposition

    X_v+1 = A_v ∏_{children z} X_z ∏_{stops i at v} q_i,
    A_v = 2^t_v D_v,     t_v=ν₂(X_v+1),    D_v odd positive.

Children are further internal odd rows with distinct bases, paid
in full. A stop is an individual copy of an odd prime with

    q_i = 2^h_i b_i−1,     b_i odd positive,    h_i ≥ T,    3≤T≤a.

Copies can repeat. For actual binary returns take q_i of odd
exponent in n, so that h_i=ν₂(X_(q_i)+1). The comparison itself
does not require that restriction. Use at least one stop.

Substitute −1 at each stop and evaluate from the bottom up,

    γ_v = A_v (−1)^(number of stops at v) ∏_{children z} γ_z − 1,
    C = ∏_{p∈S} γ_p,      K = ∏_{internal v} (A_v+1).

All γ_v are nonzero odd integers, and |C|≤K by induction. Then
one of the following holds.

* If C≠J, then |C−J|/gcd(C,J) ≥ 2^T.
* If C=J, then J>1, every seed has a stop below it and

      T ≤ log J + w + log τ(u) + [a odd].                         (1)

  Here τ is the number of positive divisors. With k=ω(J) and
  N=log n there is also the bound

      T ≤ log J/k + k log(N/k).                                  (2)

In particular, for either case,

    log max(K,J) ≥ T − max(1, w + log τ(u) + [a odd]).             (3)

When J=1 the first case is compulsory. If an entire seed row has
no selected descendant, the first case is compulsory even for J>1.
The comparison uses actual odd integers, with no hypothesis about
the binary digits of a cut difference.

## The exact product

For p in S one has X_p≡γ_p modulo 2^(T+1), since every term
involving a changed stop includes an even multiplier. Multiplying
and using ∏ X_p=FJ gives C≡J modulo 2^T. This proves the first case.

Suppose C=J. Every seed p must have a selected descendant, since
otherwise γ_p=X_p contributes e_p copies of p to J, more than δ_p.
If J=1, every |γ_p|=1. The value −1 is impossible at an internal
vertex. Propagation down the forest gives γ_v=1 and A_v=2 at
every internal row.

For odd a, 3 is a root. For even a, F≡2 modulo 3, so at J=1
some root X_p≡2 modulo 3. This row must pay 3, necessarily as a
full child since a stop is 7 modulo 8. Thus in either case 3 is
an internal row. It has even exponent since t_3=1. The product
(X_3+1)/2 is 2 modulo 3. It has no stop because every odd prime
dividing a square plus one is 1 modulo 4. Some full child X_z
is consequently 2 modulo 3 and must again pay 3 as a full child.
This contradicts uniqueness of the row at 3. Hence J>1.

Let B be the set of primes dividing J. In the exact equality all
|γ_p| factor over B. On B form the matrix

    m_pq=ν_q(|γ_p|),        A=diag(e_p)−(m_pq),        d=det A.

The sum of column q of the nonnegative matrix (m_pq) is at most
δ_q<e_q, because we dropped the other roots. Thus

    1 ≤ d ≤ ∏_{q∈B} e_q.                                         (4)

Indeed the transpose has positive diagonal, nonpositive off-diagonal
entries and strictly positive row sums. Eliminating the first column
by adding nonnegative multiples of the first row preserves these
properties in the remaining square matrix, and its diagonal entries
can only decrease. All pivots are positive and at most the original
diagonal entries. The determinant is an integer.

For p in B the product of q^A_pq over B is ±1 modulo 2^(T+1).
Use inverses for negative powers. Combining these congruences by
the adjugate gives q^d≡±1 modulo 2^(T+1) for every q in B.
Put s_q=max(ν₂(q−1),ν₂(q+1)). Squaring and lifting gives

    T+1 ≤ s_q + ν₂(d)                for every q in B.             (5)

Taking the smallest prime in B gives s_q≤log(q+1)≤1+log J/k.
Since Σ_{q∈B} e_q ≤ N, (4) and AM–GM give (2).

## Absorbing the exponents by binary orders

For q in B let l_q=ord_q(2)/2, g_q=ν_q(2^l_q+1) and r_q=ν_q(a).
Then l_q divides a with odd quotient, 2l_q divides q−1, and

    e_q = g_q+r_q+δ_q,      g_q≤l_q,      e_q≤q^δ_q (1+r_q).

The first assertion in the display follows by lifting, the second
from 3^l≥2^l+1, the last from l_q≤(q−1)/2 and δ_q≥1.

If q≡1 modulo 4, then 2^s_q l_q≤2^w(q−1) by removing the
odd part of l_q from q−1. If q≡3 modulo 4, then w=0 and q
cannot be 7 modulo 8 since 2 would have odd order. Thus s_q=2
and 2^s_q l_q≤2(q−1). In both cases

    2^s_q g_q ≤ 2^(w+[a odd]) (q−1),
    2^s_q     ≤ 2^[a odd] (q−1).

To bound 2^s_q d using (4), use the improved estimate on the
one chosen prime q,

    2^s_q e_q ≤ 2^(w+[a odd]) (q−1) (1+δ_q+r_q)
               ≤ 2^(w+[a odd]+1) q^δ_q (1+r_q).

For the last inequality use δ≤q^(δ−1) for δ≥1. On the other
primes use e_p≤p^δ_p(1+r_p). Since ∏_{p∈B}(1+r_p)≤τ(u),
(5) gives (1).

## Separate charges inside the exact equality

On B draw p→q when q divides γ_p. Take any r pairwise disjoint
nonempty subsets B_j with no arrows to their complements in B.
For instance one can take all the sink strongly connected components.
The determinant and lifting arguments apply separately on each B_j,
because all factors of |γ_p| for p in B_j still occur there. Use
J_j=∏_{q∈B_j} q^δ_q and replace τ(u) with ∏_{q∈B_j}(1+r_q).
Moreover one can use the minimum stop exponent T_j below the roots
of B_j in place of T in (5), even when T_j>a. The adjugate argument
only needs the individual root congruences. Summing gives

    Σ_j T_j ≤ log J + r(w+[a odd]) + log τ(u).                     (5a)

Thus each separate closed set costs its own local minimum, and
the divisor-count error is paid once. No estimate here forces
many such sets.

## A second comparison for a cluster of returns

In the exact case put P_i equal to the internal ancestors of
stop i, including its immediate supplier. Define positive rationals

    c_i = ∏_{v∈P_i} (γ_v+1)/γ_v,       L = lcm_i denominator(c_i),

using reduced denominators. Then L divides J. With the convention
that a minimum over no pairs is infinity, put

    V = min(a, min_{i<j} (h_i+h_j+Σ_{v∈P_i∪P_j} t_v)).

There is the additional bound

    V ≤ log L + log(Σ_i c_i 2^h_i b_i).                            (6)

Indeed insert the formal value −(1−z_i) at each stop, with a
separate variable for each copy. Divide the resulting root product
by C. Its constant term is 1. The coefficient on a nonempty
squarefree monomial indexed by I is

    (−1)^|I| ∏_{v∈union_{i∈I} P_i} (γ_v+1)/γ_v.

This follows directly by dividing each row by γ_v and expanding.
In particular C c_i is integral, and each factor in c_i is positive
and at most two since γ_v is odd and different from −1. Evaluate
at z_i=2^h_i b_i. The normalised product is F. Modulo 2^V all
terms with at least two variables vanish, using odd denominators
and ν₂(γ_v+1)=t_v. Thus the positive integer
L Σ c_i 2^h_i b_i is divisible by 2^V. This proves (6).

For example, with r stops, maximum internal depth D=max |P_i|,
T≤h_i≤T+W and a≥2T, this gives

    T ≤ log L + D + W + log r + max_i log b_i.                    (7)

For a sequence with log n=O(a) the number of stop copies is O(a)
by the integer product identity. If T/log a tends to infinity,
D+W+max log b_i=o(T) and a≥2T, the exact case needs
log L≥T−o(T), even when w is large. In particular a common small
denominator for the path products is insufficient. Here the number
of stops can tend to infinity and T can be o(a).

These conclusions leave open large odd leakage, many incomplete
intermediate payments and diffuse returns occupying several
separated ranges. They do not prove finiteness.


## Finite checks

An in-memory Python enumeration on the five known examples gave
56 threshold and forest choices with at least one stop, 54 with
J>1. Each satisfied the reduced congruence and |C|≤K. None had
C=J. Separately, factoring 2^a+1 for 1≤a≤150 and taking each
seed with 1≤δ≤8 gave 5,160 checks of the two bounds for e and
2^s e in the lifting step. A further 500 synthetic forests with
one to fourteen internal vertices and one to seven stops verified
the full rational coefficient expansion at integer values, using
Python's Fraction and random seed 1052. The exact equality argument
is a written proof beyond the scope of those examples.
