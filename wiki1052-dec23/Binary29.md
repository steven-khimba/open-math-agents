# The first side split is impossible

Use the notation of [Fork28](Fork28.md). The additional first
side test there **never splits** when the first side prime
has residue one modulo three. The only prime support condition
needed is that every prime of J is one modulo three. No growth
of the orders or of the primes is required.

Consequently, under the path and accounting hypotheses of Fork28,

    Δ + G + U/8 ≥ 1.

Indeed Fork28 already gives at least 8w or an early charge except
when that first side prime has residue one and odd exponent
divisible by three, and its additional quadratic test splits.
The proof below rules out precisely this exception. This is a
pointwise Diophantine result. The application still uses the
earlier conditional accounting.

## The starting equations

Suppose p=P(x)/(3J) and y=(p+1)/M are both one modulo three,
where P(X)=X²−X+1. Thus M≡−1 modulo three. As in
[Fork28](Fork28.md#the-shortfall-also-requires-two-unbounded-seed-factors),
a split would require integers u,v with

    v²−u²=12J+3,       v(2u+v)=12JM,       ν₂(M)=ν₂(1+3J).

Take v>0. The final two-order condition follows there from
the odd side prime and the negligible cofactor heights. We
only need the displayed conditions and M≡−1 modulo three.

For completeness v,u are units modulo three, since their
squares agree modulo three and their difference has order
exactly one there. The second equation then gives v≡u
modulo three. They have opposite parity, and v is even by
the second equation. A value v≡2 modulo four would give
v²−u²≡3 instead of 7 modulo eight. Thus 4 divides v.

Assign each full prime power of J to A if its prime divides v,
and to B if its prime divides 2u+v. No prime can divide both
by the first equation and the support of J. We obtain positive
odd A,B and positive integers m,n with

    J=AB,    m=v/(2A) even,    n=(2u+v)/(6B) odd,    mn=M.

Here 2u+v has two-order one and is divisible by three.
Set k=(v−u)/3>0. Then

    k=Am−Bn,          k(Am+3Bn)=4AB+1.                            (1)

We descend on k with fixed m,n. Intermediate A,B need only
be positive and odd, with no restriction on prime factors.

## Descent

Assume k>1. Define

    x=A−kn,       y=km−B,       z=4mx−k.

In this calculation x,y are auxiliary integers, independent
of the original seed and side prime. Equation (1) gives

    4Bx=k²−1,        4Ay=3k²+1,          mx+ny=k,
    4xy=kz+1,        3k−z=4ny.

In particular x,y are positive, x even and y odd. The fourth
identity gives z>0, and z is odd. If z=1 then 4xy=k+1=4mx, so y=m,
impossible since y is odd and m even. Define

    A'=3x−nz,                 B'=(mz−y)/3.

The numerator of B' is divisible by three because

    mz−y ≡ m²x−mk−y = −(mn+1)y ≡ 0 mod 3.

Both A',B' are odd. Positivity follows by direct multiplication,

    4yA'=z²+3,              12xB'=z²−1.

Finally

    mA'+3nB'=z,      k'=mA'−nB'=k−((4mn−2)/3)z,
    k'z=4A'B'+1.

For the last identity use k'=(4mA'−z)/3, mz=3B'+y and
4yA'=z²+3. Thus 0<k'<k and the new pair satisfies (1).

At k=1 we get x=0, so A=n and n(m−B)=1. Consequently
**n=1** for the entire descent, and the terminal pair is
A=1, B=m−1. In particular m≡−1 modulo three.

## Reverse recurrence

Write T=(4m−2)/3, a positive integer congruent to two modulo
four. We now have x=A−k and B=(m−1)A+x. A descent step sends

    (A,x) ↦ (A−3Tx, (1+3T²)x−TA),

by substituting n=1 in the formulas above. Its determinant is
one. Hence for some index j≥0 our original solution occurs in

    (A₀,x₀)=(1,0),
    A_{j+1}=(1+3T²)A_j+3T x_j,        x_{j+1}=T A_j+x_j,
    k_j=A_j−x_j,                      B_j=(m−1)A_j+x_j.          (2)

The two possible parities of j give different obstructions.

### Even index

Throughout (2) we have A_j≡1 and x_j≡jT modulo four. Thus
for even j, B_j≡m−1 modulo four, so

    1+3J ≡ 3m−2 mod 4.

If m≡0 modulo four, the right side is two. If m≡2 modulo
four, the right side is zero. In either case ν₂(1+3J) differs
from ν₂(m)=ν₂(M). This includes j=0.

### Odd index

Let j=2r+1 and write a=A_r, b=x_r. We have

    a²−3Tab−3b²=1.

Indeed the r-th power of the matrix in (2) has rows
(a,3b) and (b,a−3Tb), by induction, and has determinant one.
Squaring this matrix and applying (2) once more gives

    B_{2r+1} = ((3T−1)a+3b)
                ((2+3T²−T)a+(3T−2)b)/4.                         (3)

Explicitly A_{2r}=a²+3b² and x_{2r}=2ab−3Tb². Substitution
into B_{2r+1}=(m−1)A_{2r+1}+x_{2r+1} with 4m=3T+2
gives (3).

Both coefficients in the second bracket are divisible by four
since T≡2 modulo four. The first bracket is a positive integer
congruent to −1 modulo three, since a≡1 modulo three by (2).
It divides B_{2r+1}, contradicting the fact that **every**
positive divisor of the original B is one modulo three.

This completes the exclusion.

## Checks

A symbolic expansion of four times the recurrence expression
for B_{2r+1} gave exactly the two brackets of (3). An independent
integer loop over all m=2,8,…,1196 and 0≤j≤40 checked (1)
and the parity obstruction in all 8,200 cases. At every j>0
it also recovered the preceding pair by the descent formulas.
The descent itself applies to arbitrary positive m,n with the
stated parity and congruence, independently of these checks.
