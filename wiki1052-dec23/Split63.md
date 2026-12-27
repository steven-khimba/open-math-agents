# Moving the modulus past several large side factors

Use a cyclic system

    A_i X_i+B_i=C_i D_(i+1),       i modulo k,                 (1)

where `A_i,B_i` are positive odd integers, `C_i` is positive even,
and

    X_i=p_i^e_i,       D_i=p_i^h_i,       1<=h_i<=e_i.

All logarithms are binary. A factor `C_i` contains the outputs at row
`i` which are not followed by the selected cycle edge. It may have
arbitrary size.

The certificate in [CycleResultant61](CycleResultant61.md) suppresses
one such multiplier on its closing edge. The point here is that the
closing edge and the starting modulus can be moved around the cycle.

## The rotated certificate

Fix a starting index `s`. Read the cycle from `s` and close it with
the row `s-1 -> s`. Put

    U_j=X_j/D_j,

and define the coefficient budget which omits the closing multiplier

    R_s = sum_(i!=s-1) log(A_i+B_i+C_i)
            + log max(A_(s-1),B_(s-1)).                         (2)

The whole factor `C_(s-1)` is absent from `R_s`, irrespective of its
size. The starting extra `U_s` is absent from the resultant as well,
because the initial polynomial is just `P_s(x)=x` modulo `D_s`.

Choose a second index `t!=s` and positive degrees `a,b`. Give degree
`(a,b)` to `t` and degree `(1,1)` to every other nonstarting index.
Exactly the coefficient-norm induction of [Cluster62](Cluster62.md)
gives

    log D_s <= Q E_(s,t)
                 + |b-a h_t/e_t| log X_t,                      (3)

where

    Q=max(a,b),
    E_(s,t)=sum_(j!=s,t) log U_j+R_s.                           (4)

With degree one everywhere, the simpler exact bound is

    log D_s <= sum_(j!=s) log U_j+R_s.                          (5)

Parity is unchanged by the rotation. Every propagated polynomial is
one modulo two, and the final odd integer is divisible by `D_s`.

Thus moving the modulus hides two quantities simultaneously:

1. the entire side multiplier on the closing row;
2. the entire extra factor at the starting row.

This is useful when a dominant side output is immediately followed by
a dominant extra input in the chosen cyclic order.

## A side-cluster lower bound

Consider a sequence with scale `H` tending to infinity and assume

    log D_s >= cH,        log X_t <= MH                         (6)

for fixed M≥c>0. As in Cluster62,

    liminf E_(s,t)/H >= c^2/(16M).                              (7)

Indeed pass to a subsequence giving the lower limit ε and a
limiting share ρ at t. If ε<c/2 then log D_t≥log D_s−R_s
from successive rows, so ρ≥(c−ε)/M>c/(2M). Take Q=ceil(2M/c).
Dirichlet supplies a,b≤Q with |b−aρ|≤1/Q and both positive
because ρ>1/Q. Thus c≤Qε+M/Q, giving even ε≥c²/(6M).
The case ε≥c/2 is immediate.

If no second core is retained, (5) gives the stronger linear bound

    liminf [sum_(j!=s) log U_j+R_s]/H >= c.                     (8)

Consequently one unrestricted closing side factor cannot be followed
around the rest of the cycle only by negligible extras and negligible
side factors. After the largest side factor is hidden, the remaining
cycle still carries positive total logarithmic mass.

## Two or more separated large sides

Apply (5) after every possible rotation. For fixed cycle length, suppose all extras are
`o(H)` and all coefficients other than selected side multipliers are
`o(H)`. After passing to a subsequence, suppose the normalised side
logs converge and write

    d_s=liminf log D_s/H,
    c_i=lim log C_i/H.

For every rotation at which these limits exist, (5) implies

    d_s <= sum_(i!=s-1) c_i.                                    (9)

Thus a cycle with two separated macroscopic sides must satisfy

    c_(i_2)>=d_(i_1+1),       c_(i_1)>=d_(i_2+1)

after labelling the two closing positions appropriately. More
generally, deleting any one side from the cyclic list leaves side mass
at least the downstream modulus scale. A single dominant side with all
other side mass `o(H)` is impossible.

With one Diophantine core extra, replace each `d_s` in this statement
by the positive cluster constant in (7). This permits many individually
small side factors, but their total away from every chosen closing
position must be macroscopic.

## Several return paths

The rotation can be applied separately on different directed return
paths. Let a selected payment enter `D_s` from a vertex `v`, and let

    P_1,...,P_m

be internally vertex-disjoint directed paths from `s` back to `v`.
Each `P_l` together with the closing row `v -> s` is a cycle. The
same factor `C_v` is unrestricted on every one of these certificates.

Assume each cycle satisfies (6) with common constants `c,M`, and on
each path retain at most one core extra. Let `E_l` be its residual
budget from (4). Then (7) gives

    liminf E_l/H >= c^2/(16M)          for every l.              (10)

Because the path interiors are disjoint, their extra-factor and
interior coefficient budgets are disjoint. Assume the common closing
coefficients `A_v,B_v` have log `o(H)`, as in the small-coefficient
cycle setup. The starting extra and the large closing multiplier were
omitted already. Therefore

    liminf sum_l E_l/H >= m c^2/(16M).                           (11)

This is a genuine multiple-path gain. A large closing side output can
be hidden on every return cycle, but each independent return path must
carry its own positive residual cluster.

In graph language, after choosing a large closing side at `v`, every
return path from the selected child to `v` must meet macroscopic side
or extra mass. A family of disjoint clean return paths is therefore
bounded by the total available residual mass.

## What cannot be cancelled by moving the modulus

On a single directed cycle, one rotation removes only one multiplier
`C_i`. Two arbitrary large side factors at different vertices cannot
both be made closing factors in the same certificate. Applying two
rotations gives the paired lower bounds (9), rather than a
contradiction.

The product identity

    product_i C_i - product_i(A_i U_i) > 0

does cancel the leading cyclic products, as used in
[CycleBalance61](CycleBalance61.md), but its positive remainder may
have macroscopic height when the number of large sides or marked
vertices grows. There is no uniform coefficient saving from that
identity alone.

Thus the rigorous gain is structural.

* One dominant side is excluded.
* Several separated sides must remain balanced after every rotation.
* Internally disjoint return paths each require a separate positive
  residual cluster.

A cycle with two or more balanced macroscopic side factors on every
available return path remains outside the present resultant method.
