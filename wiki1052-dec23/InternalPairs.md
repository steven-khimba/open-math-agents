# Internal payments or many pairs of large primes

Use the paths of [EndpointSupply](EndpointSupply.md) in a unitary
perfect n. Put a=ν₂(n), b=log log a, using binary logs. Thus each
path from 2 back to 2 has distinct odd interior vertices, disjoint
from the other paths. At each odd vertex the extra input is its full
power divided by the incoming edge. Write J for the sum of logs of
the extra inputs. At each last odd vertex keep the payment 2^h and set

    B=a+1−Σh+2J.

**Result.** Fix C>0 and suppose B≤C√(ab) with a large. There are
constants K,T and c>0 depending only on C. At least one of the
following holds.

1. Internal rows, excluding the last odd vertex of each path, pay
   at least c√(ab) bits in odd factors outside the selected links
   to primes r≤(log a)^K. Each counted r receives such payments from
   at least √a/(log a)^(2K) distinct internal rows.
2. There are at least c√(ab) disjoint pairs of primes p,y occurring
   once in n, consecutive on the paths in the order y then p, with

       p+1=2^t Q,     y+1=2^s p,     5≤t≤T,    1≤s≤T,

   where Q is the full power at the next odd vertex. Either
   p≡y≡1 mod 15 and s≡t≡1 mod 4, or p≡y≡13 mod 15 and
   s≡t≡3 mod 4. In fact one fixed pair (t,s) works for at
   least c'√(ab) of the pairs. Both primes have log size between
   c√(a/b) and T√(ab).

   In this alternative log rad(n) ≫_C a b, where rad(n) is the
   product of its distinct prime factors. Thus, for example,
   log n=o(a log log a) forces the first alternative.

The calculation also permits **t≥9** using the finite graphs of
[OneFive](OneFive.md) and [EightSteps](EightSteps.md#counting-nonunit-steps).
The threshold five does not use them. Neither version requires
abc, Artin density or a bound on the number of transfers. The
first alternative concerns payments *before* the large terminal
payments and can occur alongside the [terminal supply requirement](EndpointSupply.md).
The two alternatives have not been excluded.

The [square spacing argument](SimplePaths.md) further allows every
counted internal supplier in alternative 1 to be simple.

## Cheap paths with large payments

Take L=K b, with K a sufficiently large fixed constant depending on C,
and R=√(14a/L). On a path let A multiply all successor cofactors
after removing the outgoing edge on the path, let W multiply the
extra inputs, and put v=log(4AW). As in EndpointSupply, Σv≤3B+5.
Discard paths with h≤Rv. Their total h is at most a/16 for K large.
The collision of [PathSpacing](PathSpacing.md) gives on the rest

    v<L,    2R<h<√(14aL).

Remove any paths meeting an odd base ≤2^L or with first base dividing
a. This costs at most (2^L+log a)√(14aL)=o(a) by disjointness.
Thus W=1 since any extra copy would have base larger than 2^L.
Write the odd powers along such a path as Q₁,...,Q_m and put

    Q_i+1=o_i Q_(i+1),    o_i=2^t_i d_i   (i<m),   d_i odd,
    Q_m+1=2^h u,          u odd.

In particular A=u∏o_i. We call the rows i<m internal.
All their full powers have log between h−1 and h+L because
they decrease and Q₁≤A 2^h. Delete paths making an internal
payment in some d_i to an odd prime with fewer than
√a/(log a)^(2K) distinct internal suppliers on the surviving
paths. There are at most 2^L such primes so this costs o(a)
bits. Count suppliers just before this deletion, with no iteration.
All remaining internal odd payments thus go to primes qualifying
for alternative 1. More than 3a/4 payment bits remain.

## How many changes in step size are necessary?

Put D=Σ_{i<m} log d_i and let j count the maximal constant runs
in the word of exponents t_i, with j=0 for the empty word.
For a small fixed ρ>0 the number of possible internal multiplier
words with D+j≤ρL is at most

    2^(O(ρ log(2/ρ) L)+O(log L)).                                (1)

Indeed the positive run lengths sum to at most L. The list of
run values also sums to at most L. For j runs this gives at most
binom(floor L,j)^2 choices by recording the partial sums.
Record the at most ρL nontrivial d_i by their positions and
their bit lengths. The latter sum to at most 2ρL, so the lengths
and binary digits together cost at most 4ρL+O(log L) bits by
marking the breaks. Summing the binomial bounds proves (1).

At a fixed order 2d of 2 modulo the first base, group paths by
A 2^h/S where Q₁−1=A 2^h−S. As in [PathDivisors](PathDivisors.md),
S=2+o₁+o₁o₂+⋯+o₁⋯o_(m−1), with S=2 for an empty word.
Thus the internal word, class and h determine u, and hence Q₁.
Distinct paths cannot reuse Q₁. Within a class h varies by at
most 2L. Choose ρ small enough in terms of K that (1) times
1+2L is at most (log a)^(1/2) for large a.

For c'=a/d we have h<M=√(14aL)/c', and h at distinct classes
in the same group is separated by at least (log a)/2, by the
[spacing proof](EndpointSupply.md#capacity-for-a-fixed-u).
Consequently paths with D+j≤ρL carry at most

    (log a)^(1/2) Σ_{1≤c'≤a} M(1+2M/log a) = o(a)

bits. Thus ≫√(a/L) remaining paths have D+j>ρL. This step
charges changes even if the total path length is unrestricted.

## Reading the pure links upwards

Read a block with d_i=1 upwards by x↦2^t x−1. Every value
avoids 3 and 5. After the first step each output is 1 modulo 3,
since otherwise the output or its successor integer would be
0 modulo 3. Thus every later t is odd. Outputs also avoid 4
modulo 5. On the states 1,2,3 modulo 5 the transitions are

| Input | t≡1 mod 4 | t≡3 mod 4 |
|---|---|---|
| 1 | 1 | 2 |
| 2 | 3 | forbidden |
| 3 | forbidden | 3 |

Apart from the first step and at most two transitions between
states, there are at most two constant-state stretches per block.
Within such stretches exponents are in one class modulo 4.
If restricted to steps below five this leaves one letter per
stretch. Hence in the full word

    j ≤ C₀(1+D+N₅),

where N₅ counts pure links with t≥5 and C₀ is absolute. Indeed
there are at most D impure links, and each large pure letter
can create at most two extra runs. For threshold nine instead,
cut at impure links and pure steps ≥9. Each remaining block
has at most 157,354 nonunit steps by the finite graph argument
in EightSteps, since all bases exceed 8191 eventually. Thus
the same estimate holds with N₉ and a different absolute C₀.

Fix either threshold. On a path with D+j>ρL, either D≥εL
or there are ≥c₀L large pure steps for some c₀>0 independent
of ε if ε is sufficiently small. In the latter case discard
large steps unless both that step and the next upward step
are within the same constant-state stretch of the original
pure blocks. This costs O(1+D) steps by the table. Decrease ε
enough to retain ≥c₀L/2 steps. Discard those for which either
step exceeds T, costing at most 2L/T. A sufficiently large
fixed T leaves ≫L pairs, of which at least half can be chosen
disjointly by taking alternate starting positions.

## Why these are primes

For any pure output x=r^e=2^t z−1, with z a prime power and
r>2^L, the exponent e has no odd prime divisor l. Otherwise
w=r^(e/l) gives w+1 dividing x+1 and w+1>2^t. Thus the base
of z divides w+1. The odd quotient (w^l+1)/(w+1) is a power
of that same base, and divides l by lifting. This is impossible
since it exceeds l for w≥3 and l≥3. Therefore e is a power of
two. The first output p in a retained pair is 7 modulo 8 and
the next y is 5 modulo 8 for s=1 or 7 modulo 8 for s≥3.
Neither can be a square, so each occurs to exponent one.
The table and the modulo 3 test give the stated classes.

At least half the ≫√(a/L) paths give the same alternative.
Summing their D or their disjoint pair counts proves the result,
since L=K b. In the pair case the lower log size h−1≫√(a/b)
alone gives order a bits. For the stronger radical claim use
the payment weights: after the cheap-word deletion the surviving
weight exceeds a/2. If at least a/4 comes from paths with
D≥εL, their count already gives alternative 1. Otherwise paths
carrying ≥a/4 each give ≫L disjoint pairs of log size ≥h−1.
Their total log is ≫aL, as claimed.

[Lean checks](InternalPairs.lean) cover the residues modulo 8 and
square exclusion ([axioms](InternalPairs.log)). [Finite checks](check_internal_pairs.py)
test run coding, residues, powers and prime pairs. The
[log](internal_pairs.log) also includes the earlier graph transcript
checks. The counting argument is a written proof.
