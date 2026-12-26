# The mixed chain for five and the two infinite prime-power families

Use the conditional field, radical and height hypotheses of
[Orders15](Orders15.md) and [Graph15](Graph15.md). For an odd
binary exponent a=ν₂(n) tending to infinity, delete any fixed
number k of odd prime bases whose exponents are divisible by p.
The remaining log₂ radical is at least (1−o(1))a in each case:

* p=3 or 5, ν_p(a)→∞, and the least prime divisor of a different
  from p tends to infinity (empty minimum infinity).
* p=5 and the least prime divisor of a tends to infinity.

Thus under bounded tight radical the first case requires infinitely
many distinct primes of exponent prime to p. This includes
a=3^j and a=5^j. For p=3 it complements the two separate
parity conclusions of Graph15. It does not say that the same
prime avoids both 2 and 3.

For p=5 both conclusions also allow 4|a if the conditions on
least primes concern only odd primes. In the rough case one can
replace a by w=a/M in the hypotheses on parity and roughness
for any fixed odd M|a, and use (1/M−o(1))a as the lower bound.
The proof gives a path from two to an exponent prime to five
within k steps if deleting k unrestricted odd bases beats that
bound, as in Orders15. In the infinite prime-power cases a
fixed odd multiplier M may similarly be removed at cost 1/M
in the bound, applying the construction to 2^(a/M)+1.

## Transferring the mixed chain for three

Write w=a/3^(j+1) for a fixed j≥0 in the first case. As in
Graph15 start from P(X)=X²−X+1 with X=2^w. Its value has
3-order one and P(X)/3≡1 modulo three since X≡−1 modulo three.
If one large prime takes its full rate then the cofactor B
has B/3≡1 modulo three since that prime is 1 modulo three.

Use the monomial starting variable of Orders15 followed by
P(X)/B and thereafter its arbitrary mixed maps. Thus the
initial exceptional cofactor B=3j₀ with j₀≡1 is already
covered. At two, since w is odd, the monomial version of
the paired calculation there applies. The only new
subdivision obstruction is a possible cube of α, the
unsubdivided root, when 3 divides b=w mod N.

At three the terminal primitive root ζ of order 6h has
ramification index two and reduces to a nonzero value other
than one. All inversions before the starting quadratic are
unramified: the later maps reduce to (X^h_j+1)², whose only
possible finite critical values are zero and one. Both zero
and one map to one. Thus the last value W in P(α)=BW has
residue different from one. The discriminant 4BW−3 has
order one since B/3≡1. Adjoining its square root does not
increase the ramification index since the current field
already contains √−3 and the remaining unit has an unramified
square root. Therefore ν₃(α+1)=1/2, excluding a cube by
[Graph15](Graph15.md#the-place-over-three). This proof
also works with the initial quadratic as the terminal mark
itself: then α is primitive of order six and its difference
from −1 has valuation 1/2. When 3|b the factor 2^b is a cube.
All remaining subdivision primes are handled by Orders15.

## The maps for five

For the rest put

    P(X)=Φ₁₀(X)=X⁴−X³+X²−X+1.

Use either the linear start F₀=(X+1)/D₀ at X=2^w in the
rough case, or the monomial F₀=X at X=2^w with w=a/5^(j+1)
in the unbounded five-part case. In the latter start with
the order-ten mark P(X) whether or not X itself is a row.
For each subsequent prime q_i of exponent divisible by five
choose h_i its exponent 2-part and use the order 10h_i.
The maps for successful steps and the next polynomial are

    F_{j+1}=P(F_j^h_j)/J_j,            Φ_{10h}(F_i)=P(F_i^h).

The monomial start has h₀=1. The J_j are positive odd integer
cofactors. All large recipient primes are one modulo five,
so J_j≡1 modulo five for j≥1, since P(Y)≡(Y+1)⁴ modulo five.
Also J₀≡1 unless the first input raised to h₀ is −1 modulo
five. In that case J₀=5j₀ with j₀≡1, by expanding
P(−1+5t). For the monomial start w is odd or divisible by
four, hence 2^w is never −1 modulo five and J₀≡1.

## Full degree over the cyclotomic field

Let ζ be primitive of order 10h, K=ℚ(ζ), x_i=ζ. Invert

    P(y_j)=J_j x_{j+1},         x_j^h_j=y_j

in decreasing j. We claim every inversion has full degree.
At the end put α=D₀x₀−1 in the linear case and α=x₀ in
the monomial case.

Choose a prime of K over five where 1−ζ is a nonsquare unit
on reduction. For h=1 this is 2 in the prime field. For h≥2
the reduction has order 2h, and the residue degree is f=h/2.
Write z for that reduction. Its conjugates are the coset
by μ_f since z^f has order four in the prime field. Thus
the norm of 1−z is 1−z^f; choose z^f=−2 to obtain 3.
Here and below the dyadic component of ζ can be conjugated
freely while the fifth component reduces to one.

For the first quartic when J_j≡1, reduction gives
(Y+1)⁴=z. For h≥2 this is irreducible since z has maximal
2-part in the residue field (5^f−1 has 2-part 2h), which
contains a square root of −1. For h=1 it gives two irreducible
quadratics over the field of five elements: the roots after
translation have order eight. On the other hand at two,
K has residue field of order sixteen and the same quartic
has factors of degrees one and three. Indeed modulo two

    P(P(X)) = (X⁴+X+1)(X¹²+X⁹+X⁸+X⁷+X⁶+X⁴+X²+X+1).

The factors are irreducible over the field of two elements
by the finite field test (for degree n, X^(2^n)=X modulo
the factor and the gcd with X^(2^(n/l))−X is one for each
prime l|n). Each root maps by P to a primitive fifth root,
and passing to the field of sixteen elements gives the
claimed pattern above each such value. These two separable
reduction patterns force irreducibility over K.

For any later quartic with J_j≡1, the known composition
V(x_{j+1})=ζ has even degree and leading coefficient one
modulo five, with V(0)≡V(1)≡1. Thus the norm to K of
J_j x_{j+1} reduces to 1−ζ. All previous inverse extensions
are unramified over K at five since the reduced maps
(X^h_j+1)⁴ have only zero and one as possible finite
critical values and both map to one. Thus some prime above
the chosen one gives a nonsquare residue by the norm formula.
The translated fourth power again gives full degree.

For the exceptional J₀=5j₀, put π=1−ζ₅ with ζ₅ primitive
of order five. Substitute Y=−1+πZ in P(Y)−5j₀x₁ and divide
by five. Since π⁴/5 reduces to −1 by the cyclotomic equation,
the reduction is

    1−Z⁴−x₁.

The norm of 1−x₁ reduces to 1−ζ using V(1), or directly if
x₁=ζ. Thus this too gives full degree at a suitable prime.

After a quartic with J_j≡1 the norm of y_j down to the
preceding field is 1−J_j x_{j+1}. Its norm to K reduces
to 1−ζ in the same way. Hence y_j is not a square, and
K contains a square root of −1 when h≥2. Even for h=1
the negative-four exception is excluded by this nonsquare
norm since the degree to K is even. This proves full power
degree. For J₀ divisible by five the only possible h₀>1
is two. The nonsquare test for this last y₀ is supplied
by the dyadic argument below.

## Dyadic inversion and the exceptional square

At two all inverse residues are neither zero nor one. Every
quartic inversion is unramified since P'(Y) reduces to
(Y+1)², and a root reducing to one would have image one.
In a dyadic completion write [v] for the Teichmüller lift
of a residue v, and call the order of x−[residue(x)] its
discrepancy. We may enlarge by unramified extensions freely.

For h≥2, ζ has discrepancy 1/h. Quartic inversions preserve
a discrepancy below one because the derivative is a unit.
Inverting a power of two divides such a discrepancy by the
power, by the binomial expansion around the lifted residue.
Thus y₀ before a final exceptional square has discrepancy
equal to the reciprocal of the absolute ramification index:
the valuations force the full available ramification since
the quartics are unramified. It is not a square since a unit
square differs from its residue lift by at least two steps
of the uniformiser.

For h=1 start unramified. In any quartic inversion over an
unramified field one can choose a conjugate y with discrepancy
one. Otherwise all four roots would agree with their residue
lifts modulo four. Their sum is one and their second symmetric
sum is one, so the sum of their squares is −1. But Frobenius
applied to the sum would give 1 instead, impossible modulo
four. We may choose these conjugates by the proven quartic
degrees. If a power greater than one is inverted before
reaching y₀, choose discrepancy one immediately before the
first such power inversion and then proceed as above. If
none occurs, choose discrepancy one at y₀ itself. In every
case this proves the required nonsquareness for J₀ divisible
by five, completing full degree before subdivision.

## Persistence under subdivision

Test α/2^b with b=w mod N. At two α is a unit and the
ramification indices are powers of two: the quartics are
unramified there. Thus for an odd prime dividing N a power
requires that prime to divide b. Only five is possible, and
only at a monomial start. In that case all J_j are one
modulo five. The inverse extensions at five are unramified
over K, of absolute ramification index four. The discrepancy
of ζ from its residue lift there has order 1/4, and all
inversions preserve this order since the derivatives are
units and the rational coefficients are integral at five.
Thus α is not a fifth power: the fifth power of a unit
differs from its residue lift by order at least 5/4 by the
binomial expansion. When 5|b division by 2^b does not affect
the test.

For squares when h≥2 use the norm to K exactly as in Orders15.
The constant F_i(0) is an odd ratio, except at the initial
monomial mark itself which has h=1. The proof with a dyadic
uniformiser and the odd component of ζ works unchanged with
fifth roots replacing third roots. It excludes both the
square and negative-four cases.

Suppose h=1 and N even. First handle i=0. For the monomial
mark ζ₁₀ is not a square in K since K does not contain i=√−1.
Odd b suffices by valuation, and when 4|N the allowed b are
odd or divisible by four, excluding the negative-four case.
For the linear mark odd b again suffices. For even b neither
sign of D₀ζ₁₀−1 can be a square: writing ζ₁₀=−ξ, test
z=±(1+D₀ξ) by z²≡σ(z) modulo four for Frobenius σ.
After division of the difference by two, the coefficient
of ξ is one modulo two and the only other terms have degrees
zero and two. This cannot vanish since the residue of ξ
has degree four.

For i>0 with all h_j=1 the local field is unramified and
odd b suffices. For even b write either fixed sign of α
as z=c y₀+d with c an odd integer and d integral. If all
four conjugates were squares then z²≡σ(z) modulo four for
each. In particular for the four roots y of the last quartic
we would have

    σ(y) ≡ c y²+2d y+(d²−d)/c  mod 4.

Summing gives 1≡−c+2d modulo four. Applying the same
congruence to the second symmetric sum gives a contradiction
regardless of c and d. Indeed write the right side as
c y²+2(dy+k), k=(d²−d)/(2c). Its second symmetric sum is

    Σ_{r<s} y_r² y_s² + 2c Σ_{r≠s} y_r²(d y_s+k)     mod 4.

The first term is 1−2J₀x₁ by the identity
e₂(y²)=e₂²−2e₁e₃+2e₄. The second term divided by two
reduces to a prime-field scalar by the symmetric sums of
degrees at most three. But σ(e₂)=1 and x₁ does not reduce
to a prime-field scalar. This is impossible.

Finally let e=∏ h_j>1 and let r be the greatest index with
h_r>1. Choose y_r with discrepancy one as above. For
δ_j=x_j−[residue(x_j)], j≤r, the orders are 1/(h_j⋯h_r)
by the inversion argument. The absolute ramification is e.
At the least j with h_j>1 the uniformiser δ_j gives α a
nonzero linear coefficient modulo δ_j², since all earlier
quartics are étale. If b is even this suffices for either
sign. For odd b and e≥4, 2/δ_j^e has zero linear coefficient
by the binomial argument of [Orders15](Orders15.md#ramification-at-least-four):
it uses only the power inversion and the earlier étale
inversions. So again no square is possible.

When e=2 and b is odd use the remaining calculation explicitly.
Write t=[residue(x_r)], δ=x_r−t and u=(y_r−t²)/2. Then
δ²/2=u−tδ. If any of the four choices of y_r has u reducing
to zero, its square root is unramified by lifting Z²+Z=u/(2t²)
after dividing by t² and writing the root as 1+2Z. Valuation
−b then suffices. Otherwise all four choices have unit u.
If α has residue A and linear coefficient L in δ, squareness
for either sign requires

    residue(u) L = residue(t) A,                                    (2)

by multiplying by δ^(2b). When r>0, fix the choices down
to x₁. Over the four possible residues x of x₀, the ratio
A/L is a fixed nonzero scalar times (x+c)(x+1)² with c=0
or 1, by the derivative P'(x). A cubic cannot be constant
on four distinct residues. Hence (2) fails for some choice.

If r=0, (2) requires the four residues of u to equal t²+ct
on reduction, with c=1 for the linear start and c=0 for
the monomial start. In the first case these prescribed
residues sum to zero. But the actual sum is one: the sum of
the four lifts t² is −1 modulo four, by squaring their sum
and applying Frobenius as in the discrepancy test, since
their second symmetric sum reduces to one. In the second
case all four y₀ would equal −t² modulo four, so
σ(y₀)≡−y₀² modulo four. Their second symmetric sums give
the contradiction 1≡1−2J₀x₁ modulo four as above.

This exhausts the binomial criterion, since excluding
squares for both signs excludes negative four times fourth
powers. All arguments apply pointwise to the rational data
at every fixed subdivision, hence over the small field by
rational specialisation.

## Accounting on the prime graph

Use the simultaneous charge of Graph15. Failure of any deletion
bound gives bounded radical by Escape8. At any mark either the
initial field contains a prime of its full rate by persistence
and the Laurent factor argument, or the diffuse radical pays
the entire rate. For the linear start P is used only after
the large binary prime, as in Orders15. A successful step
from a prime of exponent divisible by p multiplies its rate
by (p−1)h_j, a power of two greater than one. Thus each chain
stops at a missing mark or at a prime of exponent prime to p.

For the unbounded p-part case the starting rates are
(p−1)/p^(j+1) for j≥0, summing to one. All later rates
retain their distinct p-orders across different starts.
Consequently the terminal primes are distinct, and the missing
marks are coprime on common subdivisions by irreducibility
and differing rates. The sum of terminal rates plus the
diffuse rate is therefore at least one, proving the claimed
deletion bound. The same proof scales by 1/M for a fixed
removed multiplier. In the rough case there is one starting
rate 1/M, and the k-step assertion follows because k removed
bases cannot cover k+1 distinct increasing rates. Under
tightness no mark is missing. This does not exclude arbitrary
changes between exponents avoiding different primes.

## Finite algebra checks

SymPy confirmed the two stated irreducible factors of P(P(X))
modulo two. It also found all 136 sampled rational polynomials
for five irreducible. Use starting functions X, X+1, (X+1)/3.
Take earlier power lists empty or (1),(2),(4),(1,1), requiring
the first to be one for a nonempty monomial start. Use
J₀=1,5,11 for nonempty linear starts beginning at one or two,
and J₀=1 otherwise, with later J_j=11. Take terminal powers
1,2,4, only one for an empty monomial start. Use (N,b) among
(1,0),(2,0),(2,1),(3,2),(4,0),(5,1), replacing the last pair
by (5,0) in the monomial case. Keep degree at most 64. These
are sample checks only and do not test the geometric inputs.
