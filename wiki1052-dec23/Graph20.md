# At most one loss on a trace-four odd run

Take the surviving quadratic of [Graph18](Graph18.md)
with X=2^m, m odd, initially X²−4X+7. Use the tight field
hypotheses of Graph17 for prime applications. The following
polynomial tests themselves are independent of them.

* Through an arbitrary run of odd exponents, loss of a full
  quadratic child can occur at most once before a change of
  coordinate, at ν₂(C)=2 with C=4(2r²±1)² for an integer r.
  Here m is a multiple of three as in the application.
* Once the constant exceeds 16 and is divisible by eight,
  no later odd step can break the run.
* If instead the first exponent after restart has 2-part two,
  and the following prime has odd exponent, both steps preserve
  their entire expected rates. In particular a second consecutive
  pair cannot cause a second coordinate split at this restart.

Here a full quadratic child means one large prime of the entire
quadratic rate with negligible cofactor. No claim is made that
a permitted loss actually occurs along an infinite family.

## Odd roots of a trace-four quadratic

Let C>4 be an integer and α a root of X²−4X+C. If α/2^b
is a p-th power in ℚ(α) for an odd prime p and integer b, then

    C ∈ {8,16,54,125,972}.                                          (1)

Suppose β^p=2^l α with 0≤l<p, after multiplying the root by a
power of two. It is integral. Put s=β+bar β and t=β bar β/s².
The trace s is nonzero and divides 2^(l+2) since p is odd.
Write t=M/2^j in lowest terms with j≥0. The number t exceeds
1/4 since β is nonreal. The polynomial

    S_p(t)=z^p+(1−z)^p,         z(1−z)=t,

is given by S₀=2,S₁=1,S_k=S_{k−1}−t S_{k−2}. We have

    S_p(t)=2^(l+2)/s^p,       C=16 t^p/S_p(t)².                     (2)

Thus S_p(t) is a signed power of two. Write k=(p−1)/2.
For j>0 the leading coefficient (−1)^k p gives
2^(jk) S_p(t)=±1 by parity, so C=2^(4−j) M^p and j≤4.
For j=0 the trace polynomial at an integer is odd unless
M is odd and p=3, by the recurrence modulo two. In the
exceptional case 1−3M=−2^u, and integrality of C forces u≤2.
Only M=1,u=1 is possible, giving C=4 outside the range.
Thus in all remaining cases

    2^(jk) S_p(M/2^j)=±1.                                          (3)

If M=1 then t>1/4 gives j=0 or 1, hence C=16 or 8.
Otherwise put λ=2^(j/2) z, μ=2^(j/2)(1−z). These are
algebraic integers since their sum is an algebraic integer
and their product is M. They form a Lehmer pair:
(λ+μ)²=2^j and λμ=M are coprime nonzero integers and
λ/μ cannot be a root of unity since
λ/μ+μ/λ=2^j/M−2 is rational nonintegral. Equation (3)
says (λ^p+μ^p)/(λ+μ)=±1. Hence the Lehmer number of
index 2p equals the one of index p up to sign, and has
no primitive divisor. By [Bilu, Hanrot and Voutier,
Existence of primitive divisors of Lucas and Lehmer numbers](https://doi.org/10.1515/crll.2001.080),
every index above 30 has a primitive divisor, so p≤13.

For checking this short range the following plain integer
enumeration gives precisely (j,p,M)=(2,5,3),(3,3,3),(4,3,5).
For sign e in (3), M divides 2^(jk)−e by taking the
constant term. If that difference vanishes, j=0,e=1 and
S_p(M)≡1−pM modulo M² forces M|p.

```python
for j in range(5):
    for p in (3, 5, 7, 11, 13):
        k = (p-1)//2
        for e in (-1, 1):
            bound = 2**(j*k)-e or p
            for M in range(2, bound+1):
                if bound % M or 4*M <= 2**j or (j and M % 2 == 0):
                    continue
                a, b = 2, 1
                for n in range(2, p+1):
                    a, b = b, (1 if n % 2 else 2**j)*b - M*a
                if b == e:
                    print(j, p, M)
```

This proves (1).

## Squares and the actual levels

Suppose now that C is even. For N even and b=m mod N,
b is odd. If α/2^b is a square then α/2 is a square.
If α/2^b is negative four times a fourth power then −α/2
is a square. In either case C=4n² where n is the positive
integer norm of a square root of ±α/2. Indeed the norm is
rational with square C/4, so 2n is integral and necessarily
even since C is even. The squared trace of that square root is
±2+2n, an even rational square which is an integer. It is
therefore 4r² for integral r. Thus n=2r²∓1 is odd, giving
precisely the necessary shape claimed above.

At the restart ν₃(x²−4x+7)=1 by [Graph19](Graph19.md).
Write the prime at a step as (x²−4x+C)/B. Initially 3|B,
and at an odd exponent the next candidate constant is C+B.
The new denominator is B times the even cofactor of the successor
by its selected prime. Thus all constants remain 1 modulo three
and every denominator is divisible by three. Moreover ν₂(B)=ν₂(C)
since m is larger than all the small coefficient bit lengths
at any fixed stage. Hence the 2-orders of the constants increase
strictly. The first new constant is even and at least ten, so
only 16 in (1) can apply. The binomial criterion now gives
irreducibility on every required subdivision apart from the two
stated levels. As in Graph18 the field and tightness hypotheses
give one prime of the entire rate. Distinct constants give
distinct primes by the polynomial description. Consequently
a run that has passed the two levels cannot persist with odd
exponents forever under bounded tight radical.

In fact the exceptional constant 16 cannot occur when 3|m.
Every increment is a multiple of the first B and ν₃(B)=1.
Since 16−7=9 the initial B would have to be 3. The next
constant would then be 10 with denominator B₁ a multiple
of six. The numerator x²−4x+10 is divisible by seven since
x≡1 modulo seven. Its selected prime is large, forcing seven
into B₁, already too large to reach 16. Thus the whole odd
run has just one possible loss level.

At the first new constant C=7+B we can sharpen this. Every
prime dividing B other than 3 is 1 modulo three, since it is
odd and divides (x−2)²+3, so −3 is a square modulo it.
As ν₃(B)=1, B≡3 modulo nine and C≡1 modulo nine. This
rules out 16. In the square test n=2r²+1 is impossible too:
3∤n forces 3|r and C≡4 modulo nine. For n=2r²−1 the
remaining condition is r²≡7 modulo nine, by direct reduction.

## Returning immediately to an even exponent

Let F=X²−AX+C where A is a signed power of two divisible by
four and B,C are positive odd integers. For T≡3 modulo eight
positive, consider

    F(2^b Z^N)²+B² T.                                                (4)

Assume 3 divides m, b=m mod N. This is irreducible for every
N≥1. In particular with A=4,C=7 and an exponent twice odd
at F(x)/B the selected prime supplied via its square plus one
has rate twice the starting rate by Graph19. If its exponent
is odd, the next numerator is (4) with T=1+2d, d the odd
cofactor after removing that prime and 2. Since d≡1 modulo
four, the whole doubled rate persists again.

To prove this, put W=√(−T), K=ℚ(W). At two K is unramified
quadratic because −T≡5 modulo eight. The norm C²+B²T has
2-order exactly two, so ν₂(C−BW)=1. Thus a root α of
F(X)=BW has order 1/2 by the equation. It gives the full
degree four and the local residue field remains 𝔽₄. This
excludes squares and the negative-four obstruction after
division by 2^b. If 3|N, then 3|b so 1−2b is not divisible
by three, excluding cubes.

For p≥5 repeat the trace calculation of Graph19 with K
imaginary quadratic. The only change is the residue field of
order four. The complementary factor in the odd power sum
still has its asserted order, since the ratio of β and β'
reduces to a p-th root of unity (α and α' have the same
residue ratio one as their sum has order at least two).
This root is necessarily one since p≥5. Thus the same
normalised trace proof gives

    (p−1)r < p+2r−2,       r=ν₂(A)−1/2 ≥ 3/2.

Here the strict sign follows from the strict archimedean
inequality for nonreal t, where |z|>|1−z|>0 and p>2.
It is impossible even at p=5,r=3/2. The binomial criterion
proves (4).

**Checks.** The enumeration above returned the three displayed
triples. SymPy verified all 144 instances of (4) with
(A,C,B)=(4,7,3),(−8,7,3),(16,7,15), T=3,11,19,27,
m=3,9 and N from 1 through 6. These arithmetic checks do
not verify the field or height hypotheses.

The polynomial result does not yet rule out the exceptional
square shape on the odd run. Nor does it iterate after a
new coordinate change or after an unrestricted run of higher
degree factors.

## Even the permitted square loss leaves a quarter

At the remaining exceptional level C is even, greater than eight,
1 modulo three and of 2-order two. Thus it is not in (1). For
any N,b as above, the substituted quadratic has an irreducible
factor of degree **at least N/2**, a quarter of its degree 2N.

Here is a general reason. Put K=ℚ(α), an imaginary quadratic
field, δ=α/2^b, N=2^k M with M odd. Over K the binomial
Y^(2^k)−δ has some root y of degree at least 2^k/4.
This is immediate for k≤2. Otherwise label its roots by
integers modulo 2^k using multiplication by a fixed primitive
2^k-th root of unity. The Galois action in the splitting field
is by affine permutations j↦vj+c. The available slopes are
the automorphisms of the dyadic roots of unity fixing their
field's intersection with K. If this intersection is ℚ(i)
take v=5. Otherwise take v=3: the only other possible
nontrivial intersection is ℚ(√−2), fixed by 3. Indeed the
three quadratic subfields are generated by i, √2 and √−2
by the unit group modulo 2^k, and K is imaginary.

Both slopes have order 2^(k−2) by repeated squaring.
For a lift of the chosen slope to an affine permutation take
j=0 or 1 so that (v−1)j+c has 2-order at most ν₂(v−1).
The two values differ by v−1. If its d-th iterate fixes j,
then 2^k divides

    ((v−1)j+c)(v^d−1)/(v−1),

so v^d≡1 modulo 2^k. This proves the claimed orbit bound.
The extension K(y)/K has degree a power of two since the
whole affine group has order a power of two. For every odd
p|M the polynomial Z^p−δ is irreducible over K by (1).
Thus y cannot be a p-th power in K(y), as otherwise a p-th
root of δ would belong to this extension of 2-power degree.
The binomial Z^M−y is therefore irreducible there. A root
recovers α and y, giving degree at least 2N/4 as required.

In the tight application a common refinement capturing all
but less than a quarter of the mark by visible primes now
forces one prime of rate at least w/4, by the last argument
of Graph19. The quarter does not require the retained
coordinate itself to have trace four.

**Further controls.** Exact polynomial factorisation checked
the quarter bound for C=4n² at n=7,17,31,49 and m=9,27,
with N=2,4,6,8,12,16,24,32. All 64 checks passed.
