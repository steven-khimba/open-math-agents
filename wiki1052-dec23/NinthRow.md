# A ninth odd full power outside the simple Mersenne primes

Let n be unitary perfect with a=ν₂(n)≥9681. List its odd full
powers X_p=p^ν_p(n) in increasing order X₁<X₂<… after removing
only the primes 2^t−1 occurring to exponent one. Then

    Σ_{i>8} 1/X_i > 2^(−9682).

In particular X₉ exists and X₉<(a−7)2^9682. Separately, any rational
infinite product of distinct (1−2^(−t)) with 2^t−1 prime has
reduced denominator greater than 2^4406. This computation extends
[FareyTail](FareyTail.md). It neither proves irrationality nor
bounds a from above.

## Prefix bounds

Let R_j=(1/2)∏_{i≤j}(1+1/X_i), and P_K the product of
1−2^(−t) over the removed primes of index below K. As in FareyTail,
unitary perfection gives R_j<P_K. If the asserted tail bound fails,
then for j≤8 and every existing prefix,

    0 < P_K−R_j ≤ 2^(−a)+2^(1−K)+2^(−9682)
                        + Σ_{j<i≤8} 1/X_i.                         (1)

Missing terms count as zero. Indeed divide R_j by P_K and bound
the deficit of the product by the sum of the individual deficits.
For K≤1922 the first three summands on the right total less than
4·2^(−K). A lower bound g>0 on P_K−R_j−4·2^(−K) thus forces
another row and X_(j+1)≤(8−j)/g.

The [Python computation](check_ninth.py) uses K=64 through j=3.
It takes the least candidate prefix product strictly above each
R_j. No larger product means the branch is impossible. It enumerates
the first three odd full powers by the preceding inequality, starting
at 5 and checking prime powers by trial division. An odd full power
of exponent greater than one cannot equal 2^t−1 by parity for even
exponent and factorisation for odd exponent. Repeated bases across
the enumeration are harmless extra cases.

The improvement comes from treating rows four and five together.
Write X₃=u, and v for the upper bound on X₄ from K=64. For K=128
we need only try candidate products P with

    R₃<P≤R₃+5/(u+1)+4·2^(−128).

For each, X₄≥l=max(u+2, floor(R₃/(P−R₃))+1), since R₄<P.
Discard l>v. Otherwise P−R₄≥P−R₃−R₃/l. Subtracting 4·2^(−128)
gives a strictly positive g in every tested case. Hence the reduced
denominator of R₅ is at most den(R₃) v floor(4/g). Its maximum upper
bound in this calculation is 1,868,262,119,918,707,915,880,376,280,
less than 2^91.

Start with cap N=2^91. At each subsequent step take K=2 bitlength(N)+160
and minimise the strict left gap to every candidate P_K over rationals
of denominator ≤N by the determinant-one procedure in FareyTail.
Subtract 4·2^(−K) to obtain g and multiply N by floor((8−j)/g).
The [exact replay](ninth.log) gives

| j | K | New denominator cap in bits |
|---|---|---|
| 5 | 344 | 289 |
| 6 | 738 | 881 |
| 7 | 1922 | 2768 |

## Final separation

The [GMP checker](check_farey9.c) takes K=9689. As in FareyTail
it uses trial division of each index and the necessary Lucas–Lehmer
condition, giving 20 candidate indices. For every subset write its
product P/D with D a power of two. At cap N=2^4000 the checker
certifies that every smaller rational of denominator ≤N differs
from P/D by more than 2^(−9680).

The fast step estimates several Euclidean quotients using leading
bits. Its correctness does not depend on these estimates. For each
mask the exact final checks are

    1≤l,r≤N<l+r,   x>0, y≥0,   xr+yl=D,
    D | Pl−x,      D | Pr+y,   x 2^9680 > Dl.

Indeed the two fractions with numerators (Pl−x)/D and (Pr+y)/D
and denominators l,r have determinant one. They bracket P/D,
strictly on the left. Any strictly intermediate rational has
denominator at least l+r. The left gap is x/(Dl). This also
covers P/D=1. The four workers enumerate masks by their residue
modulo four. Each finished 262,144 masks with zero failures
([0](farey9-9689-4000-9680-0.log), [1](farey9-9689-4000-9680-1.log),
[2](farey9-9689-4000-9680-2.log), [3](farey9-9689-4000-9680-3.log)).

Apply the gap to R₈. The upper bound from (1) is at most
2^(−9681)+2^(−9688)+2^(−9682)<2^(−9680), impossible.
There are at most a+1 odd rows by the binary valuation identity,
giving the bound on X₉. For the infinite-product assertion use the second run at
precision 9600 with denominator cap 2^4408. Only four masks
failed. [Exact rechecking](check_exceptional9.py) at cap 2^4406
gives strict gaps above 2^(−9600) in all four cases, while the
other masks retain that separation by monotonicity. The nonempty
omitted tail changes the prefix by at most 2^(−9688). At cap
2^4407 all four masks already fail the auxiliary separation
([log](exceptional9.log)).

## Replay

From this directory with Homebrew GMP and Python 3, run

    sh run_farey9.sh 9689 4000 9680
    python3 check_ninth.py
    sh run_farey9.sh 9689 4408 9600
    python3 check_exceptional9.py

Keep assertions enabled. The Python script checks all four output
summaries. The C file is generated from check_farey.c by
make_farey9.py and can also be compiled directly. Exploratory
bounds at (K,N,precision)=(3217,2^1416,2990) and
(9689,2^4408,9600) failed on 2,388 and four masks respectively.
Only the latter run is used, with its exceptions checked separately.
These are counterexamples to auxiliary rational gaps only.
