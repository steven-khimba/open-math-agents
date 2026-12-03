# A compulsory finite non-pure vertex for the \(3^{19}\) Fermat packet

In the pure Fermat \(3^{19}\) branch \(a=2^t\) with \(t\ge50\), every
binary supplier packet has at least one of the following:

- A charged nonleaf of label at most \(2^{74}\).
- Two leaves of labels at most \(2^{67}\) whose least common supplier
  has label at most \(2^{74}\).

The packet may have arbitrarily many leaves. If 47 is absent as a
leaf, the corresponding bounds are \(2^{62}\) and \(2^{52}\).
The same statements hold in pointwise limits as \(t\to\infty\).

## The projected pure-chain collection

The [fixed-core reduction and mandatory-leaf computation](residue-path-gain-caps.md)
give the binary packet charge 14, its gain
\[
  G=\frac{R}{1+2^{-2^t}},\qquad R=\frac{4782969}{4194304},
\]
the unavailable core labels
\[
  5,\ 7,\ 11,\ 13,\ 23,\ 31,\ 131,\ 389,\ 2851,\ 101917,
\]
and the leaves 17 and at least one of 47 and 53. These statements hold
for \(t\ge50\), with no leaf-count restriction.

The product of the terminal primes is \(2^{2^t}+1\), congruent to
\(-1\) modulo 3, so at least one terminal is charged. A terminal
prime \(p\) has \(\operatorname{ord}_p(2)=2^{t+1}\), hence
\(p\ge2^{t+1}+1\) and \(p\equiv1\pmod4\). A terminal that was also
a leaf would have \(p+1=2\cdot3^j\) with \(j\le14\), which is too
small for \(t\ge50\). In particular one charge unit occurs at a
nonleaf, leaving leaf charge at most 13.

Take the original leaves as atoms. Retain all vertices with exactly
one atom below them, and cut each of the resulting separate upward
paths immediately before its first charged nonleaf. Let \(P\) be the
retained gain. All original leaves are still present. Every retained
nonleaf has a single child and is uncharged, so the collection has
pure unary continuations and total charge at most 13.

One [exact one-sided replay](fermat-e19-fixed-root-pure-47-gap69.out)
with required roots \(17,47\) excludes \([R-2^{-69},R]\)
in 3,394,769 nodes. The
[other replay](fermat-e19-fixed-root-pure-53.out) requires \(17,53\)
and forbids 47. It excludes radius \(2^{-57}\) in 123,571 nodes.
For that second case 47 was absent as an original leaf. Since 47 is
charged, it also cannot occur as a retained nonleaf. Therefore these
two cases cover the projected collection. As \(P\le G<R\), they give
\(P\le R-\delta\) with \(\delta=2^{-69}\) or \(2^{-57}\), respectively.

Since \(R<23/20\) and \(t\ge50\),
\[
  R-G < \delta/1024,\qquad
  \log(G/P)\ge(G-P)/G > \frac{1023}{1024}\frac{20}{23}\,\delta.
\]

## Bounding the removed vertices

Set \(Y=2^{67}\), \(Z=2^{74}\) in the first case and \(Y=2^{52}\),
\(Z=2^{62}\) in the second. Call a leaf low if its label is at most
\(Y\). Suppose neither of the corresponding configurations occurs.
Use the ancestor-path bound from
[the factorial-tail argument](fork-rank-gain-budget.md).
The log gain of the common ancestors of a leaf pair \(p,q\) is at
most \(1/(pq-1)\).

The mandatory low leaves spend at least three or five units of
charge, so the high leaves have charge budget at most ten or eight.
The [threshold checker](check_e19_fork_threshold.py) bounds their
reciprocal sum \(W_{\rm high}\) by a knapsack. For each positive
charge \(j\), it lists the first \(\lfloor \mathrm{budget}/j\rfloor\)
possible high labels \(2^b3^j-1\) surviving the primality screen,
admitting all candidates after 80 positions. Their reciprocals
bound any set of the same size and charge, and the knapsack
maximizes their sum across charges. For neutral leaves it sums
reciprocals at screened prime exponents \(b<120\) and adds
\(\sum_{b\ge120}2^{1-b}=2^{-118}\).

A minimal vertex with both a low and a high leaf below it is the
least common supplier of such a pair \(p,h\). Here \(p\ge17\).
These minimal vertices are incomparable, so their subtrees are
disjoint and the selected high leaves are distinct. Their upward
paths cover all vertices with both categories below them and
contribute at most \(W_{\rm high}/16\), using
\(1/(ph-1)\le1/(16h)\). Vertices with at least two high leaves and
no low ones are covered by high-high leaf-pair paths. Their log
gain is at most \(W_{\rm high}^2\), from
\(1/(h h'-1)\le2/(h h')\). The combined bound is thus
\(W_{\rm high}/16+W_{\rm high}^2\).

A minimal vertex with at least two low leaves below it is the least
common supplier of some pair of low leaves. These minimal vertices
are incomparable and their low leaves are disjoint. With \(N\) low
leaves there are at most \(\lfloor N/2\rfloor\) such upward paths,
covering every vertex with two or more low leaves below it. Under
the assumed absence of a witness, each path starts above \(Z\).
Its log gain is at most \(2/(Z-1)\).

There are at most six low neutral leaves in the first case and five
in the second. Their exponents must be prime. The core contains the
labels with exponents 3 and 5, and the threshold checker verifies
proper factors for the other excluded exponents through 67.

Let \(J\) be the total charge at the leaves. The mandatory roots
give \(J\ge3\) and at most \(J-1\) charged leaves in the first case.
In the second case they give \(J\ge5\) and at most \(J-3\) charged
leaves. Thus \(N\le6+J-1\) or \(N\le5+J-3\). There are at most
\(14-J\) charged nonleaves.
Each first charged nonleaf in the removed rank-one paths is above
\(Z\) and contributes log gain at most \(3/[2(Z-1)]\) on its
whole path by the [charged path cap](residue-path-gain-caps.md).
The low-pair and charged-path contributions are therefore bounded
in terms of \(J,N\) by
\[
 \frac{2\lfloor N/2\rfloor+(3/2)(14-J)}{Z-1}.
\]

These contributions cover every removed vertex. The exact checker
gives combined bounds \(81\delta/100\) and \(79\delta/100\),
each less than the required \((1023/1024)(20/23)\delta\).
This proves the disjunction. Every vertex label
and child edge in a witness is bounded by \(Z\). There are finitely
many configurations among these bounded labels, so the conclusion
also survives pointwise convergence.

## Replaying the pure-chain gaps

Run from the repository root.

~~~sh
python3 results/cyclotomic/check_e19_fork_threshold.py
python3 results/cyclotomic/check_interleaved_pure_chain_gain.py \
  --compress-starts --earliest-event --target-skips --gap-bits 69 --one-sided \
  --charge 13 --bits 95 --max-precision 95 --max-steps 22000000 \
  --ratio 4782969 4194304 --require 17:2 47:1 \
  --forbid 5 7 11 13 23 31 131 389 2851 101917
python3 results/cyclotomic/check_interleaved_pure_chain_gain.py \
  --compress-starts --earliest-event --target-skips --tight-margins \
  --charge 13 --bits 95 --max-precision 95 --max-steps 22000000 \
  --ratio 4782969 4194304 --require 17:2 53:3 \
  --forbid 5 7 11 13 23 31 47 131 389 2851 101917
~~~
