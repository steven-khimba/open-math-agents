# A cut on the direct outflow to 641 in the next Fermat residual

At binary transfer \(2^{32}+1=641\cdot6{,}700{,}417\), the
[source exclusion at 641](erdos1052-residual-641-source.md) leaves
one source component, containing \(Q=6{,}700{,}417\). Suppose the
other seeded base \(q=641\) is downstream in a different component.
Then the odd output \(O\) of the source contains at most one copy
of 641. If it contains such a copy, the source cost \(c\) is between
5 and 14, excluding 13. At cost 14 the entire output is 641, and
the remaining groups together have external input \(641^2\) and
dyadic cost 19. These constraints do not require the direct edge
to exist: the path to 641 can pass through an intermediate component.

The source receives exactly one external factor \(Q\), so its
abundance is \(2^cO/Q\), strictly between one and two. Thus \(O<Q\).
If \(q\mid O\), there must be a physical row supplying it. The
least possible such row is at least 7,691, since the first five
positive values \(-1\bmod 2q\) are not prime powers. Independently,
the repeated origin \(Q^e\) satisfies \(e\ge2\), so a distinct
physical row must supply a further copy of \(Q\) internally. The
first eleven positive values \(-1\bmod 2Q\) are not prime powers,
giving lower bound 160,810,007 for this donor.

Both inputs may come from the same donor, in which case its value
is at least \(2qQ-1\). Otherwise they occupy two distinct rows. The
[cut certificate](erdos1052-residual-f5-source-cut.py) uses the
maximum of these two abundance bounds, reserving \(Q^2\) for the
origin if it has not yet been chosen. Other mandatory prime bases
give a separate bound as in the source-641 enumeration, since those
bases may overlap with the donors. This allows exact enumeration
with no artificial prime or height cutoff. The certificate checks
the failed small prime powers and enumerates all cost and output
pairs with \(q\mid O\) and \(1\le c\le4\). It visits 5,459 prefix
states across 4,900 pairs and finds no component.

If \(q^2\mid O\), the bound \(2^cO<2Q\) forces \(c\le5\). For
\(c=5\) the only odd multiple of \(q^2\) in the allowed interval
is \(q^2\) itself, checked by the certificate in two states. Thus
there is no source component with a squared output at 641.

For any remaining direct output to 641, the same abundance bounds
give \(c\le14\). If \(c=13\), then \(O/q\) would be an odd integer
strictly between \(Q/(2^{13}q)\) and \(2Q/(2^{13}q)\), an interval
contained in \((1,3)\). For \(c=14\) the only such odd integer is
one. Removing this source component leaves both the direct binary
factor 641 and the single source output 641 on the incoming frontier.
The remaining total dyadic cost is \(33-14=19\), as claimed.

Run `python3 erdos1052-residual-f5-source-cut.py` in this directory.
