# Following a critical point through a pole at three

Use the maps and backward induction of [Runs27](Runs27.md).
Consider the earlier T₊=P/J with P(X)=X²−X+1 followed by

    Q_h(X)=(X^h+1)/(2D),       T₋(Y)=P(Y)/(3J′),       D≡−1 mod 3,

and any further maps. Here h is a power of two ≥2. Assume
full degrees from the endpoint back through Q_h. We test the
T₊ inversion itself, whose critical output 3/(4J) becomes a
pole at T₋. All statements below are pointwise.

* Every final power numerator of exponent at least four passes
  this test, regardless of the intervening maps.
* For **any** endpoint and intervening maps, cancellation of an
  odd prime p≥5 to odd multiplicity in a critical fraction at
  **any stage** rules out a split. In particular a split requires
  gcd(3^h+(4J)^h,D) to be square.
* For the square numerator immediately after the displayed T₋,
  a split requires **a prime p≡7 modulo 12 dividing J′ but
  not J**. There is a further quadratic residue test at p below.
  In particular J′=1 is excluded, as is J′ supported on primes
  one modulo four or on the primes of J.
* There is also a local test at three for large h depending
  on the residue degree of the suffix. It handles h≥8 at an
  immediate mixed endpoint and h≥8 at an immediate square
  endpoint, without a cofactor restriction.

These tests do not handle every suffix at small h.

## An integer norm at every stage

Let U be the inverse value just after T₊ and let τ²=4JU−3.
At each stage use the unreduced fraction X/Y starting at 3/(4J)
and updated by

    Q_k : (X,Y) ↦ (X^k+Y^k, 2D_k Y^k),
    T   : (X,Y) ↦ (X²−XY+Y², B Y²)

for T=P/B. For the inverse value W at that stage after at least
one update, the norm of τ down to ℚ(W) has square

    X − Y W.                                                        (1)

Indeed in taking norms of a linear factor the leading denominator
is raised to the full degree and the inverse polynomial is monic
after clearing the map denominator. The first sign disappears
since all degrees are even. Full downstream degrees justify each
norm. Both X,Y are positive. At a final power numerator with
primitive 2H-th root W, the norm of (1) to ℚ is X^H+Y^H. If
H≥4 this is not a square by
[Fermat's fourth-power descent](https://kconrad.math.uconn.edu/ross2007/descent.pdf#page=5)
applied to X^(H/4), Y^(H/4).

## Odd cancellations anywhere in the word

Fix p≥5. At every inverse stage there are embeddings in unramified
extensions of ℚ_p with at least two distinct residues of W.
Indeed the endpoint has at least two distinct simple roots
modulo p. Going backwards, the inverse equations are

    Z^k=2D_k W−1,        P(Z)=B W.

At most one of two distinct residues of W yields multiple roots.
If the coefficient of W vanishes modulo p, neither does, since
p divides neither k nor 3. At the other residue all roots are
simple and at least two are distinct. Lift in an unramified
extension by Hensel's lemma. Each root yields an embedding by
full degree. This proves the assertion by induction even at
primes dividing map denominators.

For g=gcd(X,Y), at least one of these residues makes
X/g−(Y/g)W a unit. The valuation of (1) at that embedding is
then ν_p(g), which must be even. In the pole setting X is always
odd and prime to three after the first Q_h. Indeed at Q_h its
value reduces to one modulo three, at T₋ its input fraction
reduces to one so the new numerator is a unit, and thereafter
3 divides the denominator alone. Thus g is square at each
stage. Equivalently, if one starts each update with a reduced
fraction, its new cancellation must itself be a square, since
the previous gcd was raised to an even power.

## Opposite signs at two and three

Now end directly at the square numerator after T₋. Put

    A=3^h+(4J)^h,    B=2D(4J)^h,    X=A²−AB+B²,    Y=3J′B².

The successive inverse values satisfy U^h=2D W−1 and
P(W)=3J′i. Write λ for the norm of τ to ℚ(W) and μ for the
norm of λ to ℚ(i). Thus

    λ²=A−BW,            μ²=X−Yi.                                   (2)

The choice of μ as a norm fixes its sign. It is an algebraic
integer, so write μ=a+bi with a,b ordinary integers.

At three, ℚ₃(i) has residue field of size nine. The discriminant
of the W equation is −3(1−4J′i). The second factor reduces to
1−i, whose norm to the field of three elements is −1. In
particular the discriminant has odd valuation, so the extension
is **ramified quadratic**, with unchanged residue field. Both
conjugates of W reduce to −1 and the conjugates of λ have the
same reduction. Since A≡B≡1 modulo three, we get

    μ ≡ λ² ≡ −1 mod 3.                                             (3)

At two use the valuation normalised by ν(2)=1. In ℚ₂(i) the
W equation has two simple residue branches 0,1. The factorisation
W(W−1)=3J′i−1 has right side of valuation 1/2. Thus either
ν(W)=1/2 or ν(W−1)=1/2. On the first branch 2D W−1 differs
from −1 by an element of valuation 3/2. On the second it
differs from 1 by an element of valuation 3/2. Since −1 is
square, on either branch the radicand is a nonsquare in
ℚ₂(i). Indeed a putative square root of 1 plus an element of
valuation 3/2 would differ from one by an element of valuation
3/4, outside the value group. The binomial for U therefore
has full local degree h by the binomial criterion over a field
containing i.

In either branch U reduces to one, so ν(τ²−1)=ν(4(JU−1))>2.
Exactly one sign ±1 differs from τ by valuation >1. Every
local conjugate of τ over that branch has the same sign,
because U has full local degree and τ belongs to ℚ(U).
Their product λ differs from 1 by valuation >1 since h is
even. Taking both branches gives ν(μ−1)>1. Also a²−b²=X
is odd, and 2ab=−Y has valuation ≥10, so one of a,b is
divisible by four. The possibility a even and b odd would
give ν(μ−1)=1/2, by writing μ−1=(a+b−1)+b(i−1).
Consequently

    a ≡ 1 mod 4,        4 | b.                                     (4)

## The required prime of the internal cofactor

Let g=gcd(A,B)=gcd(A,D). It is square by the cancellation
test, hence g≡1 modulo both three and four. Write A₀=A/g,
B₀=B/g, X₀=P(A₀/B₀)B₀². Since g² divides μ² in the Gaussian
integers, μ/g=a₀+b₀i is integral. By (3) and (4),

    a₀≡−1 mod 3,    b₀≡0 mod 3,     a₀≡1 mod 4,
    (a₀−b₀)(a₀+b₀)=X₀,             2a₀b₀=−3J′B₀².

Every prime divisor of X₀ is one modulo three, by coprimality
of A₀,B₀ and the order-six test. Three itself is excluded
since A₀≡B₀≡1 modulo three. Both factors on the left are
−1 modulo three, so both must be negative. Thus a₀<0 and
|a₀|≡3 modulo four. Some prime p≡3 modulo four occurs to
odd exponent in |a₀|. It cannot divide B₀, since otherwise
−b₀²≡A₀² modulo p, impossible. Hence p|J′. It cannot divide
g either, since g divides A, a sum of two coprime squares.
Thus p∤B, in particular p∤J. The actual cofactor primes of J′
are one modulo three, forcing p≡7 modulo twelve. Necessarily

    −X₀ ≡ b₀² mod p.

If this residue vanishes, p² divides both X₀ and J′, by the
two identities above. Thus a squarefree J′ requires a nonzero
square in this test.

## A suffix test independent of the rational critical values

At any place over three in ℚ(W), where W is the input of T₋,
write f for the residue degree over the field of three elements.
Every later inverse is integral here, so W reduces to −1.
Then U^h=2D W−1 reduces to one. If f is odd choose the root
−1, already nonsquare in that residue field. If f is even assume

    h ≥ 2^(ν₂(3^f−1)).

Choose a primitive h-th root of unity in the residue algebraic
closure. It is nonsquare in the field it generates over the
residue field. Indeed either the two-part already equals h or
successive quadratic residue field extensions double the two-part
until it equals h. The doubling follows since 3^f≡1 modulo four.

In both cases the chosen root lifts to U by simple lifting in
the unramified extension with that residue field. Full degree
permits this embedding. The reduction of 4JU−3 is the chosen
nonsquare, ruling out τ.

For the immediate square endpoint we saw f=2. For the immediate
mixed endpoint the base is ℚ₃(ζ) with residue degree one and
−3 a square. The factor 1−4J′ζ reduces to −1, giving an
unramified quadratic and f=2 again. In either case h≥8
suffices. More generally the same test applies to any suffix
yielding a place of suitable residue degree. Small h at a suffix
with only large even residue degrees remains open.

## Finite checks

For h in {2,4,8}, J in {1,7,13,19,31,37,43} and D in
{5,17,29,41,53,89,101,113} with 2h dividing D−1, exact
integer checks gave gcd(A,B)=gcd(A,D) in all 98 cases.
Fourteen had nonsquare gcd. For the other 84 the reduced
X₀ was one modulo three. Factoring X₀ in the 74 cases with
h≤4 confirmed that all its prime factors were one modulo
three. These are checks on the rational arithmetic only.
