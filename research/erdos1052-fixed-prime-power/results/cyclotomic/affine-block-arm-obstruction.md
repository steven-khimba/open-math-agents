# Affine residue blocks along ordinary supplier paths

Let \(\ell\) be an odd prime. Along a downward path of ordinary primes
larger than \(\ell\), write an edge as \(x+1=M y\), where \(M\) includes
the shift multiplier and all other ordinary children of \(x\). The
path may pass through charged vertices and vertices with several
ordinary children.

For a block of \(s\) edges from \(x\) to \(z\), write
\[
 x=A z-B,\qquad
 A=\prod_{i=1}^{s}M_i,\qquad
 B=1+M_1+M_1M_2+\cdots+\prod_{i=1}^{s-1}M_i.
\]
Suppose successive blocks have the same residues \(A\equiv a\) and
\(B\equiv b\pmod\ell\), with \(a\) of order \(\ell-1\). Set
\(c=b/(a-1)\) in \(\mathbb F_\ell\). A path with \(\ell-2\) such
blocks and an endpoint whose shift is prime to \(\ell\) must start
at residue \(c\). In particular the path is impossible if \(c\) is
0 or −1. When \(c\) is neither 0 nor −1, \(\ell-3\) such blocks and
that endpoint condition suffice.

Indeed every block starts at a prime above \(\ell\) and each of its
edge multipliers is a unit modulo \(\ell\), since their product is
\(a\). Thus every block boundary, including the guarded endpoint,
avoids 0 and −1 modulo \(\ell\). The boundary map is
\(x\mapsto a^{-1}(x+b)\). Away from its fixed point \(c\), its
successive iterates run through all \(\ell-1\) other residues. This
forces a forbidden residue in \(\ell-1\) boundary positions, or in
\(\ell-2\) positions when both forbidden residues differ from \(c\).

At a vertex with shift \(r+1=M\prod_i p_i\), suppose each selected
child \(p_i\) has an arm giving residue \(c_i\) by this block test.
Here \(M\) includes the other children and the binary and repeated
factors. If \(M\prod_i c_i\equiv1\pmod\ell\), no such vertex has
prime label \(r>\ell\). Thus one can combine different block types
across arms, and the proof is insensitive to the size or number of
their side branches.

For a single-edge block with \(M_i\equiv2\pmod5\), the fixed point
is 1, and two edges plus the endpoint condition suffice. For a
charged \(3^{11}\) Fermat root of charge one whose selected arms
include every child, the root multiplier is six, equivalent to
1 modulo 5. Some arm must depart from that two-edge pattern. In
this branch 5 is already supplied by 19, so a high endpoint
above 19 automatically meets the guard. This example allows
other children and charges on the two edges themselves.
