# Keeping the original indices at the binary row

Let n be unitary perfect, a=ν₂(n)=ku with k a power of two, u odd,
w=ω(u), T=τ(u). A split prime receives factors from at least two
different rows. Mark an odd prime dividing 2^a+1 if it is split or
has a path through single-supplier odd primes to a split odd prime,
without passing through 2. Let B be the number of distinct indices
ord_q(2^k)/2 of marked primes. Write r for the number of split odd
primes in n. All logs are binary.

At each odd prime select at most one incoming payment, meaning the
entire prime part supplied by that parent. Follow the selected arrows
from 2 and let Q multiply the **unused odd payments** from 2 and the
reached vertices. Uniformly as B tends to infinity,

    log Q ≥ (B + (B−r)₊ − o(B)) log B.                             (1)

If every selected payment on this forest is a whole power the bound
is (2−o(1)) B log B regardless of r. This includes stopping just before
the first split. Choosing largest inputs shows that (1) also bounds
the log of the product of all odd full powers divided by their largest
individual inputs, since every unused payment divides that product
with its multiplicity.

The earlier [payment bound](LayerPayments.md) gave coefficient 1/2
in B for arbitrary selections. Here the natural indices need never
be merged. In fact B=T−O(log(2T)) whenever 2^23 does not divide a, as detailed below.
The estimate in Ω(u) in the earlier note is separately useful.

## Proof

Use [the assigned-product identities](LayerPayments.md#assign-all-copies-by-first-index)
at the original base 2^k. At index d|u set g=kd/rad(d),
N=kφ(d), f=Φ_(2d)(2^k)/2^N. Exclude the gaining indices and first
losses, as in [OddProfiles](OddProfiles.md), leaving a correction
L=1 or a prime dividing u, with L≤g. In each remaining group let
V multiply its unused odd payments, J the extra inputs at reached
odd vertices, and A their abundance. We have

    R=2^t L V/J=A f,        1/2≤f≤2,       ∑(A−1)≤1,

where t is the sum of binary payments at the vertices minus N.
Over all groups ∏V=Q, ∏J<2Q, the J are pairwise coprime and odd.
Keep only marked indices. Each has VJ>1, since a path witnessing
the mark either uses an unselected edge or reaches a split with
an extra input. Exclude also the at most w indices with L>1 dividing J.
If R=1 now, oddness gives V=J>1.

The elementary squarefree count [ClosedChains (3)](ClosedChains.md#1-assign-even-the-split-seeds-to-a-single-index)
gives 2^(w−1)≤B+2w+2 for w>0. Thus w=O(log(2B)), so only o(B)
indices were excluded. We may assume Q≤B^(2B), since otherwise
(1) already holds. Fix K≥4 and 0<η<1. Discard J>B^K, at most
(2B+1)/K groups. Also discard A−1>B^(−1+η/4), losing o(B).

### Locating terminals

It suffices to treat V≤B². Split the groups by L and, for
g≤Z=ceil((4K+40) log B), by g, parity of ω(d) and prime factors
of d up to Z. For g>Z use only L and the designation g>Z.
There are B^o(1) classes for fixed K. In each class f varies
by O(2^(−Z)). Indeed the proof of [OddProfiles (3)](OddProfiles.md#2-how-close-two-normalised-factors-can-be)
works at 2 as well. If the first differing prime is l, the log
term at l is at least (1−1/16)2^(−gl) by ln(1+x)≥x−x²/2 and
l≥3. The tail costs at most (2/3)2^(−gl), so the difference
of the f values is between 2^(−gl)/10 and 4·2^(−gl). For g>Z
use |f−1|≤4·2^(−g) directly.

Omit R=1 for the moment. For A−1≥B^(−2K−10) the positive
abundance differences are covered by O_K(log B) intervals [z,1000z].
For smaller differences all R in the class are identical. In fact
their quotients are within O(B^(−2K−10)) of 1, but have reduced
denominator at most 2 B^(K+2) since L cancels and the binary power
can be bounded on the numerator or denominator side using the size
of the quotient. If g≤Z, the nearest-index argument of OddProfiles
Section 4 now gives O(1+w) more such intervals and at most one
empty group in the class. If g>Z, then |R−1|≥1/(2B^(K+2)g)
by the denominator bound using L≤g. Thus A−1 is comparable with
|R−1| and positive. In particular these intervals are common to
the entire class, with no restriction on the size of the first
binary exponent.

For nonempty groups the [terminal estimate](TerminalCost.md#2-a-terminal-with-a-controlled-exponent)
gives a terminal X with

    1/(A−1) ≤ X ≤ 12 J (log V+4)/(A−1),       X+1 = h 2^s, h|V.

Indeed if every terminal exceeded the upper limit the total natural
log abundance would be at most (A−1)/4, impossible. Each fixed h
therefore allows O_K(log B) values of s per interval, and different
groups have different terminals.

### Counting the two costs

The groups with V≤B^(1−η) allow only B^(1−η) choices of h.
Together with the class and interval counts this gives o(B) groups.
The omitted groups with R=1 and V≤B^(1−η) also number o(B), since
their J=V>1 are pairwise coprime.

When J=1, R=1 is impossible. In one class, R lies in an interval
of length O(B^(−1+η/4)) bounded away from zero. For V≤B^(2−η)
there are O(log B) choices of t at fixed L, and for each t only
O(1+B^(1−3η/4)) integers V in this window. Each such V allows
B^o(1) choices of h by the elementary divisor bound. So only o(B)
of the J=1 groups have V≤B^(2−η).

At most r groups have J>1, since each contains a different split
prime. Sum the remaining log V and let K increase and η decrease
after taking the limit. This proves (1).

### When the binary exponent is not divisible by 2^23

For all k, unchanged unmarked indices of even support
number at most two by the sign estimate in ClosedChains. Those of
odd support with g large for k=1 are excluded by [the even starting offsets](ClosedChains.md#3-a-long-path-inside-one-closed-forest).
For 1<k≤2^22 instead use [the first binary factor](ClosedChains.md#an-obstruction-from-the-first-binary-factor), including the finite checks in [LongStem](LongStem.md). At most 12,600,000 disjoint groups can contain a base below or at that cutoff. Every other unchanged unmarked odd-support group with g≥13,000,000 would have a row divisible by 2^k+1, an impossibility since its factors already have a binary supplier at index 1.

For bounded g, an unchanged unmarked index has abundance bounded
away from 1. In fact f differs from 1 by a constant depending on
the bound on g by the leading log term, and for odd support 2/3≤f<1 by the sign of the terms after the first in the Möbius product. Thus A=2^t/f≥1 requires t≥0.
So only O(1) such indices occur. There are also at most w gains.
For losses L>1 after the first per prime, A=2^t L/f with L≤g.
For large g, |2^t L−1|≥1/(2L) when A is close to 1, hence
A−1 ≫ 1/L. At fixed L, g≥L increases by a factor L at each
successive loss, and 2^t L is the same at all these indices with
A−1≤1/10 and g sufficiently large. Thus A−1 is comparable to
one fixed positive number there. Since V=J=1 for unmarked indices
when all whole payments are followed up to splits, the terminal
bound above gives O(1) possible s at this L (h=1). Bounded g
or A−1>1/10 costs O(1) per L as well. This gives B=T−O(1+w) in the stated range. For arbitrary k the same proof gives B≥E−O(1+w) for E the number of divisors of u having an even number of distinct prime factors. In particular E≥T/2 if w is even, by expanding the difference between the two parity counts as the product of 1−ν_l(u) over primes l dividing u.

## Scope

[Arithmetic controls](check_odd_profiles.py) include 720 binary
first differences ([output](odd_profiles.log)). The [terminal tests](check_terminal_cost.py)
check 17,257 path cutoffs. The asymptotic argument is a written
proof. For general even a the closed negative layers remain possible.
Also Q has no established absolute upper bound.
