# Density bound for neutral odd-support packets

Let \(A=2^t k\), with \(k\) odd and \(t\ge2\), be the parameter of a neutral odd-support cyclotomic packet. Write \(Y=2^A\). The [linear mass argument](neutral-packet-residue-bounds.md) associates a sum \(S\) of dyadic marks to the packet's one-leaf paths, with \(1-2/Y<S<1\). The first Mersenne root is \(2Y-1\). Each mark on one linear path has an odd gap from the preceding mark.

## A second Mersenne root has bounded offset at fixed \(t\)

Put \(I=2^{t+1}-1\) and suppose \(A\ge I+3\). If the first path takes every position through \(I\), its prime there is \(1+2^I(Y-1)\). Since \(k\) is odd, \(Y\equiv-1\pmod{2^{2^t}+1}\), and \(2^{I+1}\equiv1\pmod{2^{2^t}+1}\). Thus the prime at position \(I\) would be a proper multiple of \(2^{2^t}+1\).

The first path therefore misses a position \(i\le I\), and the odd-gap rule also prevents a mark at \(i+1\). Its total mass is at most

\[
 \sum_{j=1}^{i-1}2^{-j}+\sum_{j\ge i+2}2^{-j}
 =1-3\cdot2^{-i-1}\le1-3\cdot2^{-I-1}.
\]

If no other Mersenne root starts at an odd offset \(d\) with \(3\le d\le I\), the mass of all additional starts is at most \(\sum_{d\ge I+2,\,d\text{ odd}}2^{1-d}=(4/3)2^{-I-1}\). This makes \(1-S\ge(5/3)2^{-I-1}>2/Y\), a contradiction. Hence both \(2^{A+1}-1\) and \(2^{A+d}-1\) are prime for some \(3\le d\le2^{t+1}-1\). In particular \(A+1\) and \(A+d\) are both prime. The assumption \(A\ge I+3\) fails only at \(A=2^t\) for \(t\ge2\).

## Uniform upper bound

The number of possible neutral parameters \(A\le X\) with \(4\mid A\) is

\[
 O\!\left(\frac{X\log\log X}{(\log X)^2}\right).
\]

For fixed \(t\) the stronger bound \(O_t(X/(\log X)^2)\) holds. The proof uses the standard upper-bound Selberg sieve, applied uniformly to the two affine forms \(2^t k+1\) and \(2^t k+d\). [Kevin Ford, Sieve Methods, Theorem 4.1](https://ford126.web.illinois.edu/sieve2023.pdf)

Here are the uniform estimates. For \(k\le K\), the two forms give zero forbidden residue classes modulo 2. At an odd prime \(p\) they give one forbidden class if \(p\mid d-1\), and two otherwise. Let \(\nu(p)\) denote this count and extend it multiplicatively to squarefree moduli. The remainder in the corresponding count modulo a squarefree \(n\) has magnitude at most \(\nu(n)\le2^{\omega(n)}\), by counting each residue class in an interval. Apply the sieve with level \(D=\lfloor K^{1/6}\rfloor\) and prime cutoff \(z=\sqrt D\). The error bound is at most \(\sum_{n\le D}6^{\omega(n)}\le D^{1+\log_2 6}=O(K^{0.6})\). Values with \(k\le z\) may be omitted and then added to the upper bound because all prime values for \(k>z\) exceed the prime cutoff.

For the sieve denominator \(J\), set \(f(n)=\mu^2(n)2^{\omega(n)}\) and \(B=2(d-1)\). Then

\[
 J\ge\sum_{\substack{n\le z\\(n,B)=1}}\frac{f(n)}n
 \ge\frac{\sum_{n\le z}f(n)/n}{\prod_{p\mid B}(1+2/p)}.
\]

The second inequality follows by splitting a squarefree integer into the part supported on \(B\) and its coprime part, and then extending each coprime range to \(z\). The numerator is \(\gg(\log z)^2\). In fact each integer has a unique representation \(n=ab^2\) with \(a\) squarefree, and \(\tau(ab^2)\le f(a)\tau(b^2)\). The series \(\sum_{b\ge1}\tau(b^2)/b^2\) converges since \(\tau(b^2)\le d_3(b)\). Consequently

\[
 \sum_{n\le z}\frac{\tau(n)}n
 \le \left(\sum_{b\ge1}\frac{\tau(b^2)}{b^2}\right)
       \sum_{a\le z}\frac{f(a)}a,
 \qquad
 \sum_{n\le z}\frac{\tau(n)}n\ge
 \left(\sum_{a\le\sqrt z}\frac1a\right)^2.
\]

Writing \(H(n)=\prod_{p\mid n}(1+2/p)\), it follows that the prime-pair count is \(O(H(d-1)K/(\log K)^2)\) with an absolute constant. The factor \(H\) has bounded average because

\[
 \sum_{n\le N} H(n)
 \le N\sum_{a\ge1}\frac{f(a)}{a^2}=O(N).
\]

For \(t\le \lfloor2\log_2\log X\rfloor\), substitute \(K=\lfloor X/2^t\rfloor\) and sum over \(3\le d\le2^{t+1}-1\). This gives \(O(X/(\log X)^2)\) per \(t\); the logarithms \(\log K\) are comparable to \(\log X\) in this range. There are \(O(\log\log X)\) such values of \(t\). Larger \(t\) require divisibility by a power of 2 greater than \((\log X)^2\), and contribute \(O(X/(\log X)^2)\) by counting those integers. The exceptional pure powers of 2 contribute \(O(\log X)\).

The estimate allows sparse infinite sets. In particular it does not assert finiteness of the bounded-gap Mersenne prime pairs that the fixed-\(t\) result requires.

## What a fixed finite modular sieve can miss

Take any finite suite of odd moduli and any finite suite of position cutoffs. Let \(L\) be the least common multiple of the multiplicative orders of 2 modulo those moduli. Fix an odd integer \(k\) divisible by the odd part of \(L\), and put \(A=2^t k\) with \(t\) arbitrarily large. Then \(Y\equiv1\) modulo every chosen modulus. The abstract single-path prefix \(p_i=1+2^i(Y-1)\) passes all these modular cuts because each candidate is congruent to 1. At cutoff \(N\) its mass is \(1-2^{-N}\), and the generic unseen mass bound is \(2^{-N}\). For sufficiently large \(A\) the resulting interval contains every permitted neutral mass between \(1-2/Y\) and 1. This is compatible with a fixed factorization budget, since one can choose \(m=k\operatorname{rad}(k)\) and \(d=m\). It gives an obstruction to a single finite residue suite across all core exponents. It does not construct an actual prime path.
