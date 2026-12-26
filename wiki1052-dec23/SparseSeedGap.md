# A growing square-root gap from one sparse complementary factor

Let n be unitary perfect, a=ν₂(n) and F=2^a+1. Use binary logs.
Fix δ>0 and K≥1. Suppose that for some prime p dividing F,

    P=p^ν_p(F) ≥ 2^(δa),          popcount(D)≤K,      D=F/P.

Then, uniformly as a grows,

    (log n − 3a)/√a → +∞.                                         (1)

There is no bound on path count, on the number of primes in F,
on multiplicities or on the number of children of p. Equivalently,
for log n≤3a+C√a every seed power carrying a fixed proportion of
the binary output has a complementary factor whose binary weight
tends to infinity. The argument also permits D to be a sum of at
most K terms c_i 2^u_i with nonnegative integral u_i and positive
integer c_i of log size O(√a) whose primes outside some fixed set
contribute o(√a) to log c_i, counted with multiplicity. In fact
one may take P=A/B where both A and B have such representations
with u_i=O(a). For the original statement take A=F and B=D.

**Two seed primes.** In particular (1) holds whenever F has at most
two distinct prime factors and a is not a power of two. It also
holds for prime F. For bounded ω(F), §5 shows that near equality
requires two large prime powers at each large order, including
order 2a. The two-prime Fermat case with two large factors of
growing binary weight is left open.

The proof strengthens the circular-gap argument in
[SparseComplement](SparseComplement.md) by combining a divisibility
count for large exponents with Xiao's almost S-unit gcd theorem for
bounded exponents. It uses no abc or Vojta hypothesis.

## 1. Many children in one range

Suppose on a sequence that log n≤3a+C√a. Write R=√a and m for
the number of odd primes of n. Then m=O(R) by
[GeneralPayment (1)](GeneralPayment.md). Indeed if m/R→∞ then
log(m²/(a+1))→∞, so the positive term dominates both m and R.
Even the elementary version without the prime sieve suffices.

Let S be the seed primes dividing F and T the other odd primes
of n. For odd primes r of n put X_r=r^ν_r(n), t_r=ν₂(X_r+1),
h_r=(X_r+1)/2^t_r and b_r=(r+1)/2^t_r, an integer.
The [exact size identity](ScaleDensity.md#exact-size-identity-and-a-growth-alternative)
gives

    V=(∏_S X_r)/F,      H=∏_T h_r,         log(VH)=O(R).

Assign each r in T to any odd supplier of one copy of r.
Then h_p=U∏q with q running through the distinct assigned
children of p. Multiplying the unassigned remainders over
all odd suppliers gives V ∏_T(X_r/r), of log size O(R)
because X_r/r≤2h_r. Since b_r≤h_r we have

    log U + Σ_q log b_q = O(R).

Write p^f=X_p=P w with w dividing V. As t_p≤2 by the seed
order obstruction, and log q≤t_q+log b_q,

    Σ_q t_q ≥ δa−O(R),        q | w A + B.                         (2)

The divisibility follows by multiplying X_p+1 by B.

For one child write t=t_q and b=b_q, so q=b 2^t−1. The
positive integer in (2) is a sum of at most J=2 max(K,2) terms
c_i 2^u_i with log c_i=O(R) and 0≤u_i≤a′, where a′=O(a) is
their maximum. Its exponent residues modulo t
have a cyclic gap of length at least t/J. Rotate by a shift
0≤s<t so that all residues are at most t−t/J. Multiply
by 2^s b^L with L=⌊(a′+s)/t⌋ and use b 2^t≡1 modulo q. The result
is congruent to the positive multiple of q

    Σ_i c_i 2^((u_i+s) mod t) b^(L−⌊(u_i+s)/t⌋).

Comparison with q≥2^(t−1) gives t/J≤O(R)+(a′/t+1)log b,
hence

    t ≪ R(1+√(log b)).

Since Σ log b_q=O(R), the children with log b_q>B contribute
O(a/√B) in total for B≥1. Fix B large enough that their loss
is at most δa/4. The children with t_q<ηR also contribute at
most δa/4 for sufficiently small fixed η, since m=O(R).
By (2), after extraction there is one fixed b such that

    ≫ R distinct q=b 2^t−1 divide p^f+1,         ηR≤t≤C₁R.         (3)

Here C₁ is fixed. Each t occurs only once for this b.

## 2. A growing exponent cannot supply this many primes

If f is even then every odd prime dividing p^f+1 is 1 modulo 4,
impossible in (3). Suppose f tends to infinity through odd values.
For every q in (3) write ord_q(p)=2d. Then d divides f and q
divides p^d+1. The ones with d≤f^(1/3) have combined log size

    ≤ Σ_{1≤d≤f^(1/3)} log(p^d+1) ≪ f^(2/3) log p = o(a),

since f log p≤log n. Therefore ≫R distinct t in (3) have
gcd(f,b 2^t−2)≥d>f^(1/3).

In fact the mean of log gcd(f,b 2^t−2) for 2≤t≤C₁R is
o(log f). For each prime power l^j dividing f, the condition
l^j | b 2^t−2 either fails identically or picks one class of t
modulo ord_(l^j)(2). Its mean contribution to the log gcd is
at most

    log l · (1/ord_(l^j)(2)+O(1/R)).

For any fixed cutoff M the terms with l^j≤M have bounded total.
For the others use ord_(l^j)(2)≥log(l^j+1) and sum the log l
weights to at most log f. Let M grow after passing to the limit.
This proves the mean estimate and contradicts (3).

## 3. An almost-unit gcd obstruction for bounded exponents

Now f is bounded, so log p≫a. Since log w=O(R) we have w=1.
Use any one of the q in (3). The positive multiple in §1 is
a sum of a bounded number of positive integers y_i, each of
log size O(R). Outside some fixed finite set S of primes their
prime factors contribute only o(R) to each log. This uses
L=O(R), fixed b and the support hypothesis for the c_i.
Enlarge S to include 2, the primes of b, and the infinite place.
We have

    x=b 2^t,      x−1=q prime,    q | Σ y_i,     log q ≫ R.

We prove these conditions impossible. The argument below addresses
the exceptional varieties in [Xiao, Theorem 1.3](https://arxiv.org/pdf/2110.01751#page=2).
For two nonconstant coprime polynomials, at least one nonzero at
the origin, this theorem bounds the log gcd on almost S-unit tuples
outside a proper closed subset by any prescribed positive multiple
of the maximum coordinate height. The allowed height outside S is
a sufficiently small proportion of the total height. Here the
former is o(R) and the latter is of order R.

### Separating large and small variables

Pass to a subsequence so that the logarithmic height divided
by R has a limit for every Laurent monomial in x and the y_i.
This is possible by boundedness and diagonalisation. Modulo
sequences of height o(R) the multiplicative group generated by
these sequences is free abelian of finite rank, since heights
scale exactly under powers. Choose a basis z₁,…,z_r such that
the class of x is d times the first basis vector, d≥1. Replace
z₁ by 2^⌊t/d⌋, representing the same class, and fix t mod d by
extraction. We now have

    x=c z₁^d,      y_i=u_i ∏_j z_j^m_ij,

with fixed positive integer c, positive rational u_i of height
o(R), and integer m_ij. Every z_j has height O(R), with height
outside S of o(R). Every nontrivial Laurent monomial in the z_j
has height ≫ R, with constant depending on the monomial.

By a further diagonal extraction every rational polynomial in
the u_i either vanishes eventually or is eventually nonzero.
They therefore generate a field K over ℚ in sequences modulo
eventual equality. Every element has height o(R) on evaluation.
Take a transcendence basis v from the u_i, so that K is finite
over ℚ(v).

### Avoiding proper closed subsets

The tuples (z,v) eventually avoid every fixed proper closed
subset of the torus. It suffices to check polynomials over ℚ
since the tuples are rational. A polynomial relation groups
into terms a_j(v) z^j at distinct multi-indices, each nonzero
coefficient having height o(R). If such a relation occurs
infinitely often, take a rational linear relation supported
on as few of these terms as possible along a subsequence.
Absorb the rational scalars. Two terms are impossible by
the lower height bound on their ratio, even after allowing
o(R) for the coefficients.

For clarity, with k≥3 remaining terms w₁+…+w_k=0, apply the
ordinary Subspace Theorem to W=(w₁,…,w_(k−1)). At each place
in S take the k−1 independent forms obtained by omitting the
largest of the k terms in local absolute value. There are only
finitely many choices. Since each term has height outside S of
o(R), the product formula gives

    ∏_{s∈S} ∏_{forms L at s} |L(W)|_s = exp(o(R)) / H(W),

where H is multiplicative projective height. Indeed the full
product over all k terms is exp(o(R)) and the omitted factors
multiply to H(W) exp(o(R)) by the triangle inequality and
the negligible contribution outside S. Also log H(W)≫R by
the ratio bound. Upon division by the product of the local
sup norms to power k−1 this is at most H(W)^(−(k−1)−1/2)
eventually. The Subspace Theorem gives a nontrivial rational
linear relation among the first k−1 terms infinitely often,
contradicting minimality. This proves avoidance.

### Removing algebraic relations among coefficients

In K[Z] clear Laurent powers by a monomial and write

    A(Z)=Z^h Σ_i u_i Z^m_i,       B(Z)=c Z₁^d−1.

The polynomial B is irreducible over ℚ. A rational factorisation
into two nonconstant factors would evaluate at the growing
integers z₁ to two numbers of unbounded magnitude with bounded
denominators whose product is prime. Clearing denominators
and using primality precludes this.

It remains irreducible over K. In fact every element of K
algebraic over ℚ is constant rational, since its evaluations
are rational roots of one fixed polynomial and the field has
no zero divisors. Coefficients of monic factors of B would be
algebraic over ℚ. Also B does not divide A, since evaluating
at Z₁=c^(−1/d) and all other Z_j=1 gives a strictly positive
number for each sufficiently late evaluation of the u_i.
Equivalently one can divide by B in K[Z] and specialise the
proposed zero remainder.

Take the norm of A from K to ℚ(v), treating Z as indeterminates,
and clear coefficient denominators to get G(Z,v) over ℚ.
This is coprime to B. Indeed multiplication by A modulo B
over the field of fractions of ℚ(v)[Z]/(B) is invertible
after adjoining K, by the irreducibility just proved and the
nonzero remainder. Thus its determinant is nonzero modulo B.
Clearing denominators in v does not change this property.
Coprimality persists over the algebraic closure by conjugation.

Moreover G=A·J for a polynomial J over K in Z, by the
characteristic polynomial of multiplication by A. The
coefficients of J have height o(R), so their denominators
are prime to q for large R. All z_j are q-units since their
height outside S is o(R) and log q≫R. Consequently q divides
G(z,v), as it divides A(z). A constant G would already be
impossible. Otherwise B(z)=q and Xiao's theorem applied to
B,G contradicts log q≫R, using the avoidance just proved.
This proves (1).

## 4. At most two seed primes

Suppose a=d u with d a power of two and u>1 odd. Set B=2^d+1.
For any prime l dividing u the alternating quotient

    (2^a+1)/(2^(a/l)+1)

has gcd with its denominator dividing l, and the shared copy
occurs only once by lifting. The quotient exceeds l for large a,
since with x=2^(a/l) it is at least 2x^(l−1)/3. Thus there is a
prime of F outside B. With at most two seed primes, B must be a
prime power and hence prime. Indeed an odd proper exponent gives
a nontrivial odd factor of B−1, and a square would require its
square root plus and minus one to be powers of two differing by
two, giving B=9, impossible.

Write b=B. By lifting, ν_b(F)=1+ν_b(u). We have ν_b(u)≤2.
For each i=1,…,ν_b(u) the factor

    (2^(d b^i)+1)/(2^(d b^(i−1))+1)

contains b once and, unless i=1 and b=3, exceeds b by the same
size comparison. Thus it requires another prime, different at
every such i by the gcd property. There is only one available.
The complementary factor for the non-b seed power is therefore
D=b^j with j≤3, of popcount at most six by expanding (2^d+1)^j.
Moreover log D≤d+1+log u≤a/3+O(log a), so (1) applies.

If F has just one prime divisor, D=1 directly. The stronger
[Fermat cofactor bound](FermatCofactors.md) applies when F or F/3
is prime. The argument here covers arbitrary multiplicities in
the two-prime case with non-dyadic a. It does not force a linear
gap above 3a or settle finiteness.

## 5. Two large primes at each large order

Suppose ω(F)≤s for a fixed s, and log n≤3a+C√a. For every fixed
η>0 and every divisor h of a with a/h odd and h≥ηa, the following
holds for sufficiently large a. There must be **two distinct**
primes of order 2h for the base 2, one whose exact power in F
has log ≫ a and another whose exact power in F has log ≫ √a.
Constants can depend on s,C,η.

Indeed [Zsigmondy's theorem](https://mathworld.wolfram.com/ZsigmondyTheorem.html)
applied to the exponents 2h for all divisors h with a/h odd gives
τ(oddpart(a))≤s+1, the possible exception being h=3. Thus there
are boundedly many factors on both sides of the identity

    Φ_(2h)(2) = ∏_{j | oddpart(h)} (2^(h/j)+1)^μ(j).

Its log is φ(2h)+O_s(1) ≫_s h. The equality follows by Möbius
inversion on the factorisation of 2^h+1 and the estimate follows
by expanding the logarithms. A prime l in this value has order
2k with h/k odd. For such a prime its valuation in Φ_(2h)(2) is

    Σ_{j | h/k} μ(j) (ν_l(2^k+1)+ν_l(h/(kj)))

by lifting. For k<h this is 1 if h/k is a positive power of l
and 0 otherwise. Thus the product of all such imprimitive parts
divides h. For k=h the valuation equals ν_l(F), since l≥2h+1
exceeds a/h for large a.

Choose the largest exact primitive prime power P in this value.
Its log is ≫ a since there are at most s primes. If the second
largest had log o(√a) along a subsequence, counting a missing
power as 1, the entire quotient Φ_(2h)(2)/P would have log o(√a).
Take A to be the product of the binomials with μ(j)=1, and B
the product of those with μ(j)=−1 times that quotient. Both
expand as bounded sums of positive terms of the required form.
Now P=A/B contradicts (1). The subsequence argument gives the
claimed uniform lower bound.

In particular a single primitive prime of order 2a suffices
for (1) whenever ω(F) is bounded. More generally the same proof
works whenever the number of distinct odd prime factors of h
is bounded, h≫a, a/h is odd, and Φ_(2h)(2) is a prime power
times a factor of log o(√a), with the prime primitive and the
power taken in full. No restriction on ω(F) is needed in this
last formulation.


## Finite checks

The following Python and SymPy check returned 197 primitive
prime powers and 431 tested rotations. It checks the integer
identities of §§1 and 5 for h≤100. The asymptotic arguments,
including the exceptional-set proof, are mathematical arguments
and have not been formally verified.

```python
from math import prod
from sympy import divisors, factorint, mobius, n_order

orders = rotations = 0
for h in range(1, 101):
    odd = [j for j in divisors(h) if j % 2]
    rows = {s: [0] for s in (1, -1)}
    for j in odd:
        s = int(mobius(j))
        if s:
            rows[s] += [i + h // j for i in rows[s]]
    A, B = (sum(2**i for i in rows[s]) for s in (1, -1))
    phi, rem = divmod(A, B)
    assert not rem and (2**h + 1) % phi == 0
    factors = factorint(phi)
    old = prod(p**e for p, e in factors.items() if n_order(2, p) != 2*h)
    assert h % old == 0
    for p, e in factors.items():
        if n_order(2, p) != 2*h:
            assert e == 1
            continue
        P = p**e
        assert (2**h + 1) % (P*p)
        orders += 1
        terms = [(1, i) for i in rows[1]] + [(phi//P, i) for i in rows[-1]]
        for q in factorint(P + 1):
            if q == 2:
                continue
            t = ((q+1) & -(q+1)).bit_length() - 1
            b = (q+1) >> t
            r = sorted({i % t for _, i in terms})
            g, end = max((v-u, v) for u, v in zip(r, r[1:] + [r[0]+t]))
            shift = -end % t
            L = max((i+shift)//t for _, i in terms)
            assert g*len(terms) >= t
            assert max((i+shift)%t for _, i in terms) <= t-g
            y = sum(c * 2**((i+shift)%t) * b**(L-(i+shift)//t) for c, i in terms)
            assert y > 0 and y % q == 0
            rotations += 1
print(orders, rotations)
```
