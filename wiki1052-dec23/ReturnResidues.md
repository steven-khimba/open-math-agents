# Large returns cannot supply their seed back at bounded exponent

Use the full truncated Vojta input and the notation of
[ReturnDerivative](ReturnDerivative.md). The following is a
further proposed application of the same local derivative bound.

**Statement for #1052.** Fix B≥1 and ε>0. Write a=ν₂(n) and
X_s=s^ν_s(n) for a unitary perfect n. Let q divide 2^a+1 with
log X_q≤Ba. Take the distinct odd primes r dividing X_q+1 with

    ν₂(X_r+1) ≥ εa.

For any fixed M, for sufficiently large a **none** of these r
can have q dividing r^j+1 or r^j−1 for any 1≤j≤M. In particular
if any such r supplies q, its exponent has to grow without bound
and log X_r/a tends to infinity along that sequence. Thus when
all log X_r=O(a), any extra supplier needed at a repeated seed q
must come from outside its large-return children.

More generally, with these r indexed in increasing order, every
nontrivial product of their bounded integer powers, allowing negative
powers, has residue modulo q which avoids all algebraic relations
of bounded degree and sublinear coefficient height. Precisely, for
fixed M there exists θ>0 such that, for all sufficiently large a,
all integer vectors |d_r|≤M not identically zero, and

    U=∏ r^d_r,

every nonzero integer polynomial F of degree at most M with absolute
coefficients below 2^(θa) satisfies F(U)≠0 modulo q. The empty
list yields no assertion. This excludes multiplicative relations
among these residues with bounded exponents. It makes no claim of
algebraic independence of the whole tuple.

## A compulsory pole

Suppose this is false along a sequence, with the log coefficient
bound divided by a tending to zero. Use the same fields as in
ReturnDerivative, taking P=2^a and H=a. The list has at most
(a+1)/(εa) entries. Pass to a fixed size and fixed exponents.
Every r has log r ≥ εa−1 and ν₂(r+1)≥εa. The intermediate
exponent b=ν_q(n) is bounded by the first result there, so
fix it too. We have ρ(q)>0, and P,q are independent over k.

Each r is algebraic over k(P,q) by the generic centre argument.
Use one finite joint extension with D=P∂/∂P fixing k(q).
Write v(f)=lim ν₂(f)/a. We have

    v(U−s)≥ε,     s=(−1)^(∑ d_r),     U≠s.

The valuation bound follows by multiplying the congruences, including
inverses of odd units. Nonidentity follows by unique factorisation.
As in (4) of ReturnDerivative the Puiseux expansion gives

    A=DU/U=∑ d_r Dr/r,     v(A)=v(U−s)≥ε.

By (5) there, log den(qA)=o(a) and log⁺ |A|=o(a), since the
sum is fixed and one common q clears all large denominators.
As ν₂(A)≥(ε−o(1))a, its numerator has log at least (ε−o(1))a.
Thus its denominator must contain q and cannot contain q². In short

    ν_q(A)=−1.                                                     (1)

## A relation would force a second pole

Reduction modulo the moving prime q embeds k into the residue
ultraproduct, since all nonzero numerators and denominators from
k have log o(a) whereas log q is comparable to a. Our presumed
polynomials give a nonzero polynomial over k annihilating the
residue of U. Let f be the monic minimal polynomial of this residue.
By separability f'(U) is a unit at q. Also f(U)≠0 in the sequence
field because otherwise DU would vanish. Thus

    ν_q(f(U))≥1,        ν_q(Df(U)/f(U))≤−2,                          (2)

using Df(U)=f'(U)UA, (1) and the fact that U is a q-unit.

On the saturated product for s₀,P,q of ReturnDerivative, where s₀
is a transcendence basis for the finite small coefficient field,
resolve the field extension and all divisors including f(U).
Initially retain just the reduced inverse boundary. Call it D₀
and write R for the log discrepancy of the pullback. As before
h(R)=o(a). Enlarge D₀ by the remaining zero and pole components
E of f(U). This time E need not have small height. However, writing
Δ for the increment in the truncated count, saturation gives

    h(E) ≤ Δ+o(a).

The prime q already meets D₀ since its q coordinate reduces to
zero. Thus Δ pays nothing there. At every other good prime the
increment is bounded above by the local height of E. Hence
h(E)−Δ=o(a), a sum of the local cost at q and nonnegative
excesses elsewhere up to summable lower bounds at bad places
and infinity. Consequently λ_{E,q}=o(a).

Now apply the first normalisation in ReturnDerivative to the forms

    Ω ∧ dlog P ∧ dlog q / (q^b+1),
    Ω ∧ dlog f(U) ∧ dlog q / (q^b+1),

where Ω is the wedge of dlog s₀. They are log sections on this
enlarged model. The ratio is Df(U)/f(U). The denominator section
has local zero height

    ν_q(P+1) log q + λ_{R+E,q} + O(1) = log q + o(a)

because q is integral, ν_q(P+1)=1 by the repetition estimate in
ReturnDerivative, and both local costs are o(a).
This bounds log⁺ |Df(U)/f(U)|_q, contradicting (2). The key point
is that adding the divisor of f(U) gives no allowance at a prime
already counted. This proof neither assumes that f(U) is supported
on the old boundary nor that U is integral.

For the first assertion take U=r^j and f(T)=T±1. If q divides
X_r+1, the necessary growth of ν_r(n) gives log X_r/a→∞ because
log r≥εa−1. Also for large a a repeated q needs an odd supplier,
since ν_q(2^a+1)=1 in this configuration.

## Limitations

This only excludes short returns with a large 2-adic contribution
and bounded exponents on the reverse edge. Several such r can
still have the same seed supplier and q can get its additional
copies elsewhere. The proof uses [Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249)
throughout. The geometric steps have not been formalised.

## A compulsory remainder in each cyclotomic factor

For every positive d dividing 2b but not b put F_d=Φ_d(q), so
q^b+1 is the product of these integers. Remove from F_d **all**
copies of all the selected r. If any was removed the remaining
integer W_d has

    log W_d ≥ θ' a

for a fixed θ'>0 depending only on ε,B. Indeed log r≥εa−1,
so every removed exponent is bounded in terms of B,ε. Write U
for the product removed. Then W_d U=F_d≡1 modulo q since d>1.
The degree-one polynomial W_d T−1 in the residue assertion gives
the bound, reducing the coefficient slightly for small rounding
errors. This also applies to the whole q^b+1. As q is odd and
q divides 2^a+1, the 2-part of q^b+1 costs at most two bits.
Indeed a prime q≡7 modulo 8 has odd order for 2, and an odd b
retains the 2-part of q+1 while an even b gives valuation one.
Thus even the *odd* remainder has log size at least θ'a−2.

[Local Lean checks](ReturnResidues.lean) cover the numerical pole
comparison, the count increment and the congruence for a product
([output](ReturnResidues.log)). [Finite checks](check_return_residues.py)
test 8,012 signed products and synthetic linear relations at q,
including 6,050 with an inverse ([results](return_residues.log)).
They test arithmetic identities only. In particular the synthetic
derivative is prescribed to have the indicated pole.

    python3 check_return_residues.py

## Uniqueness of the seed supplier at this scale

For fixed B,ε and all sufficiently large a, a prime r with
t_r≥εa has **at most one** seed supplier q with log X_q≤Ba.
Here a is unrestricted. In particular this covers a with a large
odd part, outside the dyadic hypothesis in [VojtaJoint](VojtaJoint.md).
We adapt the two-child argument there using the fact that the
return makes the relevant intermediate primes transcendental.

Suppose two distinct seeds q,z work along a sequence. Write
P=2^a. By ReturnDerivative both q,z have positive relative log
size, both exponents b,e are bounded and may be fixed, and each
prime is transcendental over k(P). Also log r≥εa−1. If P,q,z
are independent, take their product of projective lines with
boundaries 0,∞ and respectively P+1, q^b+1, z^e+1 equal to zero.
The log canonical height is h(P)+b h(q)+e h(z)+O(1). Since q,z
divide P+1, the common prime r in the latter two shifts reduces
the count below this height by at least log r−O(1), impossible.

Otherwise z is algebraic over k(P,q). Compare Ω ∧ dlog P ∧ dlog q
and Ω ∧ dlog P ∧ dlog z on the joint resolution. Use just the
coordinates s₀,P,q,z and the shift P+1 in the boundary. The count
costs at most h(P)+o(a). Both forms can also be divided by P+1
as log sections. The two pairs have combined projective height
h(P)+h(L)+O(1) where L is the ratio of the original forms. Thus
L lies in k. The [norm argument](VojtaTwoSteps.md#comparing-logarithmic-forms)
now gives integers j,l with l>0 and M=q^j z^l algebraic over
k(P). This M does not belong to k by its order at z.

At r, both q and z reduce to roots of unity of bounded order, so
M has residue algebraic over k. It follows that P has residue
algebraic over k too. Indeed use an irreducible relation in
k[M,P] primitive as a polynomial in P, so not all its coefficients
can vanish at the residue of M. Reduction embeds k since r has
positive relative log size.

This contradicts the [single-contact test](VojtaTwoSteps.md#two-consequences-of-saturation-on-a-product-of-projective-lines)
on the saturated product for s₀,P,q with the two shifts P+1 and
q^b+1. Include the small coefficients of the residue relations
before taking s₀. At r the q^b+1 divisor is met, and P+1 is not,
by the negligible overlap proved in ReturnDerivative. The divisor
q^b+1=0 is smooth at these good primes as b is fixed. No other
boundary is met. Yet P and q both reduce to elements algebraic over
the small coefficient field, giving codimension at least two.
The blowup argument there applies unchanged to this smooth
horizontal divisor. This proves uniqueness.
