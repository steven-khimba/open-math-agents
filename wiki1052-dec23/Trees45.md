# Many disjoint trees with payments at every early stop

Use [Heavy45](Heavy45.md) and its parameters. Let n be unitary
perfect, e_q=ν_q(n), k_q the largest power of two dividing e_q
for present primes. Say q pays r when r is an odd prime dividing
q^e_q+1. A simple prime has e_q=1. Suppose [X,2X) contains
at least X/(V² log X) simple primes and X tends to infinity.
This applies to a sequence of bands whenever a positive amount
of log abundance escapes, by [CommonSupply](CommonSupply.md).
There is **no condition on the least split prime, split quantile,
or size of n**.

Put b=⌊w/100⌋, h=⌊w/8⌋. There are ⌊M⌋ groups, each of b roots
with at least ⌊X^(1−1/V)⌋ common simple suppliers from the band.
Each root starts a tree on h available layers including the
root. Every tree prime q has e_q≥M⁴. At each such q:

* If k_q<G and a layer remains, there are b distinct smaller
  children r with ord_r(q)=2k_q. Either all get one copy in
  q^e_q+1 or all get at least two copies and divide e_q.
  Each child has at least ⌊M⁴⌋ suppliers in the parent layer
  having exponent ≥M⁴ and the same payment type (single or multiple).
* If k_q≥G, stop and attach primes z as in Heavy45 (1).
  In particular the product of the selected powers dividing
  q^e_q+1 is at least q^((1−3/V) min(k_q,C)). These extra
  primes need not have large exponent.

All tree vertices, attached primes and selected common suppliers
are distinct across roles, trees and groups. The additional
suppliers in the first bullet are counted, not selected. One can
also reserve ⌊M⌋ of them privately per child by greedy choice,
since the selected common suppliers are outside every parent layer.

Consequently an avoiding configuration must permit trees of
growing depth or the stated large payments. The result gives no
contradiction with the total number of available prime powers.

## Construction

Give layer i=1,...,h the interval

    3V/4−2iw ≤ log log q < 3V/4−(2i−1)w.

Each has width w and lies above V/4. The next layer's maximum
prime is at most the preceding minimum raised to exp(−w).
Call these endpoints U_i and Y_i (upper and lower respectively).
Build one group at a time, avoiding all vertices of earlier
groups including attachments. Choose the common suppliers
only at the end. The forbidden set has size M^(1.5+o(1)) or
less since (1+b)^h=M^o(1).

In each layer first restrict to present primes of exponent ≥M⁴.
In layer i<h delete any such q paying an r of the next layer
with fewer than M⁴ distinct such suppliers from layer i for
the actual payment type. This deletes at most 2M⁴ U_{i+1}
primes. This count uses suppliers before any deletion. Also
discard q with r² dividing q^k+1 for any next-layer prime r
and dyadic k<G. Brun–Titchmarsh for at most k roots modulo
r² costs O(G/Y_{i+1}) relative to B/log B on each band [B,2B)
in layer i. These costs are negligible even multiplied by G.
Every remaining edge via q^k+1 at k=k_q now has its child
of exponent ≥M⁴ by the number of suppliers and has the
asserted type by lifting the exponent.

Preassign attachments to the high k_q primes of all layers.
For each assigned q add 1/q to the load at each chosen z.
Avoid the forbidden set and primes with load already ≥M^(−2).
Total load is O(CV) by Mertens, so the final forbidden and
saturated union has size <M³. By Heavy45 with this final
union, even a failed q had to belong to the exceptional set
for its band and progression. The load at any prime is at
most 2/M². Exclude forbidden q throughout.

## Constructing the lower subtrees first

We show backwards that of present primes of exponent ≥M⁴
in layer i with q≡1 mod 2d, d dyadic ≤G, the unassigned
ones have reciprocal sum o(1/d) uniformly. Here unassigned
includes all deletions and any failed tree construction.
For the last layer this follows from Heavy45 on summing
bands, since each such sum of 1/log B over dyadic bands is
O(w). Boundary bands can be covered starting at Y_i.

For layer i and each dyadic k<G use as candidates the next
layer primes r≡1 mod 2k, omitting only the unassigned present
ones of exponent ≥M⁴. Absent and low-exponent primes remain
in the sieve. No surviving parent of actual label k can hit
them. By [Order5 (4)–(5)](Order5.md#prime-distribution-needed-for-the-targets)
and induction their k-weighted reciprocal mass is (1+o(1))w.
The estimates apply since log(2G)≪exp(w/20) and even the
smallest log prime is ≥exp(V/4). Among q≡1 mod 2d
in [B,2B), fewer than 2b hits costs

    ≪ B/(d log B) · 2^(2b) exp(−(1+o(1))w/2)

by taking retention probability 1/2. Sum over the J dyadic
choices and over bands to get o(1/d) reciprocal weight.
If the hit subtrees are mutually disjoint and avoid q,
choose b children of one payment type.

## Collision estimates

For each layer i bound the largest load L_i of any vertex,
including attachments, across assigned subtrees rooted
there, counting 1/q per tree with root q. Each tree has
at most S=(1+2C)(1+b)^(h+1)=M^(0.5+o(1)) vertices.
The contribution from a root itself or a direct attachment
is at most 1/Y_i+2/M². For each next-layer root r, all
parents with some dyadic k<G hitting r have reciprocal
sum O(Gw/r) by Brun–Titchmarsh over their bands. Thus

    L_i ≤ 1/Y_i+2/M²+O(Gw)L_{i+1} ≤ M^(−2+o(1))

by iteration with L_{h+1}=0, since h log(Gw)=o(log M).
This bound only uses the lower-layer construction.

The sum of 1/(rr') over distinct next-layer roots with
intersecting subtrees is ≤L_{i+1} O(wS) by summing squared
loads. For fixed r,r' use at most k² classes modulo rr'
for parents hitting both. Brun–Titchmarsh costs in total
O(G²w² S L_{i+1})=o(1/G) reciprocal weight. A parent q
itself in a hit subtree costs at most U_{i+1} S/Y_i=o(1/G)
by counting its possible occurrences. These estimates finish
the induction. All the upper bounds for exceptional weights
at each step are independent of errors in earlier steps once
the next layer loses at most 1/d, so they hold uniformly
as h grows.

## Choosing the roots

Repeat the hit argument for simple p∈[X,2X), k=d=1 and
layer 1. First discard p paying a root with fewer than M⁴
simple suppliers in the band, costing ≤M⁴ U_1. This ensures
all hits are present of exponent ≥M⁴. The sieve exceptions
cost o(X/(V² log X)). Intersections cost O(X w S L_1/log X)
by Brun–Titchmarsh and the same squared-load sum. Some b
disjoint roots therefore have ≥X^(1−1/(2V)) common simple
suppliers by pigeonholing, since U_1^b=X^o(1/V).
Repeat for all groups. Finally remove the selected vertices
and all previously chosen common suppliers from each list.
Their number is at most MSb+M X^(1−1/V)=o(X^(1−1/(2V))),
as required. The construction uses the analytic estimates
cited above and is not formally verified.
