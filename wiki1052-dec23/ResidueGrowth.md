# A modular bound for successive cuts

This argument is elementary. It applies to any selection of odd rows, sorted by increasing full powers, with all payments to or from the other rows treated as external. All logs are binary. Write

    t = 8/15,        λ = 276/167 = 1.6526946…

For one repeated prime p^e and any selected simple return forest as in [ReturnRecurrence](ReturnRecurrence.md), let N count selected sites and all their simple ancestors, and put B=(e−Σ h_j) log p, where h_j are the selected return exponents. Then

    e log p ≤ 8 λ^N (B + log(4(N+1)) + 2).                      (1)

Since N<B, this gives

    B ≥ (1/log λ) log(e log p) − O(log log(e log p)),

with 1/log λ > 1.37. The earlier coefficient was about 1.099. The older estimate in terms of just the number of marked sites can still be stronger for long paths. The two bounds hold simultaneously.

## General form with multiple recipients

For a list of m odd rows write X_i for its increasing full powers. For the suffix beginning at i let I_i be the entering product and L_i the leaving product, counting the binary payments and including all external rows. Let D_i=L_i−I_i, B_i=log I_i, w_i=log(X_i+1), c=log(4m). As in [the adjacent-cut identity](Upward.md),

    1 ≤ D_i ≤ 2^c I_i/(X_i+1),      w_i ≤ B_i+c.

Indeed D_i/L_i≤m/(X_i+1) and L_i<2I_i. Let U_i be the product paid by row i to later rows in the list, J the part of X_i supplied from outside this suffix. At i<m choose any integers z≥2, b≥0 and h≥1 giving

    I_i = T z^b,       U_i = R z^h.

T and R must be positive integers. They may share factors with z. Define

    P_i=B_i+t w_i,     E_i=t log T+(1+t)log R.

Then

    P_{i+1} ≤ λ P_i + E_i + 2(c+2).                           (2)

When U_i=1 use E_i=0. One may minimise E_i over representations, for example taking z=U_i and b=0 when U_i>1. A separate universal bound follows from B_{i+1}≤B_i+w_i and w_{i+1}≤B_{i+1}+c. They give P_{i+1}≤(1+t)(B_i+w_i)+tc. Subtracting 2P_i gives (1−t)(w_i−B_i)+tc≤c. Thus one may use 2P_i+c.

## Proof of (2)

Suppress subscripts at the current cut and use primes for the next cut. Put X+1=A z^h, so A is even and contains R. By moving the row across the cut,

    I'=I R z^h/J,       L'=L X R/(JA),       J (A/R) D'=D X−I.

Write b=kh+r with 0≤r<h. Reducing the last identity modulo X and using A z^h≡1 gives two positive multiples of X,

    T z^r + J (A/R) A^k D',         T + J (A/R) A^(k+1) z^(h−r) D'.

They imply

    D' ≥ z^h / (16 J A^k T).                                   (3)

Indeed X≥A z^h/2. If T z^r≤X/2 the first multiple gives the result directly. If T>X/2 then z^h<4 T/A and D'≥1 suffices. Otherwise the second multiple gives D'≥z^h/(4 J A^(k+1) z^(h−r)), and the failure of the first case gives A z^(h−r)<4 T.

Write y=h log z and α=log A, so w=y+α. The integer gap D'≥1 and (3) give

    B' ≤ B+y+log R,
    w' ≤ B+log R+c+4+log T+min(y,kα).

Here the J factor cancels against the denominator of I'. Consequently it suffices to show

    (1+t)B + y + t min(y,kα) ≤ λ (B+t(y+α)) + c.              (4)

For k=0 or 1 use min(y,kα)≤α and y≤B+c. The inequality follows from 2+t≤λ(1+t), λt<1 and λ≥1. For k≥2, we have ky≤B. The left side minus the right side before adding c is maximised in α≥0 at α=y/k, since k>λ. It is then increasing in y. At y=B/k the required comparison is

    (1+t)(k²+k) ≤ λ(k²+tk+t).

After multiplication by 15·167 the difference of right and left is (k−3)(299k−736)≥0 for integer k≥2. This proves (4). The accumulated constant c+t(c+4) is at most 2(c+2). For U=1, B'≤B and w'≤B+c suffice directly.

## Application to a return forest

Use only the retained simple vertices and the origin p^e. All simple vertices are below the origin because each is a proper factor of its parent's successor, of size at most half that successor. At every suffix the only possible external input is to p, since each remaining simple vertex has its unique parent later in the list. Payments to later rows from a simple vertex can only go to p. Thus I_i is a power of p and U_i is a power of p or 1. There is no E_i penalty. The initial B₁ is at most B because all selected copies are internal. In the last suffix B_{N+1}=e log p. Iterating (2) and using P₁≤(1+t)B+t c proves (1).

## Mixed payments and scale

For the full list of odd rows, B₁=log(2^a+1). If E_i≤ε P_i except at s steps then

    log X_m ≤ 8(a+c+3) (λ+ε)^(m−1−s) 2^s.

This follows by iterating the two bounds, summing the additive errors by a geometric series with ratio at most 1/λ after normalisation. Thus growth log X_m≥2^(θa) for θ>log λ requires linearly many steps where a common power does not account for both products up to small relative logarithmic errors (take ε sufficiently small). This threshold concerns concentration in powers of the same integer. It is distinct from the abc estimate for the number of large prime bases. Neither condition is known to be mandatory at all steps, and the argument does not bound a.
