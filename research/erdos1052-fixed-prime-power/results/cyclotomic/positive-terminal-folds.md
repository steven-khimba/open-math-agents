# Positive terminal folds without a spacing condition

Use the numerical-cut setting of
[clustered terminal cuts](clustered-terminal-cut-span.md).
Write \(B\) for the normalized cut span, \(D>0\) for its
integer deficit, \(C>0\) for the bounded odd coefficient,
and \(x=\log_2Y\) for the cutoff. Thus \(B=B_F+O(1)\),
and the product of the cut terminals divides \(D+C2^B\).
For a proper cut the remaining log gain is
\(\gg D2^{-B}\) and \(\ll_e (x+1)2^{-x}\).
A whole finite cut instead has \(D=1\).

Mark distinct terminals \(p_1,\ldots,p_r\), where
\(p_i=Q_i2^{k_i}-1\), \(Q_i\) is odd, and \(k_i\ge2\).
Their order can be chosen freely. Leave \(p_r\) for last
and write \(K=k_r\). Define the lattice counts
\[
 W_0=1,\qquad
 W_j=\#\{(a_1,\ldots,a_j)\in\mathbb Z_{\ge1}^j:
                          \textstyle\sum_{i\le j}a_i k_i\le B\}.
\]
Put \(W=\sum_{j=0}^{r-2}W_j\), \(w=W_{r-1}\), and
\[
 m_j=\max\left(0,\left\lfloor
                    \frac{B-\sum_{i<j}k_i}{k_j}\right\rfloor\right),
 \qquad T=\prod_{j<r}Q_j^{m_j}.
\]
An empty sum of corrections is zero and an empty product is one.

## The positive fold

Start with \(a_0=D\) and a single monomial \(N_0(X)=X^B\).
At step \(j<r\) a term \(v2^n\) of \(N_{j-1}(2)\) has
\(n=ak_j+b\), \(0\le b<k_j\), and \(a\le m_j\).
Use the exact identity
\[
 Q_j^{m_j}v2^n =
 vQ_j^{m_j-a}2^b
 +(Q_j2^{k_j}-1)\,
             vQ_j^{m_j-a}2^b\sum_{d=0}^{a-1}
                                       (Q_j2^{k_j})^d .
\]
Summing yields
\[
 Q_j^{m_j}N_{j-1}(2)=R_j+p_jN_j(2).
\]
Here \(R_j\ge0\) is the sum of the first terms, and \(N_j\)
is the polynomial whose terms are the geometric sums on the right,
retaining multiplicities. An incoming monomial with exponent \(n\)
produces one quotient term at each exponent \(n-h k_j\) with
\(1\le h\le\lfloor n/k_j\rfloor\). Thus the number of quotient
terms counted with multiplicity is exactly \(W_j\). The coefficients
of each term in \(N_j\) and in the residue sum \(R_j\) are
bounded by \(\prod_{i\le j}Q_i^{m_i}\) before coalescing terms.
In particular
\[
 R_j\le W_{j-1}2^{k_j-1}\prod_{i\le j}Q_i^{m_i}.
\]

Inductively define the positive integer
\[
 a_j=(Q_j^{m_j}a_{j-1}+C R_j)/p_j.
\]
It is integral because \(p_j\mid a_{j-1}+C N_{j-1}(2)\).
The exact identity
\[
 a_j+C N_j(2)=Q_j^{m_j}(a_{j-1}+C N_{j-1}(2))/p_j
\]
maintains divisibility by each remaining prime. No inverses
of any \(Q_i\) at other terminal primes are needed. Writing
\(P=\prod_{i<r}p_i\), unrolling the recurrence gives
\[
 \frac{TD}{P}
 =a_{r-1}-C\sum_{j<r}
                   \frac{R_j\prod_{j<i<r}Q_i^{m_i}}{\prod_{j\le i<r}p_i}
 \ \ge\ a_{r-1}-CTW .
 \tag{1}
\]
The bound uses \(p_j\ge2^{k_j}-1\ge2^{k_j-1}\).

## A Mersenne final terminal

Let \(Q_r=1\) and write \(\operatorname{wt}_2\) for binary
weight. Every positive multiple of \(2^K-1\) has binary
weight at least \(K\), by cyclic carries modulo \(K\).
The [Lean weight lemma](MersenneDigitWeight.lean) checks the
sum-of-powers and two-summand forms. Apply this to \(a_{r-1}+C N_{r-1}(2)\). The weight of
\(C N_{r-1}(2)\) is at most
\(\operatorname{wt}_2(C)(1+\lceil\log_2T\rceil)w\).
Consequently, with
\[
 g=K-\operatorname{wt}_2(C)(1+\lceil\log_2T\rceil)w ,
\]
if \(g\ge1\) and \(2^{g-1}\ge1+CTW\), then
\[
                    D\ge (P/T)2^{g-1}.
 \tag{2}
\]
If all marked terminals are Mersenne, \(T=1\), and
\(P\ge 2^{\sum_{i<r} k_i-1}\). The latter follows since the
exponents are distinct and \(\sum_{k\ge2}2^{-k}=1/2\).
Thus the loss in the lower bound on \(\log_2 D\), relative
to \(\sum_i k_i\), is at most \(\operatorname{wt}_2(C)w+2\).

For two Mersenne terminals with exponents \(k<\ell\), take
\(\ell\) first. Then \(W=1\), \(w=\lfloor B/\ell\rfloor\),
and (2) gives the product-sized lower bound
\[
  \log_2D\ \ge\ \ell+k-\operatorname{wt}_2(C)\lfloor B/\ell\rfloor-2
\]
whenever the stated size condition holds. There is no limitation
on \(\ell-k\) and no rounding to the next multiple of \(\ell\).

## A general final terminal

Use the same folds with \(p_r=Q_r2^K-1\) arbitrary.
If \(w=0\), then \(p_r\mid a_{r-1}\), so
\(a_{r-1}\ge p_r\). Otherwise write \(C N_{r-1}(2)\)
as \(w\) positive terms \(c_h2^{n_h}\), and let
\[
 U=\left\lfloor\frac{\max_h n_h+K-1}{K}\right\rfloor,\qquad
 L=\left\lceil\log_2\left(4Q_r^U\sum_h c_h\right)\right\rceil .
\]
If \(wL<K\), then among the integers \(0\le s\le wL\)
there is a shift such that every \((n_h+s)\bmod K\)
is less than \(K-L\). Indeed, each term excludes only \(L\)
residues modulo \(K\), and the shifts being tested are distinct
modulo \(K\). Multiply the final congruence by \(Q_r^U2^s\)
and use \(Q_r2^K\equiv1\pmod{p_r}\) to fold each exponent.
All resulting odd-coefficient exponents of \(Q_r\) are
nonnegative, and the total of the folded terms is at most
\(2^K/4\). It follows that
\[
 Q_r^U2^s a_{r-1}\ge p_r-2^K/4\ge 2^{K-1}.
\]
Define \(g=K-1-wL-U\log_2 Q_r\). Then \(a_{r-1}\ge2^g\);
if \(2^{g-1}\ge CTW\), (1) again gives (2).
For \(w=0\), one can instead use \(g=K-1\) and the same
size condition. This proof includes cuts with no Mersenne
terminal. The coefficient this rotation is allowed to discard
is controlled by \(\sum c_h\le C T w\).

## Cut consequences and a full-terminal restriction

If a proper cut satisfies (2), its numerical tail bound gives
\[
 B_F\ \ge\ x+\log_2 P+g-\log_2 T-O(\log_2(x+1)).
 \tag{3}
\]
A whole finite cut is excluded whenever the right side of
(2) exceeds one.

For fixed \(u_0\), assume every marked \(k_i\ge K=k_r\to\infty\)
and \(B\le u_0K\). Then \(r\) need not be imposed as a
separate hypothesis: \(B=B_F+O(1)\) and \(B_F\ge\sum_i k_i\)
give \(r\le u_0+O(1/K)\). All the lattice counts, all
\(m_j\), and \(U\) are bounded in terms of \(u_0\).
With \(J=\sum_i\log_2 Q_i\), this gives
\(\log_2T=O_{u_0}(J)\). If \(J\le c_{u_0,C} K\) for a
sufficiently small constant \(c_{u_0,C}>0\), the general final
terminal conditions apply. Equation (3) implies
\[
 B_F\ \ge\ x+\sum_i k_i
              -O_{u_0,C}\bigl(J+1+\log_2(x+1)\bigr).
 \tag{4}
\]
In particular, for \(J=o(K)\) this adds essentially \(x\)
to the combined marked shift span. The marked exponents
can be at arbitrarily different positions in \([K,u_0K]\).

If the marked list is the entire set of cut terminals,
there must be a terminal with \(\log_2Q_i\gg_{u_0,C} K\).
Indeed exact cut cancellation gives
\(B_F=\sum_i\log_2 p_i+O(1)\le\sum_i k_i+J+O(1)\).
For a proper cut, comparing with (4) gives
\(x\ll_{u_0,C}J+1+\log_2(x+1)\), and \(x\ge K-O(1)\).
For a whole finite cut (2) contradicts \(D=1\) if \(J\)
is a sufficiently small multiple of \(K\).
The same dichotomy treats the case where the small-\(J\)
condition for (4) already fails. Thus a full set of terminals
with large shifts on a linearly bounded cut cannot consist
only of leaves, charged or neutral. Moreover, that terminal
must have an ordinary child with label at least
\(2^{c\sqrt{K\log_2 K}}\) for some \(c>0\).
Otherwise its distinct child subtrees would supply at most
\(e+\pi(\log_2(Z+1))\) children of size at most \(Z\), by
counting one distinct leaf per subtree. The elementary prime
count gives \(\log_2Q_i\ll_e(\log_2 Z)^2/\log_2\log_2 Z\)
for large \(Z\), because the core multiplier contributes
at most \(e\log_2 q\).

If some terminals are unmarked, the same computation gives
an aggregate form: the product of those unmarked terminals
has binary logarithm at least
\(x-O_{u_0,C}(J+1+\log_2(x+1))\). This allows arbitrarily
many unmarked terminals and bounds their combined size,
rather than imposing a bound on the number of leaves.

## A wider growing cluster of Mersenne terminals

Suppose all marked terminals are Mersenne, and let
\(\ell=\max_i k_i\), \(K=\min_i k_i\) and \(h=\ell-K\).
For a fixed \(\eta>0\), assume
\[
                  h\le (1-\eta)K/r,\qquad r=o(K).
\]
To oppose \(B>r\ell\), assume \(B\le r\ell\) and leave a
smallest exponent for last. Then \(\lfloor B/K\rfloor\le r\).
Counting positive tuples of sum at most \(r\) shows
\(W_j\le\binom rj\), so \(w\le r\) and \(W\le2^r\).
The size condition in (2) holds for sufficiently large \(K\).
The all-Mersenne estimate and the numerical tail therefore give
\[
 B \ \ge\ x+\sum_i k_i-\operatorname{wt}_2(C)r
                          -O(\log_2(x+1)).
\]
Since \(x\ge\ell-O(1)\) and the expression \(x-O(\log_2(x+1))\)
is eventually increasing, the right side exceeds \(r\ell\)
by at least \(\eta K-o(K)\). The whole finite cut is again
impossible directly by (2). Thus \(B_F>r\ell-O(1)\) for
arbitrary exponents in this wider cluster, without the
arithmetic-progression assumption.

The [exact replay](check_positive_terminal_folds.py) checks
1,200 positive fold chains, 406 Mersenne deficit bounds and
631 general final-terminal checks. It also checks 500 chains
with larger dyadic defects, including 357 final rotations.
[Recorded output](positive-terminal-folds.out)

## Macroscopic terminal mass when the terminal count is unbounded

Consider a sequence of proper cuts with \(B_F\to\infty\)
and \(x/B_F\to\zeta>0\). Order their terminals by
\(p_i+1\) decreasingly, and pad missing positions by zero
weights. Pass to a subsequence on which for each fixed
index the normalized weights
\[
 b_i=\lim\frac{\log_2(p_i+1)}{B_F},\qquad
 a_i=\lim\frac{k_i}{B_F}
\]
exist. This is possible since these weights are uniformly
bounded by exact cut cancellation and the positive cutoff
gain. For the indices \(i\) with \(a_i=b_i>0\), the
normalized mass satisfies
\[
                  \sum_{i:\,a_i=b_i>0} b_i\le1-\zeta .
\]
Indeed, mark any fixed finite subcollection of these indices.
Its minimum shift is a positive multiple of \(B_F\), and its
total odd logarithm is \(o(B_F)\). Apply (4) and take the
limit. Taking the supremum over finite subcollections gives
the stated inequality. Thus a positive fraction of the
terminal mass must go to terminals with a macroscopic odd
part or to terminals whose individual weights vanish, even
when the number of unmarked terminals grows without bound.

## Contracted subtrees and arbitrary positive dyadic defects

The general rotation argument allows any coherent representations
\[
             p_i=Q_i2^{k_i}-R_i,\qquad
             1\le R_i\le2^{k_i-1},\qquad Q_i\ge1 .
\]
No condition that \(k_i=v_2(p_i+1)\) is needed. The \(Q_i\)
and \(R_i\) can be arbitrary positive integers in this range.
For an incoming term with \(n=ak_j+b\), replace the fold by
\[
 Q_j^{m_j}v2^n
 = v Q_j^{m_j-a}R_j^a2^b
   +p_j\,v Q_j^{m_j-a}2^b
           \sum_{d=0}^{a-1}(Q_j2^{k_j})^dR_j^{a-1-d}.
\]
Using \(R_j\) here for the terminal's dyadic defect, denote the
aggregated residue of this fold by \(V_j\). The lattice counts
are unchanged. With
\[
        T=\prod_{j<r}Q_j^{m_j},\qquad
        T'=\prod_{j<r}(Q_jR_j)^{m_j},
\]
the bound on individual coefficients after any step uses the
appropriate prefix of \(T'\). Also \(p_j\ge2^{k_j-1}\).
The same unrolling therefore gives
\[
                 \frac{TD}{P}\ge a_{r-1}-CT'W .
\]
For the final rotation, replace \(Q_r^U\sum_h c_h\) in
the margin definition by \((Q_rR_r)^U\sum_h c_h\),
and use 8 in place of 4. Multiplication by \(Q_r^U2^s\)
is unchanged, and the final folded terms gain factors
\(R_r^{\lfloor(n_h+s)/K\rfloor}\). The folded sum is
at most \(2^K/8\), whereas \(p_r\ge2^{K-1}\).
Thus the same lower bound (2) holds with
\(g=K-2-wL-U\log_2Q_r\), provided
\(2^{g-1}\ge CT'W\). If \(w=0\), use \(g=K-1\).
In particular, for fixed \(u_0\), \(B\le u_0K\), and
\[
                       J'=\sum_i\log_2(Q_iR_i)
\]
sufficiently small relative to \(K\), (4) holds with \(J'\)
in place of \(J\). Here \(\log_2 P\ge\sum_{i<r}k_i-O_{u_0}(1)\)
follows from \(p_i\ge2^{k_i-1}\). The condition \(B_F\ge\sum_i k_i\)
used to bound the number of marks is automatic for the subtree
spans in the next application.

Indeed, let \(k_i\) be the total shift span of the entire
below-cut subtree rooted at a terminal \(p_i\), and let \(Q_i\)
be its total core multiplier. Cancellation gives
\(R_i=Q_i2^{k_i}-p_i>0\). If its smallest leaf label is
\(\ell_i\), the disjoint path cover bounds its log gain by
\(O_{q,e}(1/\ell_i)\), so
\[
 \log_2 R_i\le
          k_i-\log_2(\ell_i+1)+O_{q,e}(1).
\]
Distinct marked subtrees are disjoint, and the full set of
terminal subtrees accounts for every vertex below the cut.
In a sequence with \(B_F\to\infty\), assume every terminal
subtree has span at least a fixed positive multiple of \(B_F\).
Then at least one of them satisfies
\[
                   k_i-\log_2(\ell_i+1)\gg B_F .
\]
Otherwise their bounded count, bounded total core charge and
all their sublinear overheads would give \(J'=o(B_F)\).
Since \(\sum_i k_i=B_F\) for the full marked list, (4)
would give \(x= o(B_F)+O(\log_2(x+1))\), impossible since
\(x\ge k_i-o(B_F)\) for every terminal. A whole finite cut
again contradicts \(D=1\). This checks whole retained subtrees
rather than the immediate odd products of the terminals,
so a large immediate odd part on a unary edge does not
by itself satisfy the restriction.
