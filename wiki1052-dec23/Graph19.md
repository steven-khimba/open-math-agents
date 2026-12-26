# An archimedean obstruction after changing the quadratic coordinate

Consider the surviving branch X²−4X+7 of [Graph18](Graph18.md).
It does not have roots at separate dyadic orders zero and positive
order. Nevertheless **every next even shift retains its entire
rate under every subdivision**, by the following pointwise result.

Let A be a nonzero signed power of two with ν₂(A)≥2. Let B,C
be positive odd integers. Suppose ν₃(B)=1, A≡1 modulo three
and C≡1 modulo three. For every power of two h≥2 and arbitrary
b≥0,N≥1 the polynomial

    ((2^b Z^N)²−A(2^b Z^N)+C)^h + B^h                            (1)

is irreducible over ℚ. This statement has no assumptions on
the prime divisors of N or b.

In particular in the genuine split B₀=3,d=1 of Graph18,
suppose the retained prime has the form q=(x²−4x+7)/B with
x=2^m, m odd. Then B is odd and ν₃(B)=1: at x≡−1 modulo
three the polynomial has value 12 modulo nine by its derivative
at −1. Here q is larger than three. For the conditional visible
prime argument B is an integer because the large prime divides
the numerator. Its log is negligible by the full rate.
If the exponent of q is even, h its 2-part, the tightness and
factorisation hypotheses of Graph17 now force a single prime
of rate hw from q^h+1, where w is the starting rate. Thus
an arbitrarily large dyadic exponent does not lose rate on
this restart.

## The local places

Write K=ℚ(ζ), ζ primitive of order 2h, and let

    α²−Aα+C=Bζ.

The discriminant has order one at three, since A²−4C vanishes
modulo three and ζ has nonrational residue there. The extension K
is unramified at three. Consequently L=K(α) has degree two over
K and ν₃(α+1)=1/2 by the quadratic formula. In particular
α/2^b cannot be a cube: if it were, the distance of its cube
root from the appropriate sign would have order at least 1/2,
forcing ν₃(α/2^b±1)≥3/2 for that sign. The actual order
is 1/2 since 2^b is rational and α+1 has order 1/2.

At two, ν₂(C−Bζ)=1/h hence ν₂(α)=1/(2h) by the quadratic
equation. The full degree 2h is the ramification index, and
the residue field is binary. This rules out squares and negative
four times fourth powers of α/2^b. The binomial criterion leaves
odd primes p≥5, now without a unit place at two.

## Dividing by the trace

If α/2^b is a p-th power, take 0≤j<p with j≡−b modulo p
and β in L with β^p=2^j α. It is integral. Write a prime
on β or α for the conjugation over K. Put

    s=β+β',      t=ββ'/s²,       z=β/s,
    S=z^p+(1−z)^p=2^j A/s^p.

The nonzero algebraic integer s divides 2^j A in K by the
odd power sum identity. It therefore has no prime divisor
outside two. As β and β' have equal order and their ratio
reduces to one, factoring their p-th power sum gives

    ν₂(s) = j+ν₂(A)−(p−1)ν₂(β) = ν₂(β)+r,
    r = ν₂(A)−1/(2h) ≥ 7/4.

Indeed after dividing the complementary factor by (β')^(p−1)
the reduction is a sum of p units in the binary field.
Consequently

    ν₂(t)=−2r,       ν₂(S)=−(p−1)r.

For y in K let M(y) be the geometric mean of its absolute values
over all embeddings. Total ramification and absence of other
finite divisors give M(S)=2^(−(p−1)r). Moreover t is nonreal,
since

    t^p/S² = (C−Bζ)/A²,

and S is a rational polynomial in t by the symmetric power sum
identity. The norm of t−bar(t) has no odd denominator, and its
dyadic valuation divided by h is at least −2r. Complex
conjugation commutes with every embedding of K, so

    M((t−bar(t))/(2i)) ≥ 2^(−1−2r).

## The archimedean estimate

In any complex embedding choose z over t with Re z≥1/2,
interchanging z and 1−z if needed. Write 2z−1=u+iv.
Then u>0, 2|Im t|=u|v|, and |z|²−|1−z|²=u. Hence

    |S| ≥ |z|^p−|1−z|^p ≥ u|z|^(p−2)
        ≥ 2^(2−p)u(1+v²)^((p−2)/2) ≥ 2^(3−p)|Im t|.

Taking geometric means gives

    2^(−(p−1)r) ≥ 2^(2−p−2r),

or (p−1)r≤p+2r−2. This fails for p≥5 and r≥7/4,
proving (1).

## Arbitrarily many even inversions, with controlled splitting

Now allow A to be any nonzero integer divisible by four,
retaining A≡C≡1 modulo three and all previous assumptions on
B,C. Write a₀=ν₂(A), L₀=|A|/2^a₀. Use the polynomials

    F₀=(X²−AX+C)/B,      F_{i+1}=(F_i^h_i+1)/(2D_{i+1}),

where every D_i is positive odd and h_i a power of two ≥2.
Fix a final index k. Put D=∏_{j=0}^k h_j. For **all** b≥0,
N≥1, the polynomial F_k(2^b Z^N)^h_k+1 has a rational
irreducible factor of degree at least

    2DN / (8D+2 log₂ L₀)^(1/6).                                    (2)

The coefficients of the polynomial tower may vary arbitrarily.
The direct result above is stronger for one inversion and L₀=1.

### The two local computations

Solve the inverse tower down to W=F₀(α) exactly as in
[Graph15](Graph15.md). Then K=ℚ(W) has degree D, is totally
ramified at two, and δ=ν₂(W−1) lies in (0,1) with reduced
denominator D. At three K is unramified with W of nonrational
residue. Thus the discriminant of X²−AX+C−BW has order one
at three. The two roots α,α' have ν₃(α+1)=ν₃(α'+1)=1/2.
At two ν₂(C−BW)=δ, so both roots have order δ/2. The field
L=ℚ(α) has degree 2D and is totally ramified at two. In
particular α/2^b is neither a square nor a cube by the same
local tests as before.

### A bound for composite powers

Suppose α/2^b is an n-th power in L, n≥2. Then gcd(n,6)=1.
With n replacing p, take β^n=2^j α, 0≤j<n as before. Use the
same s,t,z,S with W replacing ζ and r=a₀−δ/2>3/2. Put g
equal to the D-th root of the odd part of |Norm_{K/ℚ}(s)|.
The dyadic trace computation works for arbitrary odd n and gives

    ν₂(t)=−2r,       M(S)=2^(−(n−1)r) L₀/g^n.

Now K may not be abelian, so taking the norm of the imaginary
part is unavailable. Instead t generates K, since S is a
rational polynomial in t and

    W=(C−A² t^n/S²)/B.

In particular every conjugate t_j is nonreal as K contains i.
Let P=∏_{j<l}(t_j−t_l)² be the nonzero rational discriminant,
and write U_j=max(1,|t_j|). At two the order of P is at
least −2rD(D−1). At odd primes, t_j is the quotient of an
algebraic integer by s_j², where s_j is the corresponding
conjugate of s. Clearing the two denominators in each squared
difference costs at most 4(D−1) copies of the norm of s.
Thus

    |P|^(1/D) ≥ 2^(−2r(D−1)) g^(−4(D−1)).

At infinity, take conjugate pairs first, then bound all
remaining differences by 2U_j U_l. This gives

    |P| ≤ 2^(D(D−1)) ∏_j |Im t_j| U_j^(2(D−2)).

In the earlier archimedean argument |z|≥√|t| and |z|≥1/2,
while u|z|≥|Im t|. Hence

    |S_j| ≥ 2^(3−n) |Im t_j| U_j^((n−3)/2).

If n≥4(D−1), the U_j exponents suffice and the factors in g
can be discarded since g≥1. Multiplying and taking logarithms
gives

    (r−1)n ≤ (1+2r)(D−1)+r−3+log₂ L₀.

As r>3/2 this proves n≤8D+2 log₂ L₀. For smaller n this
already holds. In particular the bound controls a whole
composite divisor, not just its individual prime factors.

### Keeping a large irreducible factor

Let n be the largest divisor of N for which α/2^b=γ^n in L,
allowing n=1. Take a primitive n-th root ξ. Every odd
cyclotomic field is unramified at two and hence disjoint from
L since the latter is totally ramified there. In particular

    [L(ξ):L]=φ(n).

Over L(ξ) the polynomial Z^(N/n)−γξ is irreducible. Indeed
the dyadic order of γξ in the local integral normalisation is
odd, excluding the even obstructions. If an odd prime p|N/n
gave a p-th power, adjoining the odd roots of unity of order
np would make γ a p-th power. But γ is not a p-th power in L
by maximality of n. A p-th root generates a degree p extension
of L by the binomial criterion. Inside an abelian cyclotomic
extension this extension would be normal and would contain
the p-th roots of unity. This is impossible since p−1 does
not divide p, by the same disjointness argument.

A root of this final binomial recovers α and ξ, so has degree
2DN φ(n)/n. For each prime p≥5 one has 1−1/p≥p^(−1/6)
by checking p=5 and monotonicity. Hence φ(n)/n≥n^(−1/6),
which proves (2).

## Meaning for a stopped path

Use the tightness and external field/height assumptions of
Graph18. Start with a visible quadratic prime of rate w written
as F₀(x) with x=2^m and all fixed-stage coefficients of
negligible log size. Suppose L₀ is bounded, in particular on
the branch X²−4X+7. As long as each preceding even shift has
gone to one prime up to a cofactor of negligible log, the next
even shift, **including the first one that splits**, pays at
least

    wD/(8D+2 log₂ L₀)^(1/6)

to one prime, using a fixed upper bound on L₀ in this formula.
Indeed the unsubdivided terminal polynomial is irreducible
by its full degree 2D and has nonzero constant. The marked
line gives its entire radical rate Dw. By tightness capture
all but an arbitrarily small fixed rate by finitely many
visible prime factors, including their common remaining
cofactor in the polynomial factorisation on a common binary
subdivision as in Rotation9. The prime factors are irreducible
on this subdivision (a proper factor would have positive
rate and small denominator). The remaining cofactor has
degree fraction smaller than the fraction in (2), hence
cannot contain its guaranteed factor. This proves the claim.

The rate lower bound grows at least as a constant times
D^(5/6)w for bounded L₀. It does not assert that the selected
child after such a split is another full tower polynomial.
A restart at arbitrarily many nontrivial splits or with
unbounded odd trace remains open.

**Checks.** SymPy verified direct irreducibility for
(A,C,B)=(4,7,3),(−8,7,3),(16,7,15), h=2,4,8,
N=1,2,3,5,6 and b=0,1, in all 90 cases. These controls
do not establish the analytic bounds or geometric inputs.
