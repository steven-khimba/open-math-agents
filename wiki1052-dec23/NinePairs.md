# Three step sizes and a necessary supply of prime pairs

Read a path upwards by x ↦ 2^t x−1, and call a step nonunit if t>1.
Assume every value including the anchor avoids divisibility by the
primes from 7 to 47 inclusive and by 73, 137 and 8191.

| Allowed t | Bound |
|---|---:|
| 1 and 5 | 132,416 fives |
| 1 and 9 | 9,451 nines |
| 5 and 9 | 8,660 steps |

The first line is [OneFive](OneFive.md). The last two are new
finite computations. In particular, in any word on 1,5,9 along
such a path **every interval containing 132,417 nonunit steps
contains all three letters**. The distances in ordinary steps
between the fives and nines may still be large.

## Finite proof

For each prime q in the [forward transcript](nine_pairs.log), lift
the previous directed graph by giving every vertex a coordinate
1 through q−1. For a letter t, retain the edge from r to
2^t r−1 modulo q if the latter is nonzero. Delete all vertices
lacking an incoming or outgoing edge simultaneously, until stable.
Each round costs at most one letter at either end of a walk.
Retaining the middle of any longer walk proves the claim by
induction, including the case where the graph becomes empty.

For 5 and 9 the graph becomes empty after 4,330 rounds in total.
For 1 and 9 there are 630 rounds and the 660 remaining vertices
form cycles. Besides cycles of ones the following are all the
shortest repeating words up to rotation. Each acts as x ↦ x−b
with b nonzero modulo the listed prime p.

| Word | p | Number of nines |
|---|---:|---:|
| 11119 | 8191 | 1 |
| 119991199919 | 137 | 7 |
| 11111999191199919 | 73 | 8 |

Indeed the coefficient 2 to the power of the sum of letters is 1
modulo p and the constant is nonzero, checked by affine composition.
Repeated translation meets zero within p−1 full turns. Allowing an
extra turn for the initial position gives at most p times the
listed number of nines. The maximum is 8,191, giving 9,451 with
the two ends included.

[Forward code](check_nine_pairs.cpp) stores both neighbours for
each letter and removes sources and sinks together. The
[reverse code](replay_nine_pairs.cpp) lifts using (x+1)/2^t,
computes maximal left and right extensions separately and verifies
every rotation. A vertex deleted in round j can extend at most
j−1 steps on the shorter side. Thus the maximum over vertices of
the smaller of the two deletion times, ignoring vertices infinite
on both sides, recovers the simultaneous round count. The sum of
the separate maxima over finite deletion times also bounds the
loss by trimming each side separately. The [replay](replay_nine_pairs.log)
agrees on all surviving counts and simultaneous rounds and gives
the smaller bounds 9,426 and 7,632. We use the common weaker bounds.
Compile each file with C++20, optimisation and assertions enabled.

## Consequence for unitary perfect numbers

Use a, t, J and the two choices of rows from [EightSteps](EightSteps.md).
Here a is the exponent of 2 in n, t is the exponent of 2 in X+1
for an odd full prime power X in n, and J measures split payments.
Put β=0.36937 and

    B = 1 + J + ∑_{t≥11} t^β.

For each of the following three counts N separately we have

    B + N ≫ a^β.

* The number of rows with t=5 whose full power is a prime.
* The number of rows with t=9 whose full power is a prime.
* The number of disjoint consecutive pairs of prime rows p, 2p−1
  that can be chosen, with p either 31 modulo 480 or 511 modulo 7680.

Moreover one may take N to count disjoint path segments each
containing **all three features**. If B is sufficiently small
compared with a^β, one path contains ≫ a^β/B such segments.

**Proof.** Retain whole unary edges of cost at most ten. As in
[the path count](EightSteps.md#applying-the-forest-estimates) there
are O(B) paths. A row with no odd output and cost at most ten has
value 2^t−1, giving at most ten such rows. Cut at bases 3, 5 and
all the primes in the finite proof. This costs O(1) links in total,
as the full powers have distinct bases. After the first step,
the modulo 3 test leaves only odd steps. Modulo 5, step 9 acts
exactly like 1 and 5. Thus except for O(1) steps per path, using
the 3,7 bound from OneFive, only a stretch on 1,5,9 remains with
all vertices 1 modulo 15.

Let M be the total number of nonunit steps on these stretches.
By [the moment estimate](EightSteps.md) we have B + M ≫ a^β.
Indeed the rows of cost 9 or 10 outside the stretches are either
path bottoms, cut links or among O(1) exceptions per path.
Partition each stretch into successive groups of 132,417 nonunit
steps, keeping the intervening ones and discarding the incomplete
last group. There are at least M/132417 − O(B) complete groups.
Each contains a five and a nine. It also contains a nonunit step
immediately followed by a one, since even the first 8,661
nonunit steps cannot be consecutive.

Every output P of a five or nine in a stretch is prime. Indeed
P≡7 modulo 8, so if P=r^e with e>1 then e is odd. Its predecessor
y is a prime power and (r+1) divides P+1=2^t y. If the odd prime
q underlying y divides r+1, the odd quotient (r^e+1)/(r+1) is
a power of q dividing e by lifting the exponent. But this quotient
exceeds e for r≥3 and odd e≥3. Otherwise r+1=2^t, forcing the
excluded base 31 or the composite 511. The same argument applies
to the output 2P−1 of the following one since it is 5 modulo 8
and r+1=2 would be impossible. Finally y≡1 modulo 15 gives the
claimed classes of P. The count and single-path conclusion follow
by summation and averaging.

The global deduction inherits the external inputs in EightSteps.
The graph computations use only finite arithmetic. This leaves
both large B and arbitrarily many mixed groups possible.
