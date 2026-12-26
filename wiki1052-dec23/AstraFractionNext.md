# The exact unrounded bound for arbitrary shares

**Proposed conclusion.** In the setting of [Fraction3](Fraction3.md),
the actual limiting payments satisfy Σ β_i τ_i≤z(1−z). The
first argument treats majority shares. The extension below treats
all the remaining shares. Both depend on the earlier strip reduction.

## Majority shares

Here is a proposed extension of [AstraFraction](AstraFraction.md).
It depends on that note's strip inputs, uniqueness and coprimality
arguments. **Every share b≥1/2 is covered**, including those strictly
between 15/16 and 1. This is a written proof, not a formal verification.

After the first variation in AstraFraction, the new argument needs
no further variation of the centre.
We compare the logarithms of polynomials of different degrees, so that
the prescribed coefficients depend linearly on those degrees.

## A denominator observation

Use the notation of AstraFraction. Replace the exceptional root's
claimed share by the actual limiting valuation of Z+1 divided by the
root exponent, capped at 1. This can only increase the payment and
the endpoint 1 is already excluded. More explicitly take a subsequence
on which the actual ratio converges, which exists since the full root
has positive rate and log(Z+1)=O(a). The valuation here uses the
original parent before possibly replacing it by f/Z.

Then b is a rational with denominator ≤m. Indeed expand P in powers
of T−λ and Z+1. Divide the valuation at the moving root prime by
its full exponent. Nonzero small coefficients have limiting valuation
zero and T−λ has limiting valuation one. The minimum h+bi for the
nonzero terms must be attained twice, since P evaluates to zero.
The two i's differ by at most m.

We need only treat 15/16<b<1. Use j≤m/2, z=j/m,
A=dz, B=d(1−z), with d≥4,
gcd(m,j)=1, gcd(m,d)>1, 1>A B/d, and
A≥(d−1)/(d−2) as proved in AstraFraction. Write X=T−λ,
f=F(T)/F(λ), so f(0)=1 in X and all its coefficients are positive.

## Adjacent rational slopes

Define (m₀,j₀)=(1,0) and

    j_{n+1}=m_n−j_n,    m_{n+1}=d j_{n+1}−m_n,    z_n=j_n/m_n.

Then

    m_n²−d j_n(m_n−j_n)=1,       j_{n+1}m_n−j_n m_{n+1}=1,
    m_{n+1}=(d−2)m_n−m_{n−1},   d j_n²=m_{n−1}m_n+1  (n≥1).

These follow by substitution. The m_n increase starting at 1,d−1,
and z_n increase from 0 to the smaller root z* of d z*(1−z*)=1.
Indeed the recurrence acts on the slopes by the increasing map
v ↦ (1−v)/(d(1−v)−1), fixing z*, and the invariant gives the
limit. Any rational strictly between successive slopes has denominator
at least the sum of their denominators by the determinant identity.

Write

    φ(v)=1−1/(dv),    θ(v)=1/[d(1−v)],
    w_n=m_n/(m_n+m_{n+1})=θ(z_n)=φ(z_{n+1}).

For n≥0 we have z_n<w_n<z_{n+1}. Also
φ(w_n)=z_n and θ(w_n)=z_{n+1}. At z=w_n, coprimality forces
m=m_n+m_{n+1}, j=m_n and m²−dj(m−j)=d by the recurrence.
Thus b>1−d/m²≥1−1/m, impossible by the denominator observation.
Since z≥w₁ and z<z*, we may therefore fix n≥2 with

    w_{n−1}<z<w_n,    z_{n−1}<φ(z)<z_n<θ(z)<z_{n+1}.         (1)

For 1≤h≤m_n, h(1/b−1)<h(θ(z)−φ(z)) is at most
1/m_{n−1}+1/m_{n+1}<1 by (1). Thus floor(h/b)=h
through these orders.

## Logarithmic coefficients

For any polynomial G of the indicated triangle and factor shape,
with degrees M,J in place of m,j and G(0,Z)=(1+Z)^M in X, form

    U=log(G/(1+Z)^M),      V=log(G(X,fS)/(f^J(1+S)^M)).

These are formal series in X with zero constant term. They satisfy

    V(X,S)=U(X,fS)+M log((1+fS)/(1+S))−J log f.             (2)

Write U_h,V_h for their X^h coefficients. If the ordinary contact
conditions hold through order h, U_h has only a pole at −1 of order
at most h and vanishes at infinity. This follows by the series for
the logarithm and the coefficient divisibilities by (1+Z)^(M−k)
at orders k≤h, with the latter condition vacuous at k>M.
In particular it holds for our P up to h=m_n.

At infinity the coefficient of Z^(−i) in log(G/Z^M) has degree
at most d(J/M)i in X by the triangle and multiplication. Likewise
the coefficient of S^i in log(G(X,fS)/f^J) has degree at most
d(1−J/M)i by the required powers of f and the triangle. Thus
for h≥1, writing v=J/M,

    ord_∞ U_h ≥ R_h(v)=h−floor(h φ(v)),
    ord_0 V_h ≥ L_h(v)=ceil(h θ(v)).                        (3)

For v=0 take U=0. All the log assertions about degrees concern
the expansions at infinity or at zero in the indicated variable.

For fixed M,J, (2) and the bounds (3) determine the successive
coefficients uniquely whenever L+R>h, even if we only impose the
bounds with integers L,R smaller than the ones displayed. In fact
for two solutions agreeing below order h, the differences of U_h
and V_h are identical as rational functions because f(0)=1.
A function with pole only at −1 of order at most h cannot have
zeros at 0 and infinity of total order greater than h. This proof
also works with linear combinations of data (M,J,U,V).

## Comparison polynomials

For every n there is a unique monic polynomial H_n of shape M=m_n,J=j_n
and ordinary contact through every order. Set H₀=Z+1. For n≥1
count the free coefficients before fixing the leading scalar.
Since gcd(M,dJ)=1 by the invariant, summing over 0≤i≤M gives

    Σ (floor(dJ(M−i)/M)−d max(J−i,0)+1)
       = (dJ(M−J)+M+3)/2 = M(M+1)/2+1.

The ordinary order-M condition at (0,−1) costs at most M(M+1)/2.
A nonzero solution cannot have zero leading scalar. Otherwise its
specialisation at X=0 vanishes, and at its first nonzero Taylor
coefficient the support calculation of AstraFraction gives
L+R≥h/(d v(1−v))>h, incompatible with ordinary contact.
Normalise to monic. This also fixes its constant coefficient f^J.

For n≥1 put k=j_n and H=m_n for the next comparison. At order H
the two bounds of (3) at v=z_n are

    L=k+1,             R=H−k+1.

For every 1≤h<H, the logarithms of H_{n−1}, H_n, H_{n+1}
all satisfy (3) with v=z_n. Indeed for H_{n−1} only the left
bound L could be weaker, and the interval from θ(z_{n−1}) to
θ(z_n) lies strictly between z_{n−1} and z_{n+1}, crossing only
z_n among rationals of denominator at most H. For H_{n+1}
use φ(z_{n+1})=θ(z_n) and φ(z_n)=θ(z_{n−1}) for the analogous
right bound. At order H the previous polynomial can fall short
only by one at zero, and the next only by one at infinity.

Let a_n be the coefficient of S^k in V_H for H_{n−1}, and c_n
the coefficient of Z^(−(H−k)) in U_H for H_{n+1}. Then

    a_n≠0  implies  c_n≠0.                                  (4)

Otherwise combine the data for H_n,H_{n+1} linearly to match
the degree pair of H_{n−1}, possible by determinant one.
Through order H−1 the bounds give uniqueness. At order H retain
only L=k and R=H−k+1, still with L+R>H. Uniqueness forces
agreement with the previous polynomial, contradicting a_n≠0.

## Propagation of the obstruction

For n≥2 the coefficient a_n is the leading coefficient of f
raised to k−j_{n−1}, multiplied by the coefficient of
X^{m_{n−2}} Z^k in H_{n−1}. To check this, write M=m_{n−1},
J=j_{n−1}. In the expansion at zero in (3) we need S^k
with k=M−J<M. The degree bound d(1−J/M)k=H+1/M follows
from d j_n²=m_{n−1}m_n+1. A product corresponding to any
partition of k into two or more positive parts loses at least
2/M when rounding down the degree bounds, since gcd(M,dJ)=1.
Thus only the single term [Z^k]H_{n−1} times f^(k−J) can
contribute. Its remaining degree bound after that power of f
is dJ²/M=m_{n−2}+1/M, proving the formula.

For n≥3 the same coefficient of H_{n−1} equals c_{n−2}.
Indeed m_{n−2}−j_{n−2}=J, so the coefficient at infinity is
the one at Z^(−J). Again dJ²/M=m_{n−2}+1/M makes every
nontrivial partition too small. Consequently

    a_n = lead(f)^(k−J) c_{n−2}    for n≥3.

The initial a₁ is [X^(d−1)]f, nonzero directly from H₀.
For a₂ the first formula asks for [X Z^(m₁−1)]H₁.
The coefficient of X in H₁ has degree at most m₁−1
and order at least m₁−1 at −1, with constant term [X]f>0.
Thus a₂≠0. Induction with (4) proves all a_n nonzero.

## Contradiction

Return to (1). Through order m_n the bounds (3) for P coincide
with those for H_n by the same adjacent-fraction argument. Its
logarithms have the requisite pole bound by floor(h/b)=h.
Take a linear combination of the data for H_n,H_{n−1} matching
(m,j). It agrees with the data for P through order m_n−1
by uniqueness. At order m_n weaken the zero bound by one as
in (4). Uniqueness still forces agreement. Since a_n≠0, the
coefficient of H_{n−1} in this combination must be zero.
Hence z=z_n. Coprimality gives m=m_n, which is coprime to d
by the invariant, contradicting gcd(m,d)>1.

This proves the majority-share assertion under the earlier strip
arguments. The following extension treats smaller shares.

# Extension to all smaller shares

The following continuation treats 0<b<1/2 and hence, together
with the preceding sections, gives a proposed exact unrounded bound
for every share. It uses the two earlier log expansions (2), (3).
The first interval needs a separate rational function. The remaining
intervals use two interlaced sequences of comparison polynomials.

Write r=floor(1/b)≥2 and D=rd. Exclude b=1/r by Fraction3.
We keep d≥2, z=j/m≤1/2 as before. Set

    p(v)=r−1/(dv),    q(v)=1/[d(1−v)],    0<v≤1/2.

Then in (3) the required orders are

    R_h(v)=rh−floor(h p(v)),       L_h(v)=ceil(h q(v)).

Instead of the bound h on pole order of U_h use floor(h/b).
This follows from the same logarithm expansion using
Σ floor(h_i/b)≤floor(Σ h_i/b). Also

    r < 1/b < 1/[d z(1−z)] = r + q(z)−p(z).                 (5)

Hence z lies below the smaller root of D v(1−v)=1, and
z≥1/D by the first variation in AstraFraction. Equality would
give j=1, already excluded.

## The interval 1/D<z<1/(D−1)

In this interval b≤d/(D+1) by the h=d test of AstraFraction.
We have

    0<p(z)<q(z)−1/d < 1/[d(D−2)] ≤ 1/D,
    r/(D−1)<q(z)<(D−1)/[d(D−2)].

Here the first strict upper bound on p(z) uses (5) and
the last weak inequality uses d≥2,D≥4. Put H=D−1. For 1≤h≤H,

    R_h(z)=rh,     floor(h/b)=rh+floor(h/d).

For the second identity the lower bound follows from b≤d/(D+1).
The upper bound follows from (5), since q(z)−p(z) is strictly
decreasing to the left of 1/2 and equals r/(D−1) at 1/D.
Thus h(1/b−r)<h/d+h/[d(D−1)]≤h/d+1/d. Also

    L_h(z)=floor(h/d)+1  for h<H,       L_H(z)=r+1.

Indeed for h≤D−2 the excess of h q(z) over h/d is strictly
between 0 and 1/d. At H use the displayed bounds for q(z).

Write f=Σ f_i X^i. For log comparison use the two functions

    W=X/(1+Z)^r,    Y=Z/(1+Z),
    G₁=(1+Z)^D f(W),                     (M,J)=(D,1),
    G₀=1+Z(1−f_d W^d/f(W)),             (M,J)=(1,0).

Both satisfy (2). For G₁, U=log f(W). For G₀,

    U=log(1−Y f_d W^d/f(W)).

Consequently U_h has order at infinity ≥rh and a pole only
at −1 of order at most rh+floor(h/d), since each power of Y
costs at least d powers of W. At zero in S we claim for either
function that [S^i]V has degree at most di−1 in X for i≥1,
and that

    [X^(dr−1) S^r] V = f_{d−1} f_d^(r−1) times
                          1 for G₁,  r for G₀.              (6)

For G₁ expand G₁(X,fS)/f as
Σ f_k X^k (1+fS)^(r(d−k))/f. Its constant term in S is 1.
For 1≤i≤r the leading term at S^i comes from k=d−1 and
has the asserted degree, with the binomial coefficient one at i=r.
For larger i the degree bound still holds because k=d contributes
nothing. For G₀ let C(W)=1−f_d W^d/f(W), so

    [S^i] G₀(X,fS)=f(X)^i [Z^(i−1)] C(X/(1+Z)^r).

The factor f(X)^i clears the denominator since Taylor derivatives
through order i−1 have poles of order at most i in the denominator
f. At infinity C(W)=(f_{d−1}/f_d) W^(−1)+O(W^(−2)).
Thus this polynomial has degree at most di−1, with coefficient of
X^(di−1) equal to binom(r,i−1) f_{d−1} f_d^(i−1).
In both calculations, taking logarithms does not change this
coefficient since any product with two positive indices loses
at least two degrees. Subtraction of M log(1+S) does not affect it.
This proves (6).

In (2) combine j copies of the G₁ data with m−Dj copies of the
G₀ data, allowing negative coefficients. At every order through H
both satisfy the zero bound floor(h/d)+1 and the infinity bound
rh. Their sum of orders exceeds the pole bound. Therefore this
linear combination agrees with P by uniqueness, weakening its zero
bound by one at H. But the stronger actual bound there and (6) imply

    j+r(m−Dj)=0.

This yields p(z)=1/D, contradicting the strict inequality above.

## Interlacing the remaining slopes

Restart the previous integer recurrence with D in place of d,
writing its terms as M_n,J_n to avoid confusion,

    M₀=1, J₀=0,    J_{n+1}=M_n−J_n,   M_{n+1}=D J_{n+1}−M_n.

Define slopes v_i, and reduced fractions x_i=K_i/H_i=r v_i, by

    v_{2n}   = J_n/M_n,                    (K,H)=(r J_n,M_n),
    v_{2n+1} = M_n/(D J_{n+1}),            (K,H)=(M_n,d J_{n+1}).

As before the slopes increase to the smaller root of D v(1−v)=1.
For i≥1 we have

    p(v_i)=x_{i−1},    q(v_i)=x_{i+1},    q(v₀)=x₁.

Consecutive x_i have determinant one. This follows by the invariant
M_n²−D J_n J_{n+1}=1 and the adjacent determinant identity above.
In particular the fractions are reduced. The denominators increase
strictly, starting 1,d,D−1. Indeed d J_{n+1}>M_n since
J_n<M_n/2 and d≥2, and M_{n+1}>d J_{n+1} since r≥2.
The remaining open range starts at v₂=1/(D−1).

## Polynomials at even indices

At v_{2n}, n≥1, we need degrees (M,J)=(M_n,J_n) and contact
with weights 1,1/r instead of ordinary contact. Substitute X=L^r
and apply the earlier comparison polynomial construction with D
in place of d and f(L^r) in place of f. Its proof uses only the
degree and constant term of f. The polynomial is invariant under
L↦ζL for ζ^r=1 by uniqueness of the monic solution, since the
coefficient and contact conditions are preserved. Thus it descends
to a polynomial G_{2n}(X,Z). Its coefficients have the required
degree and f-factor bounds, and the pole order in (2) is at most rh.
The top edge contains only Z^M and the leading term of f^J,
by gcd(M,dJ)=1.

## Polynomials at odd indices

At v_{2n+1} put N=r J_{n+1}, J=M_n, M=dN. Then

    d J(M−J)=M²/r−d,     gcd(N,J)=1,     J≡σ=(−1)^n mod d.

Write J=dc+σ. Factor f=∏_{l=1}^d f_l over an algebraic closure,
where f_l=1+X/(λ−α_l) for the roots α_l of 1+uT^d. For each
index l construct a polynomial of Z-degree at most N and triangle
slope J/N, imposing order c+σ at the l-th root of f on Z=0
and order c at each other root. All these orders are nonnegative.
Also impose weighted order N/r at X=0,Z=−1 for weights 1,1/r.

Such a nonzero polynomial exists by a linear count. The triangle
has (NJ+N+J+3)/2 monomials by coprimality. The first orders u_i
cost at most (Σ u_i²+J)/2, with Σ u_i²=J²/d+(d−1)/d.
The last condition costs at most (N²/r+N)/2 by summing N−rh for
0≤h<N/r. The difference is one by the displayed identity.

Multiply one such polynomial for each l. The product satisfies
the required coefficient conditions for M,J, since its orders
at the roots are all at least dc+σ=J. It has weighted order
at least M/r.
A nonzero such product must have nonzero leading scalar by the
same first-coefficient uniqueness argument as for ordinary contact,
now using 1/r>d v_{2n+1}(1−v_{2n+1}). Thus each factor has
degree N and can be made monic. Each specialises at X=0 to
(1+Z)^N, and its constant coefficient is exactly ∏ f_i^{u_i}
by degree and value at 0. Denote the monic product by G_{2n+1}.

Each factor's top edge has just two terms by gcd(N,J)=1.
With W=Z^N/X^J and C=(λ^d+1/u)^(−c)>0, the product of the
top forms divided by X^(dJ) is

    ∏ (W+C(λ−α_l)^(−σ))
       = ((λW+C)^d+W^d/u)/(λ^d+1/u)      if σ=1,
         (W+Cλ)^d+C^d/u                    if σ=−1.

Every coefficient is strictly positive in both cases. Uniqueness
also puts the monic product over the original coefficient field.

Thus no exact slope v_i with i≥2 is possible. Its displayed degree
pair is coprime by the invariant and the congruence, so the pair
equals (m,j) by the earlier extraction argument. The comparison
polynomial satisfies the actual contact conditions because b<1/r.
It equals P by uniqueness, but all its top terms are positive at
the evaluation, contrary to exponential dominance.

## A single coefficient at an intermediate slope

Suppose v_i<z<v_{i+1} for i≥2, and let H=H_i, K=K_i. Then

    x_{i−1}<p(z)<x_i<x_{i+1}<q(z)<x_{i+2}.

For 1≤h≤H we have floor(h/b)=rh. Indeed by (5),

    H(1/b−r)<H(x_{i+2}−x_{i−1})
     = 1/H_{i−1}+1/H_{i+1}+H/(H_{i+1}H_{i+2}) <1.

The last inequality follows from H_{i−1}≥2, H≥3 and strict
increase, since 1/2+1/(H+1)+H/((H+1)(H+2))<1.

Through order H the bounds (3) for P coincide with those for G_i.
For the right bound no rational of denominator ≤H occurs strictly
between x_{i−1} and x_i, and the floor at the left endpoint is
unchanged upon moving slightly to the right. For the left bound
use the same fact between x_{i+1} and x_{i+2}, both of denominator
greater than H. The previous polynomial G_{i−1} has at least as
strong a right bound and meets the left bound too below order H,
since q(v_{i−1})=x_i. At order H we have

    L_H(z)=K+1,          R_H(z)=rH−K+1.

For the second identity use H(x_i−x_{i−1})=1/H_{i−1}<1.
The previous polynomial meets the weaker left bound K. We show
its coefficient at [X^H S^K]V is nonzero.

In fact the degree bound at S^K is exactly H since
d(1−v_{i−1})=H/K. No product of two or more positive indices
summing to K can reach this bound because H/K is reduced and
each proper index rounds down strictly. Hence this coefficient
comes entirely from the linear term in the logarithm. It is
the leading coefficient at degree H of

    f^(K−J) [Z^K]G_{i−1},                                  (7)

where J is the second degree parameter of the previous polynomial.
If i is odd, K=M_n is the full Z-degree of the previous even
polynomial, so (7) is f^(M_n−J_n), of degree H. If i is even,
say i=2n, the previous odd polynomial has degree dK and J=M_{n−1}.
Here K=r J_n>J, and the term of Z-degree K on the top edge
is nonzero by the explicit product above. Thus (7) again has
degree H and nonzero leading coefficient.

Now combine the two preceding sets of log data, those of G_i and
G_{i−1}, to match the pair (m,j). Their pairs are linearly
independent since their slopes differ. The coefficient of G_{i−1}
cannot vanish since z≠v_i. Uniqueness in (2) through order H,
using the weaker left bound K there, forces agreement with P.
Indeed the two orders still sum to rH+1, and at every earlier
order L_h(z)+R_h(z)>rh by (5). This contradicts the nonzero
coefficient just proved, since P satisfies the stronger bound K+1.

This completes the proposed unrounded bound for all b, conditional
on the inherited strip and tree reductions. The work concerns a
bounded selection of positive-share trees as in Fraction3. It
does not by itself prove uniform finiteness for Erdős 1052.

## Arithmetic controls

* In the majority comparison I checked 296,719 lower-order cutoff
  identities for 4≤d≤50, 1≤n≤8 and 1≤h<min(m_n,1000), as well
  as the endpoint identities.
* For 2≤d≤30, 2≤r≤20, I checked 3,857 odd-index dimension and
  coprimality cases (0≤n≤6), 1,297,340 interlaced cutoff cases
  (2≤i≤11, 1≤h≤min(H_i,249)), and 96,425 initial-interval
  bounds (1≤h≤rd−1).
* I checked the leading coefficient calculations for the first
  interval by exact polynomial division in 220 cases with
  f=(1+3X)^d, 2≤d≤6, 2≤r≤9, 1≤i≤r. The specialised f is only
  a test of the two algebraic coefficient formulas.

These checks do not certify the formal series arguments or the
earlier strip reductions.
