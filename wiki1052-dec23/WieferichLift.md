# A higher reciprocity test with an exact Wieferich delay

Let r be an odd prime, n=r^j with j≥1, and m odd, positive and prime
to r. For r=3 assume x≢−1 modulo 3. For an odd integer x>1
consider the factor

    D_m=Φ_{2nm}(x).

For each prime q≠r in D_m, −x^m has order n modulo q since D_m
divides Φ_{2n}(x^m). Define a_q modulo n by

    (−x^m)^a_q ≡ 2^((q−1)/n) mod q,
    E_m = Σ_{q|D_m, q≠r} ν_q(D_m) a_q mod n.

Write w=ν_r(2^(r−1)−1)−1. Let z be the Teichmüller lift of x
modulo r, allowing zero. Put H(y)=1/2−1/(1+y) for y≠−1,
and H(−1)=0. Define the r-adic integer

    S_m = Σ_{s|m} μ(m/s) s H(z^s).

**Test.** The following identity and nonvanishing criterion hold:

    m E_m ≡ ((2^φ(n)−1)/n) S_m mod n,                           (1)
    E_m≠0  iff  j>w+ν_r(S_m),                                    (2)
    S_m=0  iff  z^(m/rad(m)) is 1 or −1.                         (3)

Here ν_r(0)=∞. In particular for m=1, x≠±1 mod r, the first w
levels vanish and every later level gives a witness. This includes
base-2 Wieferich primes. It does not repair the missing first level
when w>0. The earlier [ternary result](TernarySymbol.md) treats the
special ramification at r=3 separately.

## The local calculation

Use the local character χ_j and its vanishing on 1+rO_j proved
in [TernarySymbol](TernarySymbol.md#why-the-same-symbol-stops-at-the-other-congruences).
Fix compatible ζ_n and write K_j=ℚ_r(ζ_n). For m=1 and x≠−1
mod r we can compute the global symbol on (x+ζ_n)/(1+ζ_n).
The denominator is a global unit and the ratio is 1 modulo 2.
Each q in the norm gives the unique degree-one prime where
ζ_n reduces to −x. Hence χ_j at that ratio equals ζ_n^E_1.
We may replace x by z in the local ratio, since the quotient
of the two ratios is in 1+rO_j.

For clarity we give the explicit reciprocity input and normalisation.
Use the [Artin–Hasse and Iwasawa formula, Theorem 2 in Chao Li's notes](https://www.math.columbia.edu/~chaoli/doc/ExplicitReciprocity.html)
for the tower K_j. For a fixed rational r-adic unit in the first
entry of the Hilbert pairing, the resulting compatible exponents
on a norm-compatible series θ are proportional over ℚ_r to

    Tr_{K₁/ℚ_r}(ζ_r θ'(ζ_r)/θ(ζ_r)).

Indeed take m=1 in that formula and pair with the logarithm of
the rational unit, which is a scalar under the trace. One can
first raise the unit to r−1 to enter the exponential domain and
then divide by r−1. The factor 1/r and a possible inversion of
the Hilbert symbol are the same for all θ. The character used
here is the local factor with rational entry 2, using the same
orientation at each level.

Both θ(t)=(z+t)/(1+t) and θ₀(t)=t are norm compatible since
∏_{ξ^r=1}(z+ξt)=z^r+t^r=z+t^r. These are units around t=1.
The trace for θ₀ is r−1. For θ it is

    (r−1)(1/(1+z)−1/2),

by summing t/(z+t) over all r-th roots and removing t=1.
Thus the exponents for θ equal −H(z) times those for θ₀.

To calibrate θ₀, global reciprocity for the unit ζ_n gives
χ_j(ζ_n)=(ζ_n/2)_n^(-1), since the ideal of ζ_n is trivial.
Here the local character is the same inverse local factor at r
as in the computation on ratios, with the factor at 2 restored.
At 2 the residue degree is f=ord_n(2) and there are g=φ(n)/f
primes, each contributing exponent (2^f−1)/n. The sum is
(2^φ(n)−1)/n modulo n by expanding (2^f)^g modulo n².
This gives (1) at m=1. For x≡−1 mod r it holds by the vanishing
for the ramified ratio (x+ζ_n)/(ζ_n−1) in TernarySymbol, whose
norm removes the unique factor r.

## Mixed factors

For every s|m the product of D_v over v|s is Φ_{2n}(x^s).
Ignore the prime r throughout. Moving from v to s raises the
chosen root to the power s/v, multiplying its symbol exponent
by v/s modulo n. Therefore Möbius inversion of the m=1 identity
at x^s gives (1). Lifting at r gives ν_r((2^φ(n)−1)/n)=w,
proving (2).

## Why the coefficient cannot cancel indefinitely

Let b=m/rad(m), M=rad(m), y=z^b. Then

    S_m/b = Σ_{d|M} μ(M/d) d H(y^d).

For y=0 this equals −φ(M)/2. For y=±1 it vanishes. Otherwise
let η=−y have order f>2. View these algebraic quantities in a
complex embedding. At odd d with η^d≠1,

    H(y^d) = (η^d+1)/(2(η^d−1)).

Let G be the unit group modulo f. Choose an odd character ψ of G
whose conductor includes the full odd part of f. If that part is
greater than one, choose primitive characters at each odd prime
power with odd total parity, taking the character at two trivial.
At odd prime powers both parities occur among primitive characters
except modulo 3, where only odd occurs. This follows by assigning
an exponent to a generator of the cyclic unit group, avoiding zero
at prime level and multiples of the prime at higher levels.
If f is a power of two take the odd character modulo four.

For a function of η sum its conjugates η↦η^a with weights ψ(a),
a∈G. The sum for H(y) is nonzero. Indeed after identifying η
with exp(2πi/f) it is a nonzero constant times the sum of
ψ(a) cot(πa/f). By the partial fractions for cotangent and oddness
this last sum is (2f/π)L(1,ψ), nonzero by Dirichlet's theorem.
Equivalently one can use the standard character proof underlying
[the cotangent independence results recalled by Gun, Kandhil and Philippon](https://arxiv.org/pdf/2212.00366#page=6).
The character weights are complex, so rational linear independence
alone would not justify this step.

Whenever gcd(d,f)>1, an odd prime dividing both lowers the
corresponding conductor in η^d. The sum then vanishes by character
orthogonality on the kernel of reduction modulo f/gcd(f,d).
This includes η^d=1 by the convention for H. For gcd(d,f)=1
the sum is the original nonzero sum times ψ(d)^(-1). Hence the
weighted sum for S_m/b differs from that for H(y) by

    μ(M) ∏_{l|M, l prime, l∤f} (1−l ψ(l)^(-1)),

which cannot vanish. This proves (3) in the cyclotomic field and
therefore also in the chosen r-adic embedding.

## Consequences for unitary perfect numbers

Whenever (2) holds there is a q≠r dividing D_m with
ν_r(ord_q(2))≥j−w−ν_r(S_m). Indeed a term of the sum has
valuation at most w+ν_r(S_m), and 2^((q−1)/n) then has order
at least r^(j−w−ν_r(S_m)). In particular only M_r=2^r−1
could be a Mersenne witness. If j≥w+ν_r(S_m)+2 even that
possibility disappears.

For example, fix r=5, x≡2 or 3 modulo 5. Now z²=−1 and
H(z^s)=χ₄(s)H(z) for odd s, where χ₄(s)=(−1)^((s−1)/2).
The latter H(z) is a unit. Thus the delay is exactly

    h(m)=Σ_{l prime dividing m} ν₅(lχ₄(l)−1).

In the notation of [EisensteinOutput](EisensteinOutput.md), take
all odd nonseed p≡2 or 3 modulo 5 with e_p odd. Write e_p=5^J u,
5∤u. The strengthened simultaneous bound is

    N = Σ_p Σ_{m|u} max(0,J−h(m)),     ZW ≥ 3^max(0,N−1).

Indeed use each eligible pair j,m once and the previous shared
recipient argument, allowing a single simple 31. This includes
the former count and now also handles primes ±1 modulo 20 when
J is sufficiently large. It gives no bound on J independent of n.

For r=3, x=3 the same calculation has z=0 and delay
Σ_{l prime dividing m} ν₃(l−1), since S_m=−φ(m)/2.
For example j=2 and m=7 give E_m=6 modulo 9. This detects a
non-Mersenne witness in Φ₁₂₆(3), since 7−1 is not divisible by 9.
If a=ν₂(n) is even and e₃ is odd, the base 3 is a nonseed.
For e₃=3^J u with 3∤u the corresponding count
Σ_{m|u} max(0,J−Σ_{l prime dividing m} ν₃(l−1)) can be added
to N with one more allowance for a simple 7. These factors are
at a different base from the r=5 selection above.

## Verification scope

[PARI/GP](check_wieferich_lift.gp) verified 664 products
([log](wieferich_lift.log)). The [mixed test](check_mixed_lift.gp)
included 595 mixed products and found five cases where a nonzero
symbol would be missed modulo r, all with r=3 and 3 dividing x ([log](mixed_lift.log)).
For 1093 and 3511 only the explicit quotient was computed through
level three. No huge cyclotomic factorisations were attempted there.
The general proof has not been independently reviewed or formalised.
