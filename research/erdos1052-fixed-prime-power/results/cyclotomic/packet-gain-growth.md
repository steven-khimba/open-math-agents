# A quantitative lower bound from the packet gain

Let an ordinary supplier packet have full gain \(G\le2\),
ordinary primes \(p_1<\cdots<p_k\), and fixed dyadic
target \(R=r/d>1\) in lowest terms. Put
\(\delta=|G-R|\). At every prefix, let \(A_i\) be its
gain and \(D_i\) the product of its primes whose ordinary
supplier has yet to be processed. Here \(A_0=D_0=1\).
Internal ordinary factors cancel, so

\[
 A_i=\frac{2^{B_i}q^{J_i}}{D_i}.
\]

For \(i>0\), \(D_i>1\) since the largest prefix prime
is still open, and \(D_i\) is odd and coprime to \(q\).
Thus \(A_i\ne R\); also \(A_0\ne R\). Consequently
\(|A_i-R|\ge1/(dD_i)\), including at the full packet.
In particular \(\delta>0\).

Let \(j\) be the first index with
\(D_j\ge1/(2d\delta)\). It exists by applying the
separation bound to the full packet. When
\(\delta<1/(2d)\), it is positive. For every \(i<j\),
the [prefix gap inequality](PacketGrowthBound.lean) gives

\[
 G-A_i\ge\frac1{2dD_i}.
\]

Each later prime is at least \(p_{i+1}\), hence

\[
 G-A_i
 \le G\log(G/A_i)
 \le\frac{2k}{p_{i+1}}.
\]

It follows that \(p_{i+1}\le4dkD_i\) before the cutoff.
The next prefix consumes its chosen ordinary children
from the open product and adds \(p_{i+1}\), so
\(D_{i+1}\le 4dkD_i^2\). The repeated-squaring
inequality, also [checked in Lean](PacketGrowthBound.lean),
now gives

\[
 \log\frac1{2d\delta}
 \le \log D_j
 \le (2^j-1)\log(4dk)
 \le (2^k-1)\log(4dk).
\]

## An index-dependent tail bound

The same argument gives a stronger bound via a leaf
cover. Put \(p=p_{i+1}\). At most \(i\) leaves have
already been processed; the upward path from each
has at most one suffix above the cutoff. There are also
at most \(e\) unprocessed charged leaves. Every one
of these paths has logarithmic gain at most
\(2/(p-1)\le3/p\). Every other new leaf is
\(2^b-1\ge p\). Summing the caps over all integers
\(b\ge\lceil\log_2(p+1)\rceil\) bounds their total
logarithmic gain by
\(\sum_b2/(2^b-2)\le8/(p+1)\). Thus

\[
 G-A_i\le \frac{6(i+e)+16}{p_{i+1}}.
\]

In particular, at every fixed prime cutoff \(X\) the
unprocessed gain is uniformly \(O((\log X+e)/X)\):
the number of already processed neutral leaves is
at most \(\log_2(X+1)\), and there are at most \(e\)
charged leaves in total.

Before the obligatory gain cutoff, set
\(C_0=2d(6e+16)\). Combining the last display with
the prefix separation and updating the open product
gives \(D_{i+1}\le C_0(i+1)D_i^2\). After taking
logarithms and iterating, use

\[
 2^{-j}\log D_j
 \le\sum_{i=0}^{j-1}2^{-i-1}\log(C_0(i+1))
 \le\log C_0+1 .
\]

The last step uses \(\log(i+1)\le i\) and
\(\sum_{i\ge0}i2^{-i-1}=1\). This yields the explicit
lower bound

\[
 k\ \ge\
 \log_2\left(\frac{\log(1/(2d\delta))}{\log C_0+1}\right).
\]

For a fixed core and a packet with
\(\delta\le C\exp(-cL)\) for fixed \(C,c>0\), it follows
that \(k\ge\log_2 L-O(1)\). This applies to either
positive-lane Aurifeuillean factor with \(L=\ell\) and
to the charged Fermat packet with \(L=2^t\). The same
constant can be chosen over any fixed finite collection
of target gains, as for a fixed \(q^e\).

## Stronger bound when the number of leaves is bounded

Suppose the full packet has at most \(K\) ordinary leaves.
Cover the remaining vertices by the upper suffixes of
the \(K\) leaf-to-root paths. Each suffix starts at an
ordinary prime at least \(p_{i+1}\) and contributes gain
at most \((p_{i+1}+1)/(p_{i+1}-1)\) by telescoping the
slowest permitted path \(x\mapsto2x-1\). This gives

\[
 G-A_i\le \frac{4K}{p_{i+1}-1},\qquad
 p_{i+1}\le (1+8dK)D_i=:c_0D_i
 \quad(i<j).
\]

There are at most \(K\) open primes at any prefix: the
subtrees of distinct open primes have disjoint ordinary
leaves. Record their logarithms in a sorted vector of
length \(K\), padding with zeros. Each update uses at
least one slot, since an added leaf uses a free slot,
and any other added vertex consumes at least one open
child. The updated value is bounded by the previous
coordinate sum plus \(\log c_0\). Other slots stay
fixed or are cleared. In sorted coordinate order the
largest possible update therefore replaces the smallest
coordinate by this upper bound and keeps all others.
This operation is monotone in the sorted coordinates.
Iterating it from the zero vector dominates every actual
prefix vector before or at \(j\).

If \(K=1\), this comparison gives \(D_j\le c_0^j\).
In particular \(k\ge\log(1/(2d\delta))/\log c_0\), which
is linear in \(L\) when the gain error is exponentially
small in \(L\).

For \(K\ge2\), let \(\lambda_K\in(1,2)\) uniquely satisfy
\(\sum_{h=1}^K\lambda_K^{-h}=1\). Add the constant
\(b=\log c_0/(K-1)\) to each coordinate. The dominating
operation now replaces the smallest coordinate by the
sum of all the coordinates. Beginning with \(K\) copies
of \(b\), the successive appended values obey the recurrence
whose next value is the sum of its previous \(K\) values.
Their \(n\)-th value is at most \(b\lambda_K^{K-1+n}\)
by induction. Hence

\[
 \log\frac1{2d\delta}
 \le \log D_j
 \le Kb\lambda_K^{K-1+j}
 \le Kb\lambda_K^{K-1+k}.
\]

Thus for fixed \(K\ge2\), a packet with exponential
accuracy in \(L\) has at least
\((\log L)/(\log\lambda_K)-O(1)\) ordinary vertices.
For \(K=2\), \(\lambda_2\) is the golden ratio. These
are lower bounds on the number of vertices. They
leave open whether the number of leaves or the
complexity of the unary stretches must be large in
every remaining branch.
