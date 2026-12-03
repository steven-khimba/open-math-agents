# The eighth leaf in the remaining zero-charge 383 lane

For the late \(3^{11}\) Fermat prefix \((23,31,47,127,383)\), suppose every optional leaf has charge zero and each charged nonleaf spends one unit. Then the eighth leaf is one of
\[
8191,\qquad 131071,\qquad 524287,\qquad 2147483647.
\]

The exact-seven projection in the [replay](leaf-prefix-383-q0-eighth.out) excludes a projected gain in \((2-2^{-56},2)\). It fixes leaves \(11,19,23,31,47,127,383\) and cuts every later leaf. It allows unused charge and removes the early nonpure requirement. These relaxations are needed because the omitted paths can contain charged nonleaves or the first nonpure vertex. The retained charged-label bound and the cost-one condition still apply. The [patch](leaf-prefix-383-q0-eighth.patch) modifies the residue-screened checker solely for this exact-seven projection.

To use the gap, delete each upward path from an eighth or later leaf. The kept vertices still contain all their children. Removing paths counted with overlaps only increases the upper estimate on lost gain. A path from \(p\) has gain at most \((p+1)/(p-1)\) by comparison with successive \(x\mapsto2x-1\). Since the full retained gain is below 2, the absolute gain loss is at most \(4\sum_p1/(p-1)\). Every deleted leaf has the form \(2^k-1\), where \(k\) is an odd prime. If no eighth leaf exists, the path deletion loses zero gain, already a contradiction. If its exponent is at least 59, the loss is at most
\[
4\sum_{\substack{k\ge59\\ k\text{ odd}}}\frac{1}{2^k-2}
\le 6\cdot2^{-59}.
\]
Adding the inherited deficit below \(2^{-117}\) still gives a projected gain above \(2-2^{-56}\). Thus the eighth exponent is less than 59, and the Lucas–Lehmer test gives the four labels listed above. [Retained gain window](e11-charged-root-floor.md)

From this directory, prepare and replay an isolated checker.

~~~sh
scratch=$(mktemp -d)
cp hard-prefix-383/eight-residue.cpp "$scratch/exact-seven.cpp"
patch "$scratch/exact-seven.cpp" < leaf-prefix-383-q0-eighth.patch
c++ -O3 -std=c++20 "$scratch/exact-seven.cpp" -lgmpxx -lgmp -o "$scratch/exact-seven"
E11_OPTIONAL_LEAF_CHARGE=0 E11_NONLEAF_POSITIVE_KIND=1 E11_CHARGE_SCREEN_PARENTS=1 \
  "$scratch/exact-seven" e11-fermat 56 2200000 0 1 0 23 31 47 127 383
~~~

For the leaf menu, the following exact check only needs standard Python.

~~~python
from math import isqrt

labels = []
for k in range(9, 59, 2):
    if any(k % d == 0 for d in range(2, isqrt(k) + 1)):
        continue
    modulus = (1 << k) - 1
    state = 4
    for _ in range(k - 2):
        state = (state * state - 2) % modulus
    if state == 0:
        labels.append(modulus)
assert labels == [8191, 131071, 524287, 2147483647]
~~~

The [continuation ledger](leaf-prefix-383-q0-eighth-continuations.out)
excludes eighth leaves 524287 and 2147483647 using `eight-residue`
with bit 114, node limit 3,200,000, and the same three environment
variables as the projection.

Eighth leaf 131071 closes after splitting by whether the two
charged nonleaves are comparable. The comparable case closes
directly. The incomparable case closes in all eight shards
of the 36,793-call depth-15 partition. These replays apply the
[charge-deletion bounds](leaf-prefix-383-q0-charge-deletion.md)
to both prospective charged labels and the exact sum of their
reciprocal loss bounds. The [continuation audit](leaf-prefix-383-q0-eighth-audit.py)
checks both ancestry results and their replay settings.

The only eighth leaf still open in this zero-optional-charge
case is 8191. The [full-charge ninth-leaf projection](leaf-prefix-383-q0-ninth8191.md)
reduces it to four ninth labels.
