# Charged leaves cannot directly divide certain core seeds

Let \(q\) be an odd repeated prime, let \(e=2^s m\) with
\(m>0\) odd, and let an ordinary prime \(p\) divide \(q^e+1\).
If \(q\) is a \(2^r\)-th power modulo \(p\), then
\[
 2^{s+r+1}\mid p-1 .
\]
Indeed, if \(x^{2^r}=q\bmod p\) then \(x^m\) has exact order
\(2^{s+r+1}\) modulo \(p\): its \(2^{s+r}\)-th power is \(-1\)
and the next square is 1.

Suppose \(q\equiv1\bmod4\) and \(p\) is charged, meaning
\(q\mid p+1\). Quadratic reciprocity gives
\[
 \left(\frac qp\right)=\left(\frac pq\right)
   =\left(\frac{-1}q\right)=1 .
\]
Thus every charged root has \(2^{s+2}\mid p-1\).
If \(p+1=2q^jD\), the congruence requires
\(2^{s+1}\mid q^jD-1\).

## A bound for a charged leaf root

If \(p\) is also a leaf, then \(D=1\) and \(p=2q^j-1\) with
\(j>0\). Set \(h=v_2(q-1)\) and assume \(s\ge h-1\).
Since \(q\equiv1\bmod4\), factoring \(q^j-1\) gives
\(v_2(q^j-1)=h+v_2(j)\). The odd part of \(j\) leaves the
valuation unchanged, and each doubling increases it by one
because \(q^{2^k}\equiv1\bmod4\). Consequently
\[
 d=2^{s+1-h}\mid j,\qquad d\mid e .
\]
With \(E=e/d=2^{h-1}m\), \(J=j/d\), and \(y=q^d\bmod p\),
we have \(y^E=-1\) and \(2y^J=1\). Raising the latter equality
to \(E\) gives \(2^E(-1)^J=1\bmod p\). In particular
\[
 2q^j-1=p\le 2^{2^{h-1}m}+1 .
\]
This excludes charged leaf roots for every fixed \(q,m\) at
all sufficiently large \(s\).

The [Lean file](CoreSeedRootCongruence.lean) checks the general
dyadic order lemma, the quadratic reciprocity step, the shift
congruence, and the signed small-power divisibility. The final
size comparison uses \(E>0\).

## Four residual primes

If \(s\ge s_0\), then \(j\) is a multiple of \(2^{s_0+1-h}\).
For the first few positive multiples the putative prime
\(2q^j-1\) is composite, with the following proper divisors.
Combining these witnesses with the size bound excludes
charged leaf roots throughout the stated odd-cofactor range.

| \(q\) | \(s_0\) | Proper divisors for successive multiples | Lower bound on surviving \(j\) | Largest odd \(m\) excluded by this comparison |
|---:|---:|---|---:|---:|
| 17 | 9 | 7, 1721 | 192 | 97 |
| 41 | 20 | 8623 | 524288 | 702225 |
| 53 | 18 | 16249, 7, 47, 89, 7 | 786432 | 2252309 |
| 257 | 10 | 7, 23 | 24 | 1 |

The [exact replay](check_core_seed_leaf_congruence.py) checks every
proper divisor by modular exponentiation and every range endpoint
by integer comparison. The starting heights come from the
[exponent-side bounds](even-core-heights.md) in the corresponding
residual branches. An uncharged leaf cannot itself be a root for
\(s\ge1\): its shift would be \(p+1=2^b\), whereas the congruence
\(p\equiv1\bmod4\) forces \(b=1\). Hence throughout these ranges
every ordinary core seed root must have an ordinary child.

## A restriction on roots whose children are all neutral leaves

Suppose \(s\ge2\) and a seed root has ordinary children
\(r_i=2^{b_i}-1\), all neutral leaves. Write
\(p+1=2q^j\prod_i r_i\), and assume \(q\equiv1\bmod4\).
Since \(p\equiv1\bmod2^{s+1}\), reducing the odd shift
product modulo 4 forces an even number of children.
In particular a charged core root cannot have a single
neutral leaf as its only ordinary child.

For a nonempty collection of such children let
\(b=\min_i b_i\). The least exponent occurs once, since
the ordinary primes are distinct. With even arity,
\[
 v_2\left(\prod_i(2^{b_i}-1)-1\right)=b .
\]
Indeed the product is \(\prod_i(1-2^{b_i})\) and all terms
other than the unique linear term of exponent \(b\)
are divisible by \(2^{b+1}\). If the root is neutral,
the ordinary seed congruence thus forces \(b\ge s\).
If the root is charged, put \(c=h+v_2(j)\).
The extra dyadic bit forces either
\[
 b,c\ge s+1\qquad\text{or}\qquad b=c<s+1 .
\]
When \(b\) and \(c\) differ, the valuation of
\(q^j\prod_i r_i-1\) is their minimum, proving the claim.
For example, a charged \(17\)-core or \(257\)-core root
with \(s\ge h\) and only neutral leaf children cannot
have 7 as a child, since its exponent is 3 and
\(h=4\) or \(h=8\), respectively.

## The charge residues for that root shape

The same congruence determines the small children and restricts
the charge \(j\) even if the total number of children is unbounded.
For a charged root with only neutral leaves as children,
\[
 q^j\prod_{b_i\le s}(1-2^{b_i})\equiv1\bmod2^{s+1}.
\]
Exponents above \(s\) have no effect. Every exponent below \(h\)
is absent, since the least such exponent would produce a
nonzero bit below the first possible nonzero bit of \(q^j-1\).
Thus the applicable exponents in \([h,s]\) must give actual
Mersenne primes. If the ordinary prime 3 is already assigned
outside the core, omit exponent 2 as well.

Two subsets of these exponents give different products modulo
\(2^{s+1}\). At their smallest differing exponent \(b\), the
products agree at all lower bits, and exactly one has the
factor that flips bit \(b\). Also \(q\) generates the entire
subgroup \(1\bmod2^h\) modulo \(2^{s+1}\), since its order is
\(2^{s+1-h}\) by the same valuation formula. It follows that
there are at most \(2^u\) possible residues of \(j\) modulo
\(2^{s+1-h}\), where \(u\) is the number of applicable Mersenne
exponents in \([h,s]\). For each remaining residue the small
children are determined. Unavailable children or the required
even arity can impose further restrictions. Since \(u\le\pi(s)\),
the fraction of surviving charge residues is at most
\(2^{-s+O(s/\log s)}\) as \(s\) grows with \(q\) fixed.

The [same replay](check_core_seed_leaf_congruence.py) lifts each
charge residue one bit at a time and directly verifies the
resulting modular powers at the starting heights.

| \(q\) | \(s\) | Charge modulus | Admissible residues | Least possible positive charge from this test |
|---:|---:|---:|---:|---:|
| 17 | 9 | 64 | 4 | 8 |
| 41 | 20 | 262144 | 64 | 724 |
| 53 | 18 | 131072 | 32 | 158 |
| 257 | 10 | 8 | 1 | 8 |

Roots with more general descendants and finiteness of the binary exponent remain open.

## A bound for the product of general children

The signed-power argument also applies with arbitrary
ordinary child product \(D\), including subtrees of unbounded
depth. Suppose \(p+1=2q^jD\) at a charged seed root, and
\(D\equiv1\bmod2^a\) for \(h\le a\le s+1\).
The shift congruence forces \(q^j\equiv1\bmod2^a\), so
\(d=2^{a-h}\) divides \(j\) and \(e\). Set
\(X=2D\), \(E=e/d\), and \(J=j/d\). Taking powers in
\(q^{dE}=-1\bmod p\) and \(X q^{dJ}=1\bmod p\) gives
\[
  p\mid X^E-(-1)^J .
\]
This signed divisibility is also [checked in Lean](CoreSeedRootCongruence.lean).
Since \(p=q^jX-1\le X^E+1\) and \(X\ge2\), we have
\(q^j\le X^{E-1}+1\). In particular
\[
 \log_2(2D)\ \ge\ \frac{d^2\log_2 q-d}{e}.
\]
Here \(j\ge d\) and \(X^{E-1}+1\le2X^E\).
Thus if \(a\ge s-C\) for a fixed \(C\), the log-size
of the product of the immediate children is
\(\Omega_{q,C}(2^s/m)\) as \(s\) grows.
This applies to roots with any number of ordinary children.
