# A shorter final cubic step and a quartic descent

Use the notation of [CubicDivisionBound](CubicDivisionBound.md).
Thus all variables in

    q=b 2^t−1≥3,      (cq−1)R=V(2^a+1)                             (1)

are positive integers. Put L=1+log(bV), with binary logarithms.
No primality, coprimality or bound on the number of paths is assumed.

**Results.** First, a comparison of the two largest terms in the
cubic remainder gives

    47t ≤ 14a + O(L).                                              (2)

This replaces 26/87 by 14/47 for the limiting share in that note.
Second, near the reciprocal 1/4, write H=L+|a−4t|. Then

    |log(cq−1)−2t| + |log R−2t| ≪ H+√(tH).                         (3)

In particular at t/a→1/4 and L=o(a), both sides of the factor
pair in (1) must have half the total logarithmic size up to o(a).
In the unitary perfect application at log n=3a+o(a), each such
return requires a seed power with log size a/2+o(a). This is an
elementary restriction on a single return, independent of all its
siblings. Moreover §5 proves that at most one payment can lie
in a fixed neighbourhood of one quarter under near equality.
For bounded H, the imbalance in (3) must in fact tend
to infinity as t grows (§4). The quarter itself remains open.

## 1. Audit of the cubic steps

I found no substantive error in the original derivation through
26/87. In the first division the inequality cq−1≥2^(t−1) uses
q≥3 when t=1. In the estimate M≤4CZ/q, one uses M+2C=o(q),
which follows from cM≤2C. In the cubic step at the 3/10 threshold,
N≲2^(2r) makes ZN negligible against q. Beyond that threshold
the replacement using (10) is necessary. For M<√q/3 one can absorb
M²≤Eq/9 on the left, while 3CM+3CZ+EZ/M=o(Eq), giving EM≲2^h.
In all of these estimates ≲ allows the factor 2^O(L).

I checked the two final substitutions modulo 2^r in the original
proof. For example (bE)² N³=(bEN²)bEN, which after the first
substitution contains 3z bEN². This gives exactly the second
substitution displayed there. Multiplication by the squared common
denominator suffices. The next section bypasses both substitutions.

## 2. Comparing the leading positive terms

Suppose (47t−14a)/L tends to infinity. By the 3/10 bound already
proved in [CubicDivisionBound](CubicDivisionBound.md), set

    r=a−3t,    h=max(3r−t,0),    Y=2^h,    X=2^r.

Then t≤3r+O(L), and (r−5h)/L tends to infinity. Indeed
47t−14a=5t−14r. In particular X dominates Y⁵ by more than
any fixed factor 2^O(L).

Use the notation C=VX, W=Vb³, Z=C+W of that proof. Its argument
in “Excluding equality at three tenths” through the definition
of P requires only that the comparisons there tend to zero.
To isolate the dependence on h, in the case M≥q/3 the positive
remainder after dropping C³ is ≲2^(2r+h) against the modulus
≥2^(3r−h). In the case M<√q/3, using M,E≲Y the remainder is
≲Y³+XY²+X²Y against the same modulus. Both cases are therefore
excluded already by (r−5h)/L→∞. In the remaining case we have

    E≲XY,    N²≲XY,     EN²≲XY.

Indeed M≥√q/3 and MN≲X² imply the second bound. The first
follows from Eq=M²+3CM+Z(3C+N), M≲X² and N≲X². Substitution
in (8) there gives the third. Define

    z=C³/2^t,        P=K/2^t,          U=3zN+2zW+P.

Here z≲Y and P≲Y², and their denominators divide 2^max(t−3r,0)
which is at most 2^O(L). The exact identities are

    bEN²=zC+U,                                                    (4)
    CP=z(2E+3N²+B),                                               (5)

where

    B=W²+3NW+(2WE+3NE+3WN²+N³)/C+(E²+WN³+EN²)/C².

In particular B>0, and using E,N²≲XY gives

    B≲Y²+YN,               U≲Y(N+Y).                              (6)

Since K≥2^min(t,3r), and K≲X²(1+E+N²) by its explicit formula,
one of E,N² is ≳X/Y. Their product is ≲XY, hence the other is
≲Y².

* If N²≲Y², multiply (5) by bN² and use (4). Then

      0 < C(bPN²−2z²) = 2zU + bzN²(3N²+B) ≲ Y⁵.

* If E≲Y², multiply (5) by bE and use (4). This gives

      0 < C(bPE−3z²) = 3zU + bzE(2E+B).

  For the mixed term use the formula for B before estimating
  the two terms NE/C and N³/C. This gives

      E B ≲ E Y² + E N + E²N/X + E N³/X
          ≲ Y⁴ + √X Y^(3/2).

  Indeed EN≤√(E·EN²)≲√X Y^(3/2), E²N/X≲EN and
  E N³/X≲YN≲√X Y^(3/2). Thus the right side is
  ≲Y⁵+√X Y^(5/2).

In both cases the right side is o(X) by the margin over Y⁵.
But the strictly positive parenthesis multiplying C has denominator
at most 2^O(L). The same estimates give o(X 2^(−A L)) for any
fixed A, which is impossible. This proves (2).

## 3. Descent at the fourth power

Set r=max(a−4t,0), s=max(4t−a,0), C=V2^r, W=Vb⁴2^s,
Z=C+W, A=CZ. These are new definitions for the quartic case.
As in the cubic division,

    (cq−1)b⁴2^s R=C(q+1)⁴+W,      b⁴2^s R=Mq−Z

for a positive integer M. Expanding and cancelling gives

    N=cM−C(q²+4q+6),         Nq=Zc+M+4C.                          (7)

In particular N is a positive integer. Put x=Zc, y=q. Then

    N(xy−Z)=x²+A y²+4Cx+4Ay+6A.                                 (8)

Compare the integral descent in [QuarterReturn](QuarterReturn.md).
Here the orbit may have growing denominators. The two mutations
preserving (8) are

    x ↦ Ny−4C−x = (Ay²+4Ay+6A+NZ)/x,
    y ↦ (Nx−4A)/A−y = (x²+4Cx+6A+NZ)/(Ay).

Both preserve positivity. After j steps the denominators of both
coordinates divide A^j by the linear formulas. Let B=100(A+Z+C+1).
Then log B=O(H). We claim

    log N ≪ log B + √(t log B).                                  (9)

Here are details with generous constants. Put n₀=log N, d=log B.
Assume n₀≥100d. For every j≤n₀/(100d), the smaller coordinate
u is at least N^(−1/100). Write v for the larger. If v≤N^(1/4),
the right side of (8) is at most B N^(1/2), while the left side
is at least N A^(−2j)≥N^(98/100), since xy−Z is positive.
Thus v>N^(1/4), so uv≥2Z. By (8) we have Nu≤2Bv.

Mutate the larger coordinate. Its replacement is at most

    B(u²+1+N)/v ≤ 2B² u/N + B(1+N)/v.

For the last term use v≥Nu/(2B) and u≥N^(−1/100). It follows
that both new coordinates are at most

    max(4B v/N, 8B² N^(1/100)).

The second entry is less than N^(1/4). Consequently the new
maximum is at most v/√N whenever the next step index still
satisfies the cutoff, since that maximum must exceed N^(1/4).
At the start log v=O(t+H) by (1). After floor(n₀/(100d))
steps this forces n₀²≪d(t+H), proving (9).

Finally (7) gives x,M≤Nq and xM≥Aq². Hence q/N≤x,M≤Nq.
Using x=Zc and then (1) gives (3) directly.

## 4. A bounded imbalance is impossible at bounded H

Assume H and the left side of (3) are bounded along a sequence
with t tending to infinity. The definitions and (7) make
C,W,Z,A,b,N bounded. Pass to a fixed choice of these integers.
The discriminant in x of (8) is a square w², where

    w²=(N²−4A)q²−(8CN+16A)q+16C²−24A−4ZN.

Its constant term is negative since A=C(C+W)>C². Its linear
coefficient is also negative, so the leading coefficient must
be positive. This polynomial has two distinct roots. Replacing
q by y−1, y=b 2^t, gives w²=αy²+βy+γ with α>0 and distinct
roots as before.

Apply the ordinary Subspace Theorem with the real and dyadic
places to the integral primitive vectors (y,w,1), choosing w≥0.
At infinity use the forms

    y,    1,    w−√α y−β/(2√α).

The last is O(1/y) by expansion. At 2 take the three coordinate
forms, whose product of absolute values is O(1/y) since b is
fixed. Thus the product over both places is O(1/y), while the
height is comparable to y. The theorem gives a fixed nontrivial
rational linear relation on an infinite subsequence. This would
make w affine linear in y, contrary to the distinct roots.
This final qualitative statement uses the Subspace Theorem.
The bound (3) does not.

## 5. At most one payment near a quarter

There is an absolute ε>0 such that, for all sufficiently large a
and unitary perfect n with log n≤(3+ε)a, **at most one odd prime**
q of n satisfies

    |ν₂(q^ν_q(n)+1)/a − 1/4| ≤ ε.                                 (10)

Suppose otherwise along a sequence with ε tending to zero. Write
t_i for these valuations at two distinct primes q₁,q₂. Use the
application in [CubicDivisionBound](CubicDivisionBound.md).
The product V of extra seed powers and the product of odd parts
over nonseeds both have log size o(a). Thus both q_i are
nonseeds paid by seeds, and q_i=b_i 2^t_i−1 with log b_i=o(a).
Let X_i be a full supplier power, X_i=c_i q_i−1. By (3),

    log X_i=a/2+o(a),        log c_i=a/4+o(a).

The suppliers cannot be the same. Otherwise X₁+1 would equal
U q₁ q₂ with log U=o(a), U even. Taking the exact seed power
P in 2^a+1 and w=X₁/P, we have log w=o(a). The two-factor
case of [VariableBranching](VariableBranching.md) forces
t₁+t₂=o(a), a contradiction.

Thus X₁ X₂ D=V(2^a+1) with D a positive integer of log size
o(a). Put y=2^t₁ and use the small rational coefficients

    u=b₂ 2^(t₂−t₁),      v=2^(a−4t₁).

Their numerators and denominators have log size o(a).
Reduce the identity modulo q₁. At y≡1/b₁ we obtain

    D(u/b₁−1)c₂ + V(1+v/b₁⁴)−D ≡ 0 mod q₁.

All denominators are units at q₁, since it is a prime with
log q₁∼a/4. The first coefficient is nonzero since q₂≠q₁.
Clearing denominators gives

    A c₂ + B = m q₁,

with integral A>0, B signed and log max(A,|B|)=o(a).
Since log c₂∼log q₁∼a/4, also m>0 and log m=o(a).

Now the two polynomials

    G(Y)=(m(b₁Y−1)−B)(uY−1)−A,        J(Y)=1+vY⁴

have fixed degrees and coefficients of log height o(a).
At y they give A X₂ and 2^a+1 respectively. Clearing
denominators, their integer resultant is divisible by the
exact seed power of the second supplier in 2^a+1. This power
has log size a/2+o(a) since the excess divides V. A nonzero
resultant has log size o(a) by the determinant formula. Hence
G and J share a root.

This is impossible. The quadratic G has positive leading
coefficient and G(1/u)=−A<0, so both roots are real, whereas
J has no real root. This proves (10).

## Checks

I replayed [the original controls](check_cubic_division_bound.py)
on 84,180 factor pairs with specified q,t. On the same inputs
I checked (4), both positive differences in §2, (7), the
quartic discriminant, and five consecutive pairs of coordinates
per input in the descent. All 420,900 pairs satisfied (8),
positivity and the denominator bound. These computations check
algebraic identities. The limit arguments are written proofs.
