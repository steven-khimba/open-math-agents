# Additive dual, reverse walk, and sign certificates

## The exact additive space

A completely additive function \(f\) with \(f(q+1)=f(q)\) at every odd prime \(q\) is uniquely determined by \(f(2)\), since all prime factors of \(q+1\) are strictly smaller than \(q\). Thus \(f=f(2)V\), where \(V(2)=1\) and \(V(q+1)=V(q)\). The same triangular argument works for additive functions valued in any abelian group: every prime is the corresponding integer multiple of the image of 2. In particular modular additive characters give no independent direction when all ordinary shift relations are imposed.

In an actual unitary perfect number, require exact preservation only at its simple vertices and stop each simple shift forest at the repeated targets. On the primes actually present, this larger additive space has free coordinates \(f(2)\) and \(f(r)\) for each repeated base \(r\). All odd prime factors at a simple shift are present, and recursion terminates by strict descent. Setting \(f(2)=0\), let \(A_{p,r}\) count copies of \(r\) delivered by repeated source \(p^{e_p}\) and its owned simple forest. Let \(I_r\) be the number of copies of \(r\) from the dyadic seed and its simple forest. Exact balance is
\[
 e_r=I_r+\sum_p A_{p,r}.
\]
Putting \(x_r=e_rf(r)\) and \(B_{p,r}=A_{p,r}/e_r\), the vector of source losses is
\[
 \eta_p=e_p f(p)-f(p^{e_p}+1)=((I-B)x)_p.
\]
The term \(f(p^{e_p}+1)\) equals the sum of stopped terminal weights because all simple shifts along its forest are preserved. In particular
\[
 \sum_p\eta_p=\sum_r I_rf(r).
\]
If \(f(2)\) is nonzero, the extra term on the right is \(-f(2)\) times the total binary cost of the repeat-owned forests, again fixed by exact balance.

## Spectral orientation and reachability

\(B\) is column substochastic. Column \(r\) is the reverse-walk transition from target \(r\) to donor \(p\); the missing probability is \(I_r/e_r\), going to the seed. Every source is reachable in the forward contracted graph from the seed. Otherwise take all unreachable repeats \(U\). Their exact required odd mass would equal their internal deliveries, since they receive none from the reachable set or seed. But each source's product of all repeated terminal packets is strictly less than its input power \(p^{e_p}\): the root takes an odd part of \(p^{e_p}+1\), and every simple expansion also replaces its odd prime by a strictly smaller odd product. Multiplying over \(U\) is a contradiction.

Thus every reverse state has a finite positive-probability path to absorption. Finiteness of the graph gives \(m\) and \(\varepsilon>0\) with \(\|B^m\|_1\le1-\varepsilon\), so \(\rho(B)<1\). Consequently any prescribed positive loss vector can be realized by a positive stopped additive potential,
\[
 x=(I-B)^{-1}\eta=\sum_{j\ge0}B^j\eta.
\]
The substantive problem is bounding the normalized weights, not the formal existence of a support-dependent dissipative potential.

## Formal high-depth resolvent explosion

Use the known two-owner split capacity motif with primes \(128<p<q\), one seed copy at \(p\), \(m=e_p-1\) copies received at \(p\) from \(q\) and \(n=e_q\) copies received at \(q\) from \(p\). There are no self deliveries. Split each directional multiplicity into two nearly equal packets. For any imposed depth \(K\), choose \(m=2^Ku-1\), \(n=2^Kv\) with \(\delta=n\log q-m\log p\) in the open interval \((\log 8,\log(p/8))\), further restricted if necessary to the open cells where the two binary costs sum to \(\lceil\log_2p\rceil\). Such cells intersect this interval because its width exceeds \(\log2\), and occur arbitrarily far along the choices \(u,v\) by irrational rotation of \(\log p/\log q\). Consequently both repeated exponents can have indefinitely growing prescribed two-adic depth while both outside demands are of exponent size. Each formal relay has name \(2r^j-1\) and both two-relay products fit below their source capacities by the endpoint inequalities on \(\delta\). This verifies the same contracted capacity motif and distinct internal packets, with no assertion of relay primality or shifted-value divisibility.

Here
\[
 B=\begin{pmatrix}0&1\\m/(m+1)&0\end{pmatrix},\qquad
 (I-B)^{-1}=(m+1)\begin{pmatrix}1&1\\m/(m+1)&1\end{pmatrix}.
\]
The norm of the resolvent is \(2(m+1)\). For source losses at least \(e_p,e_q\), exact aggregate balance requires \(f(p)\ge e_p+e_q\). For any fixed \(p,q\), no fixed normalized additive potential can force losses growing at both high outside demands throughout this formal class. The same formal obstacle applies with \(p,q\) escaping by choosing exponents arbitrarily large after fixing each pair. The graph obstruction leaves open the use of actual primality or the missing return closure, which this motif does not satisfy.

Run:

    python3 high_depth_resolvent_motif.py --depth 16

This gives an exact finite verification at \(p,q=137,149\). The exponents are \(839712768,825622528\), the resolvent norm is \(1679425536\), and exponent-sized losses require \(f(137)\ge1665335296\). The binary windows are checked by rational logarithm brackets; huge prime powers need not be materialized.

## Canonical V can have either sign at high dyadic depth

Put \(c=3/\log_2 5\). Induction gives \(\log_2 n\le V(n)\le c\log_2n\) for all integers \(n\ge1\). For the upper bound check primes 2,3,5 directly, and for larger primes \(p\) use the explicit factor 2 of \(p+1\), saving \(c-1\) in the inductive bound. This saving beats \(c\log_2(1+1/p)\) since \((7/4)^3>5\). The same saving applied to \(5^e+1\) gives
\[
 V(5^e+1)\le c\log_2(5^e+1)-(c-1)<3e=eV(5)
\]
for every \(e\ge2\). Thus fixed base 5 gives an actual negative defect at every dyadic depth. In fact every prime \(r\ne5\) has \(c\log_2r-V(r)\ge\kappa>0\): take the minimum of the explicit gaps at 2,3 and the bound \(c\log_2(7/4)-1\) for \(r\ge7\). Since 5 does not divide its shifted power, this yields
\[
 \Delta(5,e)\le c\log_2(1+5^{-e})-\kappa\,\Omega(5^e+1).
\]
No growth claim about \(\Omega(5^{2^k}+1)\) is needed.

For positive defects, let \(p=2^m-1\) be a Mersenne prime and let an odd prime \(r\) divide \(p^{2^k}+1\). Since \(V(r)\ge\log_2(r+1)\), complete additivity gives
\[
 V(p^{2^k}+1)\ge\log_2\bigl((p^{2^k}+1)(1+1/r)\bigr).
\]
If \(2^m>2^k(r+1)\), Bernoulli gives that the right side is strictly greater than \(2^km=2^kV(p)\). Hence \(\Delta(p,2^k)\ge1\). Run:

    python3 shift_weight_signs.py

This verifies instances at depths \(8,12,16,20,24,32,48,64,128,256\), using Lucas–Lehmer, Proth primality, and modular exponentiation without factoring the shifted prime powers. At depth 256 take \(m=23209\), \(r=65\cdot2^{257}+1\), with Proth witness 3.

The negative sequence uses a fixed small base and the positive certificates have finitely many verified depths. These examples do not establish or refute a possible uniform sign theorem on a sequence whose bases and dyadic depths both escape.
