# The residual origin at 641 cannot be a separate source

Consider the residual graph for direct Fermat transfer
\(2^{32}+1=641\cdot6{,}700{,}417\). Both bases are repeated. The
[Fermat transfer theorem](erdos1052-direct-fermat-pure-forest.md)
makes \(a=32\) and the simple binary forest empty. Contract the
strongly connected components of the
[graph on repeated origins](erdos1052-compressed-suppliers.md#the-integer-budget-between-components),
including each origin's simple forest in its physical rows.
The component containing 641 cannot be a source distinct from the
component containing \(6{,}700{,}417\).

## The small source budget

Such a separate source would receive external odd input exactly 641.
If its dyadic cost is \(c\) and its external odd output is \(O\),
the component abundance is \(A=2^cO/641\). Since \(1<A<2\),
one has \(1\le c\le10\) and \(O\) odd with \(1\le O<641\).
There are just 320 pairs satisfying these inequalities and the
abundance condition. Any prime dividing \(O\) belongs to a different
component, so cannot be the base of a physical row of this source.

In each candidate, the source contains \(641^e\) with \(e\ge2\).
It receives only one copy of 641 externally, so another physical row
\(x\) must supply a 641 and is distinct from the \(641^e\) row.
It has \(x\equiv-1\pmod{1282}\). The first five positive values in
this class are all products of at least two distinct primes. Thus
\(x\ge7691\), before imposing any other requirement from its successor.

## Exact exclusion

For each fixed \((c,O)\), the [source certificate](erdos1052-residual-641-source.py)
enumerates the potential physical rows in increasing order. At a
prefix with remaining target \(R>1\), remaining cost \(h\) and next
value \(w\), the usual rational bound is \(w\le hR/(R-1)\). Any prime
already supplied and still awaiting a row must occur among these at
most \(h\) rows, at least at its received exponent, with exponent at
least two for 641. Consequently, if the mandatory floors are \(m_i\),
the remaining abundance is bounded by
\[
 (1+1/w)^{h-\#\{i\}}\prod_i(1+1/\max(w,m_i)).
\]
A separate relaxation reserves both the row at \(641^e\) and the
distinct return supplier of height at least 7691 if still unseen.
The two relaxations are applied separately because that supplier
may also have a base in the mandatory list. Both bounds decrease in
\(w\), giving an exact interval for the next row. Prefixes also track
each supplied valuation and reject oversupply of any chosen local
row or any exterior base. When the target reaches one, the cost and
both valuation ledgers must agree exactly.

All 320 abundance targets fail after 2,439 prefix states in total.
The largest search, at cost six, visits 1,204 states over five output
products. Run `python3 erdos1052-residual-641-source.py` in this directory.

## Consequence for transfer \(2^{32}+1\)

Every source component in the contracted graph must receive a seed
factor, since its abundance cannot exceed one with neither external
input nor internal gain. The source containing the \(6{,}700{,}417\)
origin is therefore unique: if that origin were not in a source,
some other source would have to contain 641 alone, which the certificate
excludes. Thus **every residual repeated origin is reachable from
\(6{,}700{,}417\)**. In particular 641 must be in the same component
as that origin or downstream from it. The residual group as a whole
remains open.
