# A quadratic geometric-mean cost for moving layer transfers

Use the repeated-base binary supplier decomposition of
[compressed suppliers](erdos1052-compressed-suppliers.md). Let
\(a=km\), \(X=2^k\), \(F_d=\Phi_{2d}(X)\), and
\(f_d=F_d/X^{\varphi(d)}\) for \(d\mid m\). Let \(T_d\) be the
entire direct and indirect odd transfer from layer \(d\) to repeated
bases, and let \(A_d\) be the abundance of its simple forest.
The cancellation identities give
\[
 A_d=2^{C_d-k\varphi(d)}T_d/f_d,\qquad
 1\le A_d<2,\qquad \prod_d A_d<2,\qquad \prod_d T_d=D .
\]
There are no restrictions on the individual or collective sets of
receiving primes. All logarithms here are natural.

Suppose \(L\) selected layers are charged, and put
\[
 B=L^2/(\log L)^4.
\]
For sufficiently large \(L\), if
\[
 |\log f_d|\le 1/(4B)
 \tag{1}
\]
on the selected layers, then
\[
 \log D\ge 2L\log L-4L\log\log L-O(L).
 \tag{2}
\]
All constants are absolute. For example, (1) follows from
\(X^{d/\operatorname{rad}(d)}\ge8B\). The rank-free bound from
the integral dyadic gap alone gives a leading coefficient 1
at the same scales. Counting distinct terminals and possible
small transfers gives the coefficient 2.

## Terminal witnesses for a given transfer

For a fixed charged layer with transfer \(T\), every terminal
successor is \(q+1=2^j u\), with \(j\ge1\) and \(u\mid T\).
In particular no more than \(\Omega(T)\) terminals have
\(u>1\), since each uses a different valuation unit of the
layer's transfer. Partition the forest into paths by assigning
every row to one terminal descendant. Rows assigned to a given
terminal are on its upward path, and along that path the next
row is at least twice the current row minus one. The path
telescoping bound gives log abundance at most \(4/(q+1)\)
for the part assigned to \(q\). If all terminal successors
exceed \(Y\), charged terminals contribute at most
\(4\Omega(T)/Y\). The uncharged successors are distinct
powers of two, so their corresponding geometric sum is at most
\(8/Y\). Thus any layer with positive log abundance \(g\) has
a terminal witness with
\[
 q+1\le 8(1+\Omega(T))/g .
 \tag{3}
\]
Different layers use different witnesses, regardless of
whether their transfers have the same support or value.

## Counting small transfers at small abundance

At most \(\log(2)/\lambda\) selected layers can have
\(\log A_d>\lambda\), where \(\lambda=(\log L)/L\).
For a remaining layer let \(T=T_d\le B\), let
\(b=\lfloor\log_2 T\rfloor\), and set \(M=T/2^b\).
The distances of \(\log M\) from \(0\) and \(\log2\)
are both at least \(1/(2T)\), since \(T\) is odd and
the two adjacent powers of two are even. By (1),
\(\log M-\log f_d\) lies in \((0,\log2)\), so the exact
cost equation forces it to equal \(\log A_d\).
In particular \(\log A_d\ge1/(4T)\).
By (3), a witness can be taken below
\(32T(1+\Omega(T))\). For a specific \(T\le B\)
there are \(O(\tau(T)\log(2B))\) possible witnesses,
by first choosing the divisor \(u\) and then \(j\).
Consequently this is also a bound for the multiplicity
of that \(T\) among the selected layers.

The bound \(\log A_d\le\lambda\) and (1) now give
\(\log M\le\lambda+1/(4B)\le2\lambda\).
Thus the candidate integers \(T\le B\) lie in windows of length
\(O(\lambda Y)\) at dyadic centres \(Y=2^b\).
In a window of this size with \(T\asymp Y\), count a divisor
at most \(\sqrt T\) from each divisor pair. For each
\(u\le \sqrt{2Y}\) there are \(O(\lambda Y/u+1)\)
multiples of \(u\) in the window. Hence the sum of
\(\tau(T)\) in that window is \(O(\lambda Y\log(2Y)+\sqrt Y)\).
Summing over dyadic centres up to \(B\), then multiplying
by the logarithmic witness factor, bounds the number of
remaining layers with \(T\le B\) by
\[
 O\!\left(\lambda B(\log(2B))^2+\sqrt B\log(2B)\right)
 =O(L/\log L).
\]
The same bound held for the excluded high-abundance layers.
The remaining \(L-O(L/\log L)\) layers have transfer greater
than \(B\). Summing their logarithms proves (2).

## Rough layers at fixed dyadic part

There is a rational-centre analogue of (2) when (1) fails
because of an initial cyclotomic factor. Fix \(k\) and an
odd head index \(h\). Select charged layers \(d=ht\),
where \(t>1\) is squarefree and coprime to \(h\).
Put \(v=h/\operatorname{rad}(h)\), \(p=P^-(t)\), and
\(\sigma=\mu(t)\). Möbius inversion gives
\[
 \log f_{ht}=\sigma\log f_h+\epsilon_{h,t},
 \qquad
 |\epsilon_{h,t}|\asymp X^{-vp}.
 \tag{4}
\]
Indeed the \(w=1\) terms in the expansion over
\(u\mid h,w\mid t\) give the first summand. In the rest the
smallest exponent is \(vp\), with coefficient
\(\mu(h/v)\mu(t/p)=\pm1\), uniquely reached at \(u=v,w=p\).
Every subsequent exponent is at least \(vp+2\), as all
exponents are odd. Their total magnitude is at most
\(X^{-vp}/(X^2-1)\), whereas
\(\log(1+X^{-vp})\ge X^{-vp}/(1+X^{-vp})\).
This gives absolute two-sided constants in (4).

Suppose all selected layers satisfy \(X^{vp}\ge K_{h,k}B\)
for a sufficiently large constant. Compare
\(R=2^{C_d-k\varphi(d)}T_d=A_df_d\) to the rational centre
\(f_h^\sigma\). If \(T_d\le B\) and \(R\ne f_h^\sigma\),
the two rationals differ by at least \(c_{h,k}/T_d\):
the centre has bounded denominator, and \(R\) has
denominator \(O_{h,k}(T_d)\) since \(R\) is bounded
above and below by positive constants. Taking \(K_{h,k}\)
large enough makes \(|f_d-f_h^\sigma|\) less than half this
separation. Therefore \(\log A_d\gg_{h,k}1/T_d\).
As above, the number of possible terminal witnesses
at a given \(T_d\) is \(O_{h,k}(\tau(T_d)\log(2B))\).
If \(\log A_d\le\lambda\), the candidate \(T_d\) lies
in a window of relative width \(O_{h,k}(\lambda)\) about
\(2^j f_h^\sigma\) for some integer \(j\). There are
two families of geometrically spaced centres, so the
same divisor count shows that the number of low-abundance
layers with \(T_d\le B\) and \(R\ne f_h^\sigma\) is
\(O_{h,k}(L/\log L)\).

The only possible rational alignment \(R=f_h^\sigma\)
has \(\sigma=+1\) and \(T_d=F_h\): the odd part appearing
in an integer times a dyadic number is an odd numerator,
whereas for \(\sigma=-1\) the centre has odd denominator
\(F_h>1\). In the aligned case
\(\log A_d=-\epsilon_{h,t}\asymp X^{-vp}\), because
\(A_d\ge1\) forces \(-\epsilon_{h,t}>0\).
Every row in this layer then satisfies
\[
 \frac1{q+1}\le\log(1+1/q)\le\log A_d\ll X^{-vp}.
\]
By (3) at least one terminal successor is also
\(O_{h,k}(X^{vp})\). Thus it is \(2^j u\), \(u\mid F_h\),
in a constant-ratio interval at scale \(X^{vp}\).
For each fixed smallest prime \(p\) there are only
\(O_{h,k}(1)\) choices of witness, and different layers
require different witnesses. In particular if \(r\)
distinct smallest primes occur among the selected \(t\),
the aligned layers number \(O_{h,k}(r)\).
The rough-layer conclusion is
\[
 \log D\ \ge\
 (L-O_{h,k}(L/\log L+r))\,(2\log L-4\log\log L).
 \tag{5}
\]
If every selected \(t\) has an odd number of prime factors, there is no
alignment and the \(r\) term is absent. If the selected
layers come from all charged squarefree combinations of
a rough prime set, \(r=O(\log L)\) whenever a fixed positive
fraction of those combinations charge. In either case
(5) gives (2) with constants depending on the fixed head
and dyadic part. This argument imposes no fixed receiving
support or bound on its size.

Neither result gives an upper bound on the transfer across
all unitary perfect numbers. The high-scale theorem leaves
small reduced indices outside (1); the rough-layer theorem
covers some of them but requires a fixed head and a sufficiently
large least prime in its complementary squarefree factor.

### Uniformity when the dyadic part moves

The fixed-head conclusion is also uniform in \(k\) for rough
families with \(r=O(\log L)\), provided the condition on the
least rough prime is strengthened to
\[
 X^{vp}\ge K_h B^{1+\varphi(h)}.
\]
If \(X\ge8B\), the near-1 result already suffices. Otherwise the
denominator of either rational centre is at most \(G_h X^{\varphi(h)}
=O_h(B^{\varphi(h)})\), by the uniform upper bound for
\(f_h\). The gap between a nonaligned \(R\) and its centre is
therefore \(\gg_h X^{-\varphi(h)}/T_d\). The stronger least-prime
condition prevents the correction in (4) from cancelling this
gap. The resulting terminal cutoff is polynomial in \(B\), with
an exponent depending on \(h\) only, so the divisor count and its
\(O_h(\log L)\) witness factor persist.

For an aligned layer, only \(T_d=F_h\le B\) needs to be
discarded. Formula (3) and the lower bound \(q+1\gg X^{vp}\)
put its terminal successor in an interval of multiplicative
ratio \(O(1+\Omega(T_d))\). For each \(p\) the number of such
successors is
\[
 O\!\left(\tau(T_d)\,[1+\log(1+\Omega(T_d))]\right)=B^{o(1)},
\]
using the uniform elementary bound \(\tau(n)\ll_\eta n^\eta\)
for every \(\eta>0\). Multiplying by \(r=O(\log L)\) leaves
\(o(L/\log L)\) discarded aligned layers. More generally the
same conclusion holds for \(r\le L^{1-\delta}\) with any fixed
\(\delta>0\). This gives (2) with \(O_h(L)\) uniformly over
the moving dyadic part in those rough families.
