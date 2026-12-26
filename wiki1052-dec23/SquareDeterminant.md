# The other direction of the Mersenne obstruction

Fix an odd prime r≡1 mod 4. Use binary logs. Let
j(q)=v_r(q²+1). For each fixed ε>0, outside a set of a with
finite reciprocal sum,

    Σ_{odd prime q|2^a+1, q≤a^(2/3−ε) r^j(q)} log q = o(a).       (1)

Thus in the equality scenario of [SquareCascade](SquareCascade.md)
for {2,r}, either a lies in this exceptional set or almost all
binary seed weight has

    (2/3−ε) log a < log q−j(q) log r = o(log q)

after deleting a negligible set. Independently the odd exponent
must be exceptional by [MersenneDeterminant](MersenneDeterminant.md).
This is a dichotomy, not a proof that a must also be exceptional.

## A determinant for a square root of minus one

Put d=ord_q(2)/2 so q divides 2^d+1. In bands
Y≤d<2Y, K≤log q<2K, put D=ceil(100Y/K).
Count primes satisfying log q≤j log r+L, j=j(q).
For K≥Y^(2/3), 0≤L≤K/(100D), Y large, there are

    O_r(D⁴(1+L) log(2Y))                                         (2)

such primes. Necessarily K≤3Y. Fix one of the two r-adic
roots α of −1 to which q reduces modulo r. Then v_r(q−α)=j
since the other root differs by a unit. Set x=q, y=2^(2d).
Split log x, log y into boxes of widths K/(100D), K/100 as
in [MersenneDeterminant](MersenneDeterminant.md). For N=2D+1
points use columns

    x^i y^u (1≤i≤D, u=0,1),     y−1.

Every row supplies q. The D columns x^i y supply 2^(D l₀)
jointly, l₀=min log y. To count the r-part expand each column
in the full N+1 columns (x−α)^i y^u, 0≤i≤D, u=0,1 over
the r-adic integers. In the multilinear expansion every nonzero
term uses distinct columns, so its valuation is at least
(I−D) min j, I=D(D+1). The three factors are coprime
since q≠2,r. For k₀=min log q, a nonzero determinant thus
has log at least

    N k₀+D l₀+(I−D)(k₀−L).

The upper bound is log(N!)+I(k₀+K/(100D))+(D+1)(l₀+K/100).
Subtracting gives at least (D+1)K−4Y−3(D+1)K/100−log(N!)>0.
Thus a nonzero F(x)+yG(x) of degrees ≤D vanishes on the box.

Use the coefficient argument of [ShiftedDeterminant](ShiftedDeterminant.md)
in the variable x−α with coefficients in the r-adic integers.
For clarity, for each nonzero coefficient pair a_i,b_i of the
translated F,G, v_r(a_i+b_i y) differs from its minimum possible
value min(v_r(a_i),v_r(b_i)) by at most O_r(log Y), with at
most one exceptional d by lifting applied to differences of y.
Exceptional d cost O(D²) points by products dividing 2^d+1.
The lower envelope of these minimum valuations plus i j
forces O_r(D log Y) possible j for all other points.

At fixed j we have q=q₀+r^j t with 0≤q₀<r^j the prescribed
root residue and 0≤t≤2^L an integer. Apply the real variation
argument there to −F(q₀+r^j t)/G(q₀+r^j t), giving O(D(1+L))
points. Common zeros cost O(D) per box and a constant ratio
forces one d, as before. There are O(D²) boxes, proving (2).

## Aggregate bound

Take 0<ε<1/3 without loss. On X≤a<2X let B=(2X)^(2/3−ε)
and L=log B. Discard d<X^(1−ε/2) at pointwise cost
O(X^(1−ε/2)τ(a))=o(X) since d|a. In the remaining Y bands,
there are also O_r(B K) possibilities per K: j=O_r(K)
and there are at most two root residues per j with O(B)
possibilities each (j=0 included trivially).

For Σ (log q)/d at fixed Y,K the two bounds are therefore

    O_r(B K²/Y),      O_r(Y³(1+L) log(2Y)/K³).

Split at K₀=Y^(4/5) B^(−1/5), which exceeds Y^(2/3)
for X large since B≤Y^(2/3). The second bound applies above
this split, including its condition on L. Summing geometrically
gives O_r(B^(3/5)Y^(3/5) log² X). A prime contributes to
Σ_{X≤a<2X} (log q)/a at most O((log q)/d). Summing over Y
therefore gives O_r(X^(1−3ε/5) log² X). Exclude a with
retained weight exceeding a X^(−ε/4). Their reciprocal sums
over dyadic X converge, proving (1).

The identical balance improves the distinct-base aggregate
cutoff in ShiftedDeterminant from 1/2−ε to 2/3−ε: the same
trivial count O(B K) follows by choosing k,m, and its varying
cofactor determinant gives the same second bound for k log s
in place of log q.
