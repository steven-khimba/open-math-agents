# Signed splitting of Fermat labels at and below half precision

Let the exact product of ordinary seed roots in a matching forest be
\((2^E+1)/M_0\), with \(M_0\) odd. The pure Fermat branch has
\(E=2^t\) and \(M_0=1\). Ancestor shift multipliers are even integers
at least 2, and include all off-path child labels and local charge.

## An adaptive forbidden interval below half precision

Suppose an ordinary prime label has a genuine signed residue
\[
 v=2^k K+\varepsilon r,
 \qquad \varepsilon\in\{1,-1\},\quad 0<r<v,\quad K,r\text{ odd},
 \qquad 0\le d:=E-2k.
\]
Let \(H=d+\lceil\log_2(r+2)\rceil+4\). Then
\[
 \boxed{\ k\le d^2/6+2d+3H+3\ }.
\]
The exception is the exact positive surrogate 1 that transports to
1 in the whole seed. For \(E\ge8\) in the pure Fermat branch that
exception has \(v=2^E+1\) itself, when the full seed is prime. In fact
pure unit ascent from a proper prime \(2^a+1\) would hit a composite
at the first step if \(a\ge2\), or by the second step if \(a=1\).

Thus any bounded nontrivial signed residual forces
\(E-2k\ge\sqrt{6k}-O(1)\). More generally,
\[
 \log_2(r+2)\ge k/3-d^2/18-5d/3-6.
\]
In particular the exponential forbidden interval of roughly \(E/6\)
residue bits persists if the precision is below half by
\(o(\sqrt E)\). For a pure Fermat exponent \(E\) this deficit \(d\)
is even, but the proof works for arbitrary integer \(E\) and does
not require that parity. For \(k\ge E/2\), use the
[existing half-precision lemma](fermat-positive-depth-cuts.md#a-forbidden-interval-for-positive-residues-at-half-precision).
For a fixed core and distinct ordinary suppliers, counting leaves in
the side subtrees gives the [stronger leaf-budget bound](fermat-half-precision-leaf-budget.md).

### Exact transport and gap

Put \(X=2^{k+d}\), and transport the label to its seed root by the
positive affine map \(x\mapsto Cx-D\), with \(0\le D<C\). Let \(P\)
be \(M_0\) times the product of the other seed roots. When
\(\varepsilon=1\), put \(T=P(Cr-D)\). We have
\[
 T=1+2^km,\qquad PCK=X-m.
\]
Here \(m\ge1\) unless \(T=1\), since \(T\) is positive. For
\(\varepsilon=-1\) put \(U=P(Cr+D)\). Then
\[
 U=2^km-1,\qquad PCK=X+m,\qquad m\ge1.
\]
In both signs these two relations give
\(P\mid m^2+2^d\). The upper path has length at most \(v_2(C)\)
because every multiplier is even.

We can assume \(k>2H+2\), otherwise the asserted bound is immediate.
This ensures \(2^k\ge2(r+1)\). In the positive case,
\(T\le rPC\) gives \(mK<r2^d\). In the negative case put \(A=PCK\).
Since \(U<(r+1)A/K\), the exact seed equation gives
\(2^E+1=A2^k-U\ge A2^{k-1}\), so \(A<3X\). Then
\(mK2^k=UK+K<(r+2)A<3(r+2)X\). Thus in either case
\(mK\le2^H\). In particular \(m<X/2\) and
\(a=v_2(C)=v_2(m)\le H\), because \(P,K\) are odd and
\(PCK=X\mp m\).

Let \(f_j=r-D_j/C_j\) in the positive case and \(f_j=r+D_j/C_j\)
in the negative case, using a prefix of the ascending path. Define
\(f_*=mK/2^d\). The exact endpoint lies strictly above \(f_*\) for
the positive sign, and strictly below it for the negative sign. In
both cases its distance is
\[
 \frac{K(2^d+m^2)}{2^d(X\mp m)}\le2^{2H+2-k}.
\]
The positive prefix values decrease and the negative prefix values
increase. Each prefix therefore stays on the strict side of
\(f_*\) in its own case.

### Adaptive prefix cutoff

The reduced denominator of \(f_*\) is \(2^{s_0}\), where
\(s_0=\max(0,d-a)\). At a prefix whose dyadic cost is
\(a_j=v_2(C_j)\), its strict gap from \(f_*\) is at least
\[
 \frac{1}{C_j 2^{\max(0,s_0-a_j)}}.
\]
This is the reciprocal of a common denominator of the two rationals.
Declare a next multiplier large if it is at least
\(4\cdot2^{\max(0,s_0-a_j)}\). After the first such multiplier the
total possible remaining change in \(D/C\) is less than
\(2/(C_jM_{j+1})\), by summing the reciprocal suffix products as a
geometric bound. It is at most half the prefix gap. Thus the final
gap is at least \(2^{-s_0-1}/C_j\).

Before the first such step, when \(a_j\ge s_0\), a small even
multiplier must be 2. At other prefixes its binary logarithm is at
most \(2+\max(0,s_0-a_j)\). The costs \(a_j\) increase by at least
1 each step and never exceed \(a\). The total logarithm of the
small-prefix multiplier product is therefore at most
\[
 a+2s_0+\int_0^a\max(0,s_0-x)\,dx
 \le a+2s_0+d^2/6.
\]
For the last inequality, if \(a\le d/2\) the integral is
\(ad-3a^2/2\), whose maximum is \(d^2/6\); if \(d/2\le a\le d\)
it is \((d-a)^2/2\); if \(a\ge d\) it is zero.

If a large step is present, comparing the lower and upper final
gap bounds gives
\(k\le d^2/6+a+3s_0+2H+3\), hence the claimed bound because
\(a+3s_0\le H+2d\). If none is present, the same prefix multiplier
bound applies to all of \(C\). Also
\(PK\le (m^2+2^d)K\le2^{2H+1}\). Since \(PCK\ge X/2\), it follows
that \(k\le d^2/6+a+2s_0+2H+2\), which is at most the claimed bound.

## Simultaneous signed substitutions on an antichain

Let \(v_i\) be incomparable labels and choose signed odd surrogates
\(r_i\) with \(|r_i|<v_i\). If \(a_i\) is the dyadic cost strictly
above \(v_i\), put \(h=\min(E,\min_i(a_i+v_2(v_i-r_i)))\).
Evaluate the whole binomial seed expression with those substitutions,
obtaining signed integer \(T\equiv1\pmod{2^h}\). When \(T\ne1\),
\[
 (2^h-1)\prod_i\frac{v_i-1}{|r_i|+1}\le 2^E+1 .
\]
Indeed at each internal substituted parent with multiplier \(m\ge2\),
\(p-1\ge m\prod(p_j-1)\) and \(|p'|+1\le m\prod(|p'_j|+1)\).
Induction gives the product bound and \(|T|\ge2^h-1\).
In a pure repeated-3 packet \(T\ne1\) whenever a charged seed root is
not itself marked, because its masked value is still \(-1\pmod3\)
and has absolute value at least 5: its multiplier contains both 2
and 3 and every child mask is a nonzero odd integer. An odd count of
negative surrogates also suffices, as the seed mask is then negative.

## Exact multiple-split rounding and the upper path budget

For incomparable labels write \(v_i=a_i2^{k_i}+r_i\), with positive
odd \(a_i\), signed relative errors \(\delta_i=r_i/(a_i2^{k_i})\),
and put \(s=E-\sum_i k_i\). Let \(G\) be the product of \(M_0\), all
unaffected seed roots, and all actual multipliers in the upper tree
above the marks. Each side root appears in its actual upper multiplier.
Ordinary cancellation gives
\[
 2^E+1=G\prod_i v_i/\rho_{\rm anc},\qquad
 1\le\rho_{\rm anc}\le\prod_i v_i/(v_i-1).
\]
For the upper bound cover the upper vertices by paths starting just
above each selected label, and telescope each path gain against
unit growth. Set
\[
 \epsilon=\log(1+2^{-E})+\sum_i|\log(1+\delta_i)|
                           +\sum_i\log(v_i/(v_i-1)).
\]
If \(s\ge0\) and \(2^s(e^\epsilon-1)<1\), the positive integer
\(G\prod_i a_i\) lies less than one away from \(2^s\); hence
\(G\prod_i a_i=2^s\). This forces every \(a_i=1\), every seed
component to be represented, and every upper multiplier to consist
solely of its dyadic factor. There is no charge strictly above the
marks and no off-path ordinary child. In a pure repeated-3 packet,
every charged seed root must therefore be itself among the marks.
The total dyadic valuation strictly above the marks is exactly \(s\).
This rounds the whole upper forest at once, however many side branches
it initially has. If \(s<0\), the condition \(2^se^\epsilon<1\)
instead contradicts positivity of that integer.

If all signed residuals are negative, the exact rounded case is
impossible because \(\rho_{\rm anc}\ge1\) makes the seed below its
leading term. If all residuals are positive, substitute the positive
constant \(r_i\) plus a variable at each mark. The resulting polynomial
has positive constant and nonnegative coefficients, and every subset
of marked variables has positive coefficient. For at least two
marks a proper nonempty subset contributes at least one, in addition
to the constant and the leading term \(2^E\). This contradicts
\(2^E+1\). For one positive mark, exact rounding can only give
residue 1 and a pure unit upper path, from the constant expression
\(C r-D=1\). Thus except for the singleton positive case, exact
rounding requires mixed signs as well as absence of upper charge
and off-path primes.

If the exact rounded case has a top chain from a seed root to the
first active branch or mark of cumulative dyadic cost \(A\le t+2\),
that entire top chain is pure unit. Indeed its affine map has
multiplier \(2^A\), and the root is 1 modulo \(2^{t+2}\); consequently
the offset is exactly \(2^A-1\). For a prime full Fermat seed an upper
top-chain cost \(0<A<E/2\) is impossible, since the lower endpoint
would be prime \(2^{E-A}+1\) with exponent strictly between consecutive
powers of 2.

## Two incomparable half splits

There is a stronger exact description when two incomparable labels
both genuinely split near the middle of a pure Fermat seed. Set
\(k=E/2\), \(X=2^k\), and suppose their representations are
\(u=K_1X+a\), \(v=K_2X+b\) with positive integers \(K_i\) and signed
odd residues \(|a|,|b|\le X/4\). Then they are exactly the two seed
roots, and \(K_1=K_2=1\). Indeed each label is at least \(3X/4\).
If they lie in one component, the LCA would be at least \(2uv-1\),
exceeding \(X^2+1\). In different components, any upper step would
make the seed product at least \((2u-1)v>X^2+1\), or the analogous
bound with the labels exchanged. An additional seed factor would
also exceed the budget. Finally if either \(K_i\ge2\), then the product
is at least \((7X/4)(3X/4)>X^2+1\).

The signs are opposite, so write \(u=X+R\), \(v=X-S\), with \(R,S>0\).
Put \(D=R-S\), \(Y=(R+S)/2\). The exact identities are
\[
 XD=RS+1,\qquad
 Y^2=XD+D^2/4-1.
\]
In particular \(D>0\). Put \(a_0=v_2(u-1)=v_2(v-1)\). These
valuations agree because \(uv-1=2^E\) and both are below \(E\).
The Fermat prime order condition gives \(a_0\ge t+2\). Moreover
\[
 D-2 =2^E-2X-(u-1)(v-1).
\]
The case \(D=2\) would give \((S+1)^2=2X\), which is not a square
because \(k\) is even. If \(2a_0\ge k+1\), the displayed identity
would make \(D-2\) divisible by \(2^{k+1}\), impossible by its size.
Thus \(2a_0<k+1\), \(v_2(D-2)=2a_0\), and we can write
\(D=2+2^{2a_0}\ell\) for positive odd \(\ell\). Also \(D\equiv1\pmod3\):
\(X\equiv1\pmod3\), one seed root is charged and the other neutral,
so one of \(R,S\) is zero modulo 3. Equivalently \(\ell\equiv2\pmod3\).
The exact square identity gives
\[
 \ell\equiv1-2^{k+1-2a_0}\pmod8,
\]
by dividing \((S+1)^2=XD-(D-2)S\) by \(2^{2a_0}\) and using
\(S\equiv-1\pmod8\). For \(t\ge5\), these constraints give
\[
 D\ge2+17\cdot2^{2t+4},\qquad
 RS\ge (2+17\cdot2^{2t+4})X-1.
\]
Indeed if \(a_0=t+2\) then \(\ell\equiv1\pmod8\) and
\(\ell\equiv2\pmod3\), so \(\ell\ge17\). For \(a_0=t+3\)
the same is true at \(t\ge6\); at \(t=5\) one instead has
\(\ell\equiv7\pmod8\) and the minimum is 23, which suffices.
For \(a_0\ge t+4\) the dyadic factor is already at least
\(16\cdot2^{2t+4}\), and odd \(\ell\equiv2\pmod3\) gives \(\ell\ge5\).
In particular one residue must have at least quarter-exponent size
with an additional factor of order \(2^t\).

There is a second exact restriction on \(D\). The Gaussian integer
factorization of \(X+i\) supplies vectors \(\mathbf a,\mathbf b\)
with squared norms \(u,v\), dot product \(X\), and determinant
\(\pm1\), by taking the coefficients of the two Gaussian factors
and conjugating one vector. Consequently
\(D=u+v-2X=\|\mathbf a-\mathbf b\|^2\) is a primitive sum of two
squares: the determinant with \(\mathbf a\) shows the difference
vector is primitive. In particular no prime 3 modulo 4 divides
\(D\). For example when \(t\equiv2\pmod3\), the first candidate
\(D=2+17\cdot2^{2t+4}\) is divisible by 7 and is excluded.

### Additional bounds if the gap has fixed squareclass

Write \(D=\delta z^2\), with \(\delta\) squarefree. Since \(D\equiv2
\pmod4\), \(\delta\) is even and \(z\) odd. If the squareclass
\(\delta\) is fixed along an escaping sequence of close pairs, then
for any \(\eta>0\), eventually
\[
 D>X^{1/4-\eta},\qquad
 \max(R,S)>X^{5/8-o(1)}
\]
in the corresponding asymptotic-exponent sense. When \(D\) has only
prime factors in a fixed finite set, the exponent bounds improve to
\(1/3\) for \(D\) and \(2/3\) for the residual maximum.

For this, the square identity gives
\[
 \left|\sqrt\delta-\frac{Y}{2^{k/2}z}\right|\ll_\delta D/X.
\]
Here \(v_2(Y)=a_0\): write \(R=1+2^{a_0}u_0\) and
\(S=-1+2^{a_0}v_0\) with odd \(u_0,v_0\); the valuation of \(D-2\)
makes their sum exactly 2 modulo 4. In lowest terms the denominator
\(q\) is at most \(X^{1/2}z/2^{a_0}\) and has dyadic valuation
\(k/2-a_0\). The weighted approximation error with the prime set
\(\{2\}\), multiplied by \(q^{2+\epsilon}\), is therefore
\(\ll_\delta D^2 X^{-1/2}2^{-a_0}q^\epsilon\). If
\(D\le X^{1/4-\eta}\), this tends to zero for sufficiently small
fixed \(\epsilon>0\), contradicting
[Ridout's theorem](https://doi.org/10.1112/S0025579300001182).
If \(D\) has fixed finite prime support, there are only finitely many
possible \(\delta\), and \(q\) is smooth in that same fixed set
after adding 2. Ridout now bounds the approximation exponent by
\(1+\epsilon\) for this denominator. Using
\(q\le X^{1/2}D^{1/2}\) excludes \(D\le X^{1/3-\eta}\). In both
cases \(RS=XD-1\) transfers the respective exponent bound to the
residual maximum. No fixed support or squareclass is needed for
the preceding exact congruence and primitive norm conditions.
