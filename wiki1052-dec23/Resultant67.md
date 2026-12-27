# The short leg needs irrational shares or infinitely many jumps

Suppose c=0 and w>0 in [Distance66](Distance66.md). If only
finitely many short-leg row extras have positive limiting height,
and w is rational, at least two of those heights are irrational. More precisely,
writing h_i for their heights in path order, at least two ratios

    ρ_i=(1/2+Σ_{j<i} h_j)/h_i

are irrational. If just two ratios are irrational both are badly
approximable. For the assertion about the heights themselves we
assume w rational (in particular at w=1/4), since then a single
irrational height is impossible.

This adapts [CycleResultant61](CycleResultant61.md) to a path
with no closing edge between the endpoints. The modulus here
is the additive offset S. The polynomial evaluated at the end
of elimination is S itself.

## A triangular system

Mark the k positive-height rows. All unmarked extras together
have negligible height by the small-input estimate. For variables
u_i replacing marked extras U_i keep all multipliers and other
extras fixed. Write B_i for the selected payment into marked
row i. Composition up to this row and along the full path gives

    M_i B_i=D_i z+R_i,       m r=I z+S.

Here D_i is the product of earlier extras, M_i the product of
earlier multipliers, and R_i the prefix offset. Each prefix is
nonempty. R_i and S are polynomials of degree at most one in
each variable with coefficients of log o(H) by expansion, since
c=0 and the row count is subexponential. Modulo two they are
respectively the products of all preceding marked variables and
of all marked variables: only the first physical term survives.
The first row is unmarked since it receives a descending payment.

Fix positive integers a_i,b_i. Reduce B_i^{b_i}/U_i^{a_i}
to L_i/J_i. Both are odd with maximum limiting height

    e_i=|b_i(1/2+Σ_{j<i} h_j)−a_i h_i|.

Indeed B_i and U_i are powers of the same prime. Put

    F_i=J_i(D_i m T+T' R_i)^{b_i}−L_i(M_i T')^{b_i} u_i^{a_i}.

At the physical inputs each F_i is divisible by S since
T'z−mT=V S. All coefficients have upper height at most e_i.
Modulo two, F_i reduces to (u_1 ... u_{i−1})^{b_i}, independent
of u_i, since M_i and m are even.

## Eliminate from the last row backwards

Start with W_k=S and put W_{i−1}=Res_{u_i}(W_i,F_i).
At each physical prefix the value remains divisible by S by
the integral Sylvester identity. Inductively W_i modulo two
is exactly (u_1 ... u_i)^{d_i}, where d_i bounds the degree in
each remaining variable and d_k=1. Indeed, the second polynomial
drops to a constant in u_i modulo two, so the determinant gives
the leading coefficient of W_i to power a_i times that constant
to power d_i. Thus d_{i−1}=(a_i+b_i)d_i bounds each remaining
degree by multihomogeneity and is attained for i>1. At i=1
the result is odd. This argument uses the original degrees even
when reduction drops a degree.

If H_i bounds the limiting coefficient log heights of W_i,
take H_k=0 and H_{i−1}=a_i H_i+d_i e_i by the same determinant.
All degrees are fixed before the sequence limit. Since W_0 is
a nonzero integer divisible by S of height w, we obtain

    w ≤ Σ_i e_i (∏_{j<i} a_j) (∏_{j>i}(a_j+b_j)).       (1)

For rational ratios choose exact degrees. One remaining irrational
ratio gives arbitrarily small error by Dirichlet approximation,
with its multiplier in (1) fixed. For two remaining irrationals
suppose one admits denominators q with ε=||qρ|| and qε tending
to zero. Take b=q for this one, and for the other apply Dirichlet
with bound Q=floor(sqrt(q/ε)). The two nonzero contributions
are O(Qε+q/Q), tending to zero. This proves the assertions.

In particular at the quarter endpoint a finite set of rational
jumps cannot work. If there are exactly two jumps, their heights
sum to 1/4 and both ratios above must be badly approximable.
The argument gives no uniform exclusion as k increases.

## Explicit Diophantine restriction for two jumps at the quarter

Let u=4h₁, so 4h₂=1−u. For any reduced rational P/Q in (0,1)
put e=1 if P is even and 2 otherwise, and f=1 if 3 divides
Q−P and 3 otherwise. Then

    u>P/Q  implies  u−P/Q ≥ 1/(ef Q²),
    u<P/Q  implies  P/Q−u ≥ 1/(2ef Q²).                    (2)

In particular sufficiently late continued fraction partial
quotients are at most 11, and those following a convergent
below u are at most 5. A convergent below u cannot have e=f=1.

To see this take a₁=eQ, b₁=eP/2, a₂=f(2Q+P)/3 and
b₂=f(Q−P)/3. In units of one quarter the signed heights of
L_i/J_i are

    v₁=e(P−Qu),     v₂=f(Qu−P).

Write D=a₂+b₂=fQ. The first equation F₁ has leading coefficient
of height max(v₁,0) and all its complex roots have log magnitude
−v₁/a₁ in these units, up to o(1). Since S=A(u₁)u₂+B with A
linear and B constant, the inner resultant has the form

    J₂ C(u₁)^{b₂} A(u₁)^{a₂} − L₂ C₀ (−B)^{a₂},

up to sign, with C linear and all coefficients of A,B,C,C₀
small. Its degree is D by parity. Taking the product over the
a₁ roots and including the leading coefficient of F₁ to degree D
bounds the limiting log of the odd certificate from above by

    D max(v₁,0) + max(a₁ max(−v₂,0)+D max(−v₁,0), a₁ max(v₂,0)).

This is ef Q² |u−P/Q| for u>P/Q and twice this for u<P/Q.
The certificate is divisible by S of height one in these units.
The continued fraction assertions use the strict error bound
1/(a_next Q²) for convergents.

The lower bound u≥1/3 also follows by allowing P=0,Q=1.
Here b₁=0 so choose F₁=U₁−u₁ (with U₁ the actual integer).
The inner resultant still reduces to u₁³ modulo two, and
evaluation at the odd U₁ gives an odd integer of upper height
3u. The earlier single-jump bound with p=0 gives u≤3/4.
