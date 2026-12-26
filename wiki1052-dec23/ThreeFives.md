# A nearly linear chain with repeated groups of four primes

Let n be unitary perfect, a=v₂(n), X_v the full power of prime v dividing n, and
t_v=v₂(X_v+1). All logs are binary. Use either setting of
[SixSteps](SixSteps.md#a-necessary-chain-of-prime-pairs-for-arbitrary-a).
In the first choose one incoming prime-power payment per odd prime
and let G be the product of the unselected payments. In the second
follow only whole payments from 2 and let D be the product paid to
the first split primes. Put

    E = 1 + log G + ∑_{odd v, t_v≥7} t_v              in the first case,
    E = 1 + log D + ∑_{reached v, t_v≥7} t_v          in the second.

Write β=0.36937. The proof uses the [AllRuns](AllRuns.md) version
without abc. It uses base-2 Artin density and, in the first case,
the logarithmic estimates of Matveev and Yu.

**Result.** There is an absolute C>0 such that either E≥a^β/C
or one chain of distinct full odd powers in n has length at least

    a / (C E)^(1/β).                                               (1)

The chain consists of steps x ↦ 2x−1 and x ↦ 32x−1, denoted
1 and 5, read upwards. Every 512 consecutive steps contain
**four consecutive primes**

    p,   32p−1,   1024p−33,   2048p−67,     p≡31 modulo 480.      (2)

The first three are 31 modulo 480 and the last is 61 modulo 480.
There are also ≫ a / E^(1/β−1) disjoint quadruples across the
chains in the second alternative, on choosing C sufficiently large.

For example, with t≤6 and polynomial G, one path has length
≫ a/(log a)^(1/β), with 1/β<2.708. The previous length was
≫ a^β/log a. For bounded E this gives a path of length ≫a.
These are necessary conditions. No impossibility of such paths or
of the large-E alternative is proved here.

## Grouping the steps before integrating

In the first setting take H to be all odd primes of n with the
chosen payments. In the second take H to be the reached odd vertices,
with their sole incoming payments. Put D₀ equal to the direct payments
from 2 to stops in the second setting and 1 in the first. Then
D₀∏ I_v=2^a+1. Use the notation of AllRuns and set

    B = 1 + (log D₀)^β + ∑ [(log U_v)^β + log J_v] + ∑_{t_v≥7} t_v^β.

Here B≪E, since ∏ U_v divides G in the first setting and equals
D/D₀ in the second. In fact (1) and the total count hold with B
in place of E, with a possible change of C.

Keep edges to a single whole child taking all the odd output for
t_v≤6. The path count is O(B) as in AllRuns. The possible terminal
values with no odd output now number at most six. For each v with
J_v>1 remove the edge representing its own step, if present. Cut
edges incident to bases ≤61 as well, including edges whose input
has such a base. The resulting paths still number O(B). All their
step vertices have J_v=U_v=1 and a single selected child.

By the [finite path reduction](SixSteps.md#a-necessary-chain-of-prime-pairs-for-arbitrary-a)
all but O(1) steps per path lie on a stretch of 1 and 5 with all
values 1 modulo 15. If it contains a run of ≥60 ones, the portion
before the last such run has at most 142 steps. Set aside that
portion and the run, retaining the suffix after it. Otherwise
retain the entire stretch. Trim all initial and final ones, dropping
an empty string. Let the remaining strings have lengths l_j.
They begin and end in 5, contain no 60 consecutive ones, and
number O(B). The omitted steps of size ≥2 within the paths number
O(B). The set-aside long runs are regular and remain subject to
the run argument.

The following strengthening is the key point.

    a^β ≪ B + ∑ l_j^β.                                            (3)

To prove it, regard as one block the output vertices of each retained
string, excluding the initial input. Every internal regular run has
length <60. A block starts and ends at an irregular vertex. At every
threshold T≥max(T₀,60), each block therefore lies wholly inside or
wholly outside each intervening piece of [AllRuns (1)](AllRuns.md#costs-with-a-cutoff).
Each of its vertices has only one selected child and at most one
parent. Further, no marked region in the proof of (7) there can
split a block, since marks have J_v>1. A block can thus be capped
as a unit in both estimates. Its weight is at most 5l_j.

More explicitly, remove the internal runs of each block from the
run list. They never reach the threshold. On the right of (1)
replace the block's irregular contributions and short runs together
by min(total block weight,2csT). The bound remains valid because
no piece needs more than 2csT. In F(KT) use min(total block weight,KT)
for the same reason at the region cutoff. The exception sum (6)
there is unchanged and one may use γ=1. Outside the blocks all
irregular vertices together contribute O(B) to the sum of w_v^β
by the path count above and the bounded number of discarded nonunit
steps per path. The cost of lowering the integral limit to zero on
the left is O(1) per remaining run. Each such run ends above a
different irregular vertex outside the blocks or above the top
of a block. Integrating gives

    ∑_{remaining runs} h_i^β ≪ B + ∑ l_j^β.

Bound the selected pool inputs by their disjoint tree weights,
grouping blocks and remaining runs before taking power β. A block
meeting such a tree belongs entirely to it. Unselected pool inputs
are covered by the J terms. Subadditivity now proves (3).

If B is sufficiently small compared with a^β, the sum on the right
over strings is ≫a^β. With O(B) strings the longest satisfies (1)
with B. Strings shorter than 1024 contribute O(B) to the sum, so
the same estimate holds on longer strings alone. Concavity gives
a total length ≫a / B^(1/β−1) on those strings. Divide each into
disjoint groups of 512 steps and discard the final remainder. The
quadruples below consist of output vertices, so none are reused.

## A lower bound on primes outside the seed

Let P be the product of primes p that occur exactly once in n and
are 31 modulo 480. None divide 2^a+1. Indeed 2 is a square
modulo p and (p−1)/2 is odd, so 2 has odd order. In the chain
alternative we have

    log P ≫ a² / B^(2/β−1).                                       (4)

For each long string take the disjoint groups of 512 above.
The first three primes of each quadruple qualify. Every step
at least doubles the input minus one in the sense that the new
value minus one is at least twice the old value minus one. Thus
the log sizes in group j, numbered from one, are at least
512(j−1)+1. Their sum over a string of length l≥1024 is ≫l².
Cauchy–Schwarz applied to the total length over O(B) strings
proves (4). In particular even with polynomial G and all t≤6,
these specific nonseed primes alone would contribute
≫ a²/(log a)^(2/β−1) bits. A number of this size is still possible
under the known bounds.

## Why four primes must occur

Consider any 480 consecutive steps of one string. If 555 never
occurs, a three-state graph tracks the count 0,1,2 of trailing
fives. Start it at zero regardless of steps before this interval.
A one resets to zero. A five increments the count and is forbidden
from state two. Adjoin a nonzero residue x of the current value
modulo each of the following primes in order, updating by
x ↦ 2^t x−1 and deleting edges giving zero.

    prime         7  11  13  17  19  23  29  31  37
    rounds        2   4   7  10  20  37  21  19  90

After each prime, in each round delete sources and sinks and
their incident edges. A walk loses at most its first and last
edges in a round. Equivalently delete edges lacking a predecessor
or successor. The next prime can be adjoined to the surviving
middle walk using the actual residues there. Every value is a
power of a prime larger than 61, so none of the required residues
is zero. Across the 210 rounds at least 60 steps survive.

The final graph has no edge labelled 5, by the two checks below.
This would give 60 consecutive ones, a contradiction. Hence 555
occurs within the first 480 steps of any 512-step interval. No 31
consecutive fives are possible because each subtracts one modulo 31.
Follow the occurrence to the end of its run of fives. Its last three
fives and the next one give 5551 within the interval.

Each output of a five is 31 modulo 32, so its exponent is odd.
If that exponent exceeds one, the [prime-power quotient argument](SixSteps.md#a-small-base-on-a-long-descent)
forces the base plus one to be a power of two, since the entire odd
output goes to a single prime power. Its 2-adic valuation is five,
forcing base 31, excluded. The next output after the three fives
is 5 modulo 8, again with odd exponent. A proper odd power would
force the base plus one to equal 2. Thus all four are primes.
Every value is 1 modulo 15, giving the residues in (2).

## Verification

The [Python edge replay](check_three_fives.py) and [C++ vertex replay](replay_three_fives.cpp)
agree on the surviving counts of five-edges at all nine stages,
ending in zero. The vertex replay can retain isolated vertices for
one further round, explaining different state counts.
[Python output](three_fives.log) and [C++ output](replay_three_fives.log).
[Local Lean checks](ThreeFives.lean) verify the affine formulas,
residues, walk length calculation and a cutoff inequality.
[Axiom report](ThreeFives.log). The finite tests and written
global argument are separate from these local lemmas.

```sh
python3 check_three_fives.py
clang++ -O3 -std=c++17 replay_three_fives.cpp -o /tmp/replay_three_fives
/tmp/replay_three_fives
```
