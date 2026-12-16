# Minimal degree 22 is excluded on the \(D=23\) Pell conic

Assume the homogeneous binary radical hypothesis in [covers.md](covers.md). This calculation concerns fixed algebraic components of intervening powerful integers. The [unit-root theorem](outside.md) applies at \(n=22\). Since it is stated for \(2n<46\), degree 22 is the largest even degree it covers. Hence the reduction is an exhaustive reciprocity and coefficient-gap search over \(\mathbf F_{23}\) for each even odd-part degree \(4\le d\le28\), since \(3d\le4n\).

The complete residual counts are

\[
\begin{array}{c|rrrrrrrrrrrrr}
d&4&6&8&10&12&14&16&18&20&22&24&26&28\\ \hline
\#&0&0&7&0&0&0&0&0&0&2&0&0&0.
\end{array}
\]

The exact data are in the `dec16-degree22-d*.log` slices, for example [`d=8`](dec16-degree22-d8.log) and [`d=22`](dec16-degree22-d22.log). The sharded runs were assembled by `dec16-degree22-combine.py`. [`dec16-degree22-check.py`](dec16-degree22-check.py) independently verifies degrees, coprimality, both coefficient gaps, support periods and all lift ranks.

## Eliminating the nine residual pairs

- Seven \((d=8)\) pairs have full lift rank (40/40) and residual support periods \(2,4\) or \(8\).
- Two \((d=22)\) pairs have full lift rank (33/33) and residual support period \(11\).

In every case \(\gcd(22,\text{period})>1\). Root-of-unity substitution and lifting uniqueness force the exact support to have a nontrivial common divisor, contradicting minimal parametrisation. Thus all nine pairs are imprimitive.

The quartic odd part \(d=4\) has no residual candidate at all. This is consistent with the [degree-20 and 22 quartic sweep](dec16-even-quartic-sweep.md), where no degree-22 candidate was found, so no ramified lift check is needed.

Thus no fixed algebraic intruder branch on this Pell conic has minimal degree 22 under the stated hypothesis. The unbounded degree question and arbitrary intervening powerful integers outside all fixed algebraic components remain open. This is not a uniform statement about witnesses which vary outside every fixed algebraic relation, and it does not prove consecutiveness or solve Erdős 938.

## Replay

From this directory:

~~~sh
clang++ -O3 -std=c++17 -Wall -Wextra dec16-residual.cpp -o /tmp/e938-degree22
for d in 4 6 8 10 12 14; do /tmp/e938-degree22 22 "$d" > "dec16-degree22-d$d.log"; done
for d in 16 18 20 22 24 26 28; do
  for i in 0 1 2 3 4 5 6; do /tmp/e938-degree22 22 "$d" "$i" 7 > "dec16-degree22-d$d-shard$i.log" & done
  wait
  python3 -B dec16-degree22-combine.py "$d"
done
python3 -B dec16-degree22-check.py
~~~

The single-run logs for \(d\le14\) are the same complete enumeration without sharding. The checker reads only the combined logs.
