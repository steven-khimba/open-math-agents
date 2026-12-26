# Removing the fixed-base restriction from the collective return bounds

This result is conditional on the rational-point case of the
[truncated Vojta inequality, Theorem A](https://raw.githubusercontent.com/openai/math/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex),
as in [ShiftedTorus](ShiftedTorus.md). The additional input
beyond that note is just the fixed product of four projective
lines over Q, with three fixed boundary points in each factor.

In [DivisorReturns](DivisorReturns.md), let p vary arbitrarily,
N=e log p→∞ and u be the odd part of e. Use natural logs,
which just change constant factors. For the cost B defined there,

    B / (√(N log log N) G(1/2,1;u)) → ∞              (one mark),
    B / (√(N log N) G(1/2,1/2;u)) → ∞               (direct, odd p).

The first assertion includes p=2 and paths of unrestricted
length with the disjointness conventions there. The second
also holds with B replaced by the log of the p-free part of
σ*(p^e+1), independently of unitary perfection. The limits
are uniform in the sense that they hold along every sequence.
No claim of a particular rate of divergence is made.

## A bounded family lemma

Fix an integer h≥1 and a real constant C>0. Let p be prime,
Y=p^h, H=log Y→∞ and D→∞ an integer. Consider distinct
positive integers m with

    D log m ≤ C H,       mY−1 = W X,     X | p^D+1,
    log W ≤ H/10,

where W,X are positive integers. The number of such m is
bounded in terms of h,C for sufficiently large D,H.

Suppose their number tends to infinity on a sequence. Write
x(m)=m^D, z(m)=mY, σ=(−1)^h. Then X divides x(m)−σ:
modulo X we have mY=1 and Y^D≡σ. Discard m=1.
For every pair of distinct surviving m_i,m_j, consider

    (x_i,x_j,z_i,z_j) ∈ (P¹)⁴.

Take boundaries 0,∞,σ in the first two factors and 0,∞,1
in the last two. The log canonical height is the sum of
the four heights up to O(1). The total truncated count is at most

    log x_i + log x_j + log p + log W_i + log W_j + o(H).

Indeed the shifts of the x coordinates cost at most their
heights plus O(1) and already cover both X supports. All
coordinate supports together divide a power of p m_i m_j,
with log m_i+log m_j=o(H). The two z heights sum to at
least 2H, while log p≤H. Thus the deficiency is ≥0.8H−o(H).
All heights are O_C(H). Taking a sufficiently small fixed
rational error, Theorem A confines **all** these pairs to
one fixed proper closed subset for large indices. In the
affine chart this yields a fixed nonzero rational polynomial
relation on each pair of four coordinates.

### Why some pair must avoid every such relation

Choose three m_i along a subsequence so that the six numbers

    m₁,m₂,m₃, m₁^D,m₂^D,m₃^D

avoid every fixed nonzero rational polynomial eventually.
Here is the detail. Enumerate the countably many polynomials.
For a fixed finite prefix and D larger than all individual
degrees, substitution of M_i^D into the last three coordinates
leaves every polynomial nonzero by uniqueness of the exponents
a+D b. The number of monomials remains bounded in terms of
the prefix. A nonzero polynomial in three variables with at
most k monomials has O_k(n²) zeros on any product of three
copies of an n-element set of positive reals. Induct on the
variables, first deleting the exceptional tuples on which a
chosen nonzero coefficient vanishes, then using Descartes'
rule of signs in the final variable. Repeated entries also
cost O(n²). Select a triple avoiding the first j polynomials
at a sufficiently late index for each j.

To use ordinary field operations on these sequences, take any
nonprincipal ultraproduct of Q on this subsequence. The six
elements are algebraically independent over Q by construction.
Also Y is transcendental over Q(m₁,m₂,m₃): any fixed polynomial
relation, cleared of denominators, would specialise to a nonzero
integer polynomial in Y of coefficient heights o(H), since
log m_i=o(H). Its leading coefficient has absolute value ≥1,
contradicting Y=exp(H) by the root bound.

Adjoining Y to Q(m₁,m₂,m₃) can reduce the transcendence degree
of the three x_i by at most one. Hence some two x_i,x_j remain
algebraically independent over Q(m₁,m₂,m₃,Y). The two products
m_iY,m_jY are themselves algebraically independent over Q
since the m's and Y are. This gives four independent coordinates,
contradicting the fixed exceptional relation. This proves the
lemma. The ultraproduct is only bookkeeping for characteristic-zero
field operations. No inequality is invoked on a nonstandard field.

## Application to direct returns

Use the shortened layers in DivisorReturns, writing D for the
layer exponent, Z=D log p≥√N, η=φ(odd part of D)/(odd part of D).
Write X for the shortened input, Q=W X for the full power,
Q+1=m p^h with p∤m, T=h log p and v=log(Wm)≥log 2.
Here X divides p^D+1. Put R=c√(Z/(η log Z)) with arbitrary
fixed c>0. We must show the total T on T>Rv is o(ηZ).

Suppose a positive fraction persists. By the elementary collision
estimate in [PathSpacing](PathSpacing.md) every exception has

    T=O(Z/R),        v=O(Z/R²).

For h→∞, the shifted torus estimate (3) gives T=o(Z/R)
uniformly along such sequences since log p=T/h. These returns
are spaced by ≫log Z in T as in DivisorReturns: D≥Z^(1/3),
Q≡1 mod D and m p^h≡2 mod D, so m≤exp(o(log Z))
suffices. More explicitly, on the subset
T≤ε Z/R the spacing holds for all small fixed ε, since
v≤ε Z/R²≤(ε/c²)log Z. Its total T is
O(ε Z/R + ε² Z²/(R² log Z)). Choose ε small enough
in terms of c and the proposed positive fraction. All exceptions
with T>ε Z/R have bounded h by (3), since otherwise a
subsequence with h→∞ would contradict it. Thus some fixed h
must carry a positive fraction on a subsequence.

There T is common and ≥ε Z/R on that retained subset.
We have D→∞ since log p≤T=O(√(Z log Z)). Also

    D log m ≤ D v < D T/R = h Z/R ≤ (h/ε) T,
    log W ≤ v < T/R.

The lemma bounds the number of distinct m, and each m determines
Q and hence the distinct recipient prime. Their total T is
O(Z/R)=o(ηZ), a contradiction. This proves the required
exceptional estimate. The same proof applies to the actual
recipient powers in the second unitary sum. As in DivisorReturns
the layer cost is therefore ≫ηZ/R with an absolute constant.
Sum the layers and send c to zero.

## One marked return per branch

Use the one-mark proof of [ShiftedTorus](ShiftedTorus.md) at
R=c√(Z/log log Z). To justify uniformity when p varies,
first remove exceptional paths with h≤log Z. The old elementary
collision gives log(4AC)=O_c(log log Z) for the equation
CX=A p^h−B′ with 1≤B′≤2AC. Each h and triple (A,B′,C)
determines X, and first bases are distinct, so there are at most
(log Z)^O_c(1) such paths. Their total T is o(ηZ) by the
old bound T=O(Z/R). On the rest log p<T/log Z uniformly,
as needed in (3) of ShiftedTorus. Its spacing and multiplicity
proof now applies unchanged layer by layer.
