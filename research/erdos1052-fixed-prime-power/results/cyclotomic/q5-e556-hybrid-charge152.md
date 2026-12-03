# Hybrid exclusion of primitive root charge 152 at e = 556

Use the hypothesis and notation of the [primitive component analysis](q5-e556-primitive-components.md). This excludes local charge 152 at every primitive terminal in the squarefree ordinary core, strengthening the even-charge upper bound to 150. It does not exclude exponent 556.

Suppose a primitive prime \(p\) has \(v_5(p+1)=152\), and write
\[
 X=5^{152},\quad R=5^{100},\quad
 p=XA-1,\quad (5^{556}+1)/p=XB-1.
\]
The exact factor identities give \(A+B=Xt\), \(AB=XR+t\) with \(1\le t\le R\), as in the earlier bound. Let \(a=\min(A,B)\) and put
\[
 k=at-R=(a^2+t)/X>0.
\]
The residue condition can be checked modulo 6672. Since \(p\equiv-1\pmod5\), quadratic reciprocity implies 5 is a square modulo \(p\). Hence its order 1112 divides \((p-1)/2\). Also \(p\equiv1\pmod3\) since ordinary 3 is assigned to the binary packet, so \(p\equiv1\pmod{6672}\). The complement is \(626\pmod{6672}\) by exact modular exponentiation. Thus
\[
 A\equiv2X^{-1},\quad B\equiv627X^{-1},\quad t\equiv629X^{-2},\quad k\equiv at-R\pmod{6672}.
\]

Set \(T=5^{16}\). For \(t\le T\), check the progression for \(t\) using the necessary square discriminant \((tX)^2-4(XR+t)\). For \(t>T\), use \(a\le2AB/(A+B)=2R/t+2/X\). This gives
\[
 \frac{k}{t}\le \frac{(2R/T+2/X)^2+R}{XT}<5,
\]
so \(a<R/T+5\). Inserting this in \(k=(a^2+t)/X\) gives \(k<((R/T+5)^2+R)/X<T+1\), hence \(1\le k\le T\). The replay verifies both strict numerical inequalities exactly.

For this small-\(k\) branch, \(a\) is the nearest integer below \(\sqrt{kX}\). Indeed \(a\ge L=\lceil\sqrt{X-R}\rceil\) from \(a^2+t=kX\) and \(t\le R\). Also \(a(Xt-a)=XR+t\), or the earlier symmetric divisor bound, implies \(t\le2XR/(XL-2)<2L+1\). Thus \(a^2<kX<(a+1)^2\). Before taking the square root, the replay uses the necessary modular solvability of
\[
 a^3-kXa+(R+k)=0,
\]
which follows by substituting \(t=kX-a^2\) in \(at=R+k\). After the wheel and extra small-prime sieves it computes \(a=\lfloor\sqrt{kX}\rfloor\), recovers \(t=kX-a^2\), and checks \(at=R+k\) exactly.

The discriminant branch exhausts residue 1637 modulo 6672, with three exact checks. The cubic-sieved branch exhausts residues 57 and 5006, with 1,778 and 1,761 exact checks. [Replay source](check_q5_e556_hybrid_charge152.cpp) · [Output](q5-e556-hybrid-charge152.out)

The hybrid split replaces the leading search scale \(5^{(2e-7j)/2}\) by \(5^{(2e-7j)/3}\) in the high-charge range by taking the threshold at order \((R^2/X)^{1/3}\). Charge 150 was not searched.
