# A finite classification by the odd payment product

For a unitary perfect integer n write a=ν₂(n) and Y=2^a+1.
An odd n>1 cannot occur since the product of its block successors
has binary valuation at least the number of blocks, and one block
alone cannot give abundance two. Also n=1 fails. Call p|Y a seed.
Write X_p for the full power at p and h(X) for oddpart(X+1). Put

    V = ∏_{p seed} X_p / Y,    H = ∏_{p odd nonseed} h(X_p).

All inequalities below concern VH, not n. The replay is a proposed
computer-assisted proof, subject to independent review.

## Exact binary exponent

[fixed57.py](fixed57.py) starts with (2^a+1)/2^(a+1), the abundance
of the binary block divided by two. Select odd blocks in increasing
order, multiplying by (X+1)/X. Stop at equality. For the reduced
fraction N/D below one, the remaining binary valuation t=ν₂(D)
is the exact sum of ν₂(X+1) still needed. This holds inductively
because we never accept a step spending more than t. Therefore at
most t blocks remain. The next x satisfies

    N/(D−N) ≤ x,      x+1 ≤ tD/(D−N).

The first bound prevents overshooting. The second follows by
bounding the deficit by the sum of remaining reciprocal successors.
Any selected base dividing N is fatal since no future denominator
can cancel it.

Pending exponents count all incoming copies from selected blocks
at unselected bases, starting with the entire factorisation of Y.
At each selection charge x/p^ν_p(Y) for a seed and h(x) otherwise.
Every pending p must use at least its pending power and exceed the
lower cutoff. Use the first such power to lower-bound its charge
by monotonicity as in [Tree56](Tree56.md). With b the remaining
multiplicative budget and k pending bases, each pending seed has
full power ≤b p^ν_p(Y), and each pending nonseed has full power
≤b 2^(t−k+1)−1 since the other k−1 bases each need a binary bit.
This bounds the next block even when it is not itself pending.

The [replay](fixed57hi.log) through a=28 at VH≤116278125 returns
only 6, 60, 90, 87360 and 146361946186458562560000. The last has
a=18 and VH=116278125.

## Unknown binary exponent

Use the [Tree56](Tree56.md) induction and its three cases. With L
the current multiple dividing a, at every selected seed u with
c copies remaining, reject if 2^L ≡ −1 modulo u^(c+1). Indeed
a/L is odd once a seed has been selected. Also insert any forced
unselected seeds from a short list into the pending checks with
zero copies if they were absent. This includes the upper bound
from an odd exponent being impossible. If the first admissible
power already exceeds that bound the state is impossible.

At budget 2^24, [reserve57.py](reserve57.py) gives upper bounds
338890, 2554822 and 703640 in the three cases, by the
[odd](reserve57odd.log) and [even](reserve57even.log) replays.
All are below 2^22. Together with the exact search this classifies
VH≤2^24 for arbitrary a. The fifth example exceeds that budget.

## Further tests for the higher budget

[threshold57.py](threshold57.py) also lower-bounds the cost of
each pending q after imposing the abundance lower cutoff. Let y be
the first q-power above that cutoff and the previous block, with
at least the pending multiplicity. A nonseed costs at least h(y).
For a seed, start with the pending factor q^k. Set z=lcm(L,m_q)
using the half-order from Tree56. A missing half-order or a binary
valuation incompatible with the current seed levels already rules
out the seed option. In any genuine seed extension
z divides a with odd quotient. Reject this seed option if z forces
a selected nonseed or overfills any selected seed. If y/q^k divides
2^z+1 the pending factor alone is a valid lower bound. Otherwise
try zq. If zq causes a conflict, q cannot divide a/z, so by
lifting ν_q(Y)=ν_q(2^z+1). Charge at least y stripped of this
many q factors, retaining at least q^k. If no conflict, iterate.
These lower bounds multiply across distinct bases. A seed option
exceeding budget forces the nonseed option for the upper test.

## Beyond the sieve

Whenever a pending q is necessarily a seed by L or because h(y)
is too large, reserve q^k for its already received payments. Write
B for the budget after these reservations. A next nonseed x must
satisfy x+1=2^j t with odd t≤B. For a next seed x we have

    x+1 = w d t,       w ∈ {2,4} (only 2 for even a),

where d divides the product of unused selected nonseed powers.
Every remaining payment goes to a seed or an unselected repeated
nonseed, since a simple unselected recipient would be smaller than
x. The seed copies are additional to the reservations. Repeated
nonseed powers X satisfy X≤h(X)², so t≤B². If B² is at most the
strict lower cutoff on x, there are no such repeated recipients
and t≤B. Thus we can enumerate possible successors directly when
the upper bound exceeds the sieve, and test prime powers by trial
division. The program aborts if its enumeration limits are exceeded.

## Classification through the fifth example

**Proposed theorem.** Among all unitary perfect numbers with
VH≤116,278,125, the only possibilities are the five in
[OEIS A002827](https://oeis.org/A002827). In particular, any
further example has VH≥116,278,127 because the product is odd.

| Binary exponent a | Visited states | Largest next-block bound |
|---|---:|---:|
| [Odd](case57-0.log) | 1,379,746 | 306,488,530 |
| [Twice odd](case57-1.log) | 1,944,189 | 46,617,530 |
| [Divisible by four](case57-2.log) | 285,162 | 19,487,171 |

All three maxima are below 2^29. For a≥29 the next block in
each genuine prefix must therefore be odd. As in Tree56, this
would give a strictly increasing path with no possible termination
in a finite tree. This excludes every such a. The fixed search
covers 1≤a≤28. [Direct trial division](verify57.py) independently
checks the five [hits](verify57.log), including V=125 and H=930225
at the fifth. This verifies the examples, not the exhaustiveness
of the pruning rules, which relies on the arguments above.

Replay with Python 3 and assertions enabled from this directory.

    python3 fixed57.py | diff - fixed57hi.log
    python3 verify57.py | diff - verify57.log
    for c in 0 1 2; do
        python3 threshold57.py 116278125 "$c" | diff - "case57-$c.log"
    done

A [second generator](sparse57.py) uses a smaller sieve for cases
[1](sparse57-1.log) and [2](sparse57-2.log). It subtracts minimum
charges at all pending bases multiplicatively, then enumerates
these bases' powers explicitly as possible next blocks and allows
their factors freely in seed successors. The same remaining-budget
argument applies to all other bases. Both state counts and maxima
agree. The two programs share the other pruning rules.

By the [size identity](ScaleDensity.md), a further example with
n≤8^a requires ≥27 distinct prime factors of Y for even a and
≥14 for odd a. The classification imposes no upper bound on VH
for arbitrary unitary perfect numbers, so it leaves #1052 open.
