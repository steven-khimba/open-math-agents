# Capped pure-chain cross-check through charge six

The independent [capped sweep](check_pure_chain_capped_gains.py) checks
targets \(T_J\), the unique rescalings of \(3^J\) by powers of 2 into
\([1,2)\). It allows arbitrary subsets of neutral pure chains, arbitrary
finite or infinite lengths, and positive-charge starts of total charge at
most the specified cap. All nonstarting vertices are uncharged unary
continuations. The [charge-six replay](pure-chain-capped-charge-six-partial.out)
lists completed lanes of this implementation.

From a start \(p=2^b3^j-1\), every upward step has the form
\(p\mapsto2^g p-1\). Distinct starts cannot share a possible vertex. If two
chains shared a vertex, iterating the odd part of \(p+1\) backwards would
give the same predecessor labels. The earliest time that one backwards
iteration reached a starting vertex, the odd part would be a power of 3.
It could therefore only be a starting vertex for the other chain too.
This also holds for screened candidate labels, since the mark screen
rejects ordinary labels divisible by 3. No cross-chain disjointness
constraint is needed during this sweep.

For a start \(p\), let \(g_0\) be a lower bound for the first upward gap.
The usual mark expansion gives
\[
  \lambda_p=p-\sum_i2^{-g_1-\dots-g_i},\qquad
  G_p=\frac{p+1}{\lambda_p}.
\]
It follows from \(g_i\ge1\) that
\(\lambda_p\ge p-2^{1-g_0}\). The implementation screens the first 16
parity-compatible steps or stops once it finds a possible first mark.
Parity of the first gap is odd for \(p\equiv1\bmod3\) and even for
\(p\equiv-1\bmod3\). In particular a charged start has \(g_0\ge2\) and
\(G_p\le1+3/(2p-1)\). Primality screening rejects only composite labels.

Above the finite start cutoff, each positive cost \(j\) has at most
\(\lfloor c/j\rfloor\) starts when the unused budget is \(c\). Order the
first possible screened high labels for this \(j\). Their \(i\)-th term
is at most the \(i\)-th true high label. The product of \(1+3/(2p-1)\)
over the first \(h\) such labels consequently bounds any \(h\) chosen
leaves of cost \(j\). The exact integer-budget knapsack maximizes the
product of these bounds over costs. This charged bound is multiplied by
a geometric bound for the neutral tail. Once the finite screen is
exhausted, subsequent labels are admitted and preserve the bound.

For each choice of starts below the cutoff, write \(N=\prod_p(p+1)\)
and let \(V\ge1\) be the high-start gain bound. If a realization reaches
the target \(T_J\), the product of the selected mantissas lies in
\[
 [N/T_J,\; V N/T_J].
\]
The replay excludes this closed band using dyadic product intervals.
Each dyadic coordinate is open at its lower endpoint. Equality would
require every subsequent digit to be a mark. Starting at the first new
prime \(r\), consecutive one-step marks give \(2^i(r-1)+1\), a composite
label when \(i\) is the multiplicative order of 2 modulo \(r\).
The upper endpoint is closed and includes stopping. The optional
prefilter takes closed intervals and merges overlaps before computing
exact product envelope intersections. An intersection only sends the
band to the adaptive sweep. A rejected intersection certifies exclusion.
Forced no-mark updates in the sweep retain all genuine possibilities.

Run the included lanes from the repository root with

~~~sh
python3 results/cyclotomic/check_pure_chain_capped_gains.py \
  --prefilter --charge 6 --exponents 2 7 12
~~~

The general arbitrary-branching bound underlying the charged start
estimate is recorded in [optional start separation](optional-mersenne-start-separation.md).
