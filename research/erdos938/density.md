# The large-core obstruction for the 23 family

Use odd Chebyshev polynomials P_j(t)=√2 T_j(t/√2). They satisfy
P_i(P_j(t))=P_{ij}(t), P_1(t)=t, P_3(t)=2t³−3t, and
P_{j+2}(t)=2(t²−1)P_j(t)−P_{j−2}(t).
In particular P_j(5) is an increasing sequence of odd integers for positive odd j.
Also P_j(5)²−2=23s² for some integer s. Indeed the pair (P_j(5),s)
starts at (5,1) and advances by multiplication of P_j(5)+s√23 by
24+5√23, preserving norm 2 and giving the same trace recurrence.

Consider x_k=P_{23(2k+1)}(5), k≥0. The coefficient s in this recurrence
at odd index j is divisible by 23 for 23|j, by expanding
(5+√23)^j/2^((j−1)/2) modulo 23 in the coefficient of √23.
Thus the progression (x_k−2)², (x_k−1)², x_k²−2 has powerful terms.

## Two exact exclusions

If m=7 or 15 divides 2k+1 then t=P_{23(2k+1)/m}(5) is an odd integer ≥5 and x_k=P_m(t).
In both cases a powerful number Q lies strictly between (x_k−1)² and x_k²−2.

For m=7 take Q=(8t⁴−16t²+1)²(t²−1)³ as in the
[November forum correction](https://www.erdosproblems.com/forum/thread/938).
For m=15 put

    A=1024t¹²−6144t¹⁰+13440t⁸−12800t⁶+4920t⁴−624t²+9
    Q=A²((t²−1)/4)³.

The denominator is harmless since t is odd. The two strict differences
after multiplying by 64 have positive coefficients in t−3. See
[PellFifteen.lean](PellFifteen.lean) for the integer proof and
[tail.py](tail.py) for exact reproduction of the quotient calculation.
The formula for A comes from the polynomial part of 8P_15(t)/(t²−1)^(3/2).
These indices satisfy k ≡ 3 mod 7 or k ≡ 7 mod 15, with union of density
1/7+1/15−1/105=1/5.

## Why these intruders escape every fixed cutoff

Let b be the unique squarefree part of t²−1, so t²−1=bz².
In either case Q has canonical squarefree cube factor b because the other
multiplier is a square and dividing by 4 changes no exponent parity.
For fixed b, the integer point

    X=t², Y=23b·t z s

satisfies Y²=23b X(X−1)(X−2). This cubic has three distinct roots,
so [Siegel's theorem](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=298)
gives only finitely many integral points. Since t increases within each
subsequence, for any fixed B all but finitely many of the excluded indices
admit an unwanted core b>B. This argument uses no abc hypothesis.

Consequently the lower natural density of indices with at least one intruder
of core greater than B is at least 1/5 for every B. The proposed estimate
that this tail vanishes on the whole orbit is false. In fact if the phases
for cores 2 and 3 were jointly uniformly distributed, the proportion avoiding
those two cores would be (1−2/2^(3/2))(1−2/3^(3/2)) < 1/5. Under that
hypothesis the proposed comparison of total tail density to finite survival
density would already fail for B≥3.

The correct sufficient comparison is to count large-core hits *only among*
the finite survivors, after excluding both systematic residue classes. To
establish infinitude it would suffice to find an unbounded sequence of cutoffs
in index space along which the count of such hits is smaller than the count of
finite survivors by a quantity tending to infinity. No such inequality is
proved here. Neither this obstruction nor the surviving 84 classes settle #938.

## Testing every rational shift of the quadratic construction

Does replacing t²−1 by D(t)=(t−h)²−z for rational h,z give a universal
intruder on the 23 family? Consider a fixed polynomial A(t) with rational
coefficients and require that Q=A(t)²D(t)³ lie strictly between
(P_23(t)−2)² and P_23(t)²−2 for infinitely many positive integer t=P_{2k+1}(5).
The following computational argument excludes this specific approach.

Take the sign of A positive at infinity. Then |P_23(t)−A(t)D(t)^(3/2)|<2
along that subsequence. Put u=t−h. Consequently A(u+h) must be the polynomial
part of P_23(u+h)/(u²−z)^(3/2) and the coefficients at u^(-1), u^(-2) must
both vanish. Indeed the error after division is O(u^(-3)) along an unbounded
sequence and the leading nonzero term of a Laurent expansion cannot violate
that bound.

In [quadratic.py](quadratic.py), the coefficients follow by expanding
(1−z/u²)^(-3/2) with coefficient (2r+1) binom(2r,r)/4^r. The first
equation has factor h. For h≠0, remove it and put w=h². The resultant
eliminating z has degree 110 in w, leading coefficient nonzero modulo 71,
and no root among the squares modulo 71. A rational root has denominator
prime to 71 by the rational root theorem, hence this precludes rational h≠0.
For h=0 the only rational root in z is 1 (exact rational root computation).
The corresponding polynomial part is printed in [the construction notes](construction/README.md).
Its denominator at any integer t is exactly 128, since the numerator after
multiplication by 128 is odd. The recurrence for t has coefficient 48
and starting values 5 and 235, so t is always 3 or 5 modulo 8, and
v₂(t²−1)=3. Hence v₂(Q)=−14+9=−5. This Q is never integral.

This only excludes a single formula with a fixed rational polynomial and monic
quadratic applied to t=P_{2k+1}(5). It does not exclude other powers of the
base unit, higher degrees of D, or varying coefficients.
