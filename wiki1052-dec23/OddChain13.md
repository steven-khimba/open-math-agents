# For powers of three the chain must reach an even exponent or disperse

Use the conditional height and field assumptions of
[Thirds13](Thirds13.md). Suppose a=ν₂(n) is odd, ν₃(a)→∞,
and the least prime divisor of a other than 3 tends to infinity,
allowing an empty minimum. This includes a=3^j. **After deleting
any fixed number of odd-exponent prime bases** one still has

    Σ_{remaining q} log₂ q ≥ (1−o(1))a.                             (1)

Thus if the sum after removing the k largest prime bases is at
most (1−δ)a for fixed δ>0, some odd prime q among those k has

    ν_q(n) even,        log₂ q ≥ (2δ/3−o(1))a.                       (2)

The witness is reached from 2 in at most k steps. More precisely
the path takes the full logarithmic rate of a single binary factor
and preserves it until the first even exponent. Under bounded
tight radical there is a separate even-exponent prime at **every**
rate 2/3, 2/9, 2/27, … . There is no assumption of tightness
or a size cap in (1) or (2).

## A trace-one calculation

For every positive even integer C and all N≥1, b≥0 with b odd
if N is even, the following is irreducible over ℚ:

    (2^b X^N)² − 2^b X^N + C.                                      (3)

Indeed let α be a root of X²−X+C. The field F=ℚ(α) is imaginary
quadratic. At two the two roots reduce to zero and one and lift
to ℚ₂ by Hensel. At the place with α a unit, α/2^b has order −b.
This excludes squares and −4 times fourth powers if N is even.
If α/2^b were a p-th power for any odd prime p then p divides b,
hence α=γ^p with γ an algebraic integer in F.

Write t for the integer trace of γ and U for its norm. Then U
is positive even since U^p=C. The power traces obey

    L₀=2, L₁=t, L_j=tL_{j−1}−U L_{j−2},    L_p=1.

For odd indices t divides the trace, so t=±1. Modulo U,
1≡t^p, forcing U=2 if t=−1. For t=1 the recurrence gives
L_p≡1−pU mod U², impossible as U cannot divide p. For
t=−1,U=2 negate γ to obtain trace one with L_p=−1.
But for trace one and norm two, L₃=−5 and L₄=1. The recurrence gives residues modulo eight
of 3 at odd indices ≥3 and 1 at even indices ≥4. This excludes −1 as well. The binomial
criterion applied over F now proves (3), since a root recovers α.

The parity condition matters: for C=16, N=2, b=0 one gets
(X²+3X+4)(X²−3X+4). This argument does not automatically
extend to even a.

## The odd chain

Use the binary quadratic starts in Thirds13. Work at a fixed
j≥0, with x=2^(a/3^(j+1)) and w=2/3^(j+1). If the initial
factor x²−x+1 has a visible prime in the initial field K₀,
it has the form q=(x²−x+C)/B with C=1 and B of negligible log.
Whenever q has odd exponent its successor q+1 divides q^e_q+1,
and

    B(q+1)=x²−x+(C+B).

At the start C+B is even since B is odd. Thereafter both C
and B are even: C is the preceding sum and B is the product
of the preceding denominator and the cofactor of q+1, an even
integer when the selected prime is odd. Both parameters remain
of negligible log size at every fixed step. The new polynomial
is irreducible on every fixed subdivision by (3), since the
exponent of x as a power of 2 is odd. It is also reduced and
nonzero at zero.

Thus either the next mark has no visible prime in K₀ or there
is a single such prime taking its entire rate w, by the field
factorisation in Thirds13. In the latter case the successor is
again of the stated form. The values of C strictly increase,
so the marks are pairwise coprime even on refinements, and the
primes are distinct. Bounded radical rate precludes infinitely
many such steps at fixed w. Stop at an even exponent or the first
missing mark, including a missing start.

The accounting of Thirds13 now applies verbatim. Rates across
different starts are distinct, and for each start the missing
or terminal rate is exactly its weight. Failure of either tail
bound gives bounded radical by Escape8. Missing marks charge
the diffuse radical jointly, so Δ plus the sum of rates at the
even terminals is at least one. This proves (1). For (2) only
fully deleted terminal chains can contribute to the deficit,
and their largest weight is at least two thirds of their sum.
When Δ=0 there is no missing mark on any chain, giving the
claimed list of even-exponent primes.

This does not say that the even terminal also has bounded
2-part as in Thirds13. The two witnesses can differ.

## Joining the odd and high dyadic parts

In fact the two proofs can be run in sequence. Continue from the
first even exponent if its 2-part exceeds H, following the dyadic
steps of Thirds13 until a missing factor or the first 2-part ≤H.
This last test now includes odd exponents. A chain stops in one
of three ways:

1. an odd step or initial factor is missing, costing w in diffuse rate,
   or an even terminal with 2≤h_q≤H contributes base rate w,
2. a later mark is missing, costing at least 4w in diffuse rate,
3. a later terminal has h_q≤H and contributes at least 4w in base rate.

To justify this, at the first even vertex start the dyadic tower
with F₀=(X²−X+C)/B. Here C and B have equal 2-order, since
q is odd and x has order comparable to a whereas C,B have
log o(a). Furthermore 0<C/B≤1, by the update of the constant
from c to (c+1)/L with L the even cofactor. Thus the rational
constant tests of Tower12 still apply after reducing C/B.

Use G with G₀(W)=W/B and F_i(X)=G(X²−X+C). At G(W)=ζ the
inverse argument gives ν₂(W/B−1)=t with denominator hd as
in Thirds13. Now W−C has order ν₂(B)+t, since C/B is an
odd 2-adic unit, so ν₂(C/B−1)≥1. This gives the full degree
hd and the same odd numerator locally. The discriminant norm
uses G(C−1/4)>0 instead of G(3/4), so Fermat's descent applies
unchanged. The remaining proof of (3) and the odd-power norm
test go through. Across starts the new rates still have distinct
3-orders. Within a chain the equal-rate odd steps have distinct
constants and the later rates strictly increase.

In particular let R be the bounded total radical rate, and B*
the sum of rates of the first even vertices with h_q≤H. Then

    B* ≥ 1−Δ−(R−1)/H.                                               (4)

Indeed the first even vertices already consume their starting
weights in R, disjointly from Δ. Together these consume at least
one by the odd-chain argument. For every high first even vertex
there is an additional charge of at least H times its starting
weight: the next realised prime or a missing factor. The latter
charges fit jointly into Δ together with the missing odd-chain
marks. The former primes are distinct from all first even vertices
and each other by the rate comparison. Thus R−1 pays at least
H times the total starting weight at high first even vertices,
proving (4). In particular when Δ=0 and R<1+H a positive mass
of even terminals already has bounded 2-part.

## A separate cost for the largest even step

If Δ=0 we also get R≥7/3. More generally, for **any** first even
vertex of rate w and 2-part h, the bound is R≥1+hw. No assumption
on h beyond evenness is needed. Use all odd-chain polynomials
up to and including each first even prime or missing factor on
a finite list of starts. Their combined radical rate is at least
the sum of the initial weights by the moving marks. The extra
polynomial (X²−X+C)^h+B^h is reduced: its derivative can
vanish at a root only at X=1/2, excluded by positivity.
It contributes hw disjointly as follows.

At a root z, z(z−1)=Bζ−C has order ν₂(B)+1/h for ζ primitive
of order 2h, since C/B is an odd unit. Thus z reduces to zero
or one. In the first case ν₂(z) has even reduced denominator,
in the second ν₂(z−1) does. In the common variable for a finite
list, the substitutions are odd powers of three. At a root
reducing to zero, passing to this variable divides the valuation
by an odd integer. At a unit root one must allow reduction to
a nontrivial root of unity: use ν₂(z^L−1) for a common odd
multiple L of the substitution exponents on the common variable.
Raising a unit reducing to one to an odd power preserves its
distance valuation from one. For the initial mark with constant
one take L divisible by three times all substitution exponents,
so its primitive sixth roots give order one after the odd power
taking them to −1. All other odd-chain marks have integral
distance valuation at roots reducing to one, and odd denominator
at roots reducing to zero after substitution. Hence no common
root with the even shift is possible. Applying the marked line
and exhausting the starts gives the claimed bound. For Δ=0
take w=2/3 and h≥2.

[Exact checks](check_thirds13.py) and [output](thirds13.log)
cover the valuation, substitution and trace calculations on
examples. They do not prove the height or field inputs.
