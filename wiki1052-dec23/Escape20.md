# A compulsory drop in the dyadic exponent on simultaneous cycles

Use the simultaneous-cycle alternative of [Escape19](Escape19.md),
with its choice q≡11 modulo 120. Write k=2^j=k_q, K=2^J=k_r
and M=8k/K. We may impose the following extra conditions after
reducing the constant c in that alternative.

* **Always** k/K ≫ log q. In particular every simple child
  paying q sends a multiple of K/4 copies, including those also
  paying r.
* If every child of r^K+1 paying only r has exponent at most
  two, then **k/K ≫ (log q)²**.
* Put L=log r and H=log q. In all cases L ≪ M⁴/H. With
  only the small exponents in the preceding case, L ≪ M²/H.
  In that case also L ≫ min(M,K) H.

All constants are absolute. The upper bounds are local. For the
first assertion we discard a set of bounded reciprocal weight
before the selection. This excludes every bounded ratio and a
growing range of ratios. It leaves larger drops possible.

## Reducing the product modulo r

The relevant no-path configuration from
[Escape19](Escape19.md#a-pure-power-of-q-at-the-triangle) has
K≥q^(1−ε), 0<ε<1/4, K≤4k and r>q^(1/4).
Call a factor s of r^K+1 pure if s+1=2q^a. These factors
are simple, with distinct a=(K/4)b, b positive integers.
Let B be the set of these b and N its cardinality. Then

    1 ≤ N,       Σ_(b in B) b ≤ 4L/H,        N ≪ √(L/H).          (1)

Indeed the product of the pure factors is at most (r^K+1)/2
and each exceeds q^a. The other simple factors paying q
are −1 modulo r.

For a child u paying only r write f=e_u, g=ν_u(r^K+1).
We have u^f+1=2r^m with f a power of two and g≤f. For f≤2
we have u²≡±1 modulo r. There is at most one exception f≥4,
and then u^f=2r−1 by the finiteness input of Escape19.
In the absence of an exception put f=1, g=0, u=1 below.

The residue z=q^(K/4) has exact order M modulo r. Put

    P(X)=2 ∏_(b in B) (2X^b−1).

After squaring the product for r^K+1 we get

    P(z)² u^(2g) ≡ ±1 mod r.                                     (2)

The crucial point is that for every complex root of unity ζ,

    2 ≤ |P(ζ)| ≤ 2·3^N.

## A uniform size bound even for a large exceptional exponent

For any positive integer v write 2gv=af+w, allowing signed w.
Because u^f≡−1 modulo r in the exceptional case, (2) gives

    P(z)^(2v) u^max(w,0) ≡ ±u^max(−w,0) mod r.                    (3)

For the dummy case take w=0. Form the product over all primitive
M-th roots ζ of the left side minus the signed right side,
substituting ζ for z. This is a rational integer by symmetry
under the cyclotomic Galois group. It is divisible by r, since
evaluation ζ_M↦z defines a homomorphism to the field modulo r
and the identity factor vanishes there. It is nonzero even for
w<0. Equality at a complex root would make P(ζ)^(2v) equal
to a signed odd integer, impossible since it is a multiple of
two in the ring of algebraic integers. For w≥0 the absolute
value bound already suffices. Hence

    L ≤ M (log 2 + 2v(log 2 + N log 3) + |w| log u).               (4)

With no exception take v=1. This gives L≪MN and then
L≪M²/H from (1). In general, pigeonhole the 8M+1 residues
of 2gi modulo f for 0≤i≤8M in 8M equal subintervals of
[0,f). Two give a difference with 1≤v≤8M and |w|≤f/(8M).
As f log u=log(2r−1)≤2L for the exception, the last term
after multiplication by M costs at most L/4. Thus L≪M²N
and (1) gives L≪M⁴/H.

## Counting the exceptional small ratios

Consider q in [W,2W), h=log W and M≤δh for a sufficiently
small absolute δ>0. The size bound gives L≪δ⁴h³ and
Σ b≪δ⁴h². Hence there are at most exp(O(δ²h)) possibilities
for B, using the subset count in
[Escape17](Escape17.md#the-small-dyadic-labels). Explicitly
the number for sum ≤Y is at most

    exp(√Y) ∏_(i≥1)(1+exp(−i/√Y)) ≤ exp(2√Y)

for Y≥1. Also f≪1+h³ since u≥2 in the exceptional case.
There are polynomially many possibilities in h for M and f.

Now use **v=f** in (3) and take w=0. The resulting integer
product involves only M,B,f and the sign. Its log absolute
value is O(M f N), polynomial in h. Hence for each choice
there are polynomially many possible prime divisors r.
Each such r is used by at most two of these q within n.
Indeed three no-path choices would force a closed r of even
exponent as in Escape18, impossible for large r.

Taking δ small therefore gives O(W^(1/2)) such q per band.
The reciprocal cost is summable uniformly in n. Removing these
q before the selection in Escape19 gives the first assertion.
Since now j>J for large q, the divisibility K/4 for every
payment to q follows from the same argument there.

## A second bound when f≤2 throughout

Put D=min(j,2J). For large q we have D≥J. All u with f≤2
are 1 modulo 2^D. Indeed u^f−1=2(r^m−1) is divisible by
2^(j+2), and u≡1 modulo four. Also r^K+1 divided by two
is 1 modulo 2^D by repeated squaring.
Write each simple child paying q as s=2q^a r^d−1 and now let
B₁ be the sum of 4a/K over **all** of them. Put x=q^(K/4)−1,
so ν₂(x)=J since q≡3 modulo eight. Then

    s ≡ 1 + 2(4a/K)x mod 2^D.

Multiplication gives 2B₁x≡0 modulo 2^D. By positivity,

    4L/H ≥ B₁ ≥ 2^(D−J−1) ≫ min(M,K).

The first inequality again uses the product bound, now over
all simple children paying q. Thus L≫min(M,K)H.
If M≤K, comparison with L≪M²/H gives M≫H².
If M>K the same conclusion follows from K≥q^(1−ε).

The argument leaves the closed shared case of Escape19 unchanged
and does not exclude simultaneous cycles for arbitrary k/K.
