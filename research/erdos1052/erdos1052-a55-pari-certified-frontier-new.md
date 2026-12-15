# Certified frontier for the remaining exponent-55 phases

The exact fixed-exponent abundance search excludes the cases `e_3=2`. This
exploratory note considers two further empty-threshold-complement
partitions at `a=55`; it does not certify that they are the only
remaining partitions:

1. the row at 3 is simple and the row at 5 is repeated;
2. the row at 5 is simple and the row at 3 has exponent at least three.

The generic replay deliberately refuses prime factors at least `2^64`.
The scoped script
[`erdos1052-a55-pari-certified-remaining-replay.py`](erdos1052-a55-pari-certified-remaining-replay.py)
leaves the abundance enumerator's source unchanged, substitutes its
large-value factor-certification callback, and wraps candidate generation
with the prime-power prefilter described below.

This note records a **partial frontier**, not an exclusion.  The first
partition was stopped at an unresolved denominator factorisation.  A later
partial run of the second partition reached the separate certified checkpoint
in
[`erdos1052-a55-simple5-partial-checkpoint-new.md`](erdos1052-a55-simple5-partial-checkpoint-new.md).

## Sound candidate-row prefilter

The original bottleneck arose when a scanned candidate row was composite
but expensive to factor completely.  A physical row need only be retained
if it is a prime power.  For every scanned candidate at least `2^64`, the
scoped replay now asks PARI for:

* `ispseudoprime(n)` and, when needed, proof by `isprime(n)`;
* the exact maximal perfect-power test `ispower(n,,&root)`;
* proof by `isprime(root)` when a perfect-power root is returned.

It accepts only a proved prime or a proved prime power whose root and
exponent recompose exactly. It rejects a composite only if it is not a
perfect power or its maximal perfect-power root is composite. Thus this
prefilter is intended to remove no physical row; the incomplete run has
not been independently audited as a search certificate.

Large reduced denominators are different: their complete prime support is
needed by the denominator recursion.  Those values are still fully factored
by PARI, every returned factor is proved prime with `isprime`, and the
factorisation is checked by exact recomposition.

## Fully resolved 133-digit denominator

The new prefilter bypassed the original hard composite candidate and reached
the 133-digit reduced denominator

\[
\begin{split}
N_{133}={}&746120085179247087065387386568603945339762809219337450845623427629\\
&6678480869718007879291784681425046236827594218011650798373341705109.
\end{split}
\]

PARI completely factored it as

\[
\begin{split}
N_{133}={}&11^6\cdot683\cdot997\cdot2971\cdot9787\cdot15683\cdot47017
 \cdot81031\cdot48912491\cdot171485959\\
&\cdot1226304887\cdot43839548142520315511
 \cdot403311806328660760983941\\
&\cdot19574715158164317950614181186239.
\end{split}                                           \tag{1}
\]

Exact multiplication reproduces `N_133`, and PARI `isprime` returns one for
every displayed base.

## The unresolved 242-digit denominator

The search then reached

\[
\begin{split}
N_{242}={}&417151373801229614859973559827126773639540121875682501187743155767\\
&632371676371006132018240399122769401207592681441810922212320657235900117\\
&516118654614448676918597232375789692126424270592169907137109914040665161\\
&29157478612047948249934110285513.
\end{split}
\]

FactorDB reported the partial factorisation

\[
 N_{242}
 =11^6\cdot683\cdot997\cdot2459\cdot2971\cdot9787\cdot15683
  \cdot47017\cdot81031\cdot C_{205},                 \tag{2}
\]

where

\[
\begin{split}
C_{205}={}&809423260477364548262658352469227411140739093512501286536413079785\\
&884253571755332609477667965351935477504080360396964292403183110040381733\\
&2645924382898662802934068005690526332720330860789545971072397893041.
\end{split}
\]

The source was the read-only FactorDB API (`factordb.com/api`, queried
2026-12-06).  Independently:

* exact Python multiplication verifies (2);
* PARI `isprime` proves every displayed small factor prime;
* PARI gives `ispseudoprime(C_205)=0` and `ispower(C_205)=0`.

Thus `C_205` is definitely composite and is not a perfect power.  The later
checkpoint analysis in
[`erdos1052-a55-partial-support-pruning-new.md`](erdos1052-a55-partial-support-pruning-new.md)
refines this initial FactorDB frontier: `C_205` contains six already-certified
factors from `N_133`, leaving a genuinely unresolved 106-digit composite
`Q_106`.  It still cannot be discarded: it belongs to a reduced denominator
whose individual prime bases drive the compulsory-row recursion.

## Stopping point and reproduction

PARI spent about four CPU minutes attempting to factor `N_242` after the
candidate prefilter had advanced through the earlier frontiers.  The run was
stopped cleanly on feasibility and resource grounds.  The Python and GP
processes both exited.  No solution, exclusion, or survivor was produced.

To reproduce the incomplete first-partition search, run

```bash
python3 research/erdos1052/erdos1052-a55-pari-certified-remaining-replay.py simple3
```

The script logs every large denominator before factoring and every accepted
large prime-power row.  Its caches are in-memory only, so this command
restarts rather than resumes the recursion.  A useful continuation must
either factor the reduced `Q_106`, add a sound branch prune from its certified partial
support, or checkpoint the exact recursion.  Repeating the unchanged
unbounded factor call is not a completed verification strategy.

The `simple5` command represents the other remaining partition.  It has not
been executed to completion; its first hard 261-digit residual denominator is
preserved by
[`erdos1052-a55-simple5-partial-checkpoint.py`](erdos1052-a55-simple5-partial-checkpoint.py),
and no exclusion claim is made about it.
