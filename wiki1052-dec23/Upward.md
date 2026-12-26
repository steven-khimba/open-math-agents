# Cancelling downward payments at adjacent cuts

This uses the fixed-parameter [rational abc input](Height.md), now in binary logs. Let a=v₂(n), Y=2^a+1, and m the number of odd rows of a unitary perfect n. Order those rows by increasing full powers X_i. Write H=log₂ X_m. An upward payment goes from an odd row i to a later row j>i and has size q_j^v where v=v_{q_j}(X_i+1)>0. Its target must be repeated, since q_j≤(X_i+1)/2<X_i<X_j.

For T≥1 let s be the number of **distinct** upward targets with log₂ q_j>T. For 0<η<1/2 let Z be the additive constant in (1−η)log z≤log rad(xyz)+Z for coprime x+y=z, in bits. Then

    H ≤ 8 (a + mT + Z + log(2m) + 3) (3+η)^floor((m−1)/2) (11/6)^s.       (1)

Thus if H≥2^(θa) for fixed θ>(log₂ 3)/2 ≈ 0.79248, a positive proportion of all odd rows must be repeated bases q receiving genuine upward transfers, with log₂ q > 2^(δa) for any sufficiently small fixed δ>0. More precisely

    liminf s/a ≥ [θ−δ−(log₂ 3)/2] / log₂(11/6)

at T=2^(δa) along such a sequence, using m≤a+1 and letting η decrease after taking limits. Large simple bases alone cannot supply this condition. The result gives no contradiction for slower growth.

## Adjacent cuts

For the suffix beginning at i let I_i be the product entering it, including supplies from 2. Let L_i be the product leaving it, including dyadic payments. Cancel all internal payments to get

    L_i/I_i = ∏_{j≥i}(1+1/X_j) ∈ (1,2),       D_i=L_i−I_i ≥ 1.

Write B_i=log I_i, h_i=log X_i, c=log(2m). The reciprocal sum gives d_i=log D_i ≤ B_i−h_i+c. Put J_i equal to the part of X_i supplied from outside this suffix. Write X_i+1=A_i U_i where U_i is the product paid to later rows. All binary factors belong to A_i. Use j_i=log J_i and α_i=log A_i. Then

    I_{i+1}=I_i U_i/J_i,           L_{i+1}=L_i X_i/(J_i A_i),
    D_i A_i U_i = I_i + D_i + J_i A_i D_{i+1}.                         (2)

The second line follows by subtracting and multiplying by J_i A_i. In particular all earlier downward payments contained in L_i have disappeared. Define

    f_i=2B_i−B_{i+1}+c+1.

Since log(X_i+1)≤h_i+1, we have f_i≥d_i+j_i+α_i≥0.

## Applying abc to the new three-term identity

Take terms I_i, D_i+J_i A_i D_{i+1}, D_i A_i U_i. After reducing by the common gcd g, bound the radical by

    rad(I_i U_i) · D_i A_i · (D_i+J_i A_i D_{i+1})/g.

Since the largest term before reduction exceeds I_i, restoring g drops a favourable η log g. For i≤m−2 we obtain

    (1−η) B_i ≤ log rad(I_i U_i) + Z + 1
                 + d_i + α_i + max(d_i,j_i+α_i+d_{i+1})
               ≤ log rad(I_i U_i) + Z + 1 + 2f_i + f_{i+1}.

Using 2f_i+f_{i+1}=4B_i−B_{i+2}+3(c+1) yields

    B_{i+2} ≤ (3+η)B_i + log rad(I_i U_i) + Z + 3c + 4.                (3)

Only prime divisors of Y and upward targets enter the radical. This differs from charging all prime bases that occur on either side of one cut.

## Counting new targets

Group successive deletions in pairs starting at i=1. Before a pair let R=a+1+mT+Z+3c+4 plus the log sum of the large upward targets counted in preceding pairs. It covers the additive terms in (3) unless a new large target appears. Let V=B_i+R/2. If no new target appears, V grows by a factor at most 3+η by (3). Otherwise the increment in R is at most log U_i+log U_{i+1}≤3 B_i+3(c+1) since log U_i≤h_i≤B_i+c and B_{i+1}≤2 B_i+c+1. Also B_{i+2}≤4 B_i+3(c+1).

To account for these constants uniformly, use the shifted variable B'_i=B_i+c+1 throughout this counting step, and V'=B'_i+R/2. Then B'_{i+1}≤2 B'_i and (3) still holds with B' in place of B. The increment in R is at most 3 B'_i. Hence a pair with a new target increases V' by at most 11/2, a factor at most 11/6 above the ordinary bound. There are at most s such pairs. Initially B₁=log Y≤a+1. After the pairs at most one step remains and H=B_m since the last suffix has only one row. Bounding twice the initial V' gives (1).
