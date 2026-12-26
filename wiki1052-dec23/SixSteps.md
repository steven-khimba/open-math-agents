# A long run of unit steps controls an entire path

Write log for log₂ and θ=𝔄/ln 2 as in [ArtinForest](ArtinForest.md).
Consider any path from a positive odd integer x to P, with at least
one step, of the form

    y ↦ 2^t y−1,     1≤t≤6.

Every value after x is an odd prime power and their bases are
distinct. Let z be the input to the final maximal string of steps of
size one, with z=P for the empty string.

**Path result.** If P≡1 modulo 2^61 then

    log z ≤ log x + 2^65,                                         (1)
    log P ≤ (1+1/c) log x + O_c(1)    for every fixed 0<c<θ.      (2)

The constant in (1) is deliberately coarse. The residue argument
for (1) is elementary and computer-assisted, including for large
powers of small primes. Estimate (2) also uses base-2 Artin density.

**Application.** Let n be unitary perfect, a=v₂(n) divisible by 2^60.
From 2 follow each whole odd prime-power payment to a seed root.
From that root follow whole unary payments while t≤6. Include the
last row with t≤6 as a step even if it branches or pays a fraction
of a power. Its odd output x is the path anchor. If a whole unary
payment reaches a row with t≥7, stop with that row's value as x.
Write D₀ for the product of seed payments to split primes, with
no further rows taken there. Then as a grows,

    log(D₀ ∏ x) ≥ (θ/(1+θ) − o(1)) a.                            (3)

The coefficient is approximately 0.35044. In particular, if every
reached row has t≤6 and all payments before the terminal row of
each path go to one entire odd power, the product in (3) is the
total transfer D to split primes. The number of paths is unrestricted.
In the general forest (3) also counts the whole payments at the
first branch or mixed row and at the first large step. Their size
is an unresolved issue.

## A small base on a long descent

Read downwards by y ↦ (y+1)/2^t, with t forced by oddness. Suppose
a row y=p^e has p≤61, log y>2^64 and at least 61 steps remaining.
Then the next value is a prime power. We claim

    p ∈ {3,7,31},    e is a prime exceeding 61.                  (4)

Indeed e>2^60. If e=km with k a power of two and m>1 odd, write
w=p^k. If w+1 has an odd prime divisor ℓ, then (w^m+1)/(w+1) is
an odd power of ℓ because the odd part of y+1 is a prime power.
By lifting, its ℓ-valuation is v_ℓ(m). This would give a quotient
at most m, whereas (w^m+1)/(w+1)>m for w≥3 and m≥3.
For even k, w+1≡2 modulo 8 and w+1>2, so such ℓ exists. For k=1
we need p+1 a power of two, giving precisely the displayed primes.
An odd composite e is then impossible by the same quotient argument
with w=p^f for a proper divisor 1<f<e, since (p^f+1)/(p+1) is
odd and exceeds 1.

The remaining possibility is e a power of two with e>2^60. Then
2^62 divides p^e−1 by lifting. The next 60 steps have size one and
take values 1+(y−1)/2^j. At j=p−1 one gets another multiple of p,
contrary to distinct bases. This proves (4).

## Descending from the end of the run

Let h be the number of final unit steps. Suppose for contradiction
that log z>log x+2^65. Then more than 204 steps remain from z down
to x because each costs at most 6 bits. Also h≥60 since the first
60 descending steps from P are forced to be unit. The 60 rows just
above z have bases exceeding 61 by (4), since they have t=1.
At each odd prime q≤61 where 2 generates the units, they force z≡1
modulo q. Indeed these rows are 1+2^j(z−1) for 1≤j≤60. The primes are

    3, 5, 11, 13, 19, 29, 37, 53, 59, 61.

Even z has base above 61. The alternatives (4) are impossible for
3 by its own residue, for 7 by reduction modulo 5 and for 31 by
reduction modulo 13, as 31 has order four there.

We now descend 143 more steps, the first of size at least two by
maximality. Each new row has more than 61 steps still available and
log size greater than 2^64. Thus it either avoids all primes through
61 or is a first exception of type (4). For every odd q≤61 start
with the possible residues w of z for which 1+2^j(w−1) is nonzero
for 0≤j<60. At each step t send each residue w to (w+1)/2^t
modulo q. Discard zero and stop that word if any set becomes empty.
At the ten primes displayed above the sets are singletons until
they become empty.

Before discarding zero check whether the singleton images could
belong to p^e as in (4). At each such q it suffices to allow
exponents coprime to q−1, since e is prime and exceeds 61.
There is just one possible exception when these exponent classes
are checked separately. It occurs at p=3 after the downward word

    511115555555555555155115151563.

Modulo 5 the exponent must be 1 modulo 4. Modulo 53 it must be
3 modulo 52. These conditions are incompatible. Finally no word
of length 143 avoids all zeros. This contradiction proves (1).

The [Python enumeration](check_six_steps.py) propagates the residue
sets. A [C++ replay](replay_six_steps.cpp) keeps the coordinate of z
itself and removes forbidden initial values. For a current value
(z+v)/2^b the next numerator is z+v+2^b and the next exponent is
b+t. The replay intersects the exponent choices modulo four as it
goes. Both find 61,811 surviving nonempty prefixes and none at level
143. [Python output](six_steps.log) and [C++ output](replay_six_steps.log).

## The height and transfer estimates

If h is large then log z≥ch by the
[unit-run argument](TwoSteps.md#counting-rows-even-with-arbitrarily-large-payments).
For completeness it suffices to consider log z<h. Each exponent
on the run is then at most 2h+1. If 2 generates the units at an
odd prime q≤h−⌈5 log(4h)⌉ and z is not 1 modulo q, some position
j>⌈5 log(4h)⌉ gives a power q^e. This is impossible by
2^j≤(q−1)(q+1)2e from lifting after squaring. Thus z−1 is divisible
by the product of these primes. Here z>1 because unit steps from 1
cannot produce a prime power. The [external density input](ArtinForest.md#inputs-and-provenance)
gives the claimed log bound. Since P≤2^h z, (1) gives (2).

For (3), the order of 2 at every seed prime is divisible by 2^61,
so each whole seed power satisfies the hypothesis and has t=1.
Consequently every root path has at least one step. In the case
of a stop before a large step, the previous row also has odd output
equal to the specified anchor. With k roots we have

    a ≤ log D₀ + ∑ log P_i ≤ (1+1/c) log(D₀ ∏ x_i) + O_c(k).

Each positive integer x can occur as anchor at most six times, since
the last included rows 2^t x−1 are distinct. Their distinctness
follows by tracing the unique whole supplier back to 2. Thus
∏ x_i ≥ (⌊k/6⌋!)^6. If k grows, the error is o(log(D₀ ∏ x_i)).
If k stays bounded it is O_c(1). Taking c up to θ proves (3).

## A necessary chain of prime pairs for arbitrary a

There is a separate application with no divisibility assumption on a.
Use either of the two settings in [ForestMoment](ForestMoment.md).
For all odd rows let J=log G, and for reached rows only let J=log D.
In the chosen set put

    E = 1 + J + ∑_{t≥7} t.

For 0<β≤0.36937 by [RunThreshold](RunThreshold.md) and sufficiently large a,
either E ≫ a^β or there is a path of length ≫ a^β/E with all of the
following properties. More precisely, for a suitable constant C,
if E<a^β/C the length is at least a^β/(CE).

* Its values are entire odd prime powers in n of distinct bases >61.
  Read upwards, every step is y ↦ 2y−1 or y ↦ 32y−1.
* All values are 1 modulo 15. No 60 consecutive steps have size one,
  and no 31 consecutive steps have size five.
* Every 90 consecutive steps contain a consecutive pair of **primes**
  p, 2p−1 with p≡31 modulo 480. The step leading to p is of size
  five and the next step has size one.

In particular, if J+∑_{t≥7}t=O(a^ρ) for 0≤ρ<0.36937, a single
such path has length ≫ a^(0.36937−ρ). This is a restriction on one
simultaneous chain. The existence of individual primes in those
congruence classes would be insufficient.

### Proof

As in [TwoSteps](TwoSteps.md#a-local-alternative-with-larger-allowed-steps)
keep all whole unary edges of steps at most six. Their paths number
O(E), since at most 2J rows supply split primes and the branching
count is at most half the number of bottom rows. Delete the edges
incident to bases through 61. This costs at most 34 edges in total
and leaves O(E) paths. The bottom rows, removed edges and singleton
paths account for O(E) in the sum of steps of size at least five,
including all t≥7.

Delete the first step of each remaining path in upward order.
After that step each value y is 1 modulo 3 since neither y nor
y+1 is divisible by 3. Thus subsequent
steps are odd. Modulo 5 no output is 4. In the
[transition table](TwoSteps.md#a-finite-bound-along-each-path),
5 acts like 1. Once state 1 is left the path spends at most one
step at state 2 and can use only steps of size 3 in state 3.
Those steps subtract one modulo 7 so there are at most six of
them. Hence outside a single stretch in state 1 only O(1) steps
per path remain. On the stretch all values are 1 modulo 15 and
all steps have size 1 or 5.

If a stretch contains a run of at least 60 ones, take the last
such maximal run in upward order. The part before it has fewer than
143 steps. Indeed the 60 rows at the bottom of the run and its
input avoid all primes through 61. Descending from its input starts
with a nonunit step if the earlier part exists. The finite check above
applies directly, with no small-base exceptions. Discard everything
up to and including this run. This loses at most 142 steps of size
five, even if the run itself is arbitrarily long. Retain the whole
stretch if no such run occurs. The remaining strings have no 60
successive ones. A run of 31 fives is impossible since that step
subtracts one modulo 31.

By [RunThreshold](RunThreshold.md) the original sum over t≥5 plus J is at least a^β.
Thus the remaining O(E) strings contain at least (a^β−O(E))/5
steps of size five. Taking the longest proves the stated alternative.

Every string of 90 steps contains 5 followed by 1. Otherwise all
ones precede all fives, giving length at most 59+30. If a row
p=s^e with odd e>1 has entire odd output a single prime power,
then s+1 must be a power of two, by the quotient argument in (4).
The output p of a 5-step is 31 modulo 32 so has odd exponent.
A nontrivial exponent would require s=31, excluded. The next value
2p−1 is 5 modulo 8 so also has odd exponent. A nontrivial exponent
would require s+1=2, impossible. Finally p≡1 modulo 15 and p≡31
modulo 32 together give p≡31 modulo 480.

[Lean checks](SixSteps.lean) prove the growth and prime-power
quotient contradiction using lifting of the exponent, the combined
prime residue and the incompatible exponent classes. [Axiom report](SixSteps.log).
The finite path enumeration and the global deductions are separate.

To replay the searches in this directory run

```sh
python3 check_six_steps.py
clang++ -O3 -std=c++17 replay_six_steps.cpp -o /tmp/replay_six_steps
/tmp/replay_six_steps
```
