# A polylogarithmic bound on the number of charged divisor packets

Fix an odd repeated prime \(q\). In an H2 witness write \(a=2^t m\)
with \(m\) odd, set \(X=2^{2^t}\), and suppose \(t\ge2\) and
\(X>2q^e\). Let \(w\) be the total number of copies of \(q\) supplied
by the binary seed and by its ordinary shifts. Let \(M\) count the
positive-charge packets on the binary side. Then
\[
 M=O_q\bigl((\log(2+w))^2\bigr).
\]
The bound holds for arbitrary ordinary widths, fork degrees and
depths. Since all squarefree divisor packets charge,
\(2^{\omega(m)}\le M\).

## Each charged packet needs a small leaf of its own

Let \(J\ge1\) be the charge of a single binary packet with normalized
seed \(U=\Phi_{2d}(X)/X^{\varphi(d)}\), where \(d\mid m\). The
[cyclotomic estimate](seed-packet-bounds.txt) gives
\((1+1/X)^{-1}\le U\le1+1/X\). Define
\[
 D_J=\lfloor\log_2(q^J)\rfloor,\qquad R_J=q^J/2^{D_J}.
\]
The packet gain \(G\) is a dyadic multiple of \(R_J/U\). We have
\(R_J-1\ge 2^{-D_J}>q^{-J}\) and
\(2-R_J\ge 2^{-D_J}>q^{-J}\). Since \(1/X<q^{-J}/2\), the doubled
multiple is above 2, and the halved multiple is below 1. Hence
\[
        G=R_J/U,\qquad
 \log G \ge 1-\frac{1+1/X}{R_J}>\frac{R_J-1}{4}.
\]
The last step uses \(R_J<2\) and \(1/X<(R_J-1)/2\).
In particular there is an ordinary vertex and an ordinary leaf in
this packet.

Let \(p\) be its least ordinary leaf. Every vertex is on an upward
path from some ordinary leaf. A path from \(\ell\) contributes at
most \(2/(\ell-1)\) to the logarithm of the gain by
[doubling of the shifted labels](limit-abundance.txt). There are
at most \(J\) leaves whose shifts contain \(q\). The other leaves
are distinct Mersenne primes. If \(b_0\) is the smallest integer
with \(2^{b_0}-1\ge p\), their total path cap is at most
\[
 \sum_{b\ge b_0}\frac{2}{2^b-2}
 \le \frac{4}{2^{b_0}-2}\le\frac{4}{p-1}.
\]
Counting shared vertices again only enlarges the bound. Comparing
the total path cap to the gain floor proves
\[
        p-1 \le \frac{2(J+2)}{1-(1+1/X)/R_J}
             < \frac{8(J+2)}{R_J-1}.                 \tag{1}
\]
The least leaves of different packets are distinct by ordinary
supplier uniqueness. Each has the form \(2^bq^j-1\), with \(b\ge1\)
and \(0\le j\le J\).

## Counting the available leaves

For each fixed \(q\), the quantitative bound for a nonzero linear
form in \(\log q\) and \(\log 2\) gives constants \(c_q>0\) and
\(\kappa_q>0\) with
\[
 R_J-1\ \ge\ \log R_J
 =J\log q-D_J\log2\ \ge\ c_q(1+J)^{-\kappa_q}.
\]
The form is nonzero because \(q\) is odd, both logarithms are
fixed, and its coefficient height is \(O_q(1+J)\).
[Baker and Wüstholz, *Logarithmic Forms and Diophantine Geometry*, Chapter 7](https://www.cambridge.org/core/books/abs/logarithmic-forms-and-diophantine-geometry/quantitative-theory/23FA26710B76362AB76BBE9FDC3D9958)

By (1), every selected leaf has \(p+1=O_q((1+w)^{1+\kappa_q})\).
Both \(b\) and \(j\) in its shifted label are therefore
\(O_q(\log(2+w))\). There are only \(O_q((\log(2+w))^2)\) pairs.
Distinct packets cannot choose the same pair, proving the bound.

An elementary version uses \(R_J-1>q^{-J}\) in (1). For integer
\(r\ge1\), packets with \(J\le r\) can select a leaf from at most
\[
 L(r)=\sum_{j=0}^r
   \left\lfloor\log_2\left(\frac{8(r+2)q^r+2}{q^j}\right)\right\rfloor
\]
virtual labels, including composites. Thus their number is
\(O_q(r^2)\). In increasing order the \(i\)-th positive charge is
\(\gg_q\sqrt{i}\), so \(w\gg_q M^{3/2}\).

## Consequences for the odd part of the binary exponent

Every even-support divisor packet charges, by the
[positive-seed argument](seed-packet-bounds.txt) and \(X>q^e\).
A neutral odd-support packet requires
\(P^2\mid d\), where \(P\) is the product of the 30 odd primes at
most 127, by the [neutral packet replay](neutral-packet-residue-bounds.md).
In particular every squarefree divisor packet charges. Hence
\[
 \omega(m)\le 2\log_2\log(2+w)+O_q(1).
\]
If \(P^2\nmid m\), every divisor packet charges and
\(\tau(m)=O_q((\log(2+w))^2)\). This includes
\(e<3^{30}-1\) by the same neutral packet replay.

In general, put \(T=\tau(m)\). If \(P^2\mid m\), choose a prime
\(\ell\mid P\) with \(v_\ell(m)+1\le T^{1/30}\), which exists
because the product of these 30 quantities divides \(T\). All
divisors with \(v_\ell(d)\le1\) charge, and there are
\(2T/(v_\ell(m)+1)\ge2T^{29/30}\) of them. In either case,
\[
                         \tau(m)=O_q((\log(2+w))^{60/29}).
\]
This bounds the number of divisor packets, leaving the sizes of
individual escaping prime factors and the binary height open.

## The same counting bound for exponent-side packets

Suppose \(v_2(a)=1\), \(q\ge7\), \(e=2^s m_0\) with \(s\ge1\) and
\(m_0\) odd, and \(A=2^s>w\). In this case the
[core packet identities](charge-conservation.md#a-lower-bound-from-the-number-of-exponent-packets)
give positive residual charges \(w_d\) summing to \(w\), and
normalized values \(P_d=2^{B_d}/q^{w_d}<2\). The ordinary gain
\(G_d=P_d/U_d\) has \(|\log U_d|\le q^{-A}\). If \(P_d<1\), then
\(1-P_d\ge q^{-w_d}>q^{-A}\), inconsistent with
\(P_d\ge U_d>1-q^{-A}\). Equality \(P_d=1\) is impossible. Thus
\[
 \log G_d\ge 1-U_d/P_d
   \ge (1-1/q)(P_d-1)/2
   \gg_q (1+w_d)^{-\kappa_q}.
\]
Here \(U_d\le1+q^{-A}\) by the signed cyclotomic estimate, and
\(P_d-1\ge q^{-w_d}\).

The charge used inside this ordinary packet can be much larger than
\(w_d\). For its leaf bound, sum over **all** virtual shifted
labels \(n=2^bq^j\ge Z=p+1\) for the least ordinary leaf \(p\).
Since \(Z\ge4\), use \(2/(n-2)\le4/n\). For every \(j\) with
\(q^j<Z\), the sum over admissible \(b\) is at most \(8/Z\).
For \(q^j\ge Z\) sum over all \(b\ge1\) and then all such \(j\);
this contributes at most \(6/Z\). The path cap gives
\[
 \log G_d\le \frac{14+8\log_q Z}{Z}=O_q(Z^{-1/2}).
\]
Hence \(p+1=O_q((1+w)^{2\kappa_q})\), and every packet chooses a
distinct pair \((b,j)\) with both coordinates \(O_q(\log(2+w))\).
It follows that \(\tau(m_0)=O_q((\log(2+w))^2)\) in this range
even when the total charge spent inside the core packets is much
larger than \(w\).

## Exact normalization restricts how the charges can split

The binary seed as a whole has normalization \(1+2^{-a}\), so
the same calculation gives gain \(R_w/(1+2^{-a})\). A zero-charge
packet has normalized gain \(UG=1\). In fact \(UG\) is then a
power of two, and \(G\ge1\) rules out \(1/2\) and lower powers.
If \(UG\ge2\), its ordinary gain is at least \(2/(1+1/X)\).
That is incompatible with the total gain being strictly below
\(2/(1+q^{-e})\).

The product of all the normalized seeds is \(1+2^{-a}\).
Consequently, if the positive charges are \(J_1,\ldots,J_M\),
\[
 \prod_i R_{J_i}=R_w,\qquad
 \sum_i D_{J_i}=D_w,\qquad
 \sum_i\{J_i\log_2q\}=\{w\log_2q\}.
\]
Every subcollection also satisfies the corresponding exact
identities at its own total charge. Indeed each of the two
subcollection products belongs to \([1,2)\), since their
product is \(R_w<2\). The normalization therefore permits
a split \(w=j+(w-j)\) exactly when \(R_j<R_w\). If the split
exists, then \(R_{w-j}=R_w/R_j\in(1,2)\). The reverse
implication follows from the same identity.

In particular, if \(R_w\) is smaller than every \(R_j\) with
\(1\le j<w\), then \(M=1\) and \(m=1\). More generally an
exact arithmetic upper bound is obtained by setting \(h(1)=1\)
and
\[
 h(w)=\max\bigl(\{1\}\cup
       \{h(j)+h(w-j):1\le j<w,\ R_j<R_w\}\bigr).
\]
This permits every valid split, including ones whose underlying
forest is impossible. The search can be restricted further
using the distinct-leaf condition (1).
