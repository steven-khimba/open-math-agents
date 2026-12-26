# Two successive exceptional squares

Use the repeated-root trees, marks and omissions of
[SquarePaths](SquarePaths.md), including h_i≥H_i/4 at every mark.
All logarithms are binary. The same external inputs are used.

Suppose marked tree i sends at least one transfer **outside its
omitted row** to another marked root q. Write o for the omission
in i. Erase every q-part from its transfer products U_v, calling
the results U'_v. Define

    P_i(q)=1+∑_{v≠o}(log U'_v)^β + ∑_{v≠o,t_v≥9} t_v^β.

**Local bound.** With H_q=log(q²) and V_q as in SquarePaths,

    H_q^β ≪ P_i(q) + V_q.                                         (1)

The right side contains neither the transfer to q nor the odd
outputs on the omitted rows of either tree. This saves the
quadratic loss at q whenever i has no other substantial costs.

**Global consequence.** In the acyclic graph of SquarePaths,
call a mark branching when it has at least two **different**
retained successors. Let d be the maximum number of repeated
vertices on a path, and r the maximum number of branching marks
on a path. In estimate (2) there we may replace k by

    min(k, floor((d+r+1)/2)).                                     (2)

In fact the better count is to leave out every marked vertex
that is the sole retained successor of some marked vertex.
This applies regardless of the exponents at the other primes.
For bounded T and b, and bounded r, it gives

    d ≥ (2/log u) [log log a − log log log a − O(1)].

Indeed if d already exceeds a sufficiently large multiple of
log log a this holds directly. Otherwise use the improved
estimate and take logarithms twice. Neither this bound nor (1)
excludes long paths.

## What a mark implies

Write the expansion for i as in SquarePaths, with U now the
multiplier of the tail **above** its chosen run. Thus

    p²=UF 2^(t+h)−UG 2^h + C,      C=U−v=c²,
    p=L−c,      L²=UF 2^(t+h),     L>2c.

The final inequality follows from F 2^t>G and 2Lc=UG 2^h.
In particular gcd(c,L)=1 because p is prime and c<p.
For each odd prime ℓ we have

    ν_ℓ(F) + ν_ℓ(C) = ν_ℓ(U) + 2ν_ℓ(G),                         (3)

from U G² 2^h=4 F C 2^t. In particular every prime in U occurs
also in F, since it divides L and is coprime to C. As q has
exponent two and the aggregate from i is even, i supplies both
copies. If one occurs in U then exactly one occurs in F.

Put E=(P_i(q)+V_q)^(1/β). Argue along a sequence where
log q/E tends to infinity. The first run in tree i has length
h≥H_i/4≥(log q)/4, since any transfer there is smaller than the
full root. We reach a contradiction in both cases below.

## Both copies below the run

Suppose q does not divide U. Since q divides F, (3) gives q|G.
In particular the input z of the run satisfies z−1=F 2^t−G≡0
modulo q. Take the last payment to q in upward order before the
run. It is not at o by hypothesis. Its output on the path is
−1 modulo q. The intervening maps up to z compose to y↦M y−b
with 0≤b<M. Consequently q divides M+b+1.

These intervening maps have log M≪E. They have no q-part, and
their nonunit moment is O(P_i(q)) by the finite bound for steps
through eight used in FreeStep. At their upper end the chosen
longest run is a boundary at least as long as every run in the
piece. The [one-sided gap induction](FreeStep.md#1-bounding-the-gaps-between-runs)
therefore bounds the entire piece. This contradicts log q/E→∞.

## A copy on either side

Now q occurs just once in U. In the tail above the chosen run
evaluate the maps starting at **1**. The result is c². Up to
the map paying q the total multiplier has log O(E), excluding
that map. This follows by the same one-sided gap estimate from
the chosen run. After the map paying q, set aside a longest
long unit run of length l, using l=0 at the top if absent.
The two sides of this latter run have total log cost O(E) by
the one-sided estimate, or the short-run bound when l=0.
The odd factor remaining on removing q at the payment itself
also has log O(E). All these cost estimates use the actual
path before the substitution at 1.

With that substitution, the input to the latter run minus one
is A q−B. Indeed at the payment the value is a positive integer
multiple of q minus one, and subsequent maps are y↦m y−1
with m≥2. Thus A,B are positive, B≥2 and log(AB)=O(E).
Writing the maps after this run as y↦V y−w gives

    c²=V 2^l (A q−B)+C',          C'=V−w≥1,    log V=O(E).        (4)

In the marked tree at q we have

    q=α 2^k−s,        s²=C_q,       α odd,       log(2αs)≪E.

This follows from the exact square there and W_q≪V_q, using
the odd part of L_q²=U_q F_q 2^(t_q+h_q), where the subscripts
here denote expansion coefficients. Hence k=log q+O(E).
Substitute in (4) to get

    c²=VAα 2^(k+l) − V(A s+B) 2^l + C'.

The middle coefficient exceeds C', the positive leading term
dominates the middle term and the coefficient logs are O(E).
Since c²≥A q−B, the small-height conclusion of
[DyadicSquare](DyadicSquare.md) is impossible. Its exact square
case gives |l−k|≪E and C'=δ². In particular l∼log q.

### Comparing the three runs

The chosen runs at i and q, and the latter run of length l at i,
all have length ≫log q. Their input and output values equal
one modulo a common odd Q with log Q≫log q. This is the
[run modulus proof](AllRuns.md#uniform-modulus-by-excluding-two-squares)
with at most six exceptional primes removed instead of four.
For the latter run the actual input is congruent to the one
evaluated above, since the first run at i ends at 1 modulo Q.
Thus A q−B≡0 modulo Q. From the chosen run at q we likewise
obtain q²≡s² modulo Q. Remove from Q its prime factors dividing
α, costing O(E) in log since Q is squarefree. On the remaining
modulus q+s=α 2^k is invertible, so q≡s. Therefore A s−B
is divisible by a modulus of log ≫log q, yet has absolute value
at most 2^O(E). It must vanish.

Write c=L'−δ from the second exact square. Its two identities are

    (L')²=VA(q+s) 2^l,           2L'δ=V(A s+B) 2^l.

Using A s=B gives s L'=δ(q+s) and hence s c=δ q.
But q is prime and s<q, so q|c. This contradicts gcd(c,L)=1
since q|U. This proves (1).

## Counting losses

Use the costs c_i in the propagation argument of SquarePaths.
If a marked i has sole retained successor q and q is marked,
then P_i(q)≤1+c_i. All its non-omitted transfers to other
recipients were removed. Also V_q≤1+c_q+∑_{q→j} y_j with
y_j=H_j^β and retained edges counted with multiplicity.
Thus (1) permits the **linear** recursion at q after adding
the predecessor's charge. Choose just one such predecessor
for each improved q. Each i is used at most once.

First give every repeated tree with no cost and no retained
successor its unit charge as in SquarePaths. If q has no retained
successor the unit term is then covered, and otherwise some y_j
exceeds one. Thus the total modified charge is O(T). No ignored
transfer is restored. Use exponent one at all improved q in the
propagation proof. If two adjacent vertices on a path still both
have exponent u, the first is a branching mark. In a path of
length m counting vertices, s positions with exponent u force at
least 2s−m−1 adjacent pairs of these positions. This proves (2).

## Local checks

[Lean](AdjacentSquares.lean) checks the collision calculation,
prime divisibility, residue and counting steps. [Axioms](AdjacentSquares.log).
The [finite checks](check_square_paths.py) exercise both payment
patterns, 627 algebraic collisions and 1,000 directed acyclic
graphs. [Transcript](square_paths.log). The synthetic paths
test identities only. For branching see [the rank argument](BranchingSquares.md).
