# A factorial penalty for missing mass at a cutoff

Use the [integer cut](erdos1052-h2-integer-cuts-2026-12-13.md)
for an even unitary perfect n. All logs are binary. Take any real
2 ≤ Y ≤ 2^a, where a is the binary exponent. Call full powers X_p ≥ Y
high, the rest low. Write L for the total low dyadic cost and I for
the odd product sent by low successors to high odd bases. Define

    A = 2^L I,    R = max(1,A/2),    k = max(0,ceil((Y/(R+1)−1)/8)).

Let G be the product of payments from high odd rows to high odd bases
having at least two suppliers (count the binary row when deciding
whether the recipient has several suppliers). Count full multiplicities.
Then, without any restriction on the number of rows,

    ∏_{i=0}^{k−1} (2i+1) ≤ A G ≤ A W²,                         (1)
    W = n / (2^a (2^a+1) ∏_{q odd in n, q not dividing 2^a+1} q).

Thus if Y/A tends to infinity, log A + log G is at least a constant
times (Y/A) log(Y/A), using the last half of the product. Even an
arbitrary number of single-supplier rows cannot avoid this cost.
In particular for log W ≤ B, uniformly over all such cuts,

    log Y ≤ log A + log(2+log A+B) − log log(4+log A+B) + O(1).

Indeed k log(2+k) = O(1+log A+B) by (1), and inversion gives
k = O((2+log A+B)/log(4+log A+B)). This improves the row-count
error when there are many rows compared to the available payments.
The old row-count estimate remains available when it is stronger.

## Paths inside the high rows

From each high odd row r choose one high odd recipient q with unique
supplier r if possible. Since the entire X_q divides (X_r+1)/2,

    X_r−1 ≥ 2(X_q−1).

The choices have distinct targets and strictly decrease full powers,
giving disjoint paths. At each endpoint r write X_r+1 = 2^t d with
d odd. Every factor of d goes either to a low recipient or to a high
recipient with several suppliers. Hence the product of all endpoint
odd parts divides O G, where O is the product sent from all high
rows to low bases. Cancelling internal payments gives high abundance
2O/A ≤ 2, so O ≤ A.

Let b be the number of distinct endpoint odd parts. They are positive
odd integers, so their product is at least the first b odd integers
multiplied together. Also G divides W²: for a seed recipient the
odd suppliers' combined payment divides W. For a nonseed recipient
with exponent e and several suppliers, e ≥ 2 and W contains e−1
copies, so 2(e−1) ≥ e. This proves the product bounds for b.

## Controlling the tail independently of the path lengths

For a path ending at x, sum 1/(X_r+1) backwards along it. The sum
is at most 2/(x−1) ≤ 4/(x+1) since x ≥ 3. For each fixed d, the
different endpoint successors 2^t d are distinct and at least Y,
so the sum of their reciprocals is at most 2/Y. Add the binary row
separately. The integer cut gives

    1/(R+1) ≤ 1−∏_{high} X_p/(X_p+1)
             ≤ Σ_{high} 1/(X_p+1) ≤ (1+8b)/Y.

Here R is the reduced numerator of the low abundance divided by two,
including R=1 for empty low. Thus b ≥ k, proving (1).

The exact rational checks in experiments/h2_cut_check.py test path
disjointness, payment divisibility, the product bound with actual b
and both tail inequalities at all 28 integral binary cutoffs across
the five examples. The estimates are written arguments. A uniform
upper bound on the available transfers or low costs remains open.
