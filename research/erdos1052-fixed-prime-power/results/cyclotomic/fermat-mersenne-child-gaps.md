# Growth of direct Mersenne children at a charged Fermat root

Fix \(3^e\). Suppose there are pure Fermat packets with \(t\to\infty\)
and a chosen charged root in each packet whose ordinary nonleaf children
are uniformly bounded. Then on a subsequence there are infinitely many
stabilized direct neutral children \(2^{k_i}-1\), with increasing prime
exponents \(k_1<k_2<\cdots\). They obey
\[
  k_{i+1}\le\sum_{j<i}k_j+C \qquad(i\ge1)
\]
for a constant \(C\) fixed along the subsequence. In particular at least
\[
  \frac{\log X}{\log\varphi}-O(1),\qquad \varphi=(1+\sqrt5)/2,
\]
of their exponents are at most \(X\). If the hypothesis holds for \(m\)
distinct marked charged roots in each packet, the resulting \(m\) sets of
Mersenne exponents are pairwise disjoint.

## Recovering the children from an odd integer

The Fermat root \(r\) is \(1\bmod2^{t+2}\), so
\((r+1)/2\equiv1\bmod2^{t+1}\). Pass to a subsequence fixing its
positive charge, the bounded nonleaf children, and each bounded charged
direct leaf. This is possible because there are only finitely many
bounded primes and at most \(e\) charged direct leaves. Each remaining
charged direct leaf can be taken to escape and then has the form
\(2^k3^j-1\) with \(k\to\infty\) and \(j\le e\). It contributes a
factor tending to \(-1\) in the 2-adic integers.

Write \(A\) for the positive product of the fixed child labels just
described times the root's power of 3. Thus \(A\) is odd and a positive
multiple of 3. Pass to a further subsequence fixing the parity of the
other child count and the membership of every fixed neutral Mersenne
prime. Each of the remaining children has the normalized factor
\(1-2^k\), up to a sign. For any fixed dyadic precision the factors
with \(k\) beyond that precision contribute 1. Thus
\[
   A\prod_{i\ge1}(1-2^{k_i})=\epsilon
   \quad\text{in }\mathbb Z_2,\qquad \epsilon\in\{1,-1\}.
\]
A finite list would give equality of ordinary integers, impossible
since the left hand side is divisible by 3. Hence the list is infinite.

Let \(P_i=A\prod_{j\le i}(1-2^{k_j})\), with \(P_0=A\).
The first omitted factor gives the exact valuation
\[
   v_2(P_i-\epsilon)=k_{i+1}.
\]
In fact all later factors are 1 modulo \(2^{k_{i+1}+1}\), and
\(P_i\) is odd. This gives a deterministic replay once \(A\) and
\(\epsilon\) are specified. At each step the valuation must strictly
increase and \(2^{k_{i+1}}-1\) must be an eligible Mersenne prime.

## Removing the most recent exponent from the growth bound

Let \(S_i=\sum_{j\le i}k_j\), and put
\(u_i=(P_i-\epsilon)/2^{k_{i+1}}\). This is an odd nonzero integer.
Modulo the most recent Mersenne prime \(M_i=2^{k_i}-1\),
\[
   u_i\equiv -\epsilon\,2^{-k_{i+1}}\pmod {M_i}.
\]
Since \(k_i\) and \(k_{i+1}\) are distinct primes, the power on the
right, ignoring the sign, is congruent to \(2^b\) for
\(1\le b\le k_i-1\). If \(u_i\) has sign \(\epsilon\), the least
positive representative for \(|u_i|\) is \(M_i-2^b\), at least
\(2^{k_i-1}-1\). If it has sign \(-\epsilon\), the least positive
representative is \(2^b\), which is even. The first possible odd
representative is then at least \(M_i+2^b\). In both cases
\[
  2^{k_i-2}\le |u_i|\le(A+1)2^{S_i-k_{i+1}} .
\]
Thus one can take \(C=\lceil\log_2(A+1)\rceil+2\).
The numbers \(S_i+C\) obey the Fibonacci upper recurrence, giving
\(S_i+C=O_{A}(\varphi^i)\) and the stated count. The same proof applies to
each marked root. Supplier uniqueness prevents any one Mersenne child
from belonging to two marked roots in the limiting lists.

## A finite bound with arbitrary nonleaf children

For a single charged Fermat root at height \(t\), put \(H=t+1\).
Let \(A\) be the root's power of 3 times the product of **all**
ordinary children other than its neutral Mersenne leaves. These
exceptional children may have arbitrary descendant trees. Set
\(C=\lceil\log_2(A+1)\rceil+2\) and list the neutral child
exponents strictly below \(H\) as \(k_1<\cdots<k_s\), with
\(S_i=\sum_{j\le i}k_j\) and \(S_0=0\). Then:

- If \(s=0\), \(H\le\log_2(A+1)\).
- If \(s\ge1\) and \(H\ge 2\log_2(A+1)\), then
  \[
    H\le S_{s-1}+C\le F_{s+1}C ,
  \]
  where \(F_0=0,F_1=1\) are the Fibonacci numbers. In
  particular, the bound on the exponent sum omits the
  largest direct Mersenne child visible at precision \(H\).

The root congruence implies \(P_s=A\prod_{j\le s}(1-2^{k_j})
\equiv\epsilon\pmod{2^H}\) for a sign \(\epsilon\). Every
intermediate valuation \(v_2(P_i-\epsilon)\) is exactly
\(k_{i+1}\) for \(i<s\), so the preceding proof bounds every
successive visible exponent. For \(s=0\), the nonzero
integer \(A-\epsilon\) already gives the stated bound.

For \(s\ge1\), put \(K=v_2(P_s-\epsilon)\ge H\) and
\(u=(P_s-\epsilon)/2^K\). If \(k_s\nmid K\), the previous
residue estimate still gives \(|u|\ge2^{k_s-2}\), because
it only used \(k_s\nmid k_{s+1}\). If \(k_s\mid K\), then
\(u\equiv-\epsilon\bmod (2^{k_s}-1)\). Since \(u\) is odd,
either \(u=-\epsilon\) or \(|u|\ge2^{k_s-2}\). The latter
bound gives \(K\le S_{s-1}+C\).

In the exceptional case \(u=-\epsilon\), take absolute
values to get
\[
  A\prod_{j\le s}(2^{k_j}-1)=2^K-1 .
\]
The right side is divisible by 3, so \(K\) is even. Each
distinct odd prime \(k_j\) divides \(K\) by the order of 2
modulo \(2^{k_j}-1\). Hence \(K\ge2\prod_{j\le s}k_j
\ge2S_s\). Taking sizes in the identity now gives
\(A+1>2^{K/2}\), so \(H<2\log_2(A+1)\), outside the bound's
hypothesis. Finally \(S_1+C\le2C\), and the earlier
recurrence gives \(S_{s-1}+C\le F_{s+1}C\).

The nonzero-residue carry estimate is [checked in Lean](MersenneChildResidue.lean).

## Combining the roots and an exact finite replay

The same finite argument applies to the product over all Fermat roots.
In that case take \(H=2t+2\), using the
[squared congruence for the stripped root product](fermat-root-forks.md).
Use the sum of the root charges in the power of 3 defining \(A\)
and take the union of their exceptional children. Some root is
charged because the Fermat seed is \(2\bmod3\), and supplier
uniqueness makes the neutral children distinct across the roots.

For a finite precision \(H\), the congruence also gives a replay
that does not enumerate possible exceptional children. It lists
the possible Mersenne exponents below \(H\), allowing any candidate
for which the primality screen did not find a compositeness witness.
For each subset, multiply the inverses of \(1-2^k\) modulo \(2^H\).
For both signs, find the least positive multiple of 3 in the
resulting residue class. The minimum over all subsets is a lower
bound for \(A\).

The three profiles give the same lower bounds below. The replay
uses the fixed core exclusions already valid at these heights.

| Precision \(H\) | Lower bound for \(\log_2 A\) |
| ---: | ---: |
| 256 | 240 |
| 512 | 445 |
| 1024 | 521 |
| 2048 | 1279 |
| 4096 | 2203 |

Each row holds for a single charged root when \(t+1\ge H\),
or for the collective exceptional product when \(2t+2\ge H\).
The bound concerns the product of exceptional child labels times
the power of 3. It imposes no upper bound on the number of these
children or their descendant trees.
[Replay script](check_fermat_exceptional_child_product.py),
[output](fermat-exceptional-child-product.out)
