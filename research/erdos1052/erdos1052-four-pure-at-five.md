# Reverse residues for four pure paths at seed five

Consider four pure paths from fixed positive odd anchors, with
prime vertices after their anchors, satisfying
\(5P_1P_2P_3P_4=2^a+1\). By the
[four-root factorisation reduction](erdos1052-four-five-pure-root-reduction.md),
an infinite family at fixed seed 5 has all roots growing and
\(a=2m\) for growing odd primes \(m\). The same reduction allows
fixed composite odd anchors by using the
[arbitrary-anchor layer count](erdos1052-charged-layer-count.md).
The growing roots then have order \(4m\) for 2, so they are
\(1\pmod4\) and all their final steps have cost one. In particular
all their shifts start with low ones at positions 0 and 1, and
\(5\prod_i V_i\equiv1\) at every fixed precision.

## An anchor residue can force finiteness

If any anchor is greater than 5 and has residue \(7,11,13\) or
\(14\pmod{15}\), the family is finite. To see this, every prime
after that anchor is greater than 5. Modulo 3 an input of residue
one permits only odd cost and stays at residue one. An input of
residue two permits only even cost and moves to residue one.
Thus all costs after the first are odd. Modulo 5, with odd
costs, an input of residue three is trapped there: a cost
\(1\pmod4\) gives zero, and a cost \(3\pmod4\) gives residue three.
It therefore cannot finish with cost one. From residue two the
only allowed odd cost is \(1\pmod4\), leading to residue three.

- An anchor \(13\pmod{15}\) starts trapped. An anchor \(7\pmod{15}\)
  has at most one step if it finishes with cost one, giving a
  bounded endpoint.
- At an anchor \(11\pmod{15}\), the required even first step is
  either inadmissible modulo 5 or produces residue three. At an
  anchor \(14\pmod{15}\), the same two outcomes hold in reverse
  order. The first step cannot be the final one because its
  cost is even.

A bounded endpoint reduces the family to the
[three-root finiteness theorem](erdos1052-three-root-uniform.md#every-fixed-odd-seed-and-arbitrary-odd-anchors).

## Coupling the low words to the exponent modulo five

Now suppose every anchor is a prime greater than 5. Every prime
vertex recorded by a marker avoids residues zero and minus one
modulo both 3 and 5. Indeed it is greater than those primes, and
residue minus one would force its pure predecessor to be 3 or 5.
Every such vertex is therefore \(1\pmod3\), so all reverse gaps
between markers are odd. Modulo 5, just after the final unit step
in reverse, the possible residues are 1 and 2. A root of residue
one maps to one, and a root of residue three maps to two; a root
of residue two would map to the excluded residue four.

From residue one, each later gap between markers is necessarily
\(1\pmod4\) and preserves residue one. From residue two, the
next gap is \(3\pmod4\) and gives residue one. Thus the low five
bits of a shift can only be \(3,7,15,19,31\). The word 19 requires
root residue three modulo 5; words 7, 15 and 31 require root
residue one. The word 3 allows either class because its next
marker is outside these five bits.

As \((4^m+1)/5\equiv m\pmod5\) for odd \(m\), the product of
the four root residues must equal \(m\pmod5\). In particular
if the low words contain \(z\) copies of 3 and \(t\) copies of 19,
the exponent residue is \(3^j\pmod5\) for some
\(t\le j\le t+z\). Coupling this to the dyadic product condition
gives the following full list up to permutation at precision 5.

| Low shift words | Possible \(m\bmod5\) |
| --- | --- |
| \((3,3,7,19)\) | 2, 3, 4 |
| \((3,7,7,31)\) | 1, 3 |
| \((3,15,15,15)\) | 1, 3 |
| \((3,15,31,31)\) | 1, 3 |
| \((7,7,15,19)\) | 3 |
| \((7,19,19,19)\) | 2 |
| \((15,15,19,31)\) | 3 |
| \((19,31,31,31)\) | 3 |

For example, the only pattern compatible with \(m\equiv4\pmod5\)
is \((3,3,7,19)\), with exactly one of the roots of word 3 in
residue three modulo 5. This is a finite residue filtering rule,
and the compatible cases above still require exclusion.
