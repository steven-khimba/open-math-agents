# Modular tariffs for long mediated paths

Let an odd repeated origin \(p^e\) supply a simple root \(z\), with \(t=v_2(e)\). Follow a selected simple path down to a physical row \(x\) that has a chosen odd repeated packet \(D>1\) dividing \(x+1\). The packet can be only part of the terminal output and may have several repeated prime factors. Every prime on the path is larger than every prime \(q\mid D\), since \(x+1\ge2q\) and simple values decrease strictly down the path.

First assume that every edge strictly above \(x\) is pure unary, so upward it is \(y\mapsto2^k y-1\), \(k\ge1\). There is no assumption on the other factors of \(x+1\), and its own dyadic cost is separate.

## A long unit run restricts its bottom residue

Use the upward orientation from \(x\) to \(z\). Let \(y\) be the bottom row of a run of \(\ell\) consecutive unit-cost edges, so its \(\ell+1\) rows have values
\[
 1+2^j(y-1),\qquad 0\le j\le\ell.
\]
Write \(H_q=\langle2\rangle\) in \((\mathbb Z/q\mathbb Z)^\times\). For any packet prime \(q\mid D\) with \(\operatorname{ord}_q(2)\le\ell+1\), primality of the entire run forces
\[
 1-y\notin H_q\pmod q.
\]
Otherwise some displayed row is a multiple of \(q\) exceeding \(q\). If 2 is primitive modulo \(q\), this says exactly \(y\equiv1\bmod q\), and then all rows in the run are \(1\bmod q\). Denote by \(Q_\ell\) the product of the distinct prime factors \(q\mid D\) for which 2 is primitive and \(q-1\le\ell+1\).

Write the lower segment from \(x\) to \(y\) as
\[
 y=2^Sx-V,\qquad 0\le V\le2^S-1.
\]
Since \(x\equiv-1\bmod q\) for every \(q\mid D\), let \(B=2^S+V+1\). Then \(1-y\equiv B\bmod q\), so
\[
 Q_\ell\mid B,\qquad 2^S<B\le2^{S+1}.
\]
In particular \(S\ge\log_2 Q_\ell-1\). For every nonprimitive \(q\) in the same order range there is also the exact restriction \(B\bmod q\notin H_q\). These conditions can be intersected without enumerating the actual physical path.

If the run is the top run, ending at \(z\), one can add a divisor from the source order. Write \(d=\operatorname{ord}_z(p)/2\); then \(2d\mid z-1\), and \(z-1=2^\ell(y-1)\). Hence \(\gcd(d,D)\mid B\), since \(D\) is odd. It is legitimate to replace \(Q_\ell\) in the stem lower bound by
\(\operatorname{lcm}(Q_\ell,\gcd(d,D))\). This uses a packet's partial valuations as actually paid, and can charge powers of receiving primes in addition to the distinct-prime product.

## More than one run

For two successive maximal unit runs, take the intermediate bridge from the top of the lower run to the bottom of the higher. It contains at least one edge of cost greater than one. If its total dyadic cost is \(S\), write its affine expression \(y=2^S x'-V\). Then \(V<2^S-1\): equality in the recurrence for \(V\) occurs only when all edge costs are one. For every primitive-2 packet prime active in both runs, both bridge endpoints are \(1\bmod q\). Thus their product \(Q_{\rm common}\) divides
\[
 2^S-V-1\in(0,2^S),
\]
and the bridge has cost \(S>\log_2 Q_{\rm common}\). These bridge costs and the first lower stem are disjoint, and the unit edges of the runs themselves are additional costs. This gives an additive tariff for multiple unit runs, even on one path and for a mixed or partial packet.

The congruence formulation also permits odd side factors. For a chosen run, require only that each full multiplier during it is \(2\bmod q\) at its active \(q\). The same residue argument applies. For a lower segment or bridge write its full affine map \(y=M x'-V\), where \(M\) is the product of all positive even multipliers, including odd side payments. Then \(0\le V\le M-1\), with equality only if every multiplier is 2. The bottom segment has \(Q_\ell\mid M+V+1\le2M\), and a bridge with a multiplier greater than 2 has \(Q_{\rm common}\mid M-V-1\in(0,M)\). Thus its dyadic cost plus the log mass of its odd cofactors obeys the same tariff. If a bridge consists of actual unit multipliers throughout, it should not be charged as a nonunit bridge.

## High source phase and total path cost

The root order always has dyadic part \(2^{t+1}\), since \(z\mid p^e+1\). Hence \(z\equiv1\bmod2^{t+1}\). If the pure path has at least \(t\) edges above its endpoint, its first \(t\) edges down from \(z\) are forced unit edges: an odd row \(1\bmod2^j\), \(j\ge2\), has valuation one in its successor and its unique odd child is \(1\bmod2^{j-1}\). If the total simple-path cost including the endpoint is greater than \(t+1\), the path does have at least \(t\) edges, since with fewer its endpoint would still be \(1\bmod4\) and would cost one.

Apply the top-run bound with its first \(t\) edges. With \(Q_t\) defined as above, total path cost (including the endpoint) is therefore at least
\[
 t+\log_2\operatorname{lcm}(Q_t,\gcd(d,D)).
\]
This supplements the short-path congruence in [primitive relays](erdos1052-primitive-relays.md), and applies no matter how long the lower path is. Across different donors these simple path costs are disjoint. Within a donor, two distinct endpoints on paths pure above their packet cannot share a simple row: pure nonterminal rows have one odd child, and a charged endpoint cannot be a pure nonterminal row on the other path. Multiple target valuations from the same endpoint must be grouped in one packet. Hence the tariffs can be summed across physical packets in a mediated circuit when those paths meet the purity assumptions.

In the special high-phase singleton case \(z=(p^e+1)/2\), put \(d_p=\operatorname{ord}_p(2)\). The forced run starting from the root has rows
\[
 x_j=1+(p^e-1)/2^{j+1}
\]
as long as it remains pure unit. If \(v_2(p^e-1)\ge d_p+1\), the first \(d_p-1\) pure unary edges would all be unit, and \(x_{d_p-1}\equiv0\bmod p\). If this candidate row exceeds \(p\), the path must therefore encounter a repeated charge or a fork before those \(d_p-1\) edges can be completed. A pure terminal also cannot stop earlier while its row remains \(1\bmod4\) and exceeds one. This is an upper bound on the uncharged singleton stem from the source prime alone.

## An exact mixed-packet example

For terminal support \(\{3,5,7,11,13,17,19,23,29,31\}\) and a top run of at least 28 rows, the primitive-2 product \(Q_\ell\) is \(1181895\). The smallest positive even \(B\) meeting all the subgroup avoidance conditions is \(7091370=6Q_\ell\): the smaller positive even multiples \(2Q_\ell,4Q_\ell\) fail, and \(6Q_\ell\) passes. Evenness holds for a pure lower segment because \(V\) is odd when it has any edge, and at \(S=0\) the value \(B\) is two. Therefore the lower segment already costs at least 22 dyadic units. This is a necessary arithmetic condition, not a prime-path construction.

## A bridge with one nonunit edge

For a bridge with affine map \(y=Mx-V\), put \(Z=M-V-1\).
Appending an upward multiplier \(m\) replaces \(Z\) by
\(mZ+(m-2)\), starting at zero. In a pure bridge with
exactly one nonunit multiplier \(2^k\), the final \(Z\)
is an integer power of two times \(2^k-2\). Thus the
divisibility by \(Q_{\rm common}\) proved above gives
\[
  \operatorname{lcm}_{q\mid Q_{\rm common}}\operatorname{ord}_q(2)
                 \ \mid\ k-1 .
\]
This can require a much larger cost than
\(\log_2 Q_{\rm common}\). For multiple nonunit edges the
same recurrence writes \(Z\) as the sum of their
\(2^k-2\) terms, each multiplied by the power of two
paid in all subsequent bridge edges. The exact
divisibility condition can then be checked on the cost
sequence before testing the candidate primes.
