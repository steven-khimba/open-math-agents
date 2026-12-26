# A finite field criterion for mixed chains of arbitrary order p

Use the conditional field, radical and height hypotheses of
[Orders16](Orders16.md). The following test concerns an odd prime
p≥5. It is finite and uses only p, independently of the length
of any chain or the powers of two in any exponents. It works
in particular for **5, 11 and 19**. No assertion that infinitely
many primes pass the test is needed or proved.

For each passing p, let a=ν₂(n)→∞, with a odd or divisible by
four. Delete any fixed number k of odd prime bases of n whose
exponents are divisible by p. The remaining log₂ radical is at
least (1−o(1))a in either of the following regimes:

* the least odd prime divisor of a tends to infinity;
* ν_p(a) tends to infinity and the least odd prime divisor of a
  other than p tends to infinity.

As usual an empty minimum is infinity. In the second regime
bounded tight radical requires infinitely many distinct primes
whose exponents are prime to p. A fixed odd multiplier M may be
removed from a in these hypotheses at cost of replacing one
by 1/M in the bound. Thus for instance a=11^j or 19^j is
covered. In the first regime one can impose the bounds
separately for every passing prime. The deleted sets must each
use one fixed divisor p of the exponents.

## The finite test

Put n₀=p−1, S=2^ν₂(n₀), P=Φ_{2p}. Require 2 to have order
n₀ modulo p, so p≡3 or 5 modulo eight. For a finite-field
polynomial write its degree set for the proper positive
subset sums of its irreducible factor degrees, allowing
multiplicities. At two compute the degree set A of P(Y)−z
over the field of 2^n₀ elements for z of order p. This is
independent of z by the order assumption.

1. For p≡3 modulo eight require no even degree in A. For
   p≡5 modulo eight require no multiple of four in A.
2. Set h*=2 in the first case and h*=1 in the second.
   Let B=A in the first case and take only even members
   of A in the second. For each sign c=±1 separately, intersect
   B with the degree sets of P(Y)−cz over the field of
   3^f elements as z ranges over the primitive 2h*p-th roots,
   where f=ord_{2h*p}(3). Require the intersection empty.
   Here 2h*p denotes 2 times h* times p.

One can stop an intersection as soon as it becomes empty.
For p=5 the first reduction has degrees 1,3 and B is empty.
For p=11,19 the two reductions below suffice. In each row
the first list is at two and the second is one choice at three.

    11      1,9         3,7
    19      3,15        1,4,6,7

Both signs are covered because negation permutes the primitive
4p-th roots. The second list for 19 has no subset of sum
3 or 15. Reproduction in PARI/GP follows at the end.

## Why this test handles all terminal orders

The maps and starts are those in Orders16 with P as above.
Use q_j^h_j as input to P whenever p divides the row exponent,
h_j its 2-part, and cofactor J_j after extracting a prime of
full rate. Every growing recipient is one modulo p. Since

    P(Y) ≡ (Y+1)^(p−1) mod p,

we have J_j≡1 modulo p except possibly initially, when the
first input may be −1 modulo p. In that case J₀=pj₀ with
j₀≡1 by expanding P(−1+pt). This is only possible for h₀
strictly below S. No J is divisible by three, since P takes
nonzero values at 0,1,−1 modulo three.

For the unbounded p-part case use the monomial starting
variable X=2^w with w=a/p^(j+1) at fixed j and the first
mark P(X), as in Orders16. Then J₀≡1 modulo p: for p≡5
modulo eight the exponent of 2 giving −1 must be 2 modulo
four, and for p≡3 it must be divisible by the odd integer
(p−1)/2>1 prime to p, excluded by roughness. For the other
case use the linear start (X+1)/D₀, X=2^a. These formulas
use a/M in place of a when removing a fixed multiplier.

At the next mark take ζ primitive of order 2hp where h
is the terminal 2-part. Let K=ℚ(ζ), x_i=ζ and invert

    P(y_j)=J_j x_{j+1},      x_j^h_j=y_j.

Consider the first P inversion when J_j≡1 modulo p. At two,
the residue field of K has degree n₀ and ζ reduces to order p.
Hence any proper factor over K has degree in A. At p let z
denote the reduction of ζ, of order 2h. The reduced equation
is (Y+1)^n₀=z. When h≥2 and h≠h* the order of the residue
multiplicative group has 2-part exactly 2h: this follows by
successively squaring p, starting with ν₂(p²−1)=3, or for
h=2,p≡5 directly over the prime field. Any residue root
requires an extension of degree divisible by S, by the
order of Y+1. When h=1 the analogous degree requirement is
two: raising an element of the prime field to n₀ cannot
give −1, and any odd extension preserves the 2-part.
Thus test 1 suffices except possibly at h=h*. There the
remaining degrees are in B and reduction at three eliminates
them by test 2 since J_j is a unit. Varying the prime above
three realises all primitive roots up to Frobenius. This
proves irreducibility of the first ordinary inversion.

## The common norm for all later inversions

For every h, one can choose a prime of K over p where the
finite-field norm of 1−z to the prime field generates its
multiplicative group. For h=1 the norm is 2. For h=2 in
the case p≡3 modulo eight, the norm from the quadratic
residue field is also 2. In all other cases h≥2 the residue
degree is f=h/2.

* For p≡5 modulo eight the norm is 1−z^f. Indeed the f
  conjugates form a full coset by μ_f. Here z^f ranges
  over the two square roots of −1, say ±i. The candidates
  1±i have product 2, so one is nonsquare. Each square
  (1±i)²=±2i generates the full odd part of the group
  after projecting away the 2-part, by the assumption on 2.
  Thus the nonsquare choice is primitive.
* For p≡3 modulo eight and h≥4 first norm to the quadratic
  residue field, obtaining 1−u with u=z^(f/2) a primitive
  eighth root, by the same coset argument. Then u has norm
  −1 and trace t with t²=−2. The norm sought is −t.
  Both signs occur and one is nonsquare since −1 is
  nonsquare. The odd part is again full by the square identity.

All residue choices used here are allowed by conjugating ζ.
Consequently any element whose norm to K reduces to 1−z
is a non-l-th-power in at least one of the residue fields
above this prime, for each prime l|n₀, provided the extension
is unramified there and the element is integral. Indeed the
product of the residue norms would otherwise be an l-th
power. The chosen prime upstairs need not be the same for
the different l. For a common binomial irreducibility test
we give a global argument below.

For a later ordinary inversion, let V(x)=ζ describe the
already inverted composition, x=x_{j+1}. Its degree is even
and its leading coefficient, V(0) and V(1) are all one modulo
p. The norm of J_j x to K therefore reduces to 1−z.
All preceding inversions were unramified above p: the maps
(X^h_j+1)^n₀ have only zero and one as possible finite
critical values modulo p, both mapping to one. In particular
the residue field test is valid. However a separate exclusion
of each prime l by reduction need not by itself prove the
whole polynomial irreducible. Here the local factorizations
give the stronger statement required: modulo the chosen
prime for l every factor of (Y+1)^n₀−J_j x has degree
divisible by l^ν_l(n₀). Indeed the ground field has size Q
congruent to one modulo n₀. A non-l-th-power element has
full l-part of its order in that field, so a root requires
ν_l(Q^d−1)≥ν_l(Q−1)+ν_l(n₀) for an extension of degree d.
For odd l, or l=2 and Q≡1 mod 4, the increment equals ν_l(d)
by the binomial expansion. When Q≡3 mod 4 one needs only
even d since then S=2. Thus every global factor degree is
divisible by every prime power in n₀, proving full degree.

For the exceptional J₀=pj₀ use the uniformiser π=1−ζ_p and
substitute Y=−1+πZ in P(Y)−pj₀x₁, dividing by p.
The residue is 1−Z^n₀−x₁, since π^n₀/p reduces to −1 by
the cyclotomic equation. The norm of 1−x₁ reduces to 1−z
using V(1), or directly for x₁=ζ. The same degree argument
works. After an ordinary inversion the norm of y_j down to
the preceding field is 1−J_j x_{j+1}. Its norm to K also
reduces to 1−z by V(1), and thus it is nonsquare. The degree
to K is even so the nonsquare norm also excludes negative
four times fourth powers. This gives full degree h_j by
the binomial criterion. In the exceptional case the only
possible h₀>1 is two, handled below as in Orders16.

## Uniform dyadic and subdivision checks

Here are the changes needed to the dyadic proof of Orders16.
For the residues at two, zero and one map to one. All roots
inverting the chosen chain avoid both. The derivative of P
in characteristic two is (Y^(p−1)+1)/(Y+1)², so each
critical point other than one maps to one too. Thus every
P inversion is étale at the roots in use. The power inversions
are still dyadic. At an unramified stage one of the n₀
roots y has discrepancy one from its residue lift: their
sum and second elementary symmetric sum are both one, so
the sum of squares is −1, incompatible with all squares
agreeing with Frobenius modulo four. This is exactly the
argument giving nonsquareness for the exceptional y₀ in
Orders16. It also supplies all the uniformiser calculations
there, as these used only power inversions and étale maps.

At two the root α=D₀x₀−1 or α=x₀ is a unit and the
ramification indices are powers of two. At p in the monomial
case all J_j are one modulo p, so all maps are étale on the
chosen inverses. The discrepancy of ζ from its residue
lift has order 1/(p−1) and this order persists through the
inversions. A p-th power unit differs from its lift by
order at least p/(p−1). Thus no odd subdivision prime
survives: a prime dividing both N and b=w mod N can only
be p in the monomial case. When h≥2 the linear coefficient
test over K at two in Orders16 uses only that the odd
component of ζ is a nontrivial unit, and is unchanged.
The initial monomial mark when h=1 uses that K contains
no fourth roots of unity of order four, and b is odd or
divisible by four if 4|N. For the initial linear mark with
even b the Frobenius test for ±(1+D₀ξ), ξ primitive of
order p, works because the residue of ξ has degree n₀>2.

For h=1 with at least one preceding map, we detail the two
places in the proof where the quartic degree had been used.

* If all h_j=1, the completion is unramified and odd b
  suffices. For even b, if all conjugates of c y+d for
  y=y₀ and fixed odd c and integral d were squares, then
  σ(y)≡c y²+2d y+(d²−d)/c modulo four at all n₀ roots.
  Put s=n₀/2. The elementary symmetric sums of the y are
  one except e_{n₀}=1−J₀x₁. The coefficient of T^n₀ in
  ∏(1+yT)(1−yT) gives

      e_s(y²)=(-1)^s (1−2J₀x₁).

  Thus e_s of the proposed Frobenius values equals
  c^s e_s(y²) plus twice a prime-field scalar modulo four:
  every first-order correction has symmetric degree at most
  2s−1 and depends only on the earlier sums. This contradicts
  e_s(σ(y))=1 provided x₁ is outside the prime field, which
  it is since it avoids zero and one. This handles both
  signs of the linear or monomial root.
* For ramification two and odd b use (2) of Orders16. If
  the single square inversion is after a previous ordinary
  map, the ratio A/L as x₀ varies is a fixed nonzero scalar
  times (x₀+c)P'(x₀), c=0 or 1, on reduction. This
  nonconstant polynomial has degree n₀−1, so it cannot be
  constant on all n₀ roots. If the single square inversion
  is at index zero the start must be linear, since the
  monomial start has h₀=1. The required residues t²+t
  sum to zero. The actual residues of (y₀−t²)/2 sum to
  one by the same first and second elementary sums as in
  Orders16. As there a zero discrepancy modulo four can
  be treated by an unramified square root.

The remaining cases (even b with ramification and odd b with
ramification at least four) are precisely the uniformiser
argument of Orders16. This proves persistence under all
subdivisions relevant to the stated starts.

## Rates

Each successful step multiplies the rate by (p−1)h_j, coprime
to p, which is enough in place of a power of two. For the
unbounded p-part case use the starts P(2^(a/p^(j+1))) with
rates (p−1)/p^(j+1). The p-orders therefore remain distinct.
Now the simultaneous charge and stopping proof of Orders16
applies verbatim, including rational specialisation of the
pointwise arguments. All geometric caveats there remain.
The criterion is sufficient only and does not establish
escape from an arbitrary changing set of exponent divisors.

## Finite field reproduction

The following PARI/GP loop reproduces the degrees. The two
choices at three run through representatives from both
Frobenius orbits for the indicated primes, so their order
may interchange with the finite-field generator.

```gp
{
  forprime(p=5,19,
    if(!setsearch([5,11,19],p),next);
    n=p-1; P=polcyclo(2*p,x);
    g=ffprimroot(ffgen(ffinit(2,n)));
    z=g^((2^n-1)/p);
    print(p," at 2 ",apply(poldegree,factor(P-z)[,1]));
    if(p>5,
      m=4*p; f=znorder(Mod(3,m));
      g=ffprimroot(ffgen(ffinit(3,f)));
      z=g^((3^f-1)/m);
      print(p," at 3 ",[apply(poldegree,factor(P-z^j)[,1])|j<-[1,7]])
    )
  )
}
```

The observed degree lists at two were [1,3], [1,9], [3,15].
At three the respective pairs for 11 and 19 were [1,9] with
[3,7], and [3,15] with [1,4,6,7]. These are exact checks
of the finite tests, not of the conditional height arguments.
