# Residue-dependent path caps and mandatory \(3^{19}\) leaves

For an upward supplier path in the \(3^e\) forest, a charge
at \(p\) means \(3\mid p+1\), so an uncharged prime is
\(1\bmod3\). Each ordinary child is at least 5. All
vertices on a path starting above 5 exceed 5.

Write \(C_c(p)=1+c/(p-1)\). A path starting at \(p>5\)
has gain at most \(C_c(p)\) with the following coefficients.

| Starting prime | \(c\) |
| --- | ---: |
| Charged | \(3/2\) |
| Uncharged, \(p\equiv1\bmod5\) | \(2\) |
| Uncharged, \(p\equiv2\bmod5\) | \(13/8\) |
| Uncharged, \(p\equiv3\bmod5\) | \(5/4\) |
| Uncharged, \(p\equiv4\bmod5\) | \(29/16\) |

These bounds allow arbitrary branching elsewhere in the
forest and arbitrary charge above the start.

## The exact path comparison

If \(r-1\ge k(p-1)\), \(1\le c\le2\), and
\(d\le k(c-1)\), then
\[
  (1+1/p)C_d(r)\le C_c(p).
\]
Indeed \(d/(r-1)\le(c-1)/(p-1)\); the remaining
inequality after multiplying by \(p(p-1)\) reduces
to \(c\le2\). This comparison is
[checked in Lean](ReciprocalPathCaps.lean).

Every parent increases \(p-1\) by a factor at least 2,
so \(C_2\) is always an available bound. For a charged
starting \(p\), a unary uncharged parent needs an even
dyadic valuation and so is at least \(4p-1\).
A charged parent is at least \(6p-1\); a mixed parent
is at least \(10p-1\). These cases give \(C_{3/2}\).

For a good prime \(p\equiv1\bmod3\), an uncharged pure
parent is \(2^b p-1\) with \(b\) odd. The existing
[modulo 5 transition table](parallel-ray-obstructions.md)
then gives the following remaining-path bounds.

- At residue 3 the uncharged pure transition stays at
  residue 3 and grows by at least 8. A charged parent
  grows by at least 6 and can use \(C_{3/2}\); an
  uncharged mixed parent grows by at least 10 and can
  use \(C_2\). The worst permitted coefficient after the
  first vertex is \(1/4\), giving \(C_{5/4}\).
- At residue 2 the uncharged pure transition goes to
  residue 3 with growth at least 2. Thus the corresponding
  contribution is at most \((5/4)/2=5/8\), giving
  \(C_{13/8}\).
- At residue 4 an uncharged pure transition goes either
  to residue 2 with growth at least 2 or to residue 1
  with growth at least 8, giving \(C_{29/16}\).

The same induction applies with coefficients \(8/7\) and
\(11/7\) at residues 3 and 2 when no later charge is
possible and the other ordinary children in a mixed
parent are at least 7. A neutral mixed transition then
grows by at least 14, with generic contribution at most
\(2/14=1/7\). The latter two coefficients also hold in an
ordinary packet of the R1 branch outside its fixed
\(\{3,5\}\) component, because a charged parent there
has a multiplier of at least \(2q\ge14\).

## A consequence with arbitrarily many leaves

In the pure Fermat \(3^{19}\) branch at \(t\ge50\), the
fixed core is
\(\{5,7,11,13,23,31,131,389,2851,101917\}\), and the
binary packet spends 14 units of 3-charge. Its gain is
\[
 G=\frac{4782969}{4194304(1+2^{-2^t})}.
\]
At least one terminal is charged since the Fermat seed
is 2 modulo 3. Every terminal exceeds \(2^{t+1}\) by
its order for base 2. Thus there are at most 13 units
of charge at primes at most \(H=10^{14}\).

Cover the packet by upward paths from all its leaves,
allowing overlap. The replay enumerates every possible leaf
below \(H\), of the form \(2^b3^j-1\) outside the fixed
core. Its upper bound includes all possible neutral leaves
for free. For charged leaves it maximizes the product of
path caps over subsets of total leaf charge at most 13.
The downward updates in the knapsack spend each candidate
once. Charges after the leaves are ignored in this upper
bound.

For the strengthened depth-two calculation, each mixed
parent has an ordinary sibling at least 17, because the
fixed core already contains \(5,7,11,13\). It is therefore
at least \(34p-1\). If the next parent is smaller, it must be
unary with a multiplier \(2^b3^j<34\). Each of those
candidates is tested for compositeness and against the
fixed core. The generic continuation at \(34p-1\) also
covers all omitted larger unary shifts. Counting a probable
prime can only increase the path cap.

The omitted leaves above \(H\) contribute at most
\((2\cdot14+4)/(H-1)\) to the sum of the path
reciprocals. The charged leaves number at most 14.
The neutral ones have distinct exponents \(b\) and
their paths give a geometric sum of \(2/(2^b-2)\).
The product of all those high path gains is at most
\(1/(1-(2\cdot14+4)/(H-1))\).
Thus the calculation covers arbitrarily many leaves
above the cutoff.

The [exact replay](check_fermat_e19_mandatory_leaves.py)
proves that every such packet contains the leaf 17 and
at least one of the leaves 47 and 53. Omitting 17 gives
gain below \(1.13\), and omitting both 47 and 53 gives
gain below \(1.14\). Both are below \(G\). No bound on the
number of leaves is used. [Fixed core and gain formula](q3-charge-bounds.md)

## The first three leaves

The only eligible leaves through 53 in this core are
17, 47 and 53. Thus the first two are \(17,p_2\) with
\(p_2\in\{47,53\}\). The same replay gives:
\[
  p_2=47\ \Longrightarrow\ p_3<576,\qquad
  p_2=53\ \Longrightarrow\ p_3<483 .
\]
These bounds also allow any number of further leaves.

Delete the union of upward paths from every leaf other than
the first two. The retained forest is downward closed, so its
gain is at most the product of the two depth-six path caps
from the replay. Write \(j_2=1\) for 47 and \(j_2=3\) for
53. Leaf 17 spends two units of charge. The charged Fermat
terminal cannot itself be a leaf, since its shift has exactly
one factor of 2 and a charged leaf with that valuation would
be \(2\cdot3^j-1\le 2\cdot3^{14}-1<2^{t+1}\).
There are therefore at most \(13-2-j_2\) omitted charged
leaves. Each contributes at most \(3/(2(p_3-1))\) to the
logarithm of the removed gain.

For the omitted neutral leaves, all Mersenne exponents
are distinct odd integers. A leaf of exponent \(b\equiv1\bmod4\)
has coefficient 2 in the table and a leaf of exponent
\(b\equiv3\bmod4\) has coefficient \(13/8\). Summing over
all eligible odd integers above the first possible exponent,
and using the larger of the two alternating geometric sums,
gives at most \(77/[30(p_3-1)]\).
As \(G-G_{\rm retained}\le G\log(G/G_{\rm retained})\), the
sum of the retained cap and the omitted-gain bound is
less than the original gain at the claimed thresholds.

Applying the same deletion bound to the first three leaves
gives the following limits for the fourth leaf. The first
leaf is always 17. These are necessary for arbitrary total
leaf count, and the same exact replay verifies each row.

| Second leaf | Third leaf | Fourth leaf strictly below |
| ---: | ---: | ---: |
| 47 | 53 | 2605 |
| 47 | 71 | 1144 |
| 47 | 107 | 661 |
| 47 | 127 | 817 |
| 47 | 191 | 639 |
| 47 | 383 | 601 |
| 47 | 431 | 474 |
| 53 | 71 | 932 |
| 53 | 107 | 518 |
| 53 | 127 | 687 |
| 53 | 191 | 527 |
| 53 | 383 | 495 |

If the second leaf were 53 and the third 431, the same
bound would force the fourth below 370, which violates
the ordering. There are no other possible second and
third leaf pairs.
