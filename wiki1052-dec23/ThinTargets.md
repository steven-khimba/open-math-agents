# Rational targets for two prime paths

Fix odd prime heads p and q. A path from p starts at p and takes
steps x ↦ 2^u x−1, u a positive integer, always landing at a prime.
At cumulative costs s₁,s₂,… its normalised endpoint or limit is

    α = p − ∑ 2^(−s_i).

Allow empty, finite and infinite paths. Write β for a second such value
from q. Neither synchronisation nor disjointness is needed. Put

    λ = 1180661/1000000,    d = log₂ λ = 0.239594787… .

**Rational targets.** For Q≥2 and fixed H>0, the number of distinct
reduced fractions J/D with 1≤D≤Q for which some pair satisfies

    |αβ − J/D| ≤ H/Q²

is O_{p,q,H}(Q^(4d)), where 4d<0.958380. In particular the sum of
1/D over all distinct rational products in this family converges.

**One varying remainder power.** For fixed C>0 and H>0, the number of
integers Q≤Y<2Q for which some pair satisfies

    |αβ − C(1+1/Y)| ≤ H/Q²

is O_{p,q,C,H}(Q^(3d)), where 3d<0.718785. The bound is uniform for C
in a fixed compact subinterval of (0,∞).

For a unitary perfect number, suppose the odd full powers consist of
two such finite paths, a fixed list F and one varying power Y. For
a=ν₂(n) set

    C = (p+1)(q+1) ∏_{Z in F}(1+1/Z) / 2.

Telescoping each path gives abundance (p+1)/α or (q+1)/β,
so unitary perfection gives αβ=C(1+1/Y)(1+2^(−a)). If 2^a≥Q²,
the preceding bound applies with H=2C. For smaller 2^a apply it
separately with centre C(1+2^(−a)), costing O(log Q) choices of a.
Thus even with unrestricted a the possible Y in this interval number
O_{p,q,F}(Q^(3d) log Q), and their reciprocals sum to a finite total
over all dyadic intervals. These bounds leave open membership of any
particular target and do not give finiteness of the exceptional sets.

## Uniform counts of digit blocks

The [earlier four-terminal cover](../erdos1052-research/ten/frontier-new/four.md)
proved the stronger-than-fourth-root threshold λ=71/60 for unary words
and treated moving forks. The [earlier path argument](../erdos1052-research/research/erdos1052/erdos1052-one-terminal-chain.md#a-covering-bound-for-the-pure-tails)
also gave 1000/841 for four paths. We extend the first calculation to
a smaller growth factor and use it at two different resolutions. The
extension counts arbitrary shifted blocks uniformly, including one
beginning partway through a step.

Encode each step by u−1 zeros and a one. Continue a finite path by
zeros forever. A length-N block in this encoding has O(λ^N) possibilities
over all starting primes and positions. To see the residue restriction,
once a parent and its predecessor are greater than 5 the parent cannot
be −1 modulo 3 or 5. Thus it is 1 modulo 3 and its next cost must be
odd to avoid a multiple of 3. Modulo 5 the permitted transitions are

| State | u=1 mod 4 | u=3 mod 4 |
|---|---|---|
| 1 | 1 | 2 |
| 2 | 3 | forbidden |
| 3 | forbidden | 3 |

Hence there is at most one class-1 stretch in state 1, at most two
changes of state, and at most one class-3 stretch in state 3. Discard
as exceptional the steps up to the first prime above 23 and one more
step if necessary. There are boundedly many since the primes increase
strictly. A block can start with one partial step and end in zeros.
All exceptional steps and partial pieces have at most one choice of
digits per length for each type. It remains to count complete stretches.

For c=1 or 3 use tiles 0000 and 0^(c−1)1. The zero tile sends the
current residue x to 16x and the marked tile sends it to 2^c x−1,
allowed only if the latter is coprime to m. Take m=7·11·13·17·19·23
for c=1, and m=7·11·13·17 for c=3. All outputs of complete steps here
are primes greater than 23. Let V_n(x) count tile strings stopping at
the first boundary at or past bit n. For n≤0 put V_n=1, otherwise

    V_n(x) = V_(n−4)(16x) + [gcd(2^c x−1,m)=1] V_(n−c)(2^c x−1)

with arguments reduced modulo m. This bounds the number of complete
stretches of length n for the given initial residue. Every V_n is
positive by the all-zero choice.

The [integer calculation](check_thin_targets.cpp) verifies the following
upper bounds for 10⁶ V_n(x)/V_(n−1)(x) simultaneously at all residues.

| c | Consecutive indices n | Ceilings of the four maxima |
|---|---|---|
| 1 | 234–237 | 1180661, 1180659, 1180651, 1180647 |
| 3 | 237–240 | 1134882, 1134882, 1134879, 1134892 |

Four consecutive ratio bounds with a common constant propagate forever
by adding the two bounds at lags 4 and c in the recurrence. Thus the
two counts are O(λ^n) and O(μ^n) respectively with μ=1.134892<λ.
Summing over the finitely many starting residues preserves these bounds.
There is no polynomial loss in the block count. Fix one of the bounded
number of orders of pieces, inserting an empty class-1 stretch if
absent. After factoring out λ^N the sum over lengths of every other
piece is bounded by a geometric series with ratio μ/λ or 1/λ.
The remaining class-1 length is determined by the total N.

## Two resolutions

Let N=ceil(log₂ Q). Through bit k a path has a dyadic prefix value
p−j/2^k, and the difference from its final value lies in [0,2^(−k)].
There are O(λ^k) choices. A joint prefix therefore locates αβ in an
interval of length O_{p,q}(2^(−k)), since α and β lie in [p−1,p]
and [q−1,q]. Taking k=2N gives O(λ^(4N)) intervals. Enlarging each
by H/Q² on both sides leaves room for O(1) reduced fractions per
interval by the 1/Q² separation. This proves the first assertion.
Dyadic summation converges since λ⁴<2.

For the second assertion αβ=C+O(1/Q). For each of the O(λ^N) first
prefixes at bit N, let A be its value. Then A≥p−1 and
β=C/A+O(1/Q). The second prefix differs from β by at most 2^(−N)
and lies on a grid of spacing 2^(−N)>1/(2Q). Thus there are only
O(1) second prefixes for each first one. Each surviving pair has
O(λ^(2N)) extensions to bit 2N by the uniform shifted-block bound.
The numbers C(1+1/Y) are separated by at least C/(4Q²) for
Q≤Y<2Q. Each extended interval enlarged by H/Q² on both sides
therefore contains O(1) candidates. This gives O(λ^(3N)) as claimed.

## Replay

From this directory use a compiler supporting unsigned 128-bit integers.

    c++ -O3 -std=c++17 check_thin_targets.cpp -o /tmp/w1052checkthin
    /tmp/w1052checkthin

The [run log](thin_targets.log) gives the checked ratio windows.
The calculation adapts [language71.cpp](../erdos1052-research/ten/frontier-new/language71.cpp).
The forbidden sentinel has count zero at all indices. Each row maximum
is checked against half the unsigned 64-bit limit before the values
can enter the next addition. Products and ceiling divisions use
unsigned 128-bit arithmetic. Only the finite windows and threshold
comparisons are computer checked. Propagation and the counting results
are the written arguments above.
