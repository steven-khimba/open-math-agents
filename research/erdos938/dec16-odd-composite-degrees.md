# Odd composite minimal degrees are not covered by the even-degree exclusion

Assume the homogeneous binary radical hypothesis in [covers.md](covers.md), and consider a fixed algebraic intruder component on the actual \(D=23\) Pell conic in the minimal parametrisation of [small-covers.md](small-covers.md), with degree \(n\). The [unit-root theorem](outside.md) covers \(n\le22\).

For an even \(n\), the four-centre exclusion in [the degree-14 note](dec16-degree14.md#eliminating-the-seven-residual-pairs) derives \(n\mid m_0\) from exact reciprocity and then contradicts \(m_0\) odd. For odd \(n\) the same derivation gives only \(n\mid m_0\), which is compatible with \(m_0=23(2k+1)\) odd, since \(23\nmid n\) in these cases.

## Degrees 13, 15 and 21

The complete residual counts over \(\mathbf F_{23}\) are

\[
\begin{array}{c|rrrrrrrrrrrrr}
n\backslash d&4&6&8&10&12&14&16&18&20&22&24&26&28\\ \hline
13&2&0&0&0&0&0&0&0&0&0&0&0&0\\
15&7&4&0&4&4&0&0&0&1&0&0&0&0\\
21&2&0&0&0&1&4&0&0&0&0&0&0&1
\end{array}
\]

- At \(n=13\) both \(d=4\) pairs have full lift rank \(24/24\), support period \(1\), and reciprocal factors.
- At \(n=15\) every pair with \(d\ge6\) has support period divisible by \(3\) or \(5\), so it is imprimitive. The seven \(d=4\) pairs have full lift rank \(28/28\), support periods \(1,2,4\), and reciprocal factors.
- At \(n=21\) the pairs at \(d=12,14,28\) have support periods \(12,7,28\), all sharing \(3\) or \(7\) with \(21\). The two \(d=4\) pairs have full lift rank \(40/40\), support period \(2\), and reciprocal factors.

The \(d=4\) pairs are regular, so the ramified check of `dec16-quartic-ramified.py` has no singular case to resolve. None is excluded by the current tests. This note records an open boundary of the method, not an intruder branch: no exact factor has been constructed for any of these pairs.

## Reproduction

From this directory:

```sh
clang++ -O3 -std=c++17 -Wall -Wextra dec16-residual.cpp -o e938-residual
./e938-residual 13 > dec16-degree13.log
./e938-residual 15 > dec16-degree15.log
./e938-residual 21 > dec16-degree21.log
```

The logs contain the residual counts and every surviving pair.
