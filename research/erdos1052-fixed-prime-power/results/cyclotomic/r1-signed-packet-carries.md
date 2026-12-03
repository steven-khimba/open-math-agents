# A leaf cutoff for each signed R1 packet

Fix an R1 core \(q^e\). At an escaping allowed prime label \(\ell\), put \(h=(\ell-1)/2\) and \(Y=2^h\). Either first Aurifeuillean seed is
\[
 T/c,\qquad T=2^\ell+s2^{h+1}+1=2Y^2+2sY+1,
 \qquad s\in\{1,-1\},\quad c\in\{1,5\}.
\]
The two packets use opposite \(s\), and \(c=5\) for the packet from which ordinary 5 was removed. Use the ordinary rooted forest of one packet, with the other packet and the fixed supplier of ordinary 3 left outside it.

Take any nonempty proper collection of its root components. If all ordinary leaves of those components are at least \(2^L-1\), then
\[
 L\le \frac{3}{11}\ell+O_{q,e}(1).
\]
Internal vertices may branch, and the collection may spend \(q\)-charge. If the selection is the whole packet, its least ordinary leaf is bounded by a constant depending only on the fixed core. This last assertion also covers a prime seed with a single component.

## The signed factorization

Let \(P_G\) be the selected root product and \(P_B\) the complementary root product. Let \(S\) be the selected forest's sum of shift 2-valuations and let \(Q=q^j\), with \(j\le e\) its charge. Its gain is \(\rho=Q2^S/P_G\). For the proof take \(L=\lfloor\log_2(p_{\min}+1)\rfloor\), where \(p_{\min}\) is the least selected leaf. This is the strongest cutoff in the assertion.

Every selected vertex is on an upward path from a leaf. The reciprocal sum on a path starting at \(p\) is at most \(2/(p-1)\) because the prime minus one at least doubles at each step. The positive-charge leaves number at most \(e\), and all other leaves are Mersenne primes with distinct exponents at least \(L\). The path cover, with overlaps counted more than once, therefore gives
\[
 \rho-1=O_e(2^{-L}).
\]
The factor at the least leaf alone gives \(\rho-1>2^{-L-1}\).

Write \(D=\ell-S\) and normalize the factors as
\[
 P_G/Q=2^S-A,\qquad cQP_B=2^D+C .
\]
Then \(A>0\), \(A\in Q^{-1}\mathbb Z\), \(A=O_e(2^{S-L})\), and
\[
 cQP_B=2^D\rho(1+s2^{-h}+2^{-\ell}).
\]
A complementary ordinary root exists since the selection is proper. At a growing cutoff this ensures \(D>0\) for large \(\ell\), so \(C\) is an odd integer. In particular \(C\ne0\). Also \(S\ge L-O_{q,e}(1)\), by the shift \(p+1=2^b q^j\) of any selected leaf.

In a sequence of proper cuts with \(L\ge h-O(1)\), both \(S\) and \(D\) must equal \(h+O(1)\). Indeed \(|C|=O_e(2^{D-h})\), and \(C\ne0\). This forces \(D\ge h-O(1)\), while the leaf bound forces the same for \(S\). Passing to a subsequence would fix \(S-h,D-h,A,C\), since the dyadic offsets are bounded and \(A,C\) have bounded odd denominators. The exact product \(T\) would then factor \(2Y^2+2sY+1\) into rational linear polynomials at infinitely many \(Y\), hence identically. Its discriminant is \(-4\), which excludes such a factorization. Therefore \(h-L\to+\infty\) on any escaping sequence of proper cuts. The lower gain bound now implies \(C>0\) even at the minus sign, and \(C=O_e(2^{D-L})\).

## The carry congruence

Since \(S+D=\ell=2h+1\), write \(X=\max(S,D)\), \(Z=\min(S,D)\). The product identity gives
\[
 2^S C-2^D A-AC=s2^{h+1}+1.
\]
We have \(Z\le h\), so \(J=(AC+1)/2^Z\) is a positive element of \(\mathbb Z[1/q]\) with bounded denominator. As \(A\ge1/Q\) and \(C\ge1\),
\[
 J=O_{q,e}(2^{X-2L}),\qquad Z\le\ell-2L+O_{q,e}(1).
\]
The second inequality uses the positive lower bound on \(J\) from its denominator. The positive integer \(C=O_e(2^{D-L})\) and the earlier leaf bound also give \(Z\ge L-O_{q,e}(1)\).

It suffices to treat sequences with \(L\ge3\ell/11-O(1)\). Set \(u=h+1-Z\), \(b=2^u\). In this range \(u\) tends to infinity at least linearly in \(\ell\), \(Z-u\) does too, and \(J/b=O_{q,e}(2^{h-2L})\) tends to zero exponentially. The identity \(X-Z=2u-1\) is exact. Put \(W=C,\varepsilon=1\) for \(S>D\), and \(W=A,\varepsilon=-1\) for \(D>S\). Substituting \(A+J=2^{X-Z}C-sb\) or \(C-J=2^{X-Z}A+sb\), respectively, yields
\[
 \tfrac12 b^2 W^2-\varepsilon(sb+J)W+1=2^Z J .
\]
In particular \(J,W\) are 2-adic units. Write \(x=b/J\) and \(B=\varepsilon JW\). Then
\[
 f(B)=2^Z J,\qquad f(B)=\tfrac12 x^2 B^2-sxB+1-B.
\]

Let \(b_k\) be the coefficients of the formal solution
\[
 F(z)=1+z F(z)+\tfrac12 z^2 F(z)^2 .
\]
The coefficients are positive rationals with denominators powers of 2. At order \(n\), set \(B_n=\sum_{k=0}^{n-1}b_k(-s x)^k\). Then \(f(B_n)\) has first nonzero term \(b_n(-s x)^n\), so its 2-adic valuation is \(nu+O_n(1)\) for growing \(u\). Also
\[
 f(B)-f(B_n)=(B-B_n)\bigl(\tfrac12 x^2(B+B_n)-s x-1\bigr).
\]
The last factor is a 2-adic unit.

The difference \(B-B_n\) is nonzero for large \(\ell\), even when \(Z=nu+O_n(1)\). Otherwise clear the denominators that are powers of 2 and multiply \(f(B_n)=2^ZJ\) by \(J^{2n}\), obtaining
\[
 \sum_{k=n}^{2n} d_k b^k J^{2n-k}=2^{Z+a}J^{2n+1},
\]
where \(a,d_k\) depend only on \(n,s\), and \(d_{2n}\ne0\). If an odd prime \(p\) divides the reduced numerator of \(J\), one must have \(0<v_p(J)\le v_p(d_{2n})\). Otherwise the \(k=2n\) term has strictly least valuation, which is smaller than the valuation on the right. Thus the numerator of \(J\) is bounded. Its denominator was already bounded, so \(J\) is bounded above and away from zero. The actual size of \(f(B_n)\) is then comparable to \(b^{2n}\), by its nonzero highest coefficient. Its valuation forces \(Z=nu+O_n(1)\), for which the size of \(2^Z J\) is comparable to \(b^n\). This is impossible as \(u\to\infty\).

Multiply \(B-B_n\) by \(J^{n-1}\). The product has bounded denominator and is nonzero. Its valuation is at least \(\min(Z,nu)-O_n(1)\). Its size is at most
\[
 O_{q,e,n}\bigl(2^{n\ell-(n-1)Z-(2n+1)L}+2^{(n-1)u}\bigr).
\]
Indeed \(W=O_e(2^{Z-L})\) and \(J=O_{q,e}(2^{X-2L})\) bound the first term. The expression from the truncated series has size \(O_n(2^{(n-1)u})\) since \(J/b\) tends to zero. Consequently:
\[
\begin{array}{ll}
 Z\ge nu: & Z\ge(2n+1)L-nh-O_{q,e,n}(1),\\[2mm]
 (n-1)u+C_{q,e,n}\le Z<nu:
    & Z\le\ell-(2+1/n)L+O_{q,e,n}(1).
\end{array}
\]
Here \(C_{q,e,n}\) is a fixed constant chosen large enough that the \(2^{(n-1)u}\) term cannot account for the valuation lower bound in the short case.

## The four orders and their boundary cases

Order 1 is full since \(Z-u\) grows linearly. If order 2 is short, its lower margin above \(u\) also grows linearly. The order-1 lower bound and order-2 upper bound give
\[
 3L-h-O(1)\le Z\le\ell-\tfrac52 L+O(1),
\]
and hence \(L\le 2(\ell+h)/11+O(1)\).

Suppose order 2 is full and order 3 is short. If \(Z=2u+O(1)\), then \(Z=2(h+1)/3+O(1)\), and the order-2 lower bound \(Z\ge5L-2h-O(1)\) gives \(L\le4\ell/15+O(1)\). Otherwise the short order-3 upper bound applies and gives
\[
 5L-2h-O(1)\le Z\le\ell-\tfrac73 L+O(1).
\]
Thus \(L\le3(\ell+2h)/22+O(1)\). Both subcases give the claimed bound.

If order 3 is full and order 4 is short, use \(Z<4u\), so \(Z\le4(h+1)/5\), and the order-3 lower bound \(Z\ge7L-3h-O(1)\). This yields \(L\le19\ell/70+O(1)\). If order 4 is full, its lower bound and the initial upper bound give \(9L-4h-O(1)\le Z\le\ell-2L+O(1)\), yielding \(L\le(\ell+4h)/11+O(1)\). The largest leading constant across the cases is \(3/11\).

## Whole packets and the joint consequence

At a fixed R1 core both first packets have positive charge for all sufficiently large allowed \(\ell\), by the [Aurifeuillean charge argument](t1-aurifeuillean-limits.md). Their exact gains, from ordinary cancellation over the entire packet, are \(c q^j2^a/(1+s2^{-h}+2^{-\ell})\) for integers \(a\) and \(1\le j\le e\). The gains lie between 1 and 2, so the possible rational factors \(c q^j2^a\) belong to a fixed finite set. None is 1. Thus the whole packet's gain is uniformly bounded away from 1, and its least leaf is bounded by the path-cover gain estimate. This handles a sole component and any choice that selects all seed roots.

As a result, every root component in both packets has an ordinary leaf at most \(2^{3\ell/11+O_{q,e}(1)}\). More generally, neither packet admits any nonempty selection of root components whose entire set of leaves lies above that scale. This is a restriction on the shared Mersenne exponents and remains valid when the number of roots or branches is unbounded.
