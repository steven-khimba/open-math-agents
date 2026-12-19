# Odd minimal degrees

Assume the homogeneous binary radical hypothesis in [covers.md](covers.md), and consider a fixed algebraic intruder component on the actual \(D=23\) Pell conic in the minimal parametrisation of [small-covers.md](small-covers.md), with degree \(n\). The [unit-root theorem](outside.md) covers \(n\le22\).

For an even \(n\), the four-centre exclusion in [the degree-14 note](dec16-degree14.md#eliminating-the-seven-residual-pairs) derives \(n\mid m_0\) from exact reciprocity and then contradicts \(m_0\) odd. For odd \(n\) the same derivation gives only \(n\mid m_0\), which is compatible with \(m_0=23(2k+1)\) odd.

## Residual sweeps

The complete residual counts over \(\mathbf F_{23}\) are

\[
\begin{array}{c|rrrrrrrrrrrrr}
n\backslash d&4&6&8&10&12&14&16&18&20&22&24&26&28\\ \hline
13&2&0&0&0&0&0&0&0&0&0&0&0&0\\
15&7&4&0&4&4&0&0&0&1&0&0&0&0\\
17&0&0&0&0&0&0&0&0&0&0&0&0&0\\
19&3&0&0&0&0&0&0&0&0&0&0&0&0\\
21&2&0&0&0&1&4&0&0&0&0&0&0&1
\end{array}
\]

Every retained pair has full lift rank and a consistent augmented rank. Every pair with \(d\ge6\) has a support period sharing a factor with \(n\), so it is imprimitive. The \(d=4\) pairs are regular, have primitive support, and are reciprocal: their counts are 2 at \(n=13\), 7 at \(n=15\), 3 at \(n=19\) and 2 at \(n=21\).

For the primes \(13\) and \(19\), these reciprocal \(d=4\) pairs are the four-centre case excluded by [reflection in every prime degree](prime-reflection.md) under the same hypothesis. At \(n=17\) no residual pair occurs at all.

The composite degrees \(15\) and \(21\) are not covered by the current tests. The prime-degree reflection proof works in characteristic \(p\) and uses \(h=(p-1)/2\); it does not extend to composite \(n\) as written. Its final projection test allows exactly the known degrees \(7\) and \(15\), so a \(d=4\) configuration at \(n=15\) need not be spurious, whereas no known construction has degree \(21\).

This records an open boundary of the method. No exact factor has been constructed for any of the \(d=4\) pairs, and no branch is claimed.

## Reproduction

From this directory:

```sh
clang++ -O3 -std=c++17 -Wall -Wextra dec16-residual.cpp -o e938-residual
for n in 13 15 17 19 21; do ./e938-residual "$n" > "dec16-degree$n.log"; done
```

The logs contain the residual counts and every surviving pair.
