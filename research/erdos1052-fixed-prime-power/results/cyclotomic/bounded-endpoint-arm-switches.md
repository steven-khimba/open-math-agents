# Opposite switches between bounded endpoint defects

Let an infinite ordinary supplier forest have rational limiting gain. After all its finitely many charged labels have entered, write the exact positive remainder of a downward-closed cut as
\[
 d=\alpha Q-\beta 2^S,
\]
where \(Q\) is the squarefree ordinary terminal product, \(S\) is the binary span, and \(\alpha,\beta\) are fixed positive integers. A neutral unary arm has recurrence \(x\mapsto2^g x-1\). Its entire update between two cuts is \(x\mapsto a x-A\), where \(a=2^k\), \(k\) is the total binary span along the arm, and \(A\) is an odd positive integer smaller than \(a\). There is no assumption on defects of cuts within such an update.

## An opposite switch forces the second interval to nearly double

Consider three successive endpoint cuts, with defects \(d_0,d_1,d_2\le D\). Between the first two cuts only one neutral arm advances, from \(r\) to \(u=ar-A\), with \(a=2^k\). Between the last two only a different arm advances, from \(s\) to \(v=bs-B\), with \(b=2^\ell\). Other terminal factors remain unchanged across all three cuts. Let \(C\) be \(\alpha\) times their product, and let \(S\) be the initial binary span. As the two moving roots grow,
\[
 \ell\ge S+k-O_{\beta,D}(1).
\]
Thus the second interval must add at least nearly its entire starting span. The number and heights of the intermediate cuts along either arm are unrestricted.

Indeed the endpoint equations are
\[
 Crs=\beta2^S+d_0,\qquad
 a d_0-d_1=C s A,\qquad b d_1-d_2=C u B.
\]
The last gives \(b/a\ge C(r-1)/d_1\), so \(a\mid b\) at late switches. The first update also gives \(a\ge Cs/d_0\to\infty\). Reducing the second update modulo \(a\) gives \(CAB=d_2+a n\), with \(n\ge0\) since \(a>d_2\). If \(n=0\), the second update gives \((b/a)d_1=C r B\). Its right side is divisible by the odd prime \(r\), while its left side cannot be once \(r>d_1\). Thus \(n\ge1\). Multiply the first update equation by \(B\) and substitute:
\[
 a(d_0 B-ns)=d_1 B+d_2s>0.
\]
This requires \(B>s/d_0\). Since \(u\ge a(r-1)\), it follows that
\[
 b>\frac{C a(r-1)s}{d_0d_1}>
       \frac{a\beta 2^S(1-1/r)}{d_0d_1}.
\]
This proves the stated inequality. The proof also applies to moving defect thresholds as long as \(r>d_1\), \(C(r-1)>d_1\), and \(Cs/d_0>d_2\), giving the explicit loss \(\log_2(d_0d_1)-\log_2\beta-\log_2(1-1/r)\).

## Cofinal bounded-defect cuts must have large gaps

For every cofinal nested sequence of cuts with defects at most \(D\), there are infinitely many consecutive selected cuts with spans \(S,S'\) satisfying
\[
 S'-S\ge S-O_{\alpha,\beta,D}(1).
\]
To prove this, suppose all late selected intervals have \(\Delta=S'-S<S-M\) for a sufficiently large constant \(M\). From the exact remaining gain, each new vertex exceeds \(\beta 2^S/D\). A fresh leaf would have label \(2^g-1\) with \(g\le\Delta\), impossible for large \(M\). If there were two bottommost new vertices, their shift products would be at most \(2^\Delta Q\), because they have disjoint old children and their combined binary spans are at most \(\Delta\). On the other hand both shifts exceed \(\beta 2^S/D\). These bounds contradict \(Q=(\beta2^S+d)/\alpha\) and the large margin \(M\). The unique bottommost new vertex forces all new vertices into one upward path. This path can initially merge old roots, but each such merge reduces terminal count and no fresh leaves occur. Thus the late intervals are pure one-arm updates on finitely many paths.

If at least two of these paths continue growing, discard the finitely many other path updates. There are then infinitely many opposite switches. The preceding theorem forces a selected gap at least its starting span minus a fixed constant, contradicting a sufficiently large \(M\). A single growing path would have rational gain after dividing off the finite spectators, impossible by the pure-ray irrationality argument in [large exact remainders](limiting-forest-defect-spikes.md). This proves the claimed gap law, and in particular \(\limsup S'/S\ge2\) along the selected sequence. In contrast to an all-cut boundedness assumption, this result allows arbitrary spikes between the selected endpoints.

## A mixed interval with arbitrary interleaving

Suppose between two bounded-defect endpoints exactly \(m\ge2\) neutral arms advance, without merging or producing new leaves. Their roots are \(r_i\mapsto a_i r_i-A_i\), with \(a_i=2^{k_i}\), \(A_i\) odd positive and less than \(a_i\). All spectators remain fixed. Let \(d,e\le D\) be the endpoint defects, \(K=\sum k_i\), \(k_*=\min k_i\), and \(X=C\prod r_i=\beta2^S+d\). Since the total normalized drop bounds the drop attributable to any one arm alone,
\[
 \frac{A_i}{a_i}\le\frac{d r_i}{X},\qquad
 C\prod_i A_i\le \frac{2^K d^m}{X^{m-1}}.
\]
In particular \(K\ge(m-1)S-O_{m,D,\beta}(1)\). Also
\[
 e\equiv(-1)^m C\prod_i A_i\pmod {2^{k_*}}.
\]
Assume \(k_*\to\infty\) and the overlap inequality
\[
 K-k_*\le(m-1)S-M_m
\]
holds with a sufficiently large fixed \(M_m\) in terms of \(m,D,\beta\). The positive product in the congruence and \(e\) are each smaller than half the modulus. Thus \(m\) is even and \(e=C\prod_i A_i\) exactly. All affine losses and the spectator product are therefore bounded. Expanding the normalized product about its constant term also forces an even number of arms to attain the smallest accumulated span \(k_*\), by taking the parity of the terms with just one advancing factor after dividing their common lowest power of 2. In particular for \(m=2\) both spans equal \(k\), with
\[
 2^k d=C(r_1 A_2+r_2 A_1),\qquad e=C A_1 A_2.
\]
For odd \(\alpha\), reduction modulo 8 of the product \((Cr_1A_2)(Cr_2A_1)=e(\beta2^S+d)\), using their sum \(2^k d\), gives \(ed\equiv7\pmod8\). Equal endpoint defects are therefore impossible. If \(\alpha\) is even, first divide \(C,d,e\) by the fixed common 2-part of \(\alpha\) and adjust the binary span by that fixed amount.

### No interior bounded cut in such a mixed interval

Suppose every moving starting root tends to infinity and there is a strictly intermediate cut of defect at most \(D\). If any arm has already advanced, its remaining span is bounded by \(\log_2D\): the full affine loss is at least \(2^h\) times the previous positive loss, where \(h\) is that remaining span. Such an arm cannot have any further update from the intermediate cut to the final one. Its update would need a binary span at least \(\log_2(X_{\rm middle}/r_{\rm middle})-\log_2 D\) by the single-arm bound, tending to infinity because at least one other arm has a growing root. Thus all arms are partitioned into a nonempty set \(J\) advancing completely before the intermediate cut and a nonempty complement advancing afterwards. Put \(K_J=\sum_{i\in J}k_i\), and let \(b\) be the size of the complement.

For \(m\ge3\), sum the individual span bounds, using initial span \(S\) for arms in \(J\) and \(S+K_J\) for the other arms. This gives
\[
 K\ge(m-1)S+bK_J-O_{m,D,\beta}(1).
\]
Combined with the overlap inequality, it forces \(bK_J\le k_*+O(1)\le K_J/|J|+O(1)\), impossible since \(b|J|\ge2\) and \(K_J\to\infty\). For \(m=2\) the intermediate cut would be a bounded opposite switch as in the first theorem, whose second span must nearly double its starting span. This contradicts the overlap inequality. Thus the endpoints are consecutive within the bounded-defect cuts even when the update order was unrestricted.

### Two mixed intervals in succession

For \(m=2\) with the same two arms and unchanged spectator product, two such overlap-controlled mixed intervals cannot follow consecutively once the roots are large. Write their common per-arm multipliers as \(a,a'\) and their four affine losses as \(A,B,A',B'\). The middle roots are \(r'=ar-A\) and \(s'=as-B\). With middle defect \(e\) the second linear identity becomes
\[
 a'e=C(B'r'+A's')=aC(B'r+A's)-C(B'A+A'B).
\]
The left term and first term on the right are divisible by \(\min(a,a')\), while the last term is positive and bounded in terms of \(D\). This is impossible for large multipliers.

### Balanced total span

If \(m=2\) and \(K\le S+O(1)\), there are only finitely many such mixed intervals on growing roots. The overlap inequality holds automatically, and the bound \(K\ge S-O(1)\) lets us freeze \(\delta=2k-S\) on a subsequence. Freeze the bounded positive \(C,A,B,d,e\) as well. Then \(Z=C(r_1 B-r_2 A)\) satisfies
\[
 Z^2+4ed=\bigl(d^2-4e\beta2^{-\delta}\bigr)2^{2k}.
\]
The fixed coefficient on the right is positive. Over the fixed imaginary quadratic field \(\mathbb Q(\sqrt{-4ed})\), the conjugate algebraic integers \(Z\pm\sqrt{-4ed}\) have norm equal to this coefficient times \(2^{2k}\). Their prime-ideal divisors therefore lie over a fixed finite set of rational primes. Their fixed nonzero difference yields an inhomogeneous two-term S-unit equation, which has finitely many solutions. This contradicts growing \(k\). [Evertse, Schlickewei and Schmidt](https://annals.math.princeton.edu/2002/155-3/p04).

## Opposite switches with a fixed phantom palette

Keep bounded endpoint defects but allow odd charges on the two arms from a fixed palette. Write \(W\) for the initial full multiplicative numerator, so \(Crs=\beta W+d_0\), and let \(a,b\) be the two full arm multipliers. Each is smooth over the palette and 2; the affine losses remain odd and less than the corresponding multiplier. At an opposite switch with \(g=\gcd(a,b)>D\), the same equations give \(CAB=d_2+gn\) with \(n\ge0\). If \(n=0\), expansion gives \(ab d_0=C(arB+bsA)\). Since \(a/g\) and \(b/g\) are coprime and both ordinary root primes lie outside the smooth palette, this forces \(a/g\mid C A\) and \(b/g\mid C B\). Both are bounded by \(D\), contrary to \(b/a\ge C(r-1)/d_1\to\infty\). Hence \(n\ge1\). Multiplying the first arm equation by \(B\) gives \(g((a/g)d_0B-ns)=d_1B+d_2s>0\), so \(B>s/((a/g)d_0)\). Consequently
\[
 \frac b g > \frac{\beta W(1-1/r)}{d_0d_1}.
\]
This gives the alternative of a bounded multiplier gcd or a large second product gap. It does not bound the number of bounded-gcd switches in a charged phantom limit.
