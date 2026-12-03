# A shared-gap obstruction at a Fermat root

Let \(r\) be an ordinary prime dividing \(2^{2^t}+1\), with \(t\ge2\),
in a binary supplier packet with fixed repeated odd prime \(q\). Write
\((r+1)/2=q^J B\prod_i p_i\), where the \(p_i\) are selected ordinary
children and \(B\) is the product of the other children. Suppose
\(q^J B>1\). This holds for a charged root and also for a root with any
unselected ordinary child.

Fix an odd \(d>1\) and a prime \(\lambda\mid 2^d-1\). For each
selected child, suppose the first \(N+\lambda+1\) downward edges form a
neutral unary arm. Each edge sends \(x\) to \((x+1)/2^g\), and both
its labels exceed \(\max(7,\lambda)\). Allow \(g=1\) or any
\(g\equiv3\pmod4\) divisible by \(d\). The nonunit gaps need not
be equal or uniformly bounded.

For each arm let \(K_i\) be the sum of the gaps before that arm first
reaches residue 1 modulo 5. Then that point occurs after at most
\(\lambda\) edges, and with \(L=\min(t+1,N)\),
\[
        L < J\log_2 q+\log_2 B+\sum_i K_i.                     \tag{1}
\]
In particular, under these gap restrictions, the total dyadic span
above the initial unit runs cannot be \(o(t)\) if \(N\gg t\), the
charge is fixed, and \(\log B=o(t)\). The statement permits arbitrary
fork degree at the Fermat root.

## Proof

Every source label of a high neutral unary edge has residue 1, 2,
or 3 modulo 5: it is prime and exceeds 5, and its shift is a power
of two times a prime exceeding 5. Thus it is neither 0 nor −1
modulo 5. We reserve the last supplied edge so that each endpoint
used in the residue argument is itself the source of a high unary
edge. No global exclusion of the label 5 is needed.

Modulo 5, downward unit edges have transitions
\(1\to1\), \(3\to2\), and the admissible nonunit gaps have
transitions \(2\to1\), \(3\to3\). Along a run of nonunit loops
at residue 3, each transition modulo \(\lambda\) adds 1, because
\(d\mid g\). All involved labels are nonzero modulo \(\lambda\), so
there can be at most \(\lambda-2\) such consecutive edges. Another
at most two edges take the arm to residue 1 modulo 5. All remaining
high unary edges in the supplied part of the arm then have gap 1.
In particular there are at least \(N\) successive unit gaps.

The label at the top of that unit run is 1 modulo \(2^N\).
Compose the preceding upward maps \(x\mapsto2^g x-1\) on 1 to get
an integer \(c_i\). It satisfies \(p_i\equiv c_i\pmod{2^N}\), is
positive, and is at most \(2^{K_i}\). If the initial residue is
already 1 then \(c_i=1\) and \(K_i=0\).

The order of 2 modulo \(r\) is \(2^{t+1}\). Since \(r\equiv1\pmod8\),
2 is a quadratic residue, and the order divides \((r-1)/2\). Hence
\((r+1)/2\equiv1\pmod{2^{t+1}}\). It follows that
\(q^J B\prod_i c_i\equiv1\pmod{2^L}\). The product exceeds one,
so \(2^L<q^J B\prod_i c_i\le q^J B2^{\sum_iK_i}\), proving (1).

For a fixed finite set of nonunit gaps with greatest value \(H\),
each \(K_i\le1+(\lambda-1)H\), and the possible positive proxies
belong to a fixed finite set. This includes, for instance, the gaps
\(3,15,27\) with \(d=3\) and \(\lambda=7\). The case with just one
nonunit gap is treated with sharper constants in the
[small-gap arm proof](fermat-small-gap-arm-products.md).

## The alphabet of gaps 1 and 3 modulo 12

In the repeated-3 setting, suppose the selected arms include every
ordinary child of \(r\) and all their first 18 edges are high neutral
unary edges, with labels greater than 13 and gaps either 1 or
\(3\bmod12\). The charge \(J\) of \(r\) must be even. In particular
the charged root of the late \(3^{11}\) Fermat branch, whose charge
is exactly one, cannot have all its arms of this form. There is no
bound on the sizes of the nonunit gaps or on the root's fork degree.

To prove this, use modulo 5 as above and note that every nonunit gap
is a multiple of 3, so it increments a downward residue modulo 7.
Every high unary source avoids both 0 and −1 modulo 7. After reserving
the last edge, a loop in modulo-5 class 3 lasts at most four edges.
A further at most two edges take the arm to class 1, leaving at least
11 unit edges. The label at the top of any 11 such unit edges must be
1 modulo 13. Indeed the successive labels are
\(1+2^{-i}(x-1)\bmod13\), and 2 has order 12 modulo 13. If \(x\ne1\)
one of the twelve labels is divisible by 13.

If the initial modulo-5 class were 3, its path to class 1 would end
in the downward block \((1,h)\) with \(h\equiv3\pmod {12}\). Starting
from the top of the unit run and reconstructing the label before
that block would give \(2^{h+1}\cdot1-3=0\pmod {13}\), impossible
for a prime greater than 13. Thus only classes 1 and 2 survive.
Their starting labels are respectively congruent to \(1\) and
\(2^h-1\) modulo 8, since they are above the unit run by zero edges
or by the single edge of gap \(h\). Both values are signs modulo 8.
All ordinary children are selected, so \((r+1)/2\equiv1\pmod8\)
implies \(3^J\equiv1\) or \(-1\pmod8\), which forces even \(J\).

## A specific child must break the pattern within 13 edges

For odd \(J\), the root identity shows that an odd number of its
ordinary children are in the classes \(3,5\pmod8\). Indeed the
product of all children is \(3^{-J}\equiv3\pmod8\), and the quotient
of \((\mathbb Z/8\mathbb Z)^*\) by \(\{1,-1\}\) records exactly
that parity. Each such child must depart from the high neutral unary
pattern within 13 edges, regardless of what happens on other arms.

For a starting label in class 3 modulo 8, its first gap is two.
For a label in class 5 modulo 8, its first gap is one and its next
label is 3 modulo 4. Thus the second gap, if allowed, is some
\(h\equiv3\pmod {12}\). If 13 high edges all followed the allowed
pattern, their first two transitions modulo 5 would be
\(3\overset{1}{\to}2\overset{h}{\to}1\), the only possible first
unit edge followed by a nonunit edge. After reserving the last edge,
ten unit edges follow from class 1. All eleven labels along those ten
edges are sources of high neutral unary edges, so they avoid both 0
and −1 modulo 13. A nontrivial unit orbit has length 12 and eleven
consecutive positions must meet one of these two residues. The top
of the unit run is therefore 1 modulo 13. Reconstructing the starting label gives
\(2^{h+1}-3\equiv0\pmod {13}\), a contradiction.

For another fixed odd repeated prime \(q\), the same argument applies
when \(q^J\equiv3\) or \(5\pmod8\), for instance at a repeated-5 root
with odd charge. [Residue checker](check_fermat_shared_gap_arms.py) ·
[Output](fermat-shared-gap-arms.out)

## Combined multipliers, including side branches

The 13-edge obstruction also applies to paths with arbitrary other
children and positive local charges. For each chosen downward edge
write \(x+1=M y\), where \(M\) includes the power of two, the repeated
prime factors, and all other ordinary children. Replace the gap
condition by
\[
        M\equiv 2\quad\text{or}\quad 8\pmod {520},
        \qquad 520=8\cdot5\cdot13.
\]
For any child in class 3 or 5 modulo 8, there is no 13-edge high path
of these two types from that child. In particular an odd-charge
repeated-3 Fermat root has such a child, even if the other children
have unrestricted shapes.

For a starting label in class 3 modulo 8, neither type is possible
at its first edge. In class 5 the first type must be 2, and after
dividing the equation by two the next label is 3 modulo 4. Thus its
next multiplier must have type 8. Modulo 5 and modulo 13 the two
combined multipliers give exactly the same maps as the two gaps in
the preceding proof. They are units modulo both primes, so every
high source still avoids 0 and −1. The proof with the final guard
edge therefore applies verbatim to these maps. Every former unary
case is covered: a power \(2^g\) with \(g\equiv3\pmod {12}\) is 8
modulo 520.
