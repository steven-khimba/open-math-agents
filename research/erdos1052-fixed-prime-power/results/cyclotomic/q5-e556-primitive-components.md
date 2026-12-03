# Restrictions on the unresolved primitive factor at e = 556

Take \(q=5\), suppose ordinary \(3\) belongs to the binary packet, and put
\[
 P=\frac{5^{556}+1}{626}=\Phi_{1112}(5).
\]
The inherited ordinary terminal is 313. Every prime \(p\mid P\) has \(\operatorname{ord}_p(5)=1112\), since 5 has order dividing \(1112=8\cdot139\), its 556th power is minus one, and the order-eight factor 313 occurs just once in \(5^{556}+1\). Thus \(p\equiv1\pmod{1112}\), and every such terminal uses dyadic span one and even local charge. The parity follows from reduction of the ordinary shift modulo 3. The exact base-two Fermat witness in the replay proves that \(P\) is composite. Under the required squarefreeness, at least two distinct extra terminal components must therefore occur.

The November 29, 2026 Cunningham main table lists the primitive factor as `C386`, with its 386 digits still unsplit. The checks here use the full integer \(P\) and require no factorization of it. [Cunningham main table, Table 5+](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt)

## Small root and component obstructions

A complete sweep of the progression \(p\equiv1\pmod{1112}\) below \(2^{36}\) finds no divisor of \(5^{556}+1\). The sweep tests 61,798,090 candidates by modular exponentiation, including composites in the progression. In particular every prime factor of \(P\) exceeds \(2^{36}\).

A terminal that is a leaf would have the form \(2\cdot5^j-1\). Since 5 has order 69 modulo 139, the terminal congruence requires \(69\mid j\). The local parity and total charge bound give \(j\in\{138,276,414,552\}\), after excluding the label one. Each candidate is coprime to \(P\).

For a two-vertex component, the terminal is \(2\cdot5^k(2^b5^j-1)-1\), with \(k\) even and \(b+j\) odd. Its congruence modulo 139 restricts \(5^k\) to the inverse of the child. The replay enumerates every possible \(b,j\) and every charge \(k\) in that residue class. A subtree with span \(B\), charge \(J\), and root \(p\mid P\) has exact gain \(2^B5^J/p<2\). Hence \(B\) is at most the bit length of \(P\), and \(J\le556\). Every one of the resulting 118,469 root candidates is coprime to \(P\).

The same arithmetic rejects every three-vertex primitive component with at most one charged vertex. A three-vertex component is either a chain or a fork with two leaves. The search uses the congruence modulo 139 to solve the single charge residue in each position. The neutral leaves have form \(2^b-1\) with odd prime \(b\) and pass a necessary primality screen. A full three-vertex test when the component has span at most 78 enumerates all charges and checks 42,231 possible chain roots and 51,863 possible fork roots after the necessary primality filters on the descendants. Thus when \(w=34\), each extra component contains at least four ordinary vertices. The span-78 calculation depends only on the ordinary core span bound \(\lfloor\log_2(5^{34})\rfloor=78\).

## A general 5-adic bound on terminal charge

For odd \(p\mid 5^e+1\) and \(j=v_5(p+1)>0\), write \(X=5^j\) and
\[
 p=XA-1,\qquad (5^e+1)/p=XB-1.
\]
Both multipliers are positive integers because the complementary divisor is also minus one modulo \(X\). The odd divisor \(p\) gives \(A\ge2\). The product of these two factors is at least \((2X-1)(X-1)>X^2\), so \(2j\le e\). Expanding the identity and dividing by \(X\) gives
\[
 A+B=tX,\qquad AB=5^{e-2j}+t,
\]
with \(t>0\). Since \(A+B\le AB+1\), \(X-1\le5^{e-2j}+1\), forcing \(3j\le e\).

If \(4j>e\), put \(R=5^{e-3j}\). The same inequality gives \(t\le (XR+1)/(X-1)<R+1\), so \(t\le R\), using \(R\le X/5\). If \(a=\min(A,B)\), then \(a\le2AB/(A+B)\le2R+2/X\), so \(a\le2R\). The identity \(AB=XR+t\) gives \(X\mid a^2+t\). Thus \(X\le a^2+t\le4R^2+R\le5R^2\), proving \(7j\le2e+1\). The case \(4j\le e\) satisfies that bound directly. This part is independent of the order of 5 modulo the terminal and of the shape of its subtree.

For \(e=556\), parity reduces the bound to \(j\le158\) at a primitive terminal. The three top possibilities \(154,156,158\) have an additional exact sieve. Since \(p\equiv1\pmod{1112}\) and its complementary divisor is \(626\pmod{1112}\),
\[
 t\equiv629X^{-2}\pmod{1112}.
\]
Also \(a^2\ge X-t\ge X-R\). With \(L=\lceil\sqrt{X-R}\rceil\), the inequality \(A+B\le2\max(A,B)\le2(XR+t)/L\) yields
\[
 0<t\le\frac{2XR}{XL-2}.
\]
Enumerate this finite progression, sieving the required square \((tX)^2-4(XR+t)=(A-B)^2\) modulo small primes and checking the remaining values by exact integer square testing. There are no squares. Thus every primitive terminal in this exceptional exponent case has local 5-charge at most 152.

### Replay

- Run `python3 results/cyclotomic/check_q5_e556_primitive_components.py`. [Output](q5-e556-primitive-components.out)
- Compile `check_q5_e556_factor_sweep.cpp` with a C++17 compiler and run it with argument `36`. [Output](q5-e556-factor-sweep.out)
- Compile `check_q5_e556_three_vertex.cpp` with `-std=c++17` and `pkg-config --cflags --libs gmpxx`, then run it with argument `78`. [Output](q5-e556-three-vertex.out)
- Compile `check_q5_e556_root_charge.cpp` with the same GMP options and run it. [Output](q5-e556-root-charge.out)

These are restrictions on the primitive terminals. The exponent \(e=556\) remains unresolved.

## Fixed-width neighborhood of the general charge bound

For each fixed integer \(K\ge0\), only finitely many exponents \(e\) can have an odd divisor \(p\mid5^e+1\) of even positive terminal charge \(j=v_5(p+1)\) with \(2e-7j\le K\). This is an ineffective finiteness statement about charges close to the general bound. To prove it, suppose that \(e\) grows and write \(\Delta=2e-7j\). Then \(-1\le\Delta\le K\), \(4j>e\) for large \(j\), and the preceding notation applies. The integer \(s=(a^2+t)/X\) is positive and at most \(5R^2/X=5^{\Delta+1}\). Also
\[
 t\le\frac{2XR}{X\lceil\sqrt{X-R}\rceil-2}=O_K(1)
\]
because \(R/\sqrt X=5^{\Delta/2}\). Thus both \(s\) and \(t\) range over finite sets. Write \(x=5^{j/2}\), so \(a^2+t=sx^2\). The numerator \(a\) is prime to 5: \(A\) is prime to 5 by the exact charge, and \(B\equiv-A\pmod5\). If \(s\) is square, the gap between consecutive squares near \(s x^2\) eventually exceeds the fixed positive \(t\). Otherwise the reduced rational \(a/x\) approximates \(\sqrt{s}\) with error \(O(x^{-2})\), while \(x\) is a power of 5. Ridout's denominator-restricted theorem gives only finitely many such approximations to each fixed irrational \(\sqrt{s}\), for example by taking exponent \(1+\epsilon=3/2\). [Ridout, Rational approximations to algebraic numbers](https://doi.org/10.1112/S0025579300001182)
