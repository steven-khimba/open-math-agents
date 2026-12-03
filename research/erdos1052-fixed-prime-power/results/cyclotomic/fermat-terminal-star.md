# Arbitrary-degree stars at Fermat terminals

Consider a pure Fermat packet at \(a=2^t\) for the repeated
part \(3^{11},3^{13}\) or \(3^{19}\). A star means that
every ordinary child of the terminal root is a leaf.
The root and its children may spend 3-charge. There is
no bound on the number of children.

- A charged Fermat root is never a star once \(t\ge22\)
  for \(3^{11},3^{13}\), or \(t\ge26\) for \(3^{19}\).
- For \(t\ge79\), an uncharged Fermat root that is a star
  has even degree, and every child's dyadic shift
  valuation is at least 80. If \(k\) is the smallest of
  those valuations, then
  \[
    k\ge t+2-4J,
  \]
  where \(J=8,9,14\), respectively, is the packet's total
  3-charge. If the star has no charged children, then
  \(k=v_2(r-1)-1\ge t+1\).

## The finite-bit obstruction

Every Fermat terminal \(r\) is 1 modulo \(2^{t+2}\), by the
order of 2 and its quadratic character. Its shift has
valuation 1. Under the star hypothesis, each ordinary
child has the form \(p_i=2^{k_i}3^{j_i}-1\), where \(k_i\ge1\)
and \(j_i\ge0\). For \(j_i=0\), its Mersenne exponent \(k_i\)
must be prime. The child cannot be used in the fixed core.
Distinct children give distinct pairs \((k_i,j_i)\). If the
root charge is \(j_0\), then \(\sum_i j_i\le J-j_0\).
The shift equation gives
\[
  (-1)^{\#\text{children}}3^{j_0}
       \prod_i(1-2^{k_i}3^{j_i})\equiv1\bmod2^{t+1}.
\]

Try both signs, retaining an overestimate because arbitrarily
large children may change the sign. At position \(k\), test
each subset of admissible \((k,j)\) choices in the remaining
charge budget, and keep only products with the correct
residue modulo \(2^{k+1}\). Factors of larger exponent cannot
repair a residue already lost. The finite replay excludes
both signs for every positive root charge at the heights
above. For root charge zero it excludes the negative sign
and finds just the empty selection through exponent 79
for the positive sign. A primality test used here can only
prune on a compositeness witness.

This proof works for arbitrary degree. Children whose
exponents exceed the precision contribute a unit in the
truncated product, and the overestimate already allows
their effect on the sign.
[Exact replay output](fermat-terminal-star.out),
[replay script](check_fermat_terminal_star.py)

## Extending the leaf floor past 80

For an uncharged root, the degree is even, so the tested
product is 1 modulo \(2^{t+1}\). Put
\[
  A=\sum_i 3^{j_i}2^{k_i},
  \qquad
  B=\sum_{i:j_i>0}s_2(3^{j_i}),
\]
where \(s_2\) is binary digit sum. The exact inequalities
\(s_2(3^j)\le2j\) for \(1\le j\le14\) give \(B\le2J\).
The neutral children contribute single bits at distinct odd
exponents. The charged children contribute \(B\) further
powers of two, counting repetitions.

Suppose \(B>0\). If \(2^{k+2B}\) divided \(A\), the nonempty
sum of all input bits below \(k+2B\) would also be divisible
by \(2^{k+2B}\), and would contain an input at position \(k\).
Binary carrying must then execute at least one pair merge
at each of the \(2B\) positions between \(k\) and \(k+2B-1\).
Each merge reduces the number of marks by one, and at least
one output mark survives. This needs at least \(2B+1\) input
marks. There are at most \(B\) neutral marks in that interval
and at most \(B\) charged marks, a contradiction.
Hence \(v_2(A)\le k+2B-1\).
For \(B=0\), the distinct neutral exponents give \(v_2(A)=k\).

All nonlinear terms of the product lie at exponents at least
\(2k\). Since \(k\ge80\) and \(2B\le4J\le56\), these cannot
cancel the lowest bit of the linear term \(A\). Thus
\[
 t+1\le v_2\!\left(\prod_i(1-2^{k_i}3^{j_i})-1\right)
      =v_2(A).
\]
This gives \(k\ge t+2-2B\) when \(B>0\), and the claimed
exact valuation when \(B=0\).

## Bounded nonleaf children

For the three cores the root itself must have a nonleaf
ordinary child past the following cutoffs. The result
applies to every charged root in the pure binary packet.

| Core | Height \(t\) at least | A nonleaf child strictly greater than |
| --- | ---: | ---: |
| \(3^{11}\) | 28 | 1000 |
| \(3^{13}\) | 36 | 1600 |
| \(3^{19}\) | 27 | 2000 |

If every nonleaf child is at most the cutoff, its entire
ordinary subtree also lies below the cutoff. The factorization
of each shift determines its children. The exact local sieve
constructs each possible subtree and rejects any repeat of an
ordinary prime, including repetitions inside a subtree. It
then enumerates the pairwise disjoint collections of nonleaf
children with enough charge left for a charged root. The
root congruence with nonleaf child product \(S\) has target
\((\epsilon 3^{j_0} S)^{-1}\) for the normalized product of
the remaining leaf children. The bit search uses the remaining
charge and omits any leaf already present in a chosen subtree.
The largest position of failure gives the height in the table.
All cutoffs are below \(2\cdot3^8-1\), so the local sieve's
charge-seven cap cannot omit a vertex below these cutoffs.
[Exact replay output](fermat-high-nonleaf-children.out),
[replay script](check_fermat_high_nonleaf_children.py)

## An obstruction for unit arms above high leaves

Suppose \(t\ge26\), all leaves below a charged terminal root
have shift valuation at least \(K=\lceil t/2\rceil+3\), and
each ordinary child is at the top of a chain from a leaf
using only uncharged unary shifts of valuation one. The
chain may have length zero. Then some chain has length
between \(2\) and \(K-2\).

Indeed, a direct leaf is \(-1\) modulo \(2^K\). For any
positive-length arm starting at leaf \(p=3^j2^k-1\), the
first step gives \(2p-1=3^j2^{k+1}-3\). A positive \(j\)
would make this prime a multiple of 3 larger than 3, so
the leaf is neutral. The top of a length-one arm is
\(-3\) modulo \(2^K\). The top of a length-\(h\) arm is
\(1+2^h(p-1)\), which is \(1\) modulo \(2^K\) if
\(h\ge K-1\).

If every arm had length zero, one, or at least \(K-1\),
the root congruence would be
\(\epsilon 3^{j_0+n}\equiv1\pmod{2^K}\) with \(n\) the
number of length-one arms. Modulo 8 requires the positive
sign and an even exponent. Lifting the exponent gives
\(2^{K-2}\mid j_0+n\). Since the root is charged,
\(n\ge2^{K-2}-J\). The \(n\) arms have distinct neutral
leaf exponents, all odd, whose sum is at least \(n^2\).
For \(E=2^t\) and \(t\ge26\),
\[
  2^{K-2}-J\ge2\sqrt E-14>\sqrt{E+1}.
\]
This violates the [binary packet budget](fermat-component-budget.md)
\(B\le E+1\), which bounds the sum of all ordinary shift
valuations.

[Direct Mersenne child growth](fermat-mersenne-child-gaps.md)
gives an additional restriction when the exceptional child product
is small, including when nonleaf children remain bounded as the height grows.
