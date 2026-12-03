# Completing cyclotomic packets with a fixed core

Suppose \(P_i\) is the union of a fixed selection of packets in a sequence
of witnesses for the same prime core \(q^e\). Suppose the total charge is
constant and the gains satisfy
\[
  \rho(P_i)\longrightarrow R=2^kq^d>1 .
\]
This holds, for example, for packets of total charge \(d\) whose seed
normalizations each tend to 1. It also holds if the normalizations cancel
in the limit. The limit support \(P\), after passage to a subsequence,
has gain \(R\) by the uniform tail estimate in
[the packet compactness proof](packetwise-limit.md). It retains ordinary
downward closure, unique ordinary suppliers, and charge at most \(d\).
The ambient abundance identity gives \(R\le 2\).

Let \(C\) be the forced ordinary closure of \(q^r+1\), excluding \(2,q\).
Suppose there is no duplicate ordinary supply, the charge \(j\) in
\((q^r+1)\prod_{p\in C}(p+1)\) satisfies \(r-j=d\), and the completed
core gain
\[
  F=\frac{q^r+1}{q^r}\,\rho(C)=2^B/q^d
\]
is strictly below 2. Assume Hargrave's one-sided gap at 2 for closed
configurations with repeated part \(q^r\) (use his squarefree gap for
\(r=1\)). Then \(P\) must meet \(C\).

Indeed if \(P\cap C=\varnothing\), the completed gain \(RF\) is a power
of 2 strictly between 1 and 4, so it equals 2. For every bound \(L\),
the union of \(C\) with the primes of \(P\) at most \(L\), together with
component \(q^r\), is closed. Ordinary children are smaller than their
supplier and there are no duplicate ordinary suppliers or cross-supplies
between the two sets. The total \(q\)-charge is at most \(j+d=r\), the
available exponent of the added component. The prefix gains increase
to 2. Moreover \(P\) is infinite. If \(P\) were nonempty and finite,
its largest prime would occur in the denominator of its gain, and
could not cancel against any shifted prime in \(P\). This contradicts
the dyadic denominator of \(R\). Thus every prefix gain is strictly
below 2 and the gap gives the contradiction.

If disjointness holds in a finite witness and its selected gain is
\(R/U\) with \(RF=2\), the same completion gives a closed gain \(2/U\).
In particular, when \(U>1\) and a certified gap is \(\delta>0\), it
requires \(U\ge 1/(1-\delta/2)\). The limit argument handles either
side of 1.

## Consequences

- A unit-charge dyadic target for \(q=3\) or \(7\) is excluded, using
  squarefree completion by \(q\) alone. For \(q=5\), the completion
  uses the ordinary descendant 3. The only possible unit-charge
  target is \(5/4<4/3\), so 3 cannot belong to that packet union.
  Hence this case is also excluded.
- For \(q=3,r=3\), \(C=\{7\}\), \(d=3\), and \(F=32/27\). Every such
  charge-3 packet union must use 7. It is impossible if 7 is reserved
  by a different packet, for instance by the fixed core when \(e\)
  is an odd multiple of 3, or when \(e=11\).
- For \(q=3,r=5\), \(C=\{31,61\}\), \(d=5\), and \(F=256/243\).
  Every charge-5 union must meet this pair. If \(5\mid e\) and \(e\)
  is odd, both belong to the fixed core and the union is impossible.
- For \(q=3,r=7\), \(C=\{23,137,547\}\), \(d=5\), and \(F=256/243\). Thus a second, disjoint hitting set
  applies to charge 5. If \(7\mid e\) and \(e\) is odd, this second
  completion excludes the union.
- For \(q=5,r=2\), \(C=\{7,13\}\), \(d=2\), and \(F=32/25\).
  Every charge-2 union must meet that pair. If \(e\equiv2\bmod4\),
  both belong to the fixed core and the union is impossible.

The same test gives further disjointness exclusions with these auxiliary
cores. They are listed with ordinary closure, effective charge, and gain.

| Auxiliary core | Ordinary closure | Effective charge | Gain |
| --- | --- | ---: | ---: |
| \(3^4\) | \(7,41\) | 3 | \(32/27\) |
| \(5^4\) | \(79,157,313\) | 3 | \(128/125\) |
| \(7^4\) | \(3,11,43,601,1201\) | 3 | \(512/343\) |
| \(11^2\) | \(31,61\) | 2 | \(128/121\) |
| \(11^4\) | \(3,7,131,523,7321\) | 3 | \(2048/1331\) |

For the comparisons to the fixed core, \(q^r+1\mid q^e+1\) when
\(r\mid e\) and \(e/r\) is odd, so every ordinary descendant of the
former seed belongs to the fixed-core packet. The gap inputs are
Hargrave's Theorem A and the fixed-core gaps in §7.4 of his v6 statement
([archive](https://doi.org/10.5281/zenodo.24709184)). Hargrave's
peeling argument also uses closure and gaps. The step here is to
complete an individual cyclotomic packet union by matching its charge
to the unused exponent of an auxiliary core.

These consequences constrain escaping packet unions. They do not
establish finiteness for the original fixed core.
