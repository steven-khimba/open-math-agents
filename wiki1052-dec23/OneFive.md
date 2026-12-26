# A uniform bound on the number of steps of size five

Consider a finite sequence of integers y₀,…,y_l satisfying

    y_i = 2^t_i y_(i−1) − 1,      t_i ∈ {1,5}.

Suppose **all** y_i, including the input, avoid 0 modulo each prime
from 7 through 47. Then at most **132,416** of the steps have size
five, independently of the size of the integers or the length of
the sequence.

This is a computer-assisted finite theorem. It does not use a
distribution theorem for primes. There is no bound here on an
uninterrupted run of ones. If the sequence has no 60 consecutive
ones then its total length is at most 60·132,416+59. In particular
the arbitrarily long strings left open in [ThreeFives](ThreeFives.md)
are impossible. The application to #1052 is in [EightSteps](EightSteps.md).

## Why a finite graph works

Start with one vertex and two loops labelled 1 and 5. At each new
prime p lift each vertex to its p−1 nonzero residues. A forward
edge with label t takes x to 2^t x−1, reducing modulo p. Delete
edges reaching zero. A sequence satisfying the hypotheses gives
a walk at every prime, before any pruning.

The following operations preserve the middle of any walk.

1. Delete all edges at sources simultaneously. At most the first
   edge of the walk is lost, since each later edge has a predecessor.
   The corresponding operation at sinks costs at most the last edge.
2. Keep as junctions the vertices with two incoming or two outgoing
   edges, after the remaining vertices have at least one of each.
   Replace each chain between junctions by an arc carrying its entire
   word. At most two partial arcs, one at either end of the walk,
   need to be discarded. When lifting at another prime, enforce the
   nonzero condition at **every intermediate letter** of every arc.
3. Every remaining component without a junction is an isolated
   directed cycle. A walk there cannot also visit the junction
   graph. If all its labels are 1 it contributes no fives. For a
   mixed cycle of length d we test every nonzero starting residue
   at another prime. If no start survives r complete turns in a
   chosen rotation, the walk has length less than (r+1)d. This
   includes an arbitrary initial rotation.

At an arc of length h each starting residue has at most one final
residue. The affine map has slope a power of two, so each final
residue also has at most one preimage. Thus even after lifting
compressed words both degrees are at most two. The lift and
compression may use separate sets of coordinates at successive
stages because any actual walk supplies the requisite residues.

## Forward calculation

The [forward constructor](check_one_five.cpp) uses bit sets of
residues at each vertex and two partial maps. It adds 7,11,13,17,
19,23,29,31. It removes vertices without predecessors to a fixed
point and then vertices without successors to a fixed point.
The second pass cannot destroy all predecessors of a retained
vertex, since a predecessor with a retained successor cannot be
removed for lack of successors. The implementation uses in-place
sweeps. We do not use their count for a numerical length bound.

At 31 the result has 81,371,096 vertices. Retaining both kinds of
junction reduces this to 7,500,272 vertices. The 16 isolated cycles
at that compression have no fives. The [forward lift](lift_one_five.cpp)
now uses the affine map x ↦ ax+b at each letter, deleting the
starting residue −b/a at each new prefix. Every surviving arc
stores the masks at its source and target. At each junction remove
source residues without an incoming edge and target residues
without an outgoing edge. Propagate each deletion along its arc
in the opposite coordinate and repeat to stability.

| Last prime | Junctions | Arcs between junctions | Max letters per arc |
|---:|---:|---:|---:|
| 31 | 7,500,272 | 11,342,555 | 107 |
| 37 | 10,223,239 | 15,371,578 | 371 |
| 41 | 4 | 6 | 1,320 |
| 43 | 0 | 0 | 0 |

At 37 both isolated cycles use only ones. At 41 there are 402
isolated cycles, exactly three containing fives. At 43 all 20
remaining isolated cycles use only ones. The [forward log](one_five.log)
contains all three mixed words and the extra primes that exclude
their repetition. This already proves boundedness by finiteness of
the lifted graphs. The reverse calculation gives the explicit bound.

## Independent calculation and accounting

The [reverse program](replay_one_five.cpp) traverses the words
backwards, using x ↦ (x+1)/2^t. It compresses at **every** prime
and inserts 31 before 29. During a chain it writes the current
value as (x+B)/A. Each letter first replaces B by B+A, then
multiplies A by 2^t. Excluding −B at each step implements the
intermediate tests. Each pruning round saves the support masks
before doing any deletions. The queue contains the vertices whose
relevant support could have changed since the preceding round.
If an arc is lost at one end the test at the other end therefore
takes effect only in the next round.

Let w denote the previous maximum arc length, initially 1. If
there are r nonempty rounds of source pruning and s of sink
pruning, add

    (r+s)w + 2(w−1)

to the bound on discarded letters. This counts pruning whole
arcs and allows two partial arcs from the previous compression.
If a walk is entirely lost, the same allowance covers it. The
calculation charges all mixed isolated components in addition,
although a walk ending in one of them uses no other such component.

| Prime | w | r | s | Cumulative bound including cycles |
|---:|---:|---:|---:|---:|
| 7 | 1 | 0 | 1 | 1 |
| 11 | 2 | 0 | 1 | 5 |
| 13 | 2 | 2 | 13 | 37 |
| 17 | 6 | 16 | 15 | 233 |
| 19 | 9 | 16 | 21 | 582 |
| 23 | 13 | 23 | 30 | 1,295 |
| 31 | 25 | 44 | 48 | 3,643 |
| 29 | 51 | 96 | 86 | 13,025 |
| 37 | 107 | 164 | 140 | 45,765 |
| 41 | 371 | 151 | 72 | 129,778 |
| 43 | 1,320 | 0 | 0 | 132,416 |

At 41 the extra terms are 22·7, 62·3 and 100·2. In the rotation
used by the reverse test no starting residue survives six turns
modulo 47, two turns modulo 43 and one turn modulo 47 respectively.
At the final stage there are no junctions or mixed cycles. Therefore
the stated bound on discarded letters bounds **all** occurrences
of five. [Reverse log](replay_one_five.log).

## The complementary alphabet 3 and 7

For steps in {3,7}, require nonzero residues at 7,11,13,17,19,
127 and 8191. Then the length is at most **24,935**.

The [small enumeration](check_three_seven.py) adds the first five
primes and discards edges without predecessors or successors,
simultaneously, until stable at every stage. The numbers of rounds
are 1,13,12,61,96. At most 366 end steps are lost. The 39 remaining
edges are a permutation on 39 vertices. The cycles are four words
entirely of sevens and one word 337 up to rotation. [Output](three_seven.log).

A step of size seven subtracts one modulo 127. Each block 337,
373 or 733 has the form 8192x−c with c respectively 1153, 1033
or 73. These translations are nonzero modulo the prime 8191.
A walk with 3·8190 surviving edges on the mixed cycle would visit
every residue at the block boundaries, including zero. The same
length is more than enough to exclude the constant-seven cycles.
This gives 366+3·8190−1 as claimed.

## Reproduction

From this directory use C++20 with assertions enabled. The forward
script creates its own temporary directory and deletes the large
intermediate graphs when done. The reverse program is independent
and uses memory instead of graph files.

    sh check_one_five.sh > one_five.log
    c++ -std=c++20 -O3 replay_one_five.cpp -o /tmp/replay_one_five
    /tmp/replay_one_five > replay_one_five.log
    python3 check_three_seven.py > three_seven.log
    python3 check_eight_controls.py

The two programs follow different prime orders and discard isolated
all-one cycles at different times. Their junction counts coincide
once both have included all primes through 31 and at every later
stage. The smaller control script checks the reported counts, cycle
witnesses and length accounting. None of the large enumerations
has been formalised in Lean.

[Independent 3,7 replay](replay_three_seven.cpp) builds all 207,360
nonzero residue vectors for the first five moduli at once. It uses
reverse steps by modular halving and simultaneous source and sink
deletion. After 116 rounds the same 39 vertices and cycle words
remain, consistent with the more conservative 183-round allowance.
[Output](replay_three_seven.log). Compile with C++20 as above.
