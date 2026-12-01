# Mutual successor supply at arbitrarily high dyadic phases

The raw successor graph permits an edge from a very high phase
to a lower phase and a return edge at arbitrary prime heights.
This persists for many designated high-valuation receiving
primes at once, with exact incoming balance on all designated
columns. The construction uses actual prime-power successors
and leaves the new outside columns and the full abundance open.

## A mutual pair

Fix a cutoff \(H\ge3\) and a phase \(t\ge1\). Choose a prime
\(p>H\) with \(p\equiv3\pmod4\) and \(p\equiv1\pmod\ell\)
for every odd prime \(\ell\le H\). These conditions give a
reduced residue class. Choose another prime \(q>p\) with
\[
 q\equiv1+2^{t+1}\pmod{2^{t+2}},\qquad
 q\equiv1\pmod\ell\quad(3\le\ell\le H,\ \ell\text{ prime}).
\]
Modulo \(p\), choose a quadratic nonresidue for \(q\). There is
just one lift of this residue modulo \(p^2\) for which
\(q^{(p-1)/2}+1\equiv0\pmod{p^2}\), since the derivative is
nonzero modulo \(p\). Choose any other lift. The Chinese
remainder theorem and Dirichlet's theorem give arbitrarily
large choices of \(q\).

As \(q\equiv1\pmod4\), quadratic reciprocity gives
\((p/q)=(q/p)=-1\). A nonresidue in the cyclic group modulo
\(q\) has an order whose 2-adic valuation is \(v_2(q-1)=t+1\).
Thus \(d=\operatorname{ord}_q(p)/2\) satisfies
\(v_2(d)=t\) and \(q\mid p^d+1\). Put \(b=v_q(p^d+1)\).
Take \(f\ge\max(3,b)\) to be an odd multiple of \((p-1)/2\)
with \(p\nmid f\), and set
\[
 e=dq^{f-b}m,
 \qquad m\text{ odd and coprime to }q.
\]
Lifting the exponent gives \(v_q(p^e+1)=f\) and
\(v_p(q^f+1)=1\). Thus the first row exactly fills the receiving
column of the second, and the second returns one unit to the
first. Both rows avoid all odd successor primes through \(H\),
since their bases are \(1\) modulo every such prime. The phase
\(t\) and the multiplier \(m\) can be arbitrarily large, while
\(f\) has phase zero and can also grow.

For example, with \(H=3\) take \(p=7\), \(q=73\), \(d=12\)
and \(f=3\). The order of 7 modulo 73 is 24, and
\[
 7^{12}+1=2\cdot73\cdot193\cdot409\cdot1201,
 \qquad 73^3+1=2\cdot7\cdot37\cdot751.
\]
Taking \(e=12\cdot73^2=63948\) gives \(v_2(e)=2\) and
\(v_{73}(7^e+1)=3\), with the same reverse valuation 1.

## Simultaneous high valuations in a finite prime range

Fix \(H\ge3\) and a finite set \(P\) of odd primes above \(H\)
with \(p-1\) not a power of two for every \(p\in P\). Write
\(s(p)=v_2(p-1)\) and assign distinct integers \(t_p\ge1\)
larger than all \(s(p')\) for \(p'\in P\) and larger than
\(\log_2 H\). We will realise \(v_2(e_p)=t_p\) at each target
\(p\), with \(e_p\) arbitrarily large.

Choose one auxiliary prime \(q_p>\max P\) per target, with
\(v_2(q_p-1)=t_p+1\) and with \(q_p\equiv1\pmod\ell\) at
all odd primes \(\ell\le H\). Choose its residue modulo its
own target \(p\) to have order \(2^{s(p)}\). Choose a lift
modulo \(p^2\) with
\(v_p(q_p^{2^{s(p)-1}}+1)=1\), by the same derivative argument
as above. Modulo every other \(p'\in P\), choose a primitive
root. In particular \(q_p\) is a quadratic nonresidue modulo
every target prime. Reciprocity gives
\[
 v_2(\operatorname{ord}_{q_p}(p'))=t_p+1\qquad(p'\in P).
\]
Hence among the target rows only \(p^{e_p}\) can supply \(q_p\),
and no target row can supply another target, since its phase
is larger than all the target values of \(s\). The same phase
condition excludes odd primes through \(H\) from the target
successors, without requiring the targets to be \(1\) modulo
those primes.

For each chosen \(q_p\), put \(d_p=\operatorname{ord}_{q_p}(p)/2\)
and \(b_p=v_{q_p}(p^{d_p}+1)\). Choose the exponent \(f_p\) of
\(q_p\) to satisfy \(f_p\ge\max(2,b_p)\), with phase
\(s(p)-1\) and with odd part coprime to \(p\) and to every odd
part of \(p'-1\) for \(p'\in P\). Its own reverse valuation is
then exactly 1. At all other targets, the order of \(q_p\)
has a nontrivial odd factor coprime to \(f_p\), so \(q_p^{f_p}+1\)
cannot supply them.

Choose the auxiliary primes successively. Take each new
\(q_p\equiv1\) modulo the earlier auxiliary primes and greater
than every earlier \(q_{p'}^{f_{p'}}+1\). The residue conditions
still use coprime moduli, and Dirichlet permits any lower
bound on the prime. These choices exclude all edges between
auxiliary rows. Now set \(e_p=d_pq_p^{f_p-b_p}m_p\) with
\(m_p\) arbitrarily large, odd and coprime to \(q_p\). By LTE,
the valuation supplied to \(q_p\) is exactly \(f_p\), as desired.

Each target \(p\) currently receives one unit, from its own
auxiliary row. For each target add a distinct prime \(y_p\)
with
\[
 y_p\equiv p^{e_p-1}-1\pmod{p^{e_p}},\qquad
 y_p\equiv1\pmod r\quad
 \text{for all other targets, auxiliary bases and odd primes through }H.
\]
Also take \(y_p\equiv1\pmod4\). This is again a reduced residue
class, and the primes can be chosen arbitrarily far out. Their
simple rows fill all the target columns exactly, leaving the
auxiliary columns exactly filled as well. These padding rows
also avoid odd primes through \(H\) in their successors. Their
charge can be made arbitrarily small. The selected exponents
remain arbitrarily large at each target and auxiliary base.

In particular \(P\) may be all primes in \((H,X]\) apart from
Fermat primes. Those exceptions have summable reciprocals,
since a prime of the form \(1+2^k\) requires \(k\) to be a
power of two. This realises near-full harmonic saturation on
arbitrary finite ranges with actual phase transitions and
mutual successor supply. Full unitary perfect balance would
also require incoming valuations at the padding primes, closure
and balance at all new successor primes, and the abundance
equation. The construction permits a local cycle sieve to
use the exact balances at its named targets and helpers while
leaving those additional constraints outside its scope.

The named columns can coexist with the binary origin and exact
2-adic budget. To exclude seed supply at every named or forbidden
prime, choose a binary exponent \(a\) whose 2-adic valuation
exceeds \(v_2(r-1)\) at every one of those finitely many primes.
Every odd prime factor of \(2^a+1\) then lies outside the list.
Alternatively, if \(a\equiv16\pmod{32}\) is required, omit
\(65537\) from the named columns and allow it as an unavoidable
binary successor. A prime \(r\) in the list can divide \(2^a+1\)
only if \(\operatorname{ord}_r(2)=32u_r\) with \(u_r\) odd and
\(u_r\mid a/16\). The case \(u_r=1\) occurs only for \(65537\),
since \(r\) then divides \(2^{16}+1\). Choose \(a/16\) odd and
\(1\pmod{u_r}\) for all \(u_r>1\) in the list. In either case
\(a\) can be arbitrarily large. Every named and padding row
above has 2-adic cost one, because the target exponents are
even and the helper and padding bases are \(1\pmod4\). Add
as many cost-one prime rows as needed to reach cost \(a+1\),
choosing them \(1\) modulo every named and forbidden odd prime.
The dyadic budget and named odd balances are then both exact.
