# Even successor valuations in the high forest for 3^19

Let N be unitary perfect with sole repeated odd component 3^19, A its
binary exponent and H = 2^272. A simple row q has cost v₂(q+1).
Call a prime negative if it is 2 modulo 3 and positive if it is 1
modulo 3. Roots are the prime divisors other than 3 of 2^A+1.

The following conclusions use a finite computation. The Lean proof
checks the arithmetic and counting implications of explicit hypotheses.

* For odd prime A ≥ H, **one or three** roots are 3 modulo 8.
  The number of roots that are 1 modulo 8 is not bounded here.
* For odd prime A ≥ H or A = 2^t with t ≥ 270, at most **four**
  simple rows q > H have even cost, counting all depths. This uses
  the earlier input that at least 13 of the remaining 14 copies of
  3 come from simple rows through 2^170.

## The common cut

The fixed closure consumes five copies of 3, forces 17 and leaves
simple forest abundance T/(1+2^(-A)), with T = 3^14/2^22.
Retain all simple rows in this forest through H. Their children are
smaller, so the retained set is closed downwards. Neither case has
a seed root through H. For odd prime A the order of 2 at each root
is 2A. For A = 2^t it is 2^(t+1), and since a root is 1 modulo 8,
2 is a square there, so each root is 1 modulo 2^(t+2).

In the odd case the seed uses one copy of 3 by reduction modulo 9.
In the even case the seed is 2 modulo 3 and has a negative root,
which uses at least one copy above H. Reserve this one copy. In
either case the retained charge is at most 13. Write c for 13 less
the retained charge, and F for the retained negative primes not yet
supplied by any retained row.

The retained abundance exceeds L = T/(1+2^(-257)). To see this,
each free endpoint has a disjoint tree with a leaf. At most 13−c
leaves are charged and at most 272 are Mersenne primes. Partition
the omitted rows into paths by choosing one high child per parent
that has one. Each start consumes a free endpoint or one of at most
c+1 remaining charges, unless it is a Mersenne prime. Thus there are
at most 286 starts of the first two kinds. Each path contributes
reciprocal loss at most 2/H, since its primes grow by p ↦ at least
2p−1. The Mersenne starts contribute at most 4/H by the geometric
series. Losses add as an upper bound, and
T(1−576/H)/(1+1/H) > L.

The reserved-endpoint search proves **|F| + c ≤ 4**. Indeed, to finish
with at least five, each earlier prefix needs at least five available
units. A negative prime costs a charge, so availability cannot rise.
When it is exactly five no current negative endpoint may be consumed
during the remaining enumeration through H. Removing these endpoints
from the inventory for both extension and path bounds is then valid.
The denominator still contains them. See README.md for the method.

## From the cut to every high row

With the earlier 13-copy input, c = 0. For odd A no high row is
negative. For A = 2^t the only negative high row is the reserved root.
It has cost one and cannot be a child. Every positive high row q of
even cost k has (q+1)/2^k odd and 2 modulo 3, hence needs a negative
child. This child must be in F. Distinct rows need distinct children
by the unit supply of every simple prime. This proves the four-row
bound even for the Fermat branch.

For odd A the roots are 1 or 3 modulo 8 because −2 is a square.
Their product (2^A+1)/3 is 3 modulo 8. An odd number have residue 3,
each of cost two. Thus their count is one or three. In the three-root
residue case at most one non-root high row has even cost.

In fact the root count only needs the availability bound, without the
13-copy input. In the odd case include all negative high rows alongside
F, giving a set of size at most |F|+c. A negative root represents itself,
and a positive root of residue 3 uses a negative child. These choices
are disjoint because each root is supplied by the seed and each child
has a unique parent. This gives the same one-or-three conclusion.

## Checks

Both prefix enumerators agree on 82,478 states through 4095. The
five-unit filter keeps 36,837. The run with the earlier supply thresholds
closed all of them after 25,838,927 visits. The separate search for three
units is outside this result.

From the free-children directory with the dependencies in README.md run

    python3 -B h2_3e19_forced_terminal.py
    python3 -B h2_3e19_deep_cover.py build
    python3 -B h2_3e19_reserve.py build --build --cross --counts 5
    python3 -B h2_3e19_reserve_controls.py build

H2HighForest.lean uses Mathlib from the Formal Conjectures checkout
9097e2f90e66d2f6244209cb1c07f7120d17ec53 with Lean 4.33.1. Run
lake env lean -DautoImplicit=false with the absolute file path.
The theorems high_count, odd_roots, one_or_three and mixed_roots
do not certify the enumeration or construct the forest from N.

The separate reserve_step theorem checks monotonicity of the available
count and the protection of retained negative endpoints at equality.
The reverse-order replay used no supply tests. It returned the same
36,837 prefixes and 25,838,927 visits, with zero open states. Both
runs use the same path-cover code. This removes the intermediate
supply inputs from the one-or-three result at A ≥ 2^272. The fixed
closure and terminal 17 are still needed. The bound of four on all
high even-cost rows uses the 13-copy input.

    python3 -B h2_3e19_reserve.py build --no-supply --counts 5

## Lowering the threshold for odd A

Put B = 2^170. A separate computation, using the earlier supply tests,
closes 36,837 prefixes in 71,960,408 visits, with zero open states.

    python3 -B h2_3e19_free_children.py build --build --counts 5

For odd prime A ≥ 2^169 the complete forest has 13 charges and its
abundance exceeds L. Every root exceeds B. The search makes no
restriction on endpoint use when pricing the future tail. If the
next-prime bound after the supply tests exceeds B the branch is
marked open, unless the bound is already below the required minimum.
Thus a completion having five negative endpoints free through B
would leave an open state. The count through B is at most four.
The proof of one or three therefore applies already at A ≥ 2^169,
and at most four rows above B have even cost.

In the case of three roots of residue 3, each needs an odd number of
negative children. They cannot use more than four altogether. Each
therefore has exactly one such child r, and no root of residue 1 can
have any, since it would require at least two. Write q+1 = 4rD.
Each prime in D is 1 modulo 3. Since 6A divides q−1, we have
q ≥ 6A+1. If D = 1 then q < 4B ≤ 8A and necessarily q = 6A+1.
At most one of the three roots has this form. For A ≥ B even that
exception is impossible. The other roots each have a positive child.

If there is only one residue-3 root it has one or three negative
children. The product of its negative children is bounded by the
three highest supplier thresholds, 2^(96+128+170) = 2^394.
Thus at A ≥ 2^394 every residue-3 root has a positive child too.

## The 170-bit cut without supply tests

The reserved search also closes at H = 2^170 with L = T/(1+2^(-160)).
After the standard reserve build, run

    python3 -B h2_3e19_short_cut.py build --minimum 5

The reverse enumeration produced 82,478 prefixes. The 36,837 with
five or more available units closed in 25,838,927 visits with zero
open states. No supply thresholds were passed to this run.

For odd prime A ≥ 2^169 or A = 2^t with t ≥ 168 every root exceeds
this H. There are at most 170 retained Mersenne leaves. With the
13−c charged leaves and c+1 remaining charges this gives at most
184 non-Mersenne starts above H. The retained abundance exceeds L
because T(1−372/H)/(1+2^(-257)) > L and A > 257. Thus |F|+c ≤ 4
at this cut. In particular the odd one-or-three conclusion here uses
no earlier supply thresholds. The four-row bound for both branches
at this cut still uses the separate 13-copy result. The terminal 17
and the fixed closure remain inputs throughout.
