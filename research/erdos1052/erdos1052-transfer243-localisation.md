# Return localisation and phase exclusions at transfer 243

At binary transfer \(3^5\), the exact abundance gaps below exclude
the entire \(a=4\ell\) and \(a=8\ell\) families, where \(a=v_2(n)\)
and \(\ell\) is an odd prime. This holds for every residual core,
including \(3^7\to547\to137\to23\). The
[previous exponent-shape theorem](erdos1052-transfer243-exponent-shapes.md)
then leaves only an odd prime exponent or an exponent \(2^s\).
The exclusions allow any number of binary roots, branches and terminals.

The smaller gaps also bound where the repeated-prime output can occur
in **every** binary forest of transfer \(3^5\), independently of the
residual core. A row is charged if its successor emits at least one
copy of 3.

## The abundance gaps

Use the [cyclotomic layer decomposition](erdos1052-compressed-suppliers.md#the-budget-of-a-layer).
The forest under consideration has abundance \(A=W/(1+2^{-a})\).
For an odd prime exponent, the initial layer is the direct factor 3
and carries no simple rows. The remaining layer spends four copies of
3. If \(a\) is a power of two, the whole forest spends all five.
For \(a=k\ell\) at \(k=4,8\), keep only the noninitial layer. The
initial forest spends two copies of 3, with abundance \(18/17\) at
\(k=4\) and \(288/257\) at \(k=8\). Dividing by those factors gives
the following centres and budgets.

| Exponent | \(W\) | Charge budget | Already occupied simple primes |
| --- | ---: | ---: | --- |
| Odd prime | \(243/128\) | 4 | None |
| Power of two | \(243/128\) | 5 | None |
| \(4\ell\) | \(459/256\) | 3 | 17 |
| \(8\ell\) | \(6939/4096\) | 3 | 11, 43, 257 |

The [exact replay](erdos1052-transfer243-localisation.py) checks
half-open gaps \([W-2^{-b},W)\). It uses the
[bounded-return search](erdos1052-semiprime-three-intervals.py),
which enumerates in increasing prime order and bounds the remaining
abundance using the ancestry-chain estimates for visible roots and
unseen terminals. The primality filter can admit pseudoprimes,
so this search is an over-approximation.

The full three-copy gaps use only the initial-layer omissions.
At \(4\ell\) the gap at \(b=60\) exhausts 816,812 states, and at
\(8\ell\) the gap at \(b=56\) exhausts 990,657. For \(a\ge b+1\),
the exact layer abundance is in its
gap because \(0<W-A<W2^{-a}<2^{1-a}\). The
[finite Pratt exclusions](erdos1052-pratt-transfer.md#direct-supplier-checks-for-the-three-survivors)
already exclude \(a\le80\) for this transfer, completing both phases.

## Bounding the sites of the returns

More generally, suppose the retained forest has abundance
\(W/(1+2^{-a})\) with \(W<2\). Removing a row \(p\) and all its
ancestors preserves closure under simple children. Their total
abundance is at most \((p+1)/(p-1)\): for successive ancestors
\(p'\ge2p-1\), multiply the resulting telescoping bounds. The
relative loss is at most \(2/(p+1)\). The relative loss for several
paths is at most the sum, by \(1-\prod_i(1-t_i)\le\sum_i t_i\)
for \(0\le t_i\le1\).

If the replay excludes \([W-2^{-b},W)\) with a smaller budget
\(J'\), delete the ancestor paths of every charged row above
\(X=2^{b+5}\). If the original budget is at most five and \(a\ge b+3\),
the abundance after deletion still lies in the gap. Indeed its
absolute deficit from \(W\) is less than
\(2(2^{-a}+10/(X+1))<2^{-b}\). Thus the charge remaining in the
forest must exceed \(J'\), and the original rows up to \(X\) already
spend at least \(J'+1\) copies. For \(J'=2\), the replay gives these cutoffs.

| Exponent | Gap precision \(b\) | At least three copies are returned at rows at most |
| --- | ---: | ---: |
| Odd prime or power of two | 44 | \(2^{49}\) |
| \(4\ell\) | 32 | \(2^{37}\) |
| \(8\ell\) | 48 | \(2^{53}\) |

In both even prime-index phases this locates every noninitial
return. The full three-copy gap at \(W=243/128\), \(b=52\) also
exhausts 298,660 states. It locates four copies at rows at most
\(2^{57}\) for \(a\ge55\). In particular all four noninitial
returns in the odd-prime phase are bounded. The gap argument
applies as stated to any fixed transfer
support if the absolute deficit bound uses twice the number of
deleted rows divided by \(X+1\) in place of \(10/(X+1)\).

## Consequences for seed roots and suppliers

For an odd prime \(a>3\), each simple seed root has order \(2a\)
for the base 2. Thus for \(a\ge2^{48}\) all such roots exceed
\(2^{49}\), so together they can spend at most one copy of 3.
The quotient \((2^a+1)/3\) is \(1\bmod3\) when \(a\equiv1\pmod6\)
and \(2\bmod3\) when \(a\equiv5\pmod6\). The number of charged
roots is respectively zero or exactly one, with a single copy in
the latter case. For a power-of-two exponent, all seed roots have
order \(2a\) and the seed is \(2\bmod3\). For \(a\ge2^{48}\) this
forces exactly one charged seed root, spending either one or two
copies, since at most two copies in total can be above the cutoff.

For \(a\ge2^{53}\), removing one simple seed root costs less than
\(1/(2a+2)\) in relative abundance, since the root is at least
\(2a+1\). Together with the seed correction \(2^{-a}\), this
leaves the abundance in the three-copy gap at \(b=52\). Thus an
odd prime \(a\equiv5\pmod6\) is impossible at and above that bound:
it must have a charged root and deleting it would leave at most
three copies. The same gap forces the unique charged seed root in
the power-of-two phase at \(a\ge2^{53}\) to spend exactly one
copy. At \(a\ge2^{56}\) its root is above \(2^{57}\), so all the
other returns lie at rows up to that cutoff.

In any unbounded family in either surviving phase, a subsequence
therefore has the same four bounded return copies at the same rows.
Only the single direct output at the Fermat seed root may move.

For every odd prime \(a>3\), at most four simple seed-root
components contain any charge. A root of an uncharged component
is \(1\bmod3\) and has dyadic cost one by the
[seed-root parity lemma](erdos1052-uncharged-seed-components.md).
It is then \(1\bmod8\), since \(q\equiv5\pmod8\) would force
\(4\mid\operatorname{ord}_q(2)=2a\). Hence every such root
is \(1\bmod{24a}\). The product of the at most four roots with
charged descendants is therefore congruent to \((2^a+1)/3\)
modulo \(24a\).

In the \(k=4,8\) prime-index branches, the noninitial seed is
\(1\bmod3\) and each of its root primes has order \(2a\). The sole
possible exception would be \(\ell=2^k+1\), giving a forbidden
second copy of the initial prime. There are either zero or two
charged roots by parity and the three-copy budget. Deleting two
such roots spends at least two copies and has relative cost less
than \(1/(a+1)\), because each is at least \(2a+1\). The one-copy
gaps at \(b=8\) and \(b=16\) therefore force zero charged roots
for \(a\ge2^{10}\) and \(a\ge2^{18}\), respectively. These
root-level conditions can be tested using fewer states than the
full exclusions above.

Simple 5 and 7 must occur in every binary forest of transfer 243,
by gaps at \(243/128\) omitting each in turn and retaining all five
copies. Similarly 31 must occur in both even prime-index layers;
the replay uses the full three-copy budget. Each prime needs a
simple forest parent. The orders for 7 and 31 are odd, and the
order for 5 is 4, which would require \(a\equiv2\pmod4\).

The replay can also omit every possible parent of one of these
primes \(r\) by excluding rows \(p\equiv-1\pmod r\). If the unique
parent is above \(X=2^{b+5}\), delete it and its ancestry. The new
forest then has no parent of \(r\) and remains in the specified gap,
a contradiction. For the power-of-two phase at \(a\ge2^{48}\),
also delete its charged seed root so the remaining budget is at
most four. That root exceeds the cutoff for either parent test,
even if it is the parent itself. The row bounds from the replay are

| Exponent | Parent of 5 | Parent of 7 | Parent of 31 |
| --- | ---: | ---: | ---: |
| Odd prime | \(2^{45}\) | \(2^{49}\) | |
| Power of two with \(a\ge2^{48}\) | \(2^{45}\) | \(2^{49}\) | |
| \(4\ell\) | \(2^{37}\) | \(2^{45}\) | \(2^{49}\) |
| \(8\ell\) | \(2^{29}\) | \(2^{45}\) | \(2^{45}\) |

## Further exact seed exclusions

For \(a=2^s\), the seed \(2^{2^s}+1\) has only simple factors
because it is coprime to 3. Its 3-weight is exactly five and every
other odd Pratt weight is at most one, by the
[Pratt transfer identity](erdos1052-pratt-entropy-dust.md).
These are sums of nonnegative contributions. One prime divisor with
too much weight therefore suffices, even with an unknown cofactor.
The [PARI/GP replay](erdos1052-transfer243-pratt-sieve.gp) verifies
39 such witnesses, at stages
\(7\)–\(19\), \(21\)–\(23\), \(25\)–\(32\), \(36\)–\(40\),
\(42,43,48,52,55,58\), and \(61\)–\(64\). It checks the modular
Fermat membership and the complete recursive successor factorisations.
The same replay verifies seed divisors for the 32 odd primes from 83
through 251. At each index their combined 3-weight exceeds five, so
the odd-prime branch can start at 257. Both checks are finite.

The two remaining full-budget targets are the gaps at \(243/128\)
with budgets four and five. The search at width \(2^{-60}\) reaches
relaxed forests for both budgets even with 23, 137 and 547 omitted.
These searches enforce abundance and the successor rules, and the
exact binary seed equation is a separate constraint. The
[exact seed search](erdos1052-transfer243-exact.md) uses that
constraint to close the odd-prime phase.

```sh
python3 erdos1052-transfer243-localisation.py --deep --pratt
```
