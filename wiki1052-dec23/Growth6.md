# More than L^(7/3) distinct ancestors with unrestricted merging

Conditional on [Width6](Width6.md) and the cubic common-factor
estimate in [Merge6](Merge6.md), including the external geometric
inputs used there. The function-field inequality is also stated
in [Corvaja and Zannier, Theorem 1](https://ems.press/content/serial-article-files/31918?nt=1#page=1).
This is a draft. Use the same limiting odd
ancestry with radical rate at most C, terminal payment c≥ε>0,
layer size m_i and layer radical rate R_i. Put

    T_i = Σ_{u∈D_i} H_u,       M_L = Σ_{i=1}^L m_i.

Then, with an absolute implied constant,

    M_L ≫ (c/C)^(4/3) L^(7/3)       for L sufficiently large,
    M_L / L^(7/3) → ∞.                                              (1)

The first bound has a threshold depending only on C/c and
transfers at each fixed large L to sufficiently large a. The
second is within each limiting graph. No bound on total height,
number of recipients, algebraic ranks or repeated visits is used.

## A local estimate that pays for excessive height

Let E_i be the total outgoing weight from D_i into D_{i−1} and
D_i combined, for i≥1. Put B_i=R_{i−1}+R_i and U_i=m_i^(3/4) B_i.
We claim

    c ≤ T_i ≤ E_i + E_{i+1},      E_i ≤ 6U_i + T_i/4.                (2)

The lower bound follows from the cut into the preceding ball.
For the upper bound count all incoming weight of D_i. The part
from earlier layers is at most the entire weight leaving the
preceding ball. That in turn is at most its incoming cut, supplied
by D_i and counted in E_i. Internal edges are also in E_i.
Only D_{i+1} can supply the rest. This uses finite balls and
does not subtract two infinite sums.

For the other inequality keep one copy per edge counted in E_i,
of total weight S. Then E_i≤S+R_i by abc. Write d_v for the
number of these suppliers to v. By Cauchy–Schwarz,

    S² ≤ B_i Σ_v b_v d_v² ≤ B_i ( S + 2 Σ_{u<r in D_i} G_ur ),

where G_ur is the log gcd rate of the two shifts. The
cubic bound G_ur³ ≤ 54 H_u H_r (b_u+b_r) and Hölder give

    Σ G_ur ≤ 54^(1/3) (Σ H_u H_r)^(1/3)
              (Σ (b_u+b_r))^(1/3) (m_i²)^(1/3)
           ≤ 4 m_i T_i^(2/3) R_i^(1/3).

Thus S ≤ B_i + 3 U_i^(2/3) T_i^(1/3). Use weighted AM–GM in
the form 3 U^(2/3) T^(1/3) ≤ 4U+T/4 to obtain (2). The key
point is that an arbitrarily large T_i also requires a large
incoming cut or large internal payments.

## Summation

By (2),

    T_i ≤ 8(U_i+U_{i+1}) + T_{i+1}/3.

Write p=4/7. Raising to p and using subadditivity, then summing
from j to k and absorbing the term with factor 3^(−p), yields

    (k−j+1)c^p ≪ Σ_{i=j}^{k+1} U_i^p + T_{k+1}^p
                 ≤ M_{k+1}^(3/7) (Σ_{i=j}^{k+1} B_i)^(4/7)
                    + T_{k+1}^p.                                   (3)

Here Hölder uses (3/4)p=3/7. Choose j=ceil(L/4) and choose
k+1 in [ceil(3L/4),L] with m_{k+1}≤4 M_L/L. Since each row
has H_u≤2C, T_{k+1}≤8C M_L/L. If M_L≥L^(5/2) the desired
bound is immediate. Otherwise T_{k+1}^p ≪ C^p L^(6/7), absorbed
for L sufficiently large depending only on C/c. Now use
Σ B_i ≤ 2C for the first bound of (1). The same sum over the
displayed moving interval tends to zero, proving the second.

This still allows indefinitely many distinct prime sequences
of rapidly decreasing base rates. The proof does not give a
uniform upper bound on the depth at finite a.
