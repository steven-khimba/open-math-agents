# Which repeated primes can cause a quadratic loss?

Use the notation of [SplitDepth](SplitDepth.md), but **stop also at
every repeated prime**, even if it has just one supplier. Thus a tree
root is a seed (a prime dividing Y=2^a+1) or an odd prime of exponent
at least two in the unitary perfect number n. Every nonroot is simple.
Only simple nonseed children are followed within each tree. Every
payment from an odd row to a repeated prime is a transfer. In
particular transfers may now include a sole payment of a full power.

Write X_v=v^ν_v(n), t_v=ν₂(X_v+1), β=0.36937, γ=0.34234 and
u=2+η for fixed η>0. Logs are binary. In **every** tree omit one
largest t_v, breaking ties arbitrarily. Let U_v be the product of
the transfers from v. For tree i put

    H_i=log X_i,     W_i=1 + ∑ (log U_v)^β + ∑_{unomitted t_v≥9} t_v^β.

All sums here are in the tree. The inputs are those of
[FreeTree](FreeTree.md) together with the uniform bounded-degree
abc estimate specified in [DyadicSquare](DyadicSquare.md).
The conclusions are written deductions using these inputs.

## Local result

For every repeated root we have H_i^β ≪ W_i except possibly if
**all** the following hold.

1. The root is a square p². Its tree is a single path whose last
   vertex is the omitted row.
2. The sum of t_v along the path is even. For each transfer recipient q the
   sum of the exponents paid to q by this entire path is even.
3. The path has the exact square identity (3) of DyadicSquare in
   the expansion below, with the chosen run length h≥max(256,3H_i/8).

Even then we have a stronger alternative to the general loss in
SplitDepth. If o denotes the omitted row, put

    V_i=1 + ∑_{v≠o} (log U_v)^β + ∑_{unomitted t_v≥9} t_v^β.

Then H_i^β ≪ V_i^u. In particular a path with no other large
step or transfer has bounded height, **regardless of the amount
paid by the omitted row**. A tree with any branch, or a single
transfer recipient paid to odd total exponent, has the linear bound.

### Proof

Use the path from the root to the omission, ending **at** the
omission. Read upwards. The odd part at the omission includes
all its simple children and all transfers. At each higher row
remove the path child from the odd part, leaving d_v. The other
children form whole side trees. The [side-tree proof](FreeTree.md#charging-the-side-trees)
applies unchanged because each simple child is paid its full
power, and all external odd payments are included in U_v. A
removed whole payment to a repeated base is just another factor
of U_v. Hence ∑(log d_v)^β≪W_i including the bottom row.

Write t=t_o and D=d_o. Start with D 2^t−1. Use the
[gap induction](FreeStep.md#1-bounding-the-gaps-between-runs)
above o, setting aside a longest long run of unit steps of length
h, or h=0 if absent. For h=0 take the empty run at the top.
The maps below the run but above o compose to y↦R y−r and
those above the run to y↦U y−v. Here 0≤r<R and 0≤v<U.
With F=RD, G=R+r+1 and C=U−v the full root is

    P = UF 2^(t+h) − UG 2^h + C.                                  (1)

All coefficients have log O(W_i^(1/β)), F 2^t>G and UG>C≥1.
For exponent at least three the two rational abc estimates in
[SplitDepth](SplitDepth.md#local-estimate-at-a-split-root)
already give the linear bound. For a square use DyadicSquare.
Only its exact case remains. In that case UF 2^(t+h) is a square.
This is exactly the product of the multipliers 2^t_v d_v on
the path including the bottom. Every off-path simple child
would occur with exponent one in that product, since its full
supply is unique. Thus there are no such children, even below
the omission. This proves the shape and both parities.
The identity gives |t−h|≪W_i^(1/β), and (1) gives H_i≤t+h+O(W_i^(1/β)).
If h<max(256,3H_i/8) the linear bound follows at once.

Now the gap induction above o alone gives log(RU)≪V_i^(1/β).
It never used the size of the starting value to price the maps
other than the one removed run. In particular log G has the same
bound. The exact case says

    U G² 2^h = 4 F C 2^t.

Taking odd parts, D divides odd(F), which divides odd(U G²).
Therefore log D≪V_i^(1/β) as well. The omitted row contributes the
single product U_o=D, so W_i≪V_i. The run estimate in SplitDepth for
a square now gives H_i^β≪V_i^u. Indeed its input minus one is
F 2^t−G, and the argument uses only the actual run, the size of
F,G and t≤H_i+1. No seed hypothesis enters.

## An estimate along paths

Mark the repeated roots satisfying all three exceptional tests
above, breaking ties in the longest long run arbitrarily.

At every marked tree ignore **all** transfers from its omitted
row. Keep the others. No restriction is needed on cycles that
have already disappeared. Remove any set B of the remaining
transfers that makes the directed graph acyclic. Put

    T=1+∑_{e in B} (log m_e)^β + ∑_{unomitted t_v≥9} t_v^β,

where m_e is the payment on e and the second sum is global.
Let d and k be the maximum numbers of repeated roots and marked
roots, respectively, on a directed path after these removals.
Include isolated vertices. Let b≥1 bound the number of retained
incoming transfers to each root. There is a constant C≥2,
independent of d,k,b and n, such that for large a

    a^(γ/u^k) ≤ C T (C b)^d.                                     (2)

Thus if T and b are bounded, we have (d+1)u^k ≫ log a. Bounded
k then forces logarithmic depth even after **one deletion in
every tree**. With d=O(log log a), the number of marked squares
on some path must be at least

    [log log a − log log log a − O(1)] / log u.

In particular, when every repeated prime has exponent two and
receives its copies from two different trees or one tree and 2,
a mark can have no outgoing transfers at all. Hence k≤1.
The lower bound on d is logarithmic in a if T is bounded, with
no restriction on the sizes of the omitted steps. This case
allows branching, multiple large transfers and cycles cut at
bounded cost.

### Applying the seed estimate

The seed bound of FreeTree applies to the present finer trees,
with every outgoing transfer counted, including any from a marked
omission. Its proof uses the whole-child property at included
children, the product formula with the remaining U_v, and the
classification of trees with U_v=1 everywhere. All three are
unchanged. Equivalently, apply FreeTree to the original coarser
trees with a deletion at each seed's chosen row. Each extra
deletion in a finer descendant tree costs at most (H_i+1)^β
by the tree product. Every transfer from an ignored row of a
marked tree can be covered in aggregate at that row by
(log U_o)^β≤(H_i+1)^β, since its entire tree has root height H_i.
These estimates give, with y_i=H_i^β at repeated vertices,

    a^γ ≪ T + ∑_{retained e} (log m_e)^β + ∑_{repeated i} y_i.    (3)

The last sum also covers any repeated seed. At all rows
subadditivity bounds the moment of a product by the sum of
the moments of its individual factors.

### Propagating just the marked losses

Let u_i=u at marks and 1 elsewhere. For each repeated i let c_i
be its charged step moment and removed outgoing weight in B.
If c_i=0 and there is no retained successor, increase c_i to
one. There are only O(1) such increases by the local bounds
and distinctness of the full powers. We have ∑ c_i≪T and

    y_i ≤ C₀ (c_i + ∑_{retained e:i→j} y_j)^u_i,

because (log m_e)^β≤y_j, and each nonzero cost is at least one.
For repeated i let k_i be the maximum number of marks on a path
starting at i and let x_i=y_i^(1/u^k_i). Then u_i/u^k_i≤1 and
u_i/u^k_i≤1/u^k_j on each retained edge. Subadditivity gives

    x_i ≤ C₀ (c_i + ∑_{retained e:i→j} x_j)

after taking C₀≥1. At level l, the maximum number of repeated
vertices on a path from i, all successors lie at smaller levels.
For S_l the sum of x_i through level l we get S_0=0 and

    S_l ≤ C₀ (O(T)+ b S_{l−1}).

Taking the power 1/u^k of (3) gives a^(γ/u^k) ≪ T+(1+b)S_d.
Iterating S_l≤C₀(O(T)+b S_{l−1}) gives
S_d≪T (2C₀ b)^(d−1) for d≥1, which suffices. For d=0 the
sum is empty. This proves (2).

The proof gives necessary conditions only. It leaves arbitrarily
long paths, marked squares, costly cycles and additional large
binary steps to control.

## Related estimates and checks

The [accounting replay](check_square_paths.py) reconstructs the
trees for the five examples and tests 860 synthetic affine paths
satisfying the exact identity. [Transcript](square_paths.log).
The latter need not have prime intermediate values. See
[AdjacentSquares](AdjacentSquares.md) and [BranchingSquares](BranchingSquares.md)
for stronger propagation, and [SparseSquares](SparseSquares.md)
for an exclusion independent of the analytic inputs.
