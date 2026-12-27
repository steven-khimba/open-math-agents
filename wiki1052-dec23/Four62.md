# A uniform interior bound for four balanced rows

Use the hypotheses of [CycleBalance61](CycleBalance61.md) with `k=4`,
`log X_1~H`, and `log X_4~2H`.  Put

    U_j=X_j/D_j       (2<=j<=4).

After taking limits, write

    u_j=lim log U_j/H.

The telescoping and individual balance bounds give

    u_2+u_3+u_4=1,       0<=u_j<=1/2.                           (1)

The weighted certificate in [Weighted62](Weighted62.md) moves this
simplex a definite distance away from all three boundary faces.

## Explicit margin

The limiting full heights and incoming shares are

    x_1=1,
    x_2=1+u_2,
    x_3=1+u_2+u_3,
    x_4=2,

and

    rho_2=1/(1+u_2),
    rho_3=(1+u_2)/(1+u_2+u_3),
    rho_4=(1+u_2+u_3)/2.                                      (2)

For degree pairs `(a_j,b_j)`, Weighted62 says that the weights

    w_j=(b_j x_j-a_j x_(j-1))
        product_(2<=l<j)b_l product_(j<l<=4)a_l

must satisfy

    1 <= sum max(0,-w_j)
         + max(0,w_4,w_4+w_3,w_4+w_3+w_2).                    (3)

The right side is at most `sum |w_j|`.

First suppose `u_2=delta`.  Since the other two entries in (1) are at
most one half, each differs from one half by at most `delta`.  Use

    (a_2,b_2)=(1,1), (a_3,b_3)=(3,2), (a_4,b_4)=(4,3).

Then

    |w_2|<=12 delta,    |w_3|<=12 delta,    |w_4|<=8 delta.

Equation (3) gives `delta>=1/32`.

For `u_3=delta`, use the degree pairs

    (3,2), (1,1), (4,3).

The three absolute weights are at most `8 delta`, `8 delta`, and
`8 delta`, giving `u_3>=1/24`.

For `u_4=delta`, use

    (3,2), (4,3), (1,1).

The corresponding bounds are `8 delta`, `6 delta`, and `6 delta`,
giving `u_4>=1/20`.  Consequently every balanced four-row cycle under
the stated hypotheses satisfies

    u_2>=1/32,       u_3>=1/24,       u_4>=1/20.                (4)

In particular all three extra incoming factors have linear log height.
The cycle cannot degenerate to the excluded three-row configuration.

There is also a qualitative irrationality restriction.  At least two of
`u_2,u_3,u_4` are irrational.  Their sum is rational, so exactly one
irrational member is impossible.  If all were rational, all three shares
in (2) would be rational, contrary to [CycleResultant61](CycleResultant61.md).

## Why the first simultaneous identity gives no more

The natural simultaneous resultant choice takes `a_j=b_j=1` at all
three marked vertices.  Since `X_j/D_j=U_j`, its closing integer is

    Z = B_1 A_2 A_3 A_4 U_2 U_3 U_4
      + C_1 B_2 A_3 A_4 U_3 U_4
      + C_1 C_2 B_3 A_4 U_4
      + C_1 C_2 C_3 B_4.                                      (5)

This odd integer is divisible by `D_1`, but it is not independent.  The
product-difference identity in CycleBalance61 shows term by term that

    Z=T D_1.                                                    (6)

Thus the all-degree-one certificate is exactly the small positive defect
already used in the balance argument.  At the level of heights it gives
equality `u_2+u_3+u_4=1` and no strict margin.

The individual cut identities have a related limitation.  Put

    Q_j=product_(i<j) C_i,       P_j=product_(i<j) L_i,
    C^j=product_(i>=j) C_i,      L^j=product_(i>=j) L_i,

where `L_i=A_i U_i`.  Substitution and telescoping give the exact formula

    Z_j = D_j Q_j^2 C^j
          - 2 D_j Q_j P_j L^j
          + D_1 P_j^2 L^j.                                    (7)

Let `p_j` be the common base of `U_j` and `D_j`.  If
`nu_(p_j)(U_j)<nu_(p_j)(D_j)` and `p_j` divides none of the other
displayed factors, the last term of (7) contains exactly the `U_j` part,
while the first two contain the larger `D_j` part.  Hence

    nu_(p_j)(Z_j)=nu_(p_j)(U_j).                                (8)

Generically, therefore, each modular identity captures exactly one extra
factor and no hidden second copy.  A direct Chinese-remainder product only
adds the three separate size bounds.

## Remaining gap

Equations (4) and (8) substantially narrow the four-row escape but do not
exclude it.  A surviving point lies in the compact polygon

    u_2+u_3+u_4=1,
    1/32<=u_2<=1/2,
    1/24<=u_3<=1/2,
    1/20<=u_4<=1/2,

and has at least two irrational increments.  The degree-one simultaneous
identity collapses to (6), while the cut identities are generically exact
at one extra factor.  A full exclusion needs a second independent identity
at one base, or a cross-identity carrying two different `U_j` within less
than the sum of their separate coefficient heights.
