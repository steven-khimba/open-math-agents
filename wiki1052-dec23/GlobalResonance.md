# A simultaneous restriction on all payments to 2

Let n be unitary perfect, a=ν₂(n), m the number of odd primes,
X_i their full powers ordered by decreasing t_i=ν₂(X_i+1).
Thus Σ t_i=a+1. Use binary logs.

Take a spanning tree directed from 2 keeping every edge from 2.
Breadth first search works since the reachable vertices have integral
abundance greater than one, hence include every vertex. Write I_i
for X_i divided by its incoming tree payment, J=Σ log I_i. Put

    C=2J+m+3,       R_k=Σ_{i>k} t_i.

For every d>0 and nonnegative integers b_i, not all zero,

    d ≤ C + Σ |t_i − d b_i|.                                   (1)

Consequently t_1≤k!(R_k+C) for every 1≤k≤m, improved at k=3 to
t_1≤4(R_3+C). There is no restriction on branching or multiplicity.

## The full identity

Adapt [TreeObstruction](TreeObstruction.md) to the entire forest.
Write O_i for the odd output outside tree edges. W=∏ I_i=∏ O_i.
With products over tree children set

    F_i(x)=2^t_i O_i x^b_i ∏_j (F_j(x)/I_j) − 1,
    G(x)=W ∏_{j child of 2} (F_j(x)/I_j),
    P(x)=G(x)−W(1+2^a x^Σb_i).

Since F_i(1)=X_i, P(1)=0. But P is nonzero. Any F_i with b_i>0
changes sign between zero and one. At its positive root its odd
parent takes value −1, so a root propagates up to G by continuity.
At this root P is strictly negative.

Each term of G corresponds to the subset S taking product terms
before stopping on the boundary. Apart from sign and 2^Σ_S t_i,
its coefficient is an integer at most W² since each denominator
appears at most once and cancels into W. Its degree is Σ_S b_i.
Put δ_i=t_i−db_i, L=Σ min(δ_i,0)−1 and U=Σ max(δ_i,0).
Every term of P of degree j has explicit binary exponent between
dj+L and dj+U, including the last term since a=Σ t_i−1.
Take the least degree j with nonzero collected coefficient. Its
absolute value is at most (2^m+2)W² 2^(dj+U). Since P(1)=0,
all higher terms together cancel it, so it has absolute value at
least 2^(d(j+1)+L) by divisibility. This gives (1).

## A factorial bound

Write E=R_k+C. The symmetric convex body

    |x_1| E/t_1 + Σ_{2≤i≤k} |x_i−x_1 t_i/t_1| ≤ 1

has volume 2^k t_1/(k! E) by a triangular change of variables.
If t_1>k! E, Minkowski's convex body theorem gives a nonzero
integer point in its interior. Its first coordinate cannot vanish.
Choose the sign making it positive. All remaining coordinates are
nonnegative by the strict inequality. Use d=t_1/x_1 and b_i=x_i
up to k, zero afterwards, contradicting (1).

For k=3 put u_i=dist(t_i/t_1,ℤ) for i=2,3. Applying (1) with
d=t_1 and nearest multiples for the first three gives
u_2+u_3≥1−E/t_1. At d=t_1/2 the sum of the two new distances
in units of d is at most 2−2(u_2+u_3), since dist(2x,ℤ)≤
1−2dist(x,ℤ). It is at least 1−2E/t_1, proving t_1≤4E.

## A consequence with no tree in the statement

Take S the odd primes dividing 2^a+1, c=Σ_S t_i≤2m by the
order obstruction in [InternalPayments](InternalPayments.md).
Write V=(∏_S X_i)/(2^a+1), H=∏_{i outside S} ((X_i+1)/2^t_i).
The outside abundance is at most two, giving n≥2^(3a−c) V H.
Each outside vertex with base q has I_i≤X_i/q and 2^t_i≤q+1
by parity and odd exponent lifting. Hence

    J ≤ log(VH) + Σ_{q outside S} log(1+1/q)
      ≤ log n − 3a + 3m.

Thus C may always be replaced by 2(log n−3a)+7m+3. If
log n=3a+o(a) then m=o(a) by m!≤n. In particular

    t_1 ≤ a/2+o(a),        R_2 ≥ a/5−o(a),       R_3 ≥ a/13−o(a).

Indeed a+1≤k t_1+R_k. More generally R_k≥a/(1+k k!)−C
for every k≤m. Even a growing k is allowed when k k! C=o(a).
This does not exclude many small payments or establish a strict
gap above 3a by itself.

[Arithmetic replay](check_global_resonance.py) and [output](global_resonance.log).

## Removing the dependence on the total number of rows

In (1) one can replace C by

    C_s = 2J + 3s + 3,       s = #{i : b_i>0}.

Consequently the factorial bound and the estimate for
three rows hold with 2J+3k+3 instead of C. For example even if
log n/a is unbounded, J=o(a) suffices for the three displayed
asymptotic restrictions. This includes squarefree odd parts.

Call vertices with b_i>0 marked. For a polynomial use the sum of
absolute coefficients weighted by 2^(−dj) in degree j. This norm
is submultiplicative. For each subtree divide the norm of F_i by
the product of all O_v 2^max(δ_v,0) in that subtree. Replace this
ratio by one if it is smaller, and call the result Z_i. In a subtree
without marks Z_i=1, by the constant formula F_i=X_i and induction.

In any other subtree let r_i count unmarked vertices therein.
The norm recurrence and I_j≥1 give

    Z_i ≤ ∏_children Z_j + 2^(−r_i)
        ≤ (1+2^(−r_i)) ∏_children Z_j.

Indeed every unmarked vertex contributes at least two to the
normalisation. Marked vertices each cost at most a factor two.
Assign each remaining ancestor of a mark to one descendant mark.
For any fixed mark its assigned ancestors lie on a chain with
strictly increasing positive r_i going upwards. Hence their
combined factors are at most exp(Σ_{r≥1}2^(−r))=exp(1).
Thus the norm of G is at most W² 2^U (2 exp(1))^s.
The other two terms add at most 2W 2^U. The same least-degree
argument proves the new constant since 2 exp(1)<8. The lower
divisibility bound uses the original expansion, unchanged.
