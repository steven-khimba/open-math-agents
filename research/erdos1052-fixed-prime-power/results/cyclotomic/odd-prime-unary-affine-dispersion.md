# Unary root residues at odd prime binary exponents

Fix a repeated part \(q^e\) for any odd prime \(q\) and consider
actual witnesses with prime binary exponent \(a>\max(3,q)\).
The binary root product after removing 3 is \((2^a+1)/3\).
Put \(K=\max_r\log_2(r+1)\) over these remaining roots, and write
\(d=\operatorname{ord}_a(2)\).

The root height satisfies
\[
        K\ge (\sqrt{2/3}-o(1))\sqrt{a\log a}.
\]
Suppose also that \(K\le\alpha\sqrt{a\log a}\) for a fixed \(\alpha<1\).
There are then \(\gg_\alpha\sqrt{a/\log a}\) charge-free unary
components whose labels exceed 5. For such a component, write its
upward composition as \(r=2^S(2^k-1)-C\), from its Mersenne leaf of
prime exponent \(k\). Let \(m\) be the number of distinct residues
\(1+(C+1)2^{-S}\pmod a\) among these components. Then
\[
 m\gg_\alpha
 \begin{cases}
     \varphi(d), & d\le\sqrt K,\\
     \min(d,K)/\log K, & d>\sqrt K.
 \end{cases}
\]
In particular \(m\gg_{\alpha,\epsilon}(\log a)^{1-\epsilon}\) for
any fixed \(0<\epsilon<1\). This excludes uniformly bounded affine
residue sets in every such dispersed odd-exponent family.

## Counting leaves

By lifting the exponent, \(v_3(2^a+1)=1\). Every other prime divisor
\(r\) has \(\operatorname{ord}_r(2)=2a\), so \(r\equiv1\pmod a\) and
none is the fixed core prime \(q<a\). If \(q\ne3\), the ordinary
root 3 is merely omitted from the count. The other roots satisfy
\(r\equiv1\) or \(3\pmod8\). For the latter test, quadratic
reciprocity for 2 excludes residue 7 because the order would be
odd, and residue 5 because its 2-adic order valuation would be two.
The ordinary roots are distinct by the witness identity, with
separate descendant components. Their total base-two logarithmic
mass is \(a-\log_2 3+o(1)\).

Let \(N\) count those components and \(F\) count those with any
ordinary fork. Distinct leaf exponents and the bounded charge
budget give \(N+F\le\pi(K)+O_e(1)\). Indeed every component has a
leaf, and a fork uses at least two. Every uncharged leaf is a
Mersenne prime. Discarding components with a charge or a label
at most 5 costs \(O_e(1)\) components.

A remaining fork-free component is a neutral unary chain. Its
Mersenne leaf above 5 is 1 modulo 3. At each step an even gap
would force the next label to be divisible by 3. An odd gap
preserves the residue 1. This reasoning applies for every core
prime because there is no core charge in these components. Its
leaf exponent cannot be \(3\bmod4\). Such a leaf starts at residue
2 modulo 5. The first upward gap, necessarily odd, must be
\(1\bmod4\) to avoid a multiple of 5, and gives residue 3 modulo 5.
Every later gap is then \(3\bmod4\), and the later labels are all
7 modulo 8. The leaf itself is 7 modulo 8, and the first label
above it is 5 or 7 modulo 8. None can be a root of order \(2a\).
Thus \(N-F\le\pi(K;4,1)+O_e(1)\).

In fact every gap in such a unary chain is \(1\bmod4\). The root
must be \(1\bmod8\), since all gaps are odd and a root \(3\bmod8\)
would require an even final gap. The leaf is \(7\bmod8\), so the
chain requires at least two edges. The last two gaps must be 1:
the last to make the root \(1\bmod4\), and the previous to make
its child \(1\bmod4\). Above 5 the only possible modulo-5 states
from an odd Mersenne exponent are 1, 2 and 3. A gap \(1\bmod4\)
maps them to 1, 3 and 0, and a gap \(3\bmod4\) maps them to 2, 0
and 3. In particular two unit gaps require state 1 at their start,
and the only path from the leaf into state 1 stays in state 1.

Combining these inequalities gives
\(a-O(1)\le KN\le K(\pi(K)+\pi(K;4,1)+O_e(1))/2\).
The prime number theorem in the two fixed classes gives the claimed
lower bound for \(K\). The first inequality also gives
\(N-F\ge2(a-O(1))/K-\pi(K)-O_e(1)\), which is at least
\((2/\alpha-2\alpha-o(1))\sqrt{a/\log a}\) under the upper cutoff.

## Counting affine endpoint residues

For each indicated chain, reduction of \(r\equiv1\pmod a\) gives
\(2^k\equiv1+(C+1)2^{-S}\pmod a\). Distinct residues of \(2^k\) are
equivalent to distinct classes of \(k\) modulo \(d\). The leaf prime
exponents are distinct across the chains. Those not coprime to
\(d\) are prime divisors of \(d\), so at most \(O(\log a)\) occur.
For each remaining class and \(d\le\sqrt K\), Brun–Titchmarsh
bounds its prime exponents by \(4K/(\varphi(d)\log K)\). For
\(d>\sqrt K\), use the elementary bound \(1+K/d\) per class.
Together with the lower count of unary chains these give the
displayed lower bounds for \(m\).
[Montgomery and Vaughan, The large sieve, Theorem 2](https://doi.org/10.1112/S0025579300004708)

Since \(a\mid2^d-1\), \(d\ge\log_2(a+1)\). For every
\(\epsilon>0\), the product formula for \(\varphi\) gives
\(\varphi(d)\gg_\epsilon d^{1-\epsilon}\): outside a fixed finite set
of primes, each factor \(1-1/p\) is at least \(p^{-\epsilon}\).
In the other case \(\sqrt K/\log K\) is larger than any fixed power
of \(\log a\). This finishes the stated uniform bound.

The leaf count uses the same modulo-5 transition as the
[Fermat mass argument](fermat-root-mass-leaves.md). Here the root
condition comes from an odd prime exponent, and the varying modulus
\(d\) constrains the number of distinct residues in the compositions.
