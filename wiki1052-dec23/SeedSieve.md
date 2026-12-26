# A lower-tail bound for odd valuations in two exponential sequences

**Update.** [Replacement](Replacement.md) gives pointwise bounds that remove the need for the path argument in these estimates.

Let w be 1 or 2, m odd, Y=2^(wm)+1. Write R_w(m) for the number
of primes r>5 with r≡2 modulo 3 and v_r(Y) odd. Use natural logarithms.
The following bounds concern **all odd indices**, without assuming
unitary perfection. For X≥3 and uniformly for 0≤z≤1, with 0^0=1,

    ∑_{m≤X odd} z^R_w(m) ≪ X (log X)^((z^w−1)/2).                 (1)

In particular for each fixed integer K≥0,

    #{m≤X odd : R_w(m)≤K}
        ≪_K X (1+log log X)^floor(K/w) / √log X.                  (2)

For fixed 0<δ<1 put I(δ)=δ+(1−δ)log(1−δ)>0. Then

    #{m≤X odd : R_w(m)≤(1−δ)(w/2) log log X}
        ≪ X / (log X)^(I(δ)/2).                                 (3)

Each counted r contributes a factor of 3 to the unitary divisor sum
σ*(Y)=∏(r^v_r(Y)+1), where the product runs over all primes dividing Y.
Thus (2) and (3) apply with v₃(σ*(Y)) in place of R_w(m).
These are one-sided estimates. They do not determine the normal order.

## Consequences for Erdős 1052

For a unitary perfect n with a=v₂(n)=wm let X_r=r^v_r(n).
Each counted prime r either has X_r≡2 modulo 3 or receives at least one
additional copy from an odd row beyond its copies in Y. Thus

    R_w(m) ≤ #{r>5 dividing Y : 3 divides X_r+1}
              + #{r>5 dividing Y : r splits and X_r≡1 mod 3}.

The first term counts distinct suppliers, so a high exponent from
one supplier does not help. It is at most v₃(n)−v₃(Y). Alternatively,
if V=(∏_{r|Y prime} X_r)/Y, the second term is at most the number of distinct primes
dividing V. Even if splitting is unrestricted, (2) bounds the number
of possible indices for which the displayed sum is bounded by K.

For example if v₃(n)=6 and only 3 and 5 may split, [SixBudget](SixBudget.md)
and [BinaryHalves](BinaryHalves.md) give w=2 and R₂(m)≤1 since only
29 can qualify. Hence the number of possible a≤A in this case is

    O(A / √log A).

The same estimate holds in the odd-a branch with only 5 split, since
2 already supplies 3 and no prime above 5 in Y may split. These are
bounds on **distinct exponents**, not counts of n. A sparse infinite
set of exponents could still support solutions. The case 4|a lies
outside this argument.

## Selecting witnesses independently of m

For w=1 let P be the odd primes 2 modulo 3. For each p in P choose
one prime r≡2 modulo 3 to odd valuation in (2^p+1)/3. This quotient
is p modulo 3, by the alternating sum. The prime has order 2p at
base 2 by [Ascent](Ascent.md), and exceeds 5.

For w=2 let P be the primes 5 or 7 modulo 8, omitting 5 itself.
Use the [two half quotients](BinaryHalves.md) at d=p to choose one
such prime in each half. Both have order 4p and exceed 5.

Make these choices once, for example by taking the smallest eligible
prime in each quotient. In either case each p has w different targets,
all greater than p. No target is shared by two sources because its
order determines p. If p|m and its target r does not divide m, lifting
leaves v_r(Y) odd. It contributes to R_w(m).

## Separating the primes whose valuations can change

For every p in P dividing m with at least one target dividing m, draw
an arrow to just one such target. Each vertex has at most one outgoing and at most one incoming arrow.
The arrows therefore form disjoint increasing paths. Ignore isolated vertices. Let b be the product of the
**full** powers in m of all vertices on these paths. Write m=bu.
Then every prime of P dividing u has all w targets outside m, so

    R_w(m) ≥ w ω_P(u),

where ω_P counts distinct prime factors in P. Removing the full powers
prevents an internal vertex from being counted again in u.

The set of possible b, including 1, satisfies for every fixed s>1/2

    ∑_{b possible} b^(−s) < ∞.                                    (4)

Indeed partition each path into consecutive blocks of two or three
vertices, using one triple for an odd length. There are at most w+w²
possible blocks starting at p. All their primes are at least p.
Summing the inverse s-powers of their products over arbitrary positive
exponents costs O_s(p^(−2s)) per starting prime. The sum over all
blocks is finite. Taking the product over blocks of one plus their
individual costs bounds (4), since it permits even overlapping blocks.
This is the step that avoids treating divisibility by a source and
its target as independent random events.

## Summation

For 0≤v≤1 set g(u)=v^ω_P(u). This completely specifies a nonnegative
multiplicative function bounded by one. Both P have reciprocal prime
sum (1/2)log log x+O(1) by [Williams, Mertens' theorem for arithmetic
progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf).
Hence the Euler product gives, uniformly in v,

    ∑_{u≤x} g(u)/u ≤ ∏_{p≤x} (1+g(p)/(p−1)) ≪ (log x)^((1+v)/2).

For clarity, the standard unweighting step needs only the Chebyshev
bound ∑_{p^j≤y} log p ≪ y. Expand log u over exact prime powers.
Writing u=p^j h with p∤h and using g(p^j)≤1 gives

    ∑_{u≤x} g(u) log u
      ≤ ∑_{h≤x} g(h) ∑_{p^j≤x/h} j log p
      ≪ x ∑_{h≤x} g(h)/h.

Here the terms j≥2 contribute O(√y (1+log y)²)=O(y) to the inner
sum at y=x/h. Splitting at √x now gives

    ∑_{u≤x} g(u) ≪ x (log x)^((v−1)/2)     for x≥3.

Take v=z^w. For b≤√X apply this bound at x=X/b and sum using (4)
at s=1. For b>√X the trivial bound X/b and (4) at s=3/4 give
O(X^(7/8)). Enlarging the constant for small X proves (1).

For (2) a qualifying m has ω_P(u)≤k=floor(K/w). In the same sum
use v=1/(1+log log X), multiplying the bound by v^(−k) to majorise
the indicator. This retains the integer part of K/w. For (3) use
z=(1−δ)^(1/w) in (1) and divide by z^((1−δ)(w/2)log log X).

## Verification and scope

[Python controls](check_seed_sieve.py) check finite selections, lifting,
block decompositions and the inequalities on the remaining factors.
[Output](seed_sieve.log). [Lean](SeedSieve.lean) checks only local
arithmetic and order inequalities. [Axiom output](SeedSieve.log).
The general estimates are written proofs. No priority claim is made.
