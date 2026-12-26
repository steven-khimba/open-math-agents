# A nearly linear bound outside a doubling sequence of prime squares

This strengthens [ThreeDispersion](ThreeDispersion.md). Use its notation. For any positive integer a set Y=2^a+1 and let each X_q be a power of q with exponent at least v_q(Y), for q prime dividing Y. Write H_q for the part of X_q+1 coprime to 6 and H for their product. In particular with the minimum exponents H is the part of the unitary divisor sum σ*(Y) coprime to 6.

**Theorem.** Uniformly as a tends to infinity,

    H ≥ a^(1/2−o(1))    for all a,
    H ≥ a^(1−o(1))      except possibly when a=p² with p in E.

Here E consists of primes p≥5 congruent to 2 modulo 3 with

    h(p)=v₃(2^(p²)+2^p+2)−1,      3^h(p)>p.

If p<r both lie in E then r>2p. In particular the second bound has at most O(log A) possible exceptions up to A, and at most one in any interval [A,4A]. For *every* such prime p, including the exceptions,

    H at a=p² is at least max(p/6, p³/(12·3^h(p))).

Consequently for any fixed ε>0 the inequality H≥a^(1−ε) can fail at only O_ε(log log A) indices up to A. Indeed, ignoring finitely many indices, any failure needs 3^h(p)>p^(1+ε), and the spacing argument below then gives r>p^(1+ε). This is a lower bound for a divisor sum and does not prove finiteness of unitary perfect numbers.

## Locating the lost power

Write a=Km with K=2^w and m odd. For p^J exactly dividing m, the coefficient b(J)=max(1,J(J−1)/2) in ThreeDispersion is at least J/2, and at least J unless J=2. This already gives the first assertion. In the proof there, a loss below J is possible only for J=2 and p≡2 modulo 3. We show how to obtain

    log H ≥ w + ∑ b'(J) log p − O(1+log(w+1)+Ω(m)),

where b'(J)=max(J,b(J)), outside the displayed exceptional set. Logs are binary. As before the error is little-oh of the main sum, since b'(J)≥J(J+1)/6 and the product of Ω(m) distinct prime powers is at least (Ω(m)+1)!. This suffices even when Ω(m) is comparable to log m.

For even a the only unresolved case is p dividing 2^K+1. The proof already reserves H_p≥p²/16 to cover p and possibly K. In the two groups of orders 2p and 2p² for B=2^K, either some exponent is repeated (which suffices), or both products are F_j/p in the earlier notation. The difference identity gives v₃(F₂−F₁)=1 since p≡2 modulo 3. Thus at least one v₃(F_j+p)≤1. Equation (2) there gives H_q≥p/6 for an additional seed, disjoint from all reservations. This recovers the missing weight.

## Mixed groups for odd a

Let p≡2 modulo 3, p≥5 and p² exactly divide a. Let r be another odd prime dividing a. We will use d=p^i r^j dividing a, with i,j positive. Form

    F=Φ_(2d)(2)=f_p(2^(p^(i−1)r^j))/f_p(2^(p^(i−1)r^(j−1))),
    f_p(x)=(x^p+1)/(x+1).

It is an integer greater than one by cyclotomic factorisation and strict increase of f_p on x≥2. The only possible factor with order less than 2d is the larger of p,r, to exponent one. Indeed for any odd prime ℓ with order t dividing 2d, Möbius inversion of v_ℓ(2^(tu)−1)=v_ℓ(2^t−1)+v_ℓ(u) leaves a nonprimitive term precisely when 2d/t is a positive power of ℓ. Then t divides ℓ−1.

First take a group with no nonprimitive factor. Each q|F is 1 modulo 2d. If any e_q≥2 then H_q≥q²/16 suffices. Otherwise the X_q multiply to F. If r=3, every q is 1 modulo 3 so H_q≥d/2. For r≠3 the two inputs to f_p are −1 modulo 3. Its derivative there is a 3-adic unit, and the denominator value is p modulo 3. Subtracting the two inputs and lifting gives

    v₃(F−1) = 1+v₃(r−1).

As F≡1 modulo 3 the minimum v₃(X_q+1) is at most this value. Consequently some H_q≥d/(6·3^v₃(r−1)), at least p^i/6 and at least d/6 if r≡2 modulo 3.

If there are at least two deficient primes (meaning p≡2 mod 3 and J=2), take pairs covering them, for example a star with one centre. In each pair write p<r and try d=pr and p²r. At most one has a nonprimitive factor, since the order of 2 at r cannot be both 2p and 2p². Each pair thus gives at least pr/6 in a new group. Distinct pairs give distinct orders. This pays for all missing weights at cost O(Ω(m)).

If there is just one deficient prime p and another prime r divides a, again try pr and p²r. A clean group pays at least p/6. If both are contaminated, necessarily p>r and ord_p(2)=2r. Since p² divides a, lifting gives e_p≥3. The contribution H_p≥p²/16 belongs to the first group of r and pays both r and the missing p. Replace the old first-group estimate for r with this one, never counting that payment twice. For r=3 that order is impossible. All higher groups of r are unchanged.

## The remaining prime squares

For odd a=p² with p≡2 modulo 3, p≥5, the first group gives p/6. The second has product F₂=(2^(p²)+1)/(2^p+1) before lifts. It is −1 modulo 3 and v₃(F₂+1)=h(p). Thus it gives at least p²/(2·3^h(p)) by the minimum valuation argument, or more if a repeated base occurs. This yields the stated estimate.

For positive integers x≡2 modulo 3 put N(x)=(-2)^(x²)+(-2)^x−2. For odd x=p this gives h(p)=v₃(N(p))−1. For x<y in this class set z=(-2)^(y−x)−1. Then

    (N(y)−N(x))/z = (-2)^(x²) ∑_{i=0}^{x+y−1}(1+z)^i + (-2)^x
                   ≡ x+y+1 ≠ 0 modulo 3.

Lifting gives v₃(N(y)−N(x))=1+v₃(y−x). In particular 3^min(h(p),h(r)) divides r−p, proving both spacing conclusions. The formula uses negative two so it also works at even representatives of the residue classes.

## Finite range and checks

For each k≥1 there is exactly one class x≡2 mod 3 modulo 3^k with N(x) divisible by 3^(k+1). The initial class works at k=1. The difference identity shows the three lifts have distinct residues for N modulo 3^(k+2), proving uniqueness and existence. If 3^h(p)>p then p is the least positive representative at k=h(p).

The [integer check](check_mixed_three.py) follows this single class until its least representative exceeds 3^300. Representatives are nondecreasing. For all p<3^300 under consideration it gives 3^h(p)≤458p, hence H≥p²/5496. This bound does not require checking primality of the representatives. The [output](mixed_three.log) also records mixed groups, correction cases and modular differences. [Local Lean checks](MixedThree.lean) cover coefficient, order incompatibility and spacing arithmetic ([output](MixedThree.log)). The main argument is a written proof. Priority and publication status are unverified.
