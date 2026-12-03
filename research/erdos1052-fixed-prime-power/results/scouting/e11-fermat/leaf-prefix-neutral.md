# Closed charge-five leaf prefixes in the \(3^{11}\) Fermat branch

The [leaf prefix menu](leaf-prefix-menu.md) leaves 43 first-six tuples
outside the third/fourth pair \((23,31)\) whose four extra leaves spend
all five remaining charge units. Every one of these tuples is excluded.
The exact replays use 266,336 nodes in total and at most 149,990 for
one tuple.

The continuation starts with 5, 11 and 19 as in the forced Fermat
replay. Write \(R=6561/4096\) and normalize the retained forest gain
by \(2/R\). Removing the unique charged terminal \(r>2^{95}\) and
accounting for the seed correction leaves normalized gain in
\((2-2^{-90},2)\). The replay keeps the inherited small-leaf cutoffs,
the charged-label cutoff, and the requirement for a nonpure
ordinary nonleaf at most \(2^{64}\).

For further replay, the actual gain lies in the sharper interval
\((2-2^{-95},2)\). A prime divisor \(r\) of \(2^{2^t}+1\) has
\(\operatorname{ord}_r(2)=2^{t+1}\) and hence \(r\equiv1\pmod8\)
for \(t\ge94\). Thus 2 is a quadratic residue modulo \(r\), and the
order divides \((r-1)/2\). In particular \(r\ge2^{96}+1\). Writing
\(a=2^t\), the normalized gain after deleting this terminal is
\(\rho=2/((1+2^{-a})(1+1/r))\). Therefore
\(2-\rho<2^{1-a}+2/(2^{96}+1)<2^{-95}\), since the difference between
\(2^{-95}\) and \(2/(2^{96}+1)\) exceeds \(2^{-192}\).

For each fixed tuple, the first four extra leaves must be inserted
at their prescribed labels. Reserve the charges of those still
pending before selecting any nonleaf. For an upper gain bound,
multiply the path caps of the pending prescribed leaves by the
ordinary open-path cap and the tail for additional leaves. That
tail starts after the largest prescribed label and uses only the
unreserved charge. These caps allow overlap of paths, which can
only increase the upper bound. In the 43 tuples the reserved
charges and the already inserted leaf charges total five, so
all unprescribed vertices are neutral.

## Reproduction

The [standalone checker](leaf-prefix-neutral-check.cpp)
preserves the exact source used in the replay. The
[patch](leaf-prefix-neutral.patch) records the change from the
forced Fermat checker at SHA-256
`880050233253458764ea9c58fbeaf1e6914216d765aa67a4f09e1882ccb9b4a8`.
From this directory run

```sh
c++ -O3 -std=c++17 leaf-prefix-neutral-check.cpp -lgmpxx -lgmp -o prescribed
python3 leaf-prefix-neutral-replay.py ./prescribed
```

The [exact output](leaf-prefix-neutral-replay.out) has SHA-256
`2d598bb82dc16427bee2800a48b0f1d06df80eafb45027b30e3145bd8808c47e`.

## Audit across all charge patterns

The same prescribed-prefix checker excludes 449 of the 503 tuples in
the complete leaf menu, including the 43 tuples above. The successful
replays use 7,808,502 nodes. The other 54 tuples reach their assigned
node caps. Each tuple allows additional leaves after its sixth leaf.

The [audit ledger](leaf-prefix-audit.out) records the complete partition,
the replay cap and terminal node count of every excluded tuple, and the
54 remaining tuples. Its SHA-256 is
`aac88ed167f067cd56c75691e8fffbf480d7a4daae92c2cae00e6f7707739b18`.
Run the [audit script](leaf-prefix-audit.py) from this directory.

```sh
python3 leaf-prefix-audit.py leaf-prefix-audit.out
python3 leaf-prefix-audit.py leaf-prefix-audit.out --checker ./prescribed
```

The first command verifies the byte identities, coverage, and totals.
The second also reruns the recorded exclusions.
