# Primitive roots and attenuation of pure returning paths

Let \(p^e\) be an odd repeated component, with \(e=2^t m\) and \(m\) odd. A primitive simple root here is an odd prime \(z\) with \(\operatorname{ord}_z(p)=2e\). In particular \(z\mid p^e+1\) and \(z\equiv1\pmod{2^{t+1}}\). Every odd prime factor of \(p^e+1\) is such a root when \(m=1\). Indeed, its order divides \(2e\) and does not divide \(e\), which determines the order when \(e\) is a power of two.

## One pure relay

Suppose a primitive simple root \(x\) has \(x+1=2q^h\) for an odd receiving prime \(q\) and \(h\ge1\). Put \(\nu(q)=v_2(q^2-1)-1\). The primitive order gives \(q^h\equiv1\pmod{2^t}\) and hence
\[
 2^{\max(0,t-\nu(q))}\mid h.
 \tag{1}
\]
For odd \(h\), the valuation of \(q^h-1\) at two is \(v_2(q-1)\le\nu(q)\). For even \(h\), lifting the exponent gives valuation \(\nu(q)+v_2(h)\), proving (1). Also \(q^h\le x\le(p^e+1)/2<p^e\), since \(x\) is an odd divisor of the even successor. Consequently
\[
 \log q < m2^{\min(t,\nu(q))}\log p.
\]
For \(q\equiv3,5\pmod8\), this implies \(q<p^{4m}\).

For a self relay \(q=p\), let \(u=2^{\max(0,t-\nu(p))}\), \(Z=p^u\), \(E=e/u\) and \(H=h/u\). These are integers by (1). Set \(g=\gcd(E,H)\). Since \(x=2Z^H-1\) and \(x\mid Z^E+1\), taking powers and eliminating \(Z^{EH/g}\) gives
\[
 x\mid 2^{E/g}-(-1)^{H/g}.
\]
This nonzero integer has absolute value at most \(2^E+1\). Therefore
\[
 h\log_2 p\le e/u+1.
 \tag{2}
\]
In particular \(h\ge u\) and \(u\le e\) give \(u^2\log_2 p\le2e\). Since \(u\ge e/(m2^{\nu(p)})\) and \(2^{\nu(p)}\le p+1\), it follows that
\[
 e\le \frac{2m^2\,2^{2\nu(p)}}{\log_2 p}
   \le \frac{2m^2(p+1)^2}{\log_2 p}.
\]
For bounded odd part \(m\), this excludes such a pure primitive self relay at sufficiently large \(p\) with superquadratic exponent \(e>p^{2+\epsilon}\), for fixed \(\epsilon>0\).

### Exact classification for powers of two in two residue classes

Suppose \(m=1\), \(e\ge2\) and \(p\equiv3,5\pmod8\). Then \(\nu(p)=2\), and the only self relays are
\[
 (p,e,x,h)=(3,2,5,1)\quad\text{and}\quad(3,8,17,2).
\]
For \(t=1\), one has \(h<e=2\), so \(h=1\). Then \(x=2p-1\) divides \(5\), giving the first case. For \(t\ge2\), (1) and \(h<e\) give \(h=e/4,e/2,3e/4\). In the first case put \(z=p^{e/4}\). Then \(x=2z-1\) divides \(z^4+1\), so \(x\mid17\), hence \(z=9\) and \((p,e,x,h)=(3,8,17,2)\). The middle case gives \(x\mid5\) after putting \(z=p^{e/2}\), and would require \(p^{e/2}=3\), impossible for \(t\ge2\). In the last case put \(z=p^{e/4}\). Now \(x=2z^3-1\) divides \(z^4+1\), so \(x\mid2(z^4+1)\equiv z+2\pmod x\), impossible since \(0<z+2<x\). The asserted relays are actual divisibilities: \(9+1=2\cdot5\), \(5+1=2\cdot3\), \(3^8+1=2\cdot17\cdot193\), and \(17+1=2\cdot3^2\). The second configuration asserts only the local relay, not complete unitary perfect balance.

## A pure unary path above the terminal

Let \(x+1=2p^h\) and suppose the simple path from \(x\) up to a primitive root \(z\) is pure unary. Every step strictly above \(x\) is of the form \(y\mapsto2^b y-1\), with no other odd factor in the new node's successor. Write \(S\) for its cumulative cost, with \(S=0\) if \(x=z\). Composing these maps gives
\[
 z=2^S x-V=2^{S+1}p^h-A,
 \qquad 0\le V\le2^S-1,
 \qquad A=2^S+V.
\]
The equality \(V=2^S-1\) holds exactly when every step has cost one, including an empty path. This follows by induction from the constant term update \(V\mapsto2^bV+1\).

If \(S\le t\), then \(z\equiv1\pmod{2^{S+1}}\) forces \(A=2^{S+1}-1\) and hence every step has cost one. The congruence \(z\equiv1\pmod{2^{t+1}}\) now gives \(2^{t-S}\mid p^h-1\), so
\[
 u=2^{\max(0,t-S-\nu(p))}\mid h.
\]
As before, put \(Z=p^u\), \(E=e/u\), \(H=h/u\) and \(g=\gcd(E,H)\). The two congruences \(2^{S+1}Z^H\equiv A\pmod z\) and \(Z^E\equiv-1\pmod z\) give
\[
 z\mid A^{E/g}-(-1)^{H/g}2^{(S+1)E/g}.
\]
The difference is nonzero by parity, and its absolute value is at most \(2^{1+(S+1)E/g}\). Since \(z\ge p^h\), this proves
\[
 h\log_2 p\le (S+1)e/u+1.
 \tag{3}
\]

For \(0<\eta\le1\), a returning exponent \(h\ge\eta e\) therefore requires
\[
 S\ge t-\nu(p)-\log_2(t+2)-\log_2(1/\eta)
 \ge \log_2\frac{e}{m(p+1)}-\log_2(t+2)-\log_2(1/\eta).
\]
When \(S\le t\), (3) and \(u\le e\) give \(u\le(S+2)/(\eta\log_2 p)\), which yields the first inequality. When \(S>t\) the stated lower bound is automatic. This forces a long unit-cost trunk, or a cumulative cost exceeding \(t\), for a macroscopic pure self return when \(t-\nu(p)\) grows. It does not bound transfers split over multiple terminals, or paths that use additional odd factors above the terminal.

## An order constraint for other receiving primes

A weaker constraint does not require the terminal transfer to return to the same origin. If \(z\) is a simple root of exact half-order \(d=\operatorname{ord}_z(p)/2\) at the origin and \(D\) is an odd divisor of \(x+1\) at the bottom of a pure unary path, then
\[
 \gcd(d,D)\mid 2^S+V+1\le2^{S+1}.
\]
Indeed \(z\equiv1\pmod d\) by the order condition, and \(x\equiv-1\pmod D\) in the affine identity for \(z\). Thus a terminal's transfer sharing many factors with the root half-order consumes at least \(\log_2\gcd(d,D)-1\) dyadic units along the path. Since \(d\mid e\), this only charges the common part with the origin exponent and may be small relative to the origin's logarithmic size.
