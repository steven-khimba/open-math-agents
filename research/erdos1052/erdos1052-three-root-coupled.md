# Coupled residue certificates for small three-root Fermat seeds

Fix three odd prime anchors. A pure path has prime vertices and steps
\(p\mapsto2^u p-1\) with integral \(u\ge1\). There are only finitely
many solutions of
\[
 (1+2^b)P_1P_2P_3=2^a+1
\]
with endpoints of three such paths for \(b=2,4,8,16,32,64\). No
disjointness of the paths is required. The
[large Fermat seed theorem](erdos1052-three-root-uniform.md) handles
all powers of two \(b\ge128\).

## The conditions used in the search

Write \(D=1+2^b\). By the
[three-root reduction](erdos1052-three-moving-pure-roots.md) and
[uniform two-root theorem](erdos1052-fixed-seed-uniform.md), an
infinite family would have all roots growing, \(a=bm\) for growing
odd primes \(m\), and every endpoint would have order \(2bm\) for
the base 2. In particular every root is \(1\bmod2b\), and for
\(b\ge4\) it is \(1\bmod4b\), since 2 is then a quadratic residue.
Write each root as \(P_i=2^{S_i}x_i-V_i\). The reverse shift \(V_i\)
has a one-bit, called a marker, at each reverse cumulative cost,
including zero and excluding the final cost at the anchor. It
begins with two consecutive ones for \(b=2\) and \(\log_2(4b)\)
consecutive ones for \(b\ge4\). At
each fixed precision the three shifts satisfy
\[
 D V_1V_2V_3\equiv-1.
\]
When extending the known bits at position \(j\ge1\), the parity
of the three new bits is therefore fixed by the known shifts.

At an auxiliary prime \(\ell\), the reverse transition over gap
\(g\) sends a residue \(r\) to \((r+1)2^{-g}\). The new residue
cannot be zero: for each fixed cost in reverse the corresponding
prime vertex grows with the endpoint. Keep a mask of the possible
residues at each last marker \(j\). A residue \(r\) still in that
mask determines the residue of the original endpoint by
\[
 P_i\equiv2^jr-(V_i\bmod2^j)\pmod\ell.
\]
Thus the masks also determine the candidate products of the three
endpoints modulo \(\ell\).

This fixed-precision sieve also applies to paths from arbitrary fixed
positive odd anchors once all three roots grow and the exponent and
orders above are known. Any inspected position remains strictly above
the anchor because the total cost in each path grows. See the
[charged layer count](erdos1052-charged-layer-count.md) and
[two-root theorem for odd anchors](erdos1052-fixed-seed-odd-anchors.md)
for reductions applicable to that variant.

For \(\ell\nmid D\), compare those products with
\((2^{bm}+1)D^{-1}\pmod\ell\), as \(m\) ranges over units modulo
the least common multiple of 2 and the order of \(2^b\) modulo
\(\ell\). For \(\ell\mid D\), take that order modulo \(\ell D\)
instead, reduce \(2^{bm}+1\) modulo \(\ell D\), and divide by \(D\)
to recover the quotient modulo \(\ell\). The growing prime \(m\)
is eventually coprime to every fixed period used. For each prime
test, record the classes of \(m\) still possible. For two such
tests these classes must share a residue modulo the gcd of their
periods. Mask independence across primes and pairwise consistency
are relaxations, so they cannot discard a genuine path triple.

## Exact replay

The [verifier](erdos1052-three-root-coupled.py) uses the auxiliary
primes from 3 through 43. It retains all sorted path states
consistent with the dyadic product, and tests the odd residue
conditions above. Run `python3 erdos1052-three-root-coupled.py`
in this directory.

| \(b\) | First zero precision | Peak states |
| ---: | ---: | ---: |
| 2 | 200 | 27,703 |
| 4 | 110 | 2,816 |
| 8 | 99 | 2,745 |
| 16 | 84 | 969 |
| 32 | 112 | 2,403 |
| 64 | 160 | 2,750 |

Any infinite family would contribute a state at the prescribed
finite precision, which contradicts the zero state count.
