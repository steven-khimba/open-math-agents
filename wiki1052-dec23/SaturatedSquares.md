# A transfer between two squares with large payments to fixed primes

Let S be any fixed finite set of primes. Write [n]_S for the
largest divisor of n supported on S. Use natural logarithms.
For primes x,y tending to infinity, suppose

    y | x²+1,      log [x²+1]_S ∼ log x,     log [y²+1]_S ∼ log y.

Then

    log y = o(log x).                                               (1)

This local result uses the classical p-adic Subspace Theorem.
It allows arbitrarily many other factors in x²+1. In fact x need
only be a positive integer. The conclusion applies whenever y is
a large prime divisor, including one shared with other suppliers.

We use [Schlickewei's theorem, Bilu 2.3](https://arxiv.org/pdf/0907.2098#page=4)
on integer vectors with the coordinate forms at infinity. If at
each of finitely many finite places we give a basis of forms
with algebraic coefficients, and the product of the absolute
values at all these places and infinity is at most a fixed
negative power of the maximum coordinate, the vectors belong to
finitely many proper rational linear subspaces.

## Local choices

Suppose along a subsequence Y=log y≥δX for X=log x and fixed
δ>0. We have Y≤2X+O(1). Delete 2 from S at a bounded cost.
Pass to a further subsequence so that for each ℓ in S the
valuations of x²+1 and y²+1 are each bounded or tend to infinity.
In a divergent case x or y approaches one fixed ℓ-adic square
root of −1, respectively α or β, after another subsequence.
The distance has valuation exactly that of the corresponding
quadratic by simple roots. In bounded cases use α=0 or β=1 as
appropriate and count zero valuation. Write c_ℓ,b_ℓ for these
retained valuations. Thus

    Σ c_ℓ log ℓ = X+o(X),       Σ b_ℓ log ℓ = Y+o(X).

Set z=(x²+1)/y. At these places ν_ℓ(z)≥c_ℓ since y is a unit.

## Forcing a curve

Choose a fixed integer m≥1 with (m+2)δ>2. Take the integer vector
of the following monomials, including the last coordinate z:

    x^i y^j       (0≤i≤2, 0≤j≤m),        z.

At ℓ take the translated monomials (x−α)^i (y−β)^j and the form
whose value is

    z (y−β)^(m+1).

This is indeed a linear form on the vector because zy=x²+1.
Its coefficient at z is (−β)^(m+1). The choice β=1
when b_ℓ=0 keeps this coefficient nonzero. No saving from
y−β is required there. Thus the forms are independent.
The archimedean log cost of the monomials is cancelled up to
o(X) by the translated forms, since m is fixed. The last coordinate
contributes at most

    2X−Y − X − (m+1)Y + o(X) = X−(m+2)Y+o(X).

This is negative by a fixed multiple of X and the vector has
log norm O_m(X). The theorem supplies a fixed nonzero linear
relation on an infinite subsequence. Multiply by y to get a
nonzero polynomial vanishing at (x,y). Indeed only the term
from z can have a nonzero constant coefficient in y. Remove all
factors y, which cannot vanish at the points in question. Pass to
an irreducible factor F over the rationals vanishing throughout a
subsequence, of degree n≥1 in its second variable.

## Excluding every exceptional curve

Clear denominators. We have y|F(x,0) and y|x²+1. Since y tends
to infinity, the resultant forces X₀²+1 to divide F(X₀,0).
Indeed if coprime, an integral polynomial combination of the two
polynomials is a fixed nonzero integer divisible by every such y,
which is impossible. Here F(X₀,0) is nonzero by irreducibility and y>0. At each
place with c_ℓ growing, F(α,T) is therefore divisible by T and
is not identically zero, since otherwise X₀²+1 would divide all
coefficients of F. Write

    F(α,T)=T^j G(T),         j≥1,    G(0)≠0,   deg G≤n−1.

Crucially, y is a unit, so the factor T^j uses none of the local
freedom. If G is constant there are no such points for large
c_ℓ by evaluating F(x,y) at that place. In particular n=1 is
already excluded.

Choose a large fixed N and now use the nN monomials

    x^i y^j        (0≤i<N, 0≤j<n).

At each growing place we construct an independent basis of
linear forms indexed by k=0,...,nN−1 with valuations at least

    floor(k/(n−1)) c_ℓ − O_{F,N,ℓ}(1).                             (2)

To see this work over the algebraic coefficient field containing
α, using U=X₀−α and Laurent polynomials in T. Modulo F(α+U,T)
and U^b the quotient of K[U,T,T⁻¹] has dimension at most b deg G, where
K is the coefficient field. Indeed
reduce each successive coefficient of U^i modulo T^j G(T),
subtracting the same multiple of F(α+U,T) times U^i. Laurent
remainders have degree below deg G with no negative powers since
G(0)≠0. The kernel on our nN-dimensional space thus has codimension
at most b(n−1), and these kernels are nested. For decreasing k
select a vector in the kernel for b=floor(k/(n−1)) independent
of those already chosen. This is possible since b(n−1)≤k and only
nN−1−k vectors are already chosen. A kernel member has the form
AF+U^b R for Laurent polynomials A,R in T polynomial in U.
Evaluation kills the multiple of F and
the remaining Laurent polynomial times U^b gives (2) since y is
an ℓ-adic unit. All forms are fixed independently of the points.
At other places use the coordinate forms.

The log of the product in the theorem is at most

    nN(N−1)X/2 + Nn(n−1)Y/2
       − (Σ_{k<nN} floor(k/(n−1))) (X+o(X)) + O_{F,N,S}(1).

The floor sum is n²N²/(2(n−1))+O_n(N).
For fixed n the coefficient of N²X is n/2−n²/(2(n−1))<0,
and Y≤2X+O(1). Choose N sufficiently large before taking limits.
The new rational relation has degree below n in y, so is coprime
to F. The resultant in y then confines x to finitely many values.
This contradiction proves (1).

The [application to fixed sets](SquareCascade.md) uses only this
local result and the earlier fixed-set estimates.


## Extension to irreducible factors

The same proof works with x²+1 replaced by any fixed nonconstant
irreducible polynomial P in the integers and y²+1 by any fixed
nonconstant squarefree polynomial Q with integer coefficients
and Q(0) nonzero. Take absolute values for the S-parts and assume
the same two asymptotic equalities with log x and log y respectively.
Use 0≤i≤deg P and z=P(x)/y in the first vector. At each divergent
place a root is approached by compactness, and since it is simple,
the distance valuation differs from the polynomial valuation by
O(1). This works at the finitely many bad reduction primes too.
A root of Q is nonzero. Use m with (m+2)δ>deg P.
The resultant gives P dividing F(X₀,0) over the rationals, so
the exceptional-curve argument is unchanged with Y≤deg(P)X+O(1).
For example this covers x+1 and all x^(2^j)+1 with j fixed.
The proof of irreducibility for the latter uses Eisenstein at 2
after translating by 1. The conclusion again permits y to be
shared by multiple sources.

[Arithmetic tests](check_saturated_squares.py) verify the quotient
identity, dimension inequality and local divisibilities for sample
edges ([log](saturated_squares.log)). They do not prove the
Subspace Theorem deductions.
