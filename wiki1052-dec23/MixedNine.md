# A nearly linear mixed chain with recurring prime triples

Let n be unitary perfect, a=v₂(n), X_v the full power of prime v
in n, and t_v=v₂(X_v+1). All logarithms are binary. Use either
setting of [EightSteps](EightSteps.md). Choose a single incoming
payment M_v for each odd prime v and set J=log ∏(X_v/M_v), using
all odd rows. Alternatively follow whole payments from 2, stopping
before the first split primes. Take J to be the log product of
payments to those stops, using just the reached odd rows. Write

    β = 0.36937,      B = 1 + J + ∑_{t_v ≥ 11} t_v^β.

**Result.** There is an absolute C>0 such that either B≥a^β/C
or one chain of distinct full odd powers in n has length at least

    a / (C B)^(1/β).                                               (1)

Read the chain upwards, with steps x ↦ 2^t x−1, t in {1,5,9}.
Every vertex is 1 modulo 15. Every 9,000,000 consecutive steps
contain both a five and a nine. Each of those outputs is prime.
Every 1,710,000 consecutive steps contain three successive **prime**
outputs of the form

    p,  2^t p−1,  2^(t+1) p−3,             t in {5,9}.             (2)

The first two primes are each either 31 modulo 480 or 511 modulo
7680. There are also ≫ a / B^(1/β−1) disjoint triples across the
chains in the second alternative, increasing C if needed.

Let P_t be the product of primes occurring exactly once in n with
v₂(p+1)=t and p≡1 modulo 15. In the chain alternative, **separately
for t=5 and t=9**,

    log P_t ≫ a² / B^(2/β−1).                                      (3)

These primes do not divide 2^a+1 since 2 has odd order at any
prime congruent to 7 modulo 8. For example, with all steps ≤10
and polynomially bounded ∏(X_v/M_v), (1) gives length
≫ a/(log a)^2.708 and (3) gives ≫ a²/(log a)^4.415 bits in each
of the two products for large a.

The new finite results below are independent of analytic hypotheses.
The global statements use the [base-2 Artin density input and
provenance](ArtinForest.md#inputs-and-provenance), specifically
[part ii at 2](https://github.com/markprizmic1-source/artin-lean/blob/2d3fe54851211576235cba6c82e85b45a2ba8dda/Solution.lean#L34-L39),
and in the all-odd case the classical logarithm estimates in
[AllRuns](AllRuns.md#how-to-replace-abc). No rational abc is used.
The estimates still allow unbounded B and unbounded mixed chains.

## A long run can only start near the beginning

For the finite arguments assume all path values, including the
anchor, avoid divisibility by primes ≤10^6. Consider any path on
1,5,9. A maximal run of ≥10^6 ones has **at most 109 steps before
it**. In particular there can be at most one such run.

Write z for its input. The run values including z are
1+2^j(z−1) for 0≤j≤10^6. For a prime q≤10^6 the possible z
avoid all residues 1−2^(−j) modulo q. The exponents cover a full
period, leaving only z=1 when 2 has order q−1. If there are
preceding steps, read them backwards starting with a five or
nine by maximality. After inverse steps the current value is

    (z+b)/2^k,     initially b=k=0.

For the next inverse step t replace (b,k) by (b+2^k,k+t).
Delete the residue −b for the updated b at every prime. Empty
options at any prime exclude the entire prefix and its extensions.

The [prefix calculation](check_nine_descent.py) uses the 29,339
primes from 7 to 10^6 with 2 primitive and 35 other primes below
300. For the former it tests gcds of b+1 against products of primes.
For every rejection it saves one witness prime. The first step
needs no deletion since −1 is forbidden by the run at every prime.
There are 32,168 nonempty surviving prefixes in total, peaking at
723. At length 109 nine remain and at length 110 none remain.

The [independent replay](replay_nine_descent.cpp) reads just the
[1,906 distinct witness primes](nine_descent_primes.txt), checks
primality by trial division and pulls zero back until its first
return under the inverse unit step. It carries each allowed current
residue forward under the inverse letters, dropping zeros. It
does not use primitive-root tests, prefix sums or the original tree.
[First counts](nine_descent.log) and [second counts](replay_nine_descent.log)
agree at every depth.

## Forcing consecutive nonunit steps

In any interval with no consecutive nonunit steps there are at most
**11,566 nonunit steps**. Discard a possible final five or nine,
then parse the rest into tokens 1, 51 and 91. Each costs at most
one nonunit step. Use the [NinePairs](NinePairs.md#finite-proof)
graph on these tokens, rejecting zero also at the intermediate value.

| Prime | 7 | 11 | 13 | 17 | 19 | 23 | 31 | 29 | 37 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Simultaneous rounds | 2 | 2 | 5 | 25 | 33 | 83 | 202 | 1240 | 95 |

Twice their sum plus the final allowance is 3,375. The remaining
11,819 vertices form 58 cycles. Of these, 48 use just ones. The
other ten reduce to three primitive words up to rotation. Each
period acts by nonzero translation modulo the stated prime, so at
most the prime times the number of nonunit letters per period is
needed, including an allowance for arbitrary starting phase.

| Cycles | Shortest word length | Nonunit letters | Prime | Allowance |
|---:|---:|---:|---:|---:|
| 5 | 59 | 21 | 71 | 1491 |
| 1 | 60 | 23 | 47 | 1081 |
| 4 | 5 | 1 | 8191 | 8191 |

Only one surviving cycle can be traversed. Thus 3375+8191 suffices.
[Forward code](check_nine_adjacent.cpp) and [output with words](check_nine_adjacent.log).
[Inverse code](replay_nine_adjacent.cpp) and [output](replay_nine_adjacent.log)
agree on the rounds, vertex counts, cycles and translation tests.
The latter also gives a smaller bound using asymmetric trimming.

## Fixed gaps in a retained string

Suppose now that there are no 10^6 consecutive ones. Apply the
same descent argument at a run of 60 ones to intervals satisfying
one extra restriction. Use all primes from 7 to 61. The initial
inverse step, when present, is still nonunit at a maximal run.
For the third restriction the previous inverse step determines
whether a nonunit is permitted.

| Restriction | First empty inverse length | Total surviving prefixes | Maximum nonunits |
|---|---:|---:|---:|
| No nine | 143 | 20,603 | 132,416 |
| No five | 7 | 15 | 9,451 |
| No adjacent nonunits | 77 | 2,787 | 11,566 |

The final column uses [NinePairs](NinePairs.md) and the preceding
section. [Direct code](check_nine_short.py) and [prefix code](replay_nine_short.py)
give [matching](nine_short.log) [counts](replay_nine_short.log).

For each row let d be the first empty length and m the maximum
nonunits. The last maximal run of ≥60 ones has at most d−1 earlier
steps and length <10^6. After it there are at most m nonunits and
at most 59(m+1) ones. This last estimate alone works if there is
no such run. Thus each interval satisfying the restriction has
length at most

    d−1 + 999999 + m + 59(m+1).

The first two bounds are below 9,000,000. The third plus 8,661 is
below 1,710,000. Consequently in the latter window there are two
adjacent nonunits with at least 8,661 steps left. At most 8,660
consecutive nonunits can occur by NinePairs. Take the last two of
their run and the next one. The [prime-power argument](NinePairs.md#consequence-for-unitary-perfect-numbers)
makes all three outputs prime when the path consists of full odd
powers. This gives (2).

## Global deduction

Use the [grouping proof of ThreeFives](ThreeFives.md#grouping-the-steps-before-integrating)
with the following changes. Retain unary links to one whole child
taking the entire odd output when t≤10. There are O(B) paths by
[NinePairs](NinePairs.md), including singleton paths. Cut the step
of any row with J_v=X_v/M_v>1 and all links incident to bases ≤10^6.
There are O(B) cuts, as each base appears once globally, and discarded
steps on the retained paths have bounded cost. In the reached case
all J_v=1. The mod 3 and mod 5 reductions in NinePairs leave one
stretch on 1,5,9 per path with all values 1 modulo 15, after omitting
O(1) steps per path.

Set aside the long run of ≥10^6 ones, if present, and its preceding
≤109 steps. Trim leading and trailing ones from each remaining
stretch. The nonempty strings have lengths l_j, number O(B), begin
and end in a nonunit and have no run of 10^6 ones.

For clarity, the grouped moment estimate is

    a^β ≪ B + ∑ l_j^β.                                             (4)

Use the [AllRuns cutoff](AllRuns.md#costs-with-a-cutoff) only for
T≥max(T₀,10^6). A string's output vertices form a block of weight
≤9 l_j. All have a single chosen child, J_v=U_v=1, and its internal
unit runs are below threshold. Its two ends are irregular. Therefore
neither a threshold run nor a marked vertex can split the block.
In the piece inequality cap its total weight at 2csT, and in the
marked-region inequality cap it at KT, exactly as for ThreeFives.
Integrating each cap costs O(l_j^β). Outside the blocks all irregular
weights together have β-moment O(B) by the path count, the omitted
step bounds, and the payments contributing to J. The number of
remaining regular runs is O(B), since each ends at an irregular row
outside the blocks or against a block end. The lower cutoff thus
costs O(B). The same positive coefficient in AllRuns bounds the
remaining run moments by the right side of (4). A selected input
tree contains each block it meets in full. Grouping by blocks,
remaining runs and other rows before subadditivity gives (4), with
direct payments to stops charged to J.

For B small enough compared with a^β, strings of length at least
18,000,000 still contribute ≫ a^β in (4), since the shorter strings
cost O(B). Their count is O(B), proving (1). By concavity their
total length is ≫ a / B^(1/β−1). Partition into disjoint windows of
9,000,000 within each string and drop incomplete tails. This proves
the triple count. For each of the two step sizes select one prime
per full window. Within one string each successive step at least
doubles the current value minus one. The selected log sizes thus
sum to ≫ l_j² separately for each step size. Cauchy–Schwarz over
O(B) strings proves (3).

[Local Lean checks](MixedNine.lean) cover the inverse update, window
arithmetic and triple formulas. [Axiom output](MixedNine.log).
The graph searches and global argument are separate from these
checks. There is no proof here that the mixed strings are bounded.

Run `sh check_mixed_nine.sh` to recreate both descents and both
adjacency graphs, compare their transcripts and check the rotations
and numerical bounds. [Driver](check_mixed_nine.sh) and
[results](mixed_nine_checks.log). The earlier OneFive, NinePairs
and AllRuns inputs have their own checks.
