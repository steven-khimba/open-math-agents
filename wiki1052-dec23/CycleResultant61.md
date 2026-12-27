# A parity obstruction for cycles with one unrestricted output

Use binary logs. Number k≥2 marked odd rows in cyclic order. Assume

    D_1 | X_1,     D_1 | A_k X_k + B_k,
    A_i X_i + B_i = C_i D_{i+1}     (1≤i<k).

A_i,B_i are positive odd integers and C_i positive even integers.
For 2≤j≤k write X_j=p_j^e_j and D_j=p_j^h_j with 1≤h_j≤e_j.
In a direct cycle A_i=B_i=1. The multiplier on the closing
edge is unrestricted, allowing a large side output.

Consider a sequence with fixed k, scale H→∞, all log X_i=O(H),
log D_1≥cH for some c>0 and all displayed coefficients of log o(H).
Pass to limits ρ_j=lim h_j/e_j for 2≤j≤k.

**At least two of these shares must be irrational. If exactly two
are irrational, both must be badly approximable**, meaning that
inf over positive integers a of a times the distance from aρ
to the nearest integer is positive. Two marked vertices never
suffice, even with arbitrarily large exponents. No abc input is used.

## Integer certificate

Choose arbitrary positive integers a_j,b_j. Write

    U_j/V_j = X_j^b_j / D_j^a_j

in lowest terms. Both are odd, and since the base is common,

    log max(U_j,V_j) = |b_j − a_j h_j/e_j| log X_j.

Start with P_1(x)=x. For j=2,...,k put i=j−1 and form

    F_i(x,y)=U_j(A_i x+B_i)^a_j − V_j C_i^a_j y^b_j,
    P_j(y)=Res_x(P_i(x),F_i(x,y)).

Every P_j(X_j) is divisible by D_1 by the integer Sylvester
identity, since F_i(X_i,X_j)=0. Modulo two the first resultant
is constant one. Each subsequent resultant is again one modulo
two. Indeed F_i reduces to (x+1)^a_j with leading coefficient
one. The other polynomial reduces to one, possibly dropping degree,
which does not change this value since F_i remains monic modulo two.
Equivalently evaluate the first polynomial at the roots of the
second with multiplicity, keeping the original degrees for the sign.

For d_i=deg P_i we have d_1=1 and d_j=b_j d_i by taking the top
y coefficient. Thus

    Z = A_k^d_k P_k(−B_k/A_k)

is an odd integer divisible by D_1. Reduce the homogenised
polynomial at −B_k ≡ A_k X_k modulo D_1, without dividing by A_k.
In particular Z cannot vanish.

Let L_i be the log of the sum of absolute coefficients of P_i.
The determinant expansion, bounded by the product of row sums of
coefficient norms, gives L_1=0 and

    L_j ≤ a_j L_i + d_i [ |b_j−a_j h_j/e_j| log X_j
                     + log((A_i+B_i)^a_j+C_i^a_j) ].
    log D_1 ≤ L_k + d_k log max(A_k,B_k).                       (1)

These inequalities hold individually for all degree choices.
For example in a direct two-vertex cycle

    log D_1 ≤ |b−a h_2/e_2| log X_2 + log(2^a+C_1^a).

## Taking limits

Take fixed degrees first. Put M=max_j limsup (log X_j / H).
Iterating (1) gives

    c ≤ M Σ_{j=2}^k |b_j−a_jρ_j| ∏_{2≤l<j} b_l ∏_{j<l≤k} a_l.    (2)

No share is zero. From the row equality, log D_{i+1}≥log X_i−o(H),
so by induction every log D_j≥cH−o(H).

Take exact degrees for rational shares. For one irrational share
the remaining error can be made arbitrarily small by Dirichlet
approximation, contradicting (2). For two irrational shares let
the first chosen one fail bad approximability. Choose denominators
q→∞ with error ε=||qρ|| satisfying qε→0. For the other use
Dirichlet with Q=floor(sqrt(q/ε)), giving denominator ≤Q and
error ≤1/Q. The right side in (2) is then O(Qε+q/Q)=o(1),
in either ordering. All numerators can be taken positive and at
most their denominators. This proves the assertion.

## Compression and limits

Intervening odd rows can be suppressed when their total extra
incoming and outgoing factors have log o(H). For example if

    A X+B=C y,     I y+1=M D,

with I odd and M even, substitution gives

    I A X + (I B+C) = C M D.

Parity is preserved. Iterating, log coefficients are bounded by
the sum of logs of factors plus O(chain length), which is absorbed
by the even multipliers. A large multiplier is allowed on the last
physical step of the closing chain since only divisibility is used.

Thus a bounded number of marked vertices with bounded exponents
after the first cannot sustain such a cycle. A second large side
output, an increasing number of substantial merges, or multiple
irrational shares can defeat this argument. The hypotheses have
not been deduced for every equality pattern in [EntropyGap](EntropyGap.md).
