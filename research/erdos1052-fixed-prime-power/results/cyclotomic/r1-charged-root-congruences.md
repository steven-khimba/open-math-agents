# Exponent congruences when every root in a packet supplies q

Take \(q=17\) or \(53\) in R1, and any allowed prime \(\ell\ne3\)
dividing \(m=a/2\). Use the divided and untouched packets \(S_D,S_U\)
in the [joint constraints](aurifeuillean-pair-constraints.md). For
either packet suppose all seed roots have positive charge, and write
\(k\) for the least such charge. Then \(k\) is even and \(k\ge2\).
Put \(n_{17}=8\) and \(n_{53}=52\). The exponent restrictions are

\[
 \begin{aligned}
 S_U\text{ all charged} &\ \Longrightarrow\
   \ell\equiv1\pmod{2n_q q^{k-1}},\\
 S_D\text{ all charged} &\ \Longrightarrow\
   \ell\equiv1\text{ or }3\pmod{2n_q q^{k-1}} .
 \end{aligned}
\]

In either case the packet contains an even number of seed roots.
In particular outside \(\ell\equiv1\pmod{272}\) for \(q=17\),
or \(\ell\equiv1\pmod{5512}\) for \(q=53\), the untouched packet has an
uncharged root. Outside the respective pair of classes \(1,3\) the
divided packet has one too. Each such root has ordinary child product
at least \(2\ell+1\).

In particular, either packet has charge zero at its seed root whenever
the packet's seed is itself prime. This only concerns the root's
shift, so its descendants can still supply \(q\).

Indeed, write each shift \(r+1=2q^jB_r\), since seed roots are
1 modulo \(4\ell\). Since \(B_r\equiv1\pmod3,\ r\equiv1\pmod3\)
and \(q\equiv-1\pmod3\), the exponent \(j\) is even. Each charged
root reduces to \(-1\) modulo \(q^k\). In the untouched packet,
\(S_U\equiv-1\pmod q\) would give \(Y^2-\sigma Y+1=0\). Such
a root gives an element of order 3 in \(\mathbb F_q^\times\),
which is impossible as \(q\equiv2\pmod3\). In the divided packet,
the finite checks in [Lean](R1ChargedRoots.lean) exclude
\(5S_D\equiv-5\pmod q\) for \(h=(\ell-1)/2\equiv0,1\pmod4\);
for \(q=53\) they also use \(13\nmid\ell\). So the parity of the
root count is even and the seed is 1 modulo \(q^k\).

For \(S_U\), the only possibility is \(Y\equiv\sigma\bmod q^k\),
using \(S_U-1=2Y(Y-\sigma)\). In the divided packet,
\(5(S_D-1)=2(Y-\sigma)(Y+2\sigma)\), whose two nontrivial
factors differ by \(3\sigma\). So \(Y\equiv\sigma\) or
\(Y\equiv-2\sigma\) modulo \(q^k\). The order of 2 modulo \(q\)
is \(n_q\). The checked values modulo \(q^2\) and lifting the
exponent make its order modulo \(q^k\) exactly \(n_qq^{k-1}\).
The unique half-period power is \(-1\). With \(h\) even and
\(\sigma=1\), only \(Y\equiv1\) has the right parity. This
forces \(h\equiv0\) modulo the order. With \(h\) odd and
\(\sigma=-1\), only \(Y\equiv2\) has the right parity, forcing
\(h\equiv1\) modulo the order in the divided packet. The untouched
packet is thus never fully charged in the odd-\(h\) case.
