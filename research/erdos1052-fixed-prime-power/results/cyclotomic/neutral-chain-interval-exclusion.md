# A finite interval test forces a small charge or fork

Fix an ordinary supplier forest with repeated prime \(q\), total charge at most \(e\), and rational gain \(R\). A fork is an ordinary vertex with at least two ordinary children. Put \(t=1/R\). The test below allows arbitrarily many ordinary leaves, chains of arbitrary depth, and any shape above the tested cutoff.

For integers \(N\ge K\ge4\), form the interval test described below, allowing the target band
\[
 [t,\ t/(1-2^{3-K})].
 \tag{1}
\]
If it eliminates the entire band, let
\[
 B=K+\lceil\log_2(e+K+4)\rceil+2.
\]
Then the numerical downward cut \(F\) of ordinary primes at most \(2^B\) must contain a positive \(q\)-charge or a fork. The generic test allows ordinary \(3\) freely whenever \(q\ne3\). In particular when the forest is charge-free, the generic test forces a fork.

There is an optional version for \(q\ne3\) in which \(F\) contains ordinary \(3\) and has no supplier of \(3\). This forces the singleton component \(\{3\}\) in the cut and excludes every other prime congruent to \(2\bmod3\). The optional result is conditional on this extra information about the cut.

## Neutral chains in the numerical cut

Suppose \(F\) has neither a charged vertex nor a fork. Each connected component of \(F\) is then a finite pure chain, starting at an ordinary Mersenne prime \(2^k-1\). There is at most one chain per possible exponent \(k\). If the end span is \(n\), the component's reciprocal gain, called \(\lambda\), is its terminal label divided by \(2^n\). The pure shifts give
\[
 1-2^{1-k}\le\lambda\le1-2^{-k}.
 \tag{2}
\]
Indeed the initial ratio is \(1-2^{-k}\) and each subsequent mark at span \(j\) subtracts \(2^{-j}\).

At each scale \(j\ge k\) consider the exact ceiling \(\lceil 2^j\lambda\rceil\). At every actual mark \(j\le n\), the tail after that mark contributes strictly less than \(2^{-j}\) to \(\lambda\), so this ceiling is exactly the actual ordinary prime. Between consecutive marks \(i<\ell\), the shift law gives \(p_\ell=2^{\ell-i}p_i-1\), and ceiling after dividing by \(2^{\ell-j}\) for \(i<j<\ell\) gives the even value \(2^{j-i}p_i\). After the chain terminates, the synthetic ceilings simply double and are also even. Therefore every odd ceiling, through any chosen synthetic scale \(N\), is an actual prime other than \(q\). In the isolated-3 version, all odd ceilings other than the fixed singleton label \(3\) are \(1\bmod3\).

For each candidate Mersenne prime exponent \(k<K\), start at the dyadic interval of (2). Split its cells at dyadic positions through scale \(N\), retaining a cell indexed by \(u\) at scale \(j\) if \(u\) is even or it passes the odd primality and ordinary-label restrictions. A cell indexed by \(u\) is the closure of the half-open interval \(((u-1)/2^j,u/2^j]\). Every true mantissa is kept by its actual ceiling cell. These cells are nested as \(j\) increases, including at a terminal dyadic endpoint. Keeping closed cells and merging adjacent ones can only enlarge the search.

Take all products obtained by choosing for each low exponent either no component, with value \(1\), or one surviving interval. An interval product has lower and upper endpoints the products of the respective positive endpoints. To prune after processing a prefix of exponents, the possible future product is at most \(1\) and at least the product of the lower bounds \(1-2^{1-k}\) for all remaining low exponents. Thus a partial interval can be discarded if its upper endpoint is below the lower target or its lower endpoint times that remaining lower bound exceeds the upper target. In the isolated-3 version start the product at \(3/4\) and omit exponent \(2\) from the choices. Possible cross-chain label collisions are allowed by this search, which only enlarges the surviving intervals.

## Accounting for the leaves and vertices above the two cutoffs

Put \(H=2^{2-K}\). In the cut \(F\), the product of the component mantissas with leaf exponents at least \(K\) is at least
\[
 1-\sum_{k\ge K}2^{1-k}=1-H,
\]
by distinctness of the Mersenne exponents and the product inequality for factors in \([0,1]\).

There are at most \(B\) cut terminals if \(F\) has no charge. Choose a distinct descendant Mersenne leaf in each of their disjoint subtrees. Each of those leaves is at most \(2^B\), so its exponent is at most \(B\). Cover all vertices omitted from \(F\) by upward paths from the first omitted suppliers of the old terminals and from omitted leaves. A path from a label \(r\) has reciprocal sum at most \(2/(r-1)\). The paths from the old terminals and from the at most \(e\) omitted charged leaves therefore contribute at most \(2(B+e)2^{-B}\). For omitted neutral leaves use their distinct exponents \(k\ge B+1\) to sum the upper bound \(4\cdot2^{-k}\). The total omitted reciprocal sum is at most
\[
 U=[2(B+e)+4]2^{-B}.
\]
The chosen \(B\) gives \(U\le H/4\). To see this let \(Z=e+K+4\) and \(L=\lceil\log_2 Z\rceil\), so \(2^BH=16\cdot 2^L\ge16Z\) while \(2(B+e)+4=2(Z+L)\le4Z\).

The product of gains above \(F\) is at most \(1/(1-U)\). This follows by expanding the product of \(1+1/p\), or by bounding each finite partial product by the reciprocal of one minus its sum, then passing to the limit. Thus the product of all cut mantissas is between \(t\) and \(t/(1-U)\). After removing the high-leaf cut components the low component product lies in
\[
 [t,\ t/((1-U)(1-H))]\ \subseteq\ [t,\ t/(1-2H)].
\]
This is (1), so eliminating that band proves the claimed fork-or-charge conclusion.

The same result applies to a finite packet whose full gain is \(R/(1+2^{-a})\), provided \(a\ge K\). Here the low component product includes an extra factor \(1+2^{-a}\); since \(2^{-a}\le H/4\), the bound \(1/(1-U-2^{-a}-H)\) still fits (1). In that version the conclusion concerns a bounded ordinary label of the finite packet itself. If the optional isolated-3 condition is used, it is enough that its unique supplier lie beyond the numerical cutoff.

## Replayed target bands

The [exact replay](check_neutral_chain_interval.py) tests \(R=q^w/2^{\lfloor\log_2(q^w)\rfloor}\), using integer computations for the dyadic power, rational interval endpoints, and trial division by a sieve of all necessary primes. The following generic rows permit ordinary 3 wherever the prime is ordinary.
[Replay output](neutral-chain-interval-exclusion.out)

| \(q\) | \(w\) | \(N\) | \(K\) |
|---:|:---|---:|---:|
| 3 | 1 through 11 | 20 | 20 |
| 5 | 1, 3, 4 | 20 | 20 |
| 5 | 2 | 38 | 36 |
| 11 | 1, 3, 5, 7 | 20 | 20 |
| 11 | 2, 4, 6 | 38 | 36 |
| 17 | 31 | 20 | 20 |
| 17 | 22 | 38 | 36 |
| 23 | 1 through 6, 8 | 20 | 20 |
| 23 | 7 | 38 | 36 |
| 53 | 26, 37, 48, 78, 89 | 38 | 36 |

The optional isolated-3 rows have the following parameters.

| \(q\) | \(w\) | \(N\) | \(K\) |
|---:|:---|---:|---:|
| 5 | 1, 4 | 12 | 4 |
| 5 | 2 | 12 | 10 |
| 5 | 3 | 12 | 7 |
| 17 | 22 | 12 | 7 |
| 17 | 31 | 12 | 10 |
| 53 | 26, 37, 48 | 12 | 7 |
| 53 | 78 | 20 | 18 |
| 53 | 82 | 30 | 22 |
| 53 | 89 | 38 | 33 |

For example, the isolated-3 lanes \(q=53\), \(w=26,37,48\) require a charged vertex or fork at an ordinary label below \(1024(e+11)\), and the same statement with the given larger cutoff follows for those lanes without the isolated-3 hypothesis. The certificate does not rule out forests having the required early charge or fork.
