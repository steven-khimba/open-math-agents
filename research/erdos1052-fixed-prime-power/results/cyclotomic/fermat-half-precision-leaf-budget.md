# A leaf budget for residues just below half precision

Fix a repeated-prime core \(q^e\). Suppose the
ordinary seed roots of a packet have product
\((2^E+1)/M_0\) with \(M_0\) odd. Assume ordinary
primes occur at most once in the supplier forest.
Let an ordinary label have the signed representation
\[
 v=2^kK\pm r,\qquad K,r>0\text{ odd},\quad r<v,
 \qquad d=E-2k\ge0,
\]
and put \(H=d+\lceil\log_2(r+2)\rceil+4\).
Except for the positive surrogate 1 that transports
to 1 in the whole binomial, we have
\[
 \boxed{\quad
 k\le 3H+3+(d+2)\bigl(2e+\pi(d+2)\bigr).
 \quad}
\tag{1}
\]
The exception in the pure Fermat branch \(E=2^t\),
\(t\ge3\), is only the full root \(2^E+1\) itself.
Neither a bound on the number of leaves nor a bound
on the number of side children at a path vertex
is assumed.
Here \(\pi(d+2)\) may be replaced by the number
of actual Mersenne-prime exponents at most \(d+2\),
or just the number of such exponents available to
the packet after removing fixed ordinary primes.
If the packet has \(L\) leaves and \(R\) roots,
the entire factor \(2e+\pi(d+2)\) may also be
replaced by \(J+L-R\), where \(J\le e\) is the
packet's total charge.

The same estimate applies to a product of any
nonempty group of siblings, or any nonempty group
of seed roots. In the first case take the product
as the affine input, and absorb the other sibling
labels into the first upward multiplier. In the
second case there is no upward multiplier, and
the other seed roots go into \(P\). The proof
uses the prime leaves of the omitted subtrees
and does not require the marked product itself
to be prime. For such products retain the stated
exception when the positive surrogate transports
to 1, since the argument restricting it to a
single prime label uses primality.

## Counting the low-odd-multiplier prefix

Use the [signed affine transport](fermat-multiple-signed-splits.md#an-adaptive-forbidden-interval-below-half-precision)
from \(v\) to its component root. Put \(C\)
for the full multiplier, \(P\) for the other
seed roots times \(M_0\), \(X=2^{k+d}\), and
let \(m>0\) be defined by \(PCK=X\mp m\).
The case \(k\le2H+2\) is immediate. Otherwise
that transport gives
\[
 \begin{gathered}
 mK\le2^H,\quad a=v_2(C)=v_2(m)\le H,\quad
 P\mid m^2+2^d,\quad PCK\ge X/2,\\
 \left|f_{\rm end}-\frac{mK}{2^d}\right|
              \le2^{2H+2-k},
 \qquad f_j=r\mp D_j/C_j ,
 \end{gathered}
\]
where \(x\mapsto C_jx-D_j\) is the map after \(j\)
ascending steps. The \(f_j\)'s stay on the same
strict side of \(mK/2^d\), whose reduced denominator
is \(2^s\) with \(s=\max(0,d-a)\).

Call the next multiplier after \(C_j\) large if
it is at least \(4\cdot2^{\max(0,s-v_2(C_j))}\).
The argument in the linked transport proof shows
that at the first such step the final gap is at
least \(2^{-s-1}/C_j\). Write \(C_*\) for the
multiplier of the entire prefix strictly before
that step, or \(C\) itself when there is no such
step.

Within this prefix, a step with an odd factor
has whole multiplier less than \(2^{s+2}\).
Every such step has either a positive core charge
or an off-path ordinary child less than \(2^{s+2}\).
There are at most \(e\) charged steps. For each
other step choose a leaf of one off-path child
subtree. All the chosen leaves are distinct,
because these side subtrees are disjoint.
At most \(e\) chosen leaves carry charge. Each
remaining chosen leaf is a Mersenne prime
\(2^h-1\) with prime \(h\le s+2\). Thus at most
\(2e+\pi(s+2)\) steps in the prefix have any
odd factor. Their odd parts contribute at most
\((s+2)(2e+\pi(s+2))\) bits altogether, and the
dyadic parts of all prefix steps contribute at
most \(a\). Hence
\[
              \log_2 C_*
                 \le a+(s+2)(2e+\pi(s+2)).
\]

For the explicit leaf-count version, there are at
most \(J\) charged steps and at most \(L-R\) side
subtrees. The subtree at the mark and the \(R-1\)
other root components use at least \(R\) distinct
leaves outside those side subtrees.

If a large step occurs, compare the lower
gap \(2^{-s-1}/C_*\) with the upper gap
\(2^{2H+2-k}\). This gives
\(k\le \log_2 C_*+s+2H+3\).
In the other case, \(PK\le2^{2H+1}\) and
\(PCK\ge X/2\) give the bound with \(s+3\)
replaced by 2. Now use \(a+s=\max(a,d)\le H\)
and \(s\le d\) to conclude (1).

## Quantitative consequences

The [elementary primorial estimate](exact-seed-denominator-walk.md#a-growing-fork-below-a-sole-seed-root)
gives \(\pi(u)\le(2+o(1))u/\log_2u\).
For fixed \(e\) and fixed residual \(r\),
if \(k\to\infty\), (1) gives
\[
 d\ \ge\ (1/2-o(1))\sqrt{k\log_2 k}.
\]
Indeed \(k\le(2+o(1))d^2/\log_2 d\) first
implies \(\log_2 d\ge(1/2-o(1))\log_2 k\),
which then gives the displayed bound. In particular
if \(k\sim E/2\), the difference \(E/2-k\)
is at least \((1/(4\sqrt2)-o(1))\sqrt{E\log_2 E}\).

Allowing the residue to vary, (1) also gives
\[
 \log_2(r+2)\ \ge\
 \frac{k}{3}-d-6-\frac{(d+2)(2e+\pi(d+2))}{3}.
\]
Thus the forbidden signed-residue interval of
\(E/6-o(E)\) bits persists below half precision
whenever \(d=o(\sqrt{E\log E})\).
In a family with a uniform bound on the number of
available neutral leaves, the same inequality
makes the deficit from half linear in \(E\) for
every fixed signed residue.
