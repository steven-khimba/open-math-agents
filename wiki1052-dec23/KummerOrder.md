# An odd-order obstruction at every power of two

**Theorem.** Let x be odd and s≥1. Suppose −2 has odd multiplicative order modulo every odd prime dividing x^(2^s)+1. Then

    x ≡ 1 or −1 modulo 16.

In fact if x≡3 or 5 modulo 8, some such prime has order of −2 divisible by four. The restriction s≥1 matters, as x=5 and s=0 show.

The original claim is credited to public board note #1290793 in the [earlier audit](../erdos1052-research/research/erdos1052/erdos1052-kummer-odd-order-audit.md). That audit recorded a finite test and uncertainty about the intended range. Here is a proof of the audited formulation, independent of any unpublished argument. It uses standard Hilbert reciprocity. The original board text and its authorship have not been independently recovered here.

## The power character

Put m=s+1≥2, n=2^m and h=n/2. Choose compatible roots ζ=ζ_n, so ζ_n²=ζ_(n/2), and put K=ℚ(ζ). Write χ_m(u) for the n-th power residue symbol of −2 at the odd part of the principal ideal (u). More precisely at each odd prime ideal P of norm Q use the unique n-th root of unity reducing to

    (−2)^((Q−1)/n) mod P,

raised to v_P(u), and multiply. This is multiplicative and trivial on global units. For the automorphism σ_t sending ζ to ζ^t, t odd, one has χ_m(σ_t u)=χ_m(u)^t by permuting the prime ideals.

By [Hilbert reciprocity, in the power residue form of Benois, §1, formula (4)](https://www.math.u-bordeaux.fr/~dbenoua/Documents/vostokov-volume.pdf#page=3), this character is the inverse local symbol at the unique place above 2, using the corresponding convention for the arguments. There are no real places, and at odd places −2 is a unit. Thus it extends continuously and multiplicatively to the dyadic completion and the same equivariance holds by density. This local extension is the only reciprocity input. We use the standard cyclotomic facts that the dyadic integer ring is O=ℤ₂[ζ] with basis 1,ζ,...,ζ^(h−1), and v₂(1−ζ)=1/h, also obtained from the Eisenstein polynomial (1+T)^h+1.

## The character is trivial on 1+8O

Use the convergent exponential and logarithm on 4O and 1+4O. These are inverse homomorphisms, as follows from the formal series identities and convergence at valuation ≥2. Set

    F(y)=χ_m(exp(4y)),   y∈O.

This is an additive-to-multiplicative continuous character. We show F(y)²=1 everywhere. For y=1 this follows by complex conjugation. For 0<j<h, write j=2^b u with u odd. The automorphism with t=1+2^(m−1−b) sends ζ^j to −ζ^j. Hence F(ζ^j)^(t+1)=1. Unless j=h/2 the exponent t+1 is twice an odd number, proving the assertion since the character has 2-power order. At the one exception ζ^j=i, this gives order at most four. By the integral basis and continuity we already have F(y)^4=1 for all y, so χ_m is trivial on 1+16O.

To settle i, we need χ_m(1+4i)=−1 for every m. At m=2 the norm is 17 and (−2)^4≡−1 modulo 17. On passing from K_(m−1) to K_m for m≥3, each prime over 17 either splits or stays inert. In the split case the two identical local symbols multiply to the previous one, by squaring. In the inert case with previous norm Q, the new symbol reduces to the old one raised to (Q+1)/2, by the quotient of the exponents. The old symbol has order dividing 2^(m−2), since −2 is a square modulo 17. And Q≡1 modulo 2^(m−1), so (Q+1)/2≡1 modulo 2^(m−2). This proves the claimed stability.

Finally log(1+4i)≡4i+8 modulo 16O by the series. Hence

    −1=χ_m(1+4i)=F(i)F(1)²=F(i).

This finishes the basis argument. In particular χ_m(exp(8y))=1 for all y, as asserted.

## Descending the value at 9

For odd x use the dyadic unit

    α_m(x)=(x−ζ)/(1−ζ)=1+(x−1)/(1−ζ).

It is integral and has norm (x^h+1)/2. Its character value depends only on x modulo 16 by the preceding result, since 16/(1−ζ) belongs to 8O. At x=1 the value is one. Replacing x by −x acts on the value by the odd power 1+h, since it is the automorphism ζ↦−ζ up to the global unit −(1+ζ)/(1−ζ). In particular this preserves both signs.

At m=2 the norm of α₂(9) is 41 and (−2)^10≡−1 modulo 41. For m≥3,

    α_m(9)−α_(m−1)(9) = 8ζ/(1−ζ²) = 4 ∑_{0≤j<h/2} ζ^(2j+1).

Both α values lie in 1+4O. Their ratio is consequently congruent modulo 8O to the product of the factors 1+4ζ^(2j+1). Each factor has character F(ζ^(2j+1)), since the exponential agrees modulo 8O. All these values equal F(ζ) by equivariance and its order at most two. There are h/2 even in number, so their product is one.

Every odd prime p below α_(m−1)(9) divides 3^h+1. Thus 3 has order n modulo p and p splits completely in K_m. The split calculation above gives χ_m(α_(m−1)(9))=χ_(m−1)(α_(m−1)(9)). Induction proves

    χ_m(α_m(x)) = −1     for x ≡ ±7 modulo 16.

## Recovering the prime orders

Every odd p dividing x^h+1 has ord_p(x)=n, hence p≡1 modulo n. In particular all residue fields at such p are ℤ/pℤ. If −2 has odd order there, the local factor in χ_m is one. The sign above proves the desired exclusion when x≡±7 modulo 16.

For x≡3 or 5 modulo 8, x²≡9 modulo 16. If m≥3 then

    χ_m(α_m(x))² = χ_(m−1)(α_(m−1)(x²)) = −1.

Indeed the relative norm of α_m(x) is α_(m−1)(x²), and squaring the local symbols at the split primes gives exactly the lower symbols with valuations summed over the primes above each one. Thus some local factor has order at least four, forcing the asserted divisibility for the order of −2. At m=2 the odd number (x²+1)/2 is 5 modulo 8 and each prime divisor is 1 modulo 4. Some p is therefore 5 modulo 8, and −2 is a quadratic nonresidue there, giving order divisible by four. This exhausts the forbidden classes.

## A consequence for Erdős #1052, including shared payments

Let N be unitary perfect with a=v₂(N) odd. Write X_p=p^e_p for each full power, S for the primes dividing Y=2^a+1, and C=∑_{p∈S} v₂(X_p+1). Let B be the set of odd bases p with e_p even and p not congruent to ±1 modulo 16. Put s_p=v₂(e_p). Then

    N/8^a > 2^(−C) ∏_{p∈B} (2^s_p+1).

In fact each such p must pay a nonseed q≡1 modulo 2^(s_p+1), meaning q divides X_p+1 but not Y. Apply the theorem to x=p and s=s_p. Its witness q divides X_p+1 since e_p/2^s_p is odd. It cannot divide Y because (−2)^a≡1 at every seed. Its order for p is exactly 2^(s_p+1). If p≡±3 modulo 8 then the order of 2 at q is itself divisible by four, since the order of −2 is divisible by four.

Choose one witness per p. For each chosen q, its exponent e_q is at least the number of times it was chosen, by the unitary perfect identity. Since q≡1 modulo 4, convexity gives

    oddpart(X_q+1)=(q^e_q+1)/2 ≥ ((q+1)/2)^e_q.

This pays for every choice at q simultaneously. Multiply over nonseeds and apply the [exact size identity](ScaleDensity.md#exact-size-identity-and-a-growth-alternative). In particular the sum of the s_p is less than C+log₂(N/8^a). The estimate does not bound a or require all repeated primes to lie in B.

## Verification

[Lean](KummerOrder.lean) checks local algebra, divisibility, residue alternatives and the two small modular computations. The [axiom output](KummerOrder.log) does not certify the number field argument. The full proof above is a paper proof. The independent [finite checks](check_kummer_order.py) compute the character by factoring the odd norm and taking ζ↦x at the unique prime over p dividing x−ζ. They cover 5,319 inputs, 12,134 prime incidences and 14 tower levels at 17 ([output](kummer_order.log)). Run python3 check_kummer_order.py with SymPy.
