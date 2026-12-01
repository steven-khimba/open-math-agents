# Necessary conditions for four pure roots at odd seed three

Fix four positive odd anchors and take pure paths with prime vertices
after their anchors. In an infinite family satisfying
\(3P_1P_2P_3P_4=2^a+1\), every root grows along a subsequence and
\(a\) is eventually prime with \(a\equiv1\pmod6\). Exactly one
path ends with dyadic cost two. Its rerooted shift is 5, and the
other three end with cost one and have reverse shifts satisfying
\[
 15 V_1V_2V_3\equiv1
\]
at every fixed dyadic precision for large members. At least one of
these three shifts has its first zero at position at most four.

A bounded root reduces the product to
[three pure roots at a fixed odd seed](erdos1052-three-root-uniform.md#every-fixed-odd-seed-and-arbitrary-odd-anchors),
so all four roots must grow. Divisibility by 3 makes \(a\) odd.
The [pure layer count](erdos1052-charged-layer-count.md) bounds
\(\Omega(a)\le2\). If \(a=\ell q\) is composite, take a prime
factor \(\ell\) growing along a subsequence, with \(q\ge3\). Then
both \(2^\ell+1\) and \((2^{\ell q}+1)/(2^\ell+1)\) grow. The
first factor needs four endpoint copies by three-root finiteness,
since the part of the fixed seed 3 allocated to this factor stays
fixed along a subsequence. But the second factor needs at least
one endpoint copy too. Thus \(a\) is eventually prime.

No endpoint is \(7\pmod8\), since 2 has odd order at any such
prime. A final step of cost at least three would give residue 7,
so all final costs are one or two. Reducing the seed modulo 4
shows that an odd number of those costs are two. A growing path
ending with cost two has a prime predecessor that is \(2\pmod3\):
residue one would make the endpoint divisible by 3, and
predecessor 3 itself would give the fixed endpoint 11. That prime
predecessor must be reached from a vertex divisible by 3. If this
earlier vertex is prime, reroot at 3; if it is the fixed initial
anchor, the path already ends there in reverse. The shift is then
exactly \(1+2^2=5\). In particular with prime anchors such an endpoint
has the form \(3\cdot2^S-5\). This already gives finiteness when all
anchors are primes greater than 3, or more generally when the odd
anchors are greater than 1 and coprime to 3: a prime 3 cannot be
reached from any such anchor, and the original anchor cannot be the
required multiple of 3 either.

If three costs were two, the remaining shift would be congruent
to \(375^{-1}\) at each fixed precision. Modulo \(2^{12}\) the
inverse is 2119, with markers at positions \(0,1,2,6,11\).
Reading backwards modulo 3, a gap \(g\) changes a residue \(r\)
to \((r+1)2^{-g}\). The two initial unit gaps force residue one
at positions 1 and 2, because zero residues are unavailable at
fixed reverse positions from a growing root. The gap four then
gives residue two at position 6. The gap five gives zero at
position 11, a contradiction. Thus exactly one cost is two.

The other endpoints finish with a unit step, so they are all
\(1\pmod3\): residue two would force predecessor 3, or a fixed
initial anchor divisible by 3, making the endpoint bounded. The
cost-two endpoint is also \(1\pmod3\) from its rerooted form.
Consequently \((2^a+1)/3\equiv1\pmod3\), which for a prime
\(a>3\) forces \(a\equiv1\pmod6\). Using the four shifts in the
seed equation gives the congruence with coefficient 15 above.
If the three remaining shifts all had five low ones, their
product times 15 would be \(-15\equiv17\pmod{32}\), a
contradiction. The case with one cost-two ending remains to be
excluded.

With prime anchors, the charged-shift root and its predecessor are
\(3\cdot2^S-5\) and \(3\cdot2^{S-2}-1\). The predecessor modulo 5
excludes \(S\equiv3\pmod4\), and the root modulo 7 excludes
\(S\equiv2\pmod3\). Modulo 11, the predecessor and the root exclude
respectively \(S\equiv4\) and \(6\pmod{10}\). These exclusions apply
to the unbounded branch since both values are larger than the fixed
sieve primes.
