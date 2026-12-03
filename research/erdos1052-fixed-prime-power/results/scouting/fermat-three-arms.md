# A finite three-arm cut below a charged Fermat root

Let \(r\) be a Fermat root of positive charge \(J\), with three
large ordinary children \(p_1,p_2,p_3\) and remaining child product
\(D\). Put \(M=3^J D\). Its exact shift and order give
\[
  r+1=2M p_1p_2p_3,\qquad
  M(-p_1)(-p_2)(-p_3)\equiv1\pmod{2^{t+1}} .
\]
The following exclusions all use \(D=1\). If the indicated
precision is \(n\), assume \(t+1\ge n\) and each starting child
exceeds \(59\cdot 2^{n-1}\). The three arms cannot all be
pure and uncharged through \(n\) visible bits under the small-prime
conditions below.

| Root charge \(J\) | Bits \(n\) | Conditions on small shift factors |
| ---: | ---: | --- |
| 1 | 215 | Forbidden factors from the \(3^{11}\) core |
| 2 | 210 | All ordinary factors at most 59 absent from the visited shifts |
| 3 | 199 | Same condition |
| 4 | 191 | Same condition |

A pure step has a single ordinary child and shift
\(p+1=2^g p'\), or is an uncharged leaf \(p+1=2^g\).
In the leaf case the formal child 1 supplies the remaining bits.
For a real pure uncharged step within the visible window, both
ordinary endpoints are \(1\bmod3\), hence \(g\) is odd. The size
condition ensures that all real vertices read at these bits exceed
59, since each downward step can reduce size by at most \(2^g\).

For the \(3^{11}\) case, the ordinary primes 7 and 17 are already
in the fixed core, and 5 already has supplier 19. Ordinary 13 and 41
would supply 7 again, and 29 and 59 would supply 5 again. Thus in
this case a visited prime cannot supply any of
\(5,7,13,17,29,41,59\). For the other rows the stronger stated
condition permits any of the cores \(3^{11},3^{13},3^{19}\) with
applicable charge. It holds, for example, if every visited real
vertex is an uncharged leaf or has one ordinary child greater than
59 and no other ordinary children, even if the next shift is unseen.

## Why the exact finite search covers the arms

The signed word \(-p_i\) starts with bit 1. Its marked 1 positions
record the cumulative dyadic shifts of the pure descent. At a new
mark in position \(s\), let \(L\) be the lower bits before the mark.
The prime at that position equals \((p_i+L)/2^s\). Modulo any
screening prime \(\lambda\), this excludes \(p_i\equiv-L\).
If that shift cannot contain \(\lambda\), exclude
\(p_i\equiv-L-2^s\) as well. The same rule allows the formal child 1.

The exact replay keeps all three partial signed words with their
possible starting residues independently at each screening prime.
When extending a product of three odd words by one bit, choosing
two bits forces the third. The sum of the three bits is the parity
required by the exact target \(M^{-1}\). This arithmetic step is
also checked in [Lean](ThreeArmsArithmetic.lean). It is safe to sort the
three words because all constraints are symmetric in the arms.
The additional root screen rejects a prime modulus only when
the allowed residue masks make \(2M p_1p_2p_3-1\) divisible
by that prime. It makes no assumption that a surviving set of
residues can be realized.

Run the exact [replay](replay-fermat-three-arms.py) with GMP
installed. On Homebrew, set
\( \texttt{GMP\_PREFIX}\) to the GMP installation root. The remaining
Fermat cases include a fork below the root, a mixed early
descendant, and at least four high arms.

## Small side products in the \(3^{11}\) core

Keep the weaker small-prime condition from the charge-one row, and
allow additional good ordinary children whose product \(D\) is at
most 100. Their disjoint closures must avoid the fixed core and the
already assigned supplier of 5. The candidate products are exactly
\(1,19,31,37,43,61,73\) under these closure tests. The candidate
79 drops because it would supply 5 again independently of 19.

The three-arm replay exhausts the six additional values as follows.

| \(D\) | 19 | 31 | 37 | 43 | 61 | 73 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bits | 244 | 181 | 204 | 240 | 207 | 183 |

These checks use the same coefficient \(2M=6D\) in the root screen.
A side prime is also unavailable as a shift factor along a disjoint
arm. The replay verifies the side-product list before testing the
marked words.

In particular, at \(t\ge243\), consider all children of the charged
root above \(71\cdot2^{243}\). If the product of the other children
is at most 100 and they all are good, then either there are at
least four high children or one of the high arms fails to be pure
and uncharged through 244 visible bits. Zero high children would
make \(r+1=6D\) too small. The one-arm case is covered by the
[75-bit residue walk](fermat-e11-high-spine.md); the two-arm case
uses the [138-bit replay](fermat-e11-two-arms.md). The root may
still have a larger low-side product, a mixed early descendant,
or more high arms.
