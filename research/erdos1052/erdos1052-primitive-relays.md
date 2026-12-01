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

## Several paths and the source phase

The path divisibility condition allows nonprimitive roots, different
receiving primes, and terminals of any dyadic cost. Start at a full
origin \(p^e\), where \(p\) can be two, and set \(t=v_2(e)\). Let
\(z\) be a simple prime root dividing \(p^e+1\). Its order for
the base \(p\) divides \(2e\) but does not divide \(e\), so the
order has 2-part \(2^{t+1}\) and \(z\equiv1\bmod2^{t+1}\).

Suppose the simple path from a terminal \(x\) up to \(z\) has
only unary edges \(y\mapsto2^b y-1\), and the terminal has
\(x+1=2^c q^h\) with \(c,h\ge1\) and a single odd receiving
prime \(q\). Let \(S\) be the total edge cost and \(C=S+c\) the
total dyadic cost of the simple rows on the path, including
the terminal. The shift identity gives
\[
 z=2^C q^h-A,\qquad A=2^S+V,\qquad 0\le V\le2^S-1.
\]
If \(C\le t+1\), reducing modulo \(2^C\) gives
\(A+1\equiv0\bmod2^C\). But
\(0<A+1\le2^{S+1}\le2^C\), so equality holds throughout.
In particular \(c=1\) and \(V=2^S-1\), so every edge has
unit cost. Now \(z=2^C(q^h-1)+1\). Reducing this expression
modulo \(2^{t+1}\) and lifting the exponent at two gives
\[
 v_2(h)\ \ge\ \max\{0,t+1-C-\nu(q)\},
 \qquad \nu(q)=v_2(q^2-1)-1 .
 \tag{4}
\]
If \(C>t+1\), (4) holds trivially. If the origin supplies
\(q\) directly with no simple path, (4) also holds with
\(C=0\): the order condition gives \(q\equiv1\bmod2^{t+1}\),
so \(\nu(q)\ge t+1\) if \(t\ge1\), and \(\nu(q)\ge2\) otherwise.

For a genuine simple path with \(C\le t+1\), there is also a
bound independent of the source exponent. Its terminal is
\(x=2q^h-1\), and its unit chain at depth \(j\) is
\[
 2^j(x-1)+1\equiv1-2^{j+1}\pmod q.
\]
At depth \(\operatorname{ord}_q(2)-1\) this would be a
multiple of \(q\) exceeding \(q\). Thus every short path has
\(C<\operatorname{ord}_q(2)\). In particular there is no such
path with total cost in
\[
 [\operatorname{ord}_q(2),\,t+1].
\]
This constraint depends on the receiver alone, so it applies
simultaneously to all its short returning paths.

For a repeated base \(q\), suppose every incoming contribution
is either direct from a full origin, or from a path of the
specified kind. Write \(t_q=v_2(e_q)\) and let \(T_q\) be the
least of the origin phases among these contributions. At
least one incoming valuation \(h\) has \(v_2(h)\le t_q\),
since their sum is \(e_q\). Equation (4) forces its path
to cost at least
\[
 (T_q+1-\nu(q)-t_q)_+,\qquad (u)_+=\max(u,0).
\]
For a set of such receiving bases these lower bounds sum to
at most \(a+1\), where \(a=v_2(n)\). Indeed the paths selected
for different \(q\) cannot share a simple row. Each shared row
would have a unique continuation down its sole odd factor
and hence the same receiving prime. Direct contributions
have cost zero, and the total cost of all odd rows is \(a+1\).

For another consequence, suppose all self returns at \(p\)
from its own origin use paths of this kind and each costs
at most \(K\). Their combined valuation is a multiple of
\(2^{\max(0,t+1-K-\nu(p))}\). Since this power divides \(e_p\),
the external valuation \(H=e_p-\sum h\) is a multiple of it
as well. The external valuation is positive by the
[compressed supplier inequality](erdos1052-compressed-suppliers.md#each-repeated-origin-strictly-loses-size).
Thus at least one path must exceed \(K\) whenever
\(H<2^{t+1-K-\nu(p)}\). Equivalently, if every self return
uses these pure paths, then their maximum cost is at least
\(t+1-\nu(p)-v_2(H)\) whenever that lower bound is positive.
Self returns then necessarily exist because in their absence
\(H=e_p\). These phase restrictions use exact valuations
and remain valid when the return is split over many terminals.

### Terminal products with several receiving primes

The same short-path calculation gives a congruence without
requiring the terminal to have just one odd factor. If
\(x+1=2^c D\) with \(D\) odd and the path above \(x\) is
unary, put \(C=S+c\) as before. For \(C\le t+1\) the
argument with \(z=2^C D-A\) again forces equality
\(A=2^C-1\), hence \(c=1\) and unit edges. It follows that
\[
 D\equiv1\pmod{2^{t+1-C}}.
\]
If a chosen collection of origins all has phase at least
\(T\), and its transfers consist of direct factors and
complete terminal products along such paths of cost at most
\(K\le T+1\), the product of those transfers is therefore
\(1\bmod2^{T+1-K}\). In this product each terminal is
included with all its odd factors. If the collection supplies
exactly that part of \(\prod_{q\in Q}q^{e_q}\) left over
after external transfers \(E\), for a set \(Q\) of receiving
primes, then
\[
 \prod_{q\in Q}q^{e_q}\equiv E\pmod{2^{T+1-K}}.
\]
This test measures the net transfer at the cut even when
different primes in a terminal product cancel modulo a
power of two.
