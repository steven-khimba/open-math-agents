# Core-seed unary paths and child-product bounds

Let \(p\) be an ordinary prime dividing \(q^e+1\), where \(q\) is the fixed odd core prime and \(e=2^s m\) with \(m\) positive odd. Then \(p\equiv1\bmod2^{s+1}\) because \(q^m\) has order \(2^{s+1}\) modulo \(p\). If the root is charged and \(q\equiv1\bmod4\), the [quadratic reciprocity argument](core-seed-leaf-congruence.md) supplies one extra bit. All the bounds below may use only the weaker congruence.

## A bounded-depth chain charged only at its leaf

Suppose the whole ordinary subtree of \(p\) is a unary chain of depth \(d\), and its only charged vertex is its leaf, with charge \(j>0\). Put \(h=v_2(q-1)\) and assume \(q\equiv1\bmod4\). If \(d<s\), all shifts above the leaf are units: each neutral unary step sends \(p_i\equiv1\bmod2^H\), \(H\ge2\), to \((p_i+1)/2\equiv1\bmod2^{H-1}\). The leaf still has shift valuation 1 and equals \(2q^j-1\). Consequently
\[
 p=1+2^{d+1}(q^j-1).
\]
If \(d\le s-h\), the root congruence and lifting the exponent give
\[
 D=2^{s-h-d}\mid j,\qquad D\mid e .
\]
Put \(J=j/D\) and \(E=e/D=2^{h+d}m\). Reducing the displayed root formula modulo \(p\) and raising the resulting \(q^j\) congruence to \(E\) gives the nonzero integer divisibility
\[
 p\mid (2^{d+1}-1)^E-(-1)^J2^{(d+1)E}.
\]
It follows from \(p\ge q^j\), \(j\ge D\), that
\[
 2^{s-h-d}\log_2q < (d+1)2^{h+d}m+1.
\]
Thus fixed \(q,m,d\) exclude this shape for sufficiently large \(s\). More quantitatively, either \(d>s-h\) already, or
\[
 2d+\log_2(d+1)\ge s-2h-\log_2m-O_q(1).
\]
An entirely neutral unary chain is simpler. Its Mersenne leaf has \(v_2(p_{\rm leaf}-1)=1\), a unit upward shift raises this valuation by 1, and any larger pure shift resets it to 1. Hence at least \(s\) final unit shifts are required to reach a core root.

## A charged vertex on a long one-child descent

Assume \(q\) is non-Wieferich to base 2. Start at the seed root and suppose the first \(d\) steps are neutral unary steps, followed by a positive \(q\)-charge at the current vertex. These \(d\) steps are automatically units as long as \(d<s\). If the entire component is unary and its total charge is \(J\), then
\[
 s-d=O_q(q^J).
\]
Thus an early charged unary subtree requires \(J\ge\log_q(s-d)-O_q(1)\). Even when the allowed core charge \(e\) tends to infinity, a unary component of bounded depth and bounded local charge cannot survive arbitrarily large height \(s\).

There is a version allowing low side children. Fix \(Y\ge3\), call an ordinary child high if it exceeds \(Y\), and follow the unique high child until a fork or a terminal, assuming the first \(d\) steps above are still wholly neutral and unary. Include in \(D_{\rm low}\) the product of ordinary low side children at the first charged shift and on the subsequent path, including any terminal shift which has only low children. Put \(L=q^J D_{\rm low}\), bounding the total odd multipliers on this part of the path, and \(Y_*=\max(q,Y)\). Suppose that there is no chain of primes beginning at \(q\), increasing at each step from \(\lambda\) to \(r\) with \(\lambda\mid\operatorname{ord}_r(2)\), and ending at a Wieferich prime at most \(Y_*\). If the component never forks into two high ordinary children, then
\[
 s-d\le 2(Y_*+3)L+\lceil\log_2(2Y_* L)\rceil+2. \tag{1}
\]
For \(q\in\{17,41,53,257\}\) and \(Y=6\cdot10^{15}\), the hypothesis holds by the [Wieferich census](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.html). The only possible endpoints 1093 and 3511 have orders 364 and 1755, whose odd prime factors are all at most 13, so neither can have an increasing predecessor path starting at \(q\ge17\).

To prove (1), suppose \(H=s-d\) exceeds its right side. At the first charged vertex, the residue is 1 to \(H+1\) bits and the shift valuation is 1. If all children are low, the shift identity contradicts its size. Otherwise its only high child is congruent to \(1/M\) modulo \(2^H\), where \(M\) is the charged odd multiplier including low children. In later steps keep the unreduced rational state \(N/M\) with \(0<N<M\). The shift valuation is \(k=v_2(N+M)\) while precision suffices. For odd multiplier \(F\) from charge and low children, the new state is
\[
 \frac{(N+M)/2^k}{MF}.
\]
The prime \(q\) stays in the reduced denominator, since \(q\mid M\) and \(q\nmid N\). On a stationary stretch with \(F=1\), reduce first. A full cycle of the odd numerator map has dyadic span \(\operatorname{ord}_{M_{\rm red}}(2)\), as in the [effective Fermat walk](../scouting/fermat-fork-effective.md). The no-dependency hypothesis forces a prime \(\lambda\mid M_{\rm red}\) for which the full-cycle affine update is a nonzero translation modulo \(\lambda\). By \(\lambda\) cycles a high prime would be divisible by \(\lambda\). Therefore a stationary stretch can spend at most \(Y_*M\) bits. A step with an attachment spends at most \(\log_2(2M)\le2M\) more bits. The raw denominators increase by a factor at least 3 at each such step, so their sum is at most \(3L/2\). This bounds the entire expenditure by \(2(Y_*+3)L\), with room in (1) for the next inspected shift.

Any current vertex with \(h'\) bits remaining is at least \(2^{h'}/M\), by the positive nonzero multiple \(Mp-N\) of \(2^{h'}\). The reserve in (1) keeps all inspected vertices above \(Y_*\), ensures enough precision for the next shift, and rules out an all-low endpoint by the same shift size inequality. Thus the finite tree cannot exhaust a path without a high fork. In the purely unary case use no low factors and take the modulus bound \(q\); non-Wieferichness of \(q\) alone suffices since the denominators are powers of \(q\).

## A multiple-child charge forces large side product

For a charged root write \(p+1=2q^j D_0\), with \(D_0\) the ordinary child product. If \(q\equiv1\bmod4\), then \(q^jD_0\equiv1\bmod2^{s+1}\). Set \(a=\min(s+1,v_2(D_0-1))\), interpreting the valuation as infinite when \(D_0=1\). If \(a\ge h=v_2(q-1)\), then \(d=2^{a-h}\) divides \(j\) and \(e\). Modulo \(p\), \(2D_0q^j=1\), hence
\[
 p\mid (2D_0)^{e/d}-(-1)^{j/d}.
\]
In particular
\[
 \log_2(2D_0)\ge\frac{d^2}{e}\log_2q-\frac d e.
\]
If the child product is \(1\bmod2^{s-O(1)}\) and \(m\) is fixed, its base-2 logarithm is \(\Omega_q(2^s/m)\). With bounded arity this forces an exponentially large ordinary child. For neutral leaf children of even arity, the valuation is their least Mersenne exponent, as shown in the [star congruence](core-seed-leaf-congruence.md). A bounded offset is also possible: if \(D_0\equiv q^b\bmod2^a\) for an integer \(b\), then \(d\mid j+b\) and the signed comparison is between \((2D_0)^{e/d}\) and \((-1)^{(j+b)/d}q^{be/d}\), after clearing any negative exponent.

There is also a side-product bound without a dyadic hypothesis. Isolate any shift with charge \(j>0\) in an ordinary core subtree and replace \(q^j\) in it by a variable \(x\). The evaluated root is \(Ax-C\), with integers \(A>C>0\), because the recursion along its ancestor path is affine and its evaluation at \(x=1\) is positive. Write \(e=k j+r\), \(0\le r<j\). Since \(p=Aq^j-C\) divides \(q^e+1\), it divides both positive integers
\[
 q^rC^k+A^k,\qquad C^{k+1}+q^{j-r}A^{k+1}.
\]
Choose the integer with smaller residual \(q\)-exponent. Comparing with \(p\ge Aq^j/2\) gives
\[
 \frac{j^2}{2e}\le\log_q A+\frac{2j}{e}\log_q2 .
\]
If \(B,J\) are the total dyadic sum and charge of the subtree, then \(A\le2^Bq^{J-j}\) by multiplication of its path factors. At a charged root, \(A=2D_0\) and \(C=1\), so any root charge comparable to \(e\) forces \(\log D_0\) comparable to \(e\), without an assumption about the low bits of \(D_0\). When the surrounding tree is bounded and only this charge varies with fixed remaining shifts, \(A,C\) are fixed and the bound gives \(j,\log p=O(\sqrt e)\).

## Bounded shapes with a shared large charge divisor

Suppose \(d\mid e\) and each charge in an ordinary core subtree has the form \(d u_v+\beta_v\), with \(u_v,\beta_v\ge0\), at least one \(u_v>0\). Put \(X=q^d\), \(E=e/d\), \(N\) equal to the vertex count, \(B\) equal to the sum of shift 2-valuations, and \(A_0=\sum_v\beta_v\). The root is \(p=P(X)\) for an integer polynomial of degree at most \(E\). This follows by the recursion
\[
 P_v(X)=2^{b_v}q^{\beta_v}X^{u_v}\prod_{w\text{ child of }v}P_w(X)-1 .
\]
Its sum of absolute coefficients is at most \(H=2^{B+N}q^{A_0}\), by the triangle inequality at each vertex. Since \(P\) is nonconstant, its leading coefficient is positive and even.

If \(P\) and \(X^E+1\) are coprime as polynomials, their nonzero integer resultant has absolute value at most \(H^E\), by evaluating \(P\) on the unit-circle roots of \(X^E+1\). The evaluated common divisor \(p\) divides it. Some vertex supplies at least \(d\) charge, hence \(p\ge X\), so
\[
 d\log_2q\le E(B+N+A_0\log_2q).
\]

If the polynomials share a factor, take a monic nonconstant integer common factor \(H_1\) of \(X^E+1\). Its roots have modulus 1, so \(H_1(X)>1\) for the actual integer \(X\ge3\). The evaluated root is prime, hence the integer polynomial quotient \(P/H_1\) evaluates to 1. Its leading coefficient is even, so it is not the constant 1. The coefficient height of the quotient is at most \(2^E H\). One way to see this is to expand \(1/H_1\) at infinity: the coefficient of order \(k\) after its leading power is at most \(\binom{\deg H_1+k-1}{k}\), by its unit-circle roots. The coefficients needed for polynomial division have \(\deg H_1+k\le E\). The usual integer polynomial root bound for \(P/H_1-1\) now gives \(X\le2+2^EH\), so
\[
 d\log_2q\le B+N+A_0\log_2q+E+2.
\]

In either case, if \(d=2^{s-r}\) with fixed \(r,m\), all offsets are bounded, and the number of vertices is bounded, the dyadic sum \(B\) must grow linearly in \(2^s\). In particular no bounded profile of dyadic shifts survives in these fixed shapes. The argument does not require the shape to be a star or a chain.
