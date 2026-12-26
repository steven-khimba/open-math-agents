# Finiteness through six paths by reverse placement of a forced top

**Main result.** The [unrestricted final-head computation](#extending-the-computation-to-every-ordinary-head) excludes an infinite family with at most six paths. The smaller-modulus calculation below is a separate intermediate result.

Use the extracted six-path setting of [SixFermat](SixFermat.md).
The [previous modulus](FermatRelation.md) bounded the power-of-two
part of every ordinary exponent. We can now use that bound during
a new search.

## The last head from an earlier payment

Suppose four of the five ordinary heads have appeared in a prefix
of the ordinary rows sorted by size. Take any unseen non-Mersenne
base q already paid by one of those heads. The full power q^f is
a bounded ordinary top by [MovingIndex](MovingIndex.md), since no
binary prime is bounded and any fixed base of a growing ordinary
top is Mersenne.

There are only two possibilities.

* If the top is itself a head, q^f is below 2^52.
* Otherwise the lifting argument in [FixedPowerArms](FixedPowerArms.md)
  forces f to be a power of two, so f belongs to 1,2,4,…,16384
  by [FermatRelation](FermatRelation.md).

For each such f at least as large as the total already paid valuation,
form the reverse list starting with q^f, iterating x ↦ oddpart(x+1).
Stop before a value known not to be a prime power, a forbidden
residue modulo 3 or one. If f is not a power of two, keep only the
initial value. Extra terms from deliberately incomplete compositeness
tests enlarge the search safely.

If the unseen top extends a path already represented in the prefix,
its reverse list includes the current free tip of that path. Otherwise
it contains the missing head. Therefore if none of these lists
intersects the free tips, the last head is restricted to their union.
When the last head has yet to appear, the entire prefix and that head
are below 2^52. Larger reverse values need not be stored for either
test. Pure extensions must still be tried before choosing the head.

## The smaller modulus

Take w=16, M=2^w−1=3·5·17·257. Starting from an ordinary row
congruent to one modulo M, apply the reverse argument of FermatRelation.
The first predecessor leaving residue one must be 2^j modulo M with
j≡2 modulo 4. In fact j odd would force that predecessor to be 5
or 11, and j a nonzero multiple of four would make its successor
divisible by 17 or 257, both excluded on ordinary paths.

The resulting alternatives are as follows.

1. An ordinary head is 1,4,64,1024 or 16384 modulo M.
2. There are consecutive ordinary rows 5, x=5·2^s−1, y=2^u x−1
   with s≡0 or 14 modulo 16 and y≡1 modulo M.

For (2), when the predecessor x is a nonhead, x+1=2^s 5^f as
in FermatRelation. The same calculation modulo 17 forces f odd,
hence one. The two pairs (j,s) are (2,0),(14,14) modulo 16.
The row y is required because x was reached by leaving residue one.

## Replay design

[check_smaller_modulus.py](check_smaller_modulus.py) uses the same
five ordinary paths and exact target 2/(1+2^(−128)) as FermatRelation.
The two modes test the special head and the extension from 5.
For the latter, whenever a pure step from 5 has already occurred,
the next step on that path, if encountered, must land at residue one.
A head payment to 5 is impossible because the extension in (2)
supplies it in full.

At most two head-payment bases outside the unseen Mersenne list
are allowed. Once both are used, generate new head payments only
from these bases and unseen Mersenne primes. Otherwise test all
eligible prime powers up to the abundance cutoff when this fits
the pool, or use the forced-top restriction above. For a required
last special head one can directly enumerate its residue classes.
The replay reports a miss if no such enumeration was performed,
and asserts that the total miss count vanishes. No candidate for
a pure step is lost by restricting the new heads. Once the last
head is present each later step must be pure.

Run with Python 3, SymPy and assertions enabled.

    python3 -B check_smaller_modulus.py 16 0
    python3 -B check_smaller_modulus.py 16 5

For the derived searches it suffices to test whether the **first**
reverse value at most the last prefix entry is a free tip, omitting
q^f no larger than that entry. A faster pretest for f=2^j≥64
looks at the first j+1 reverse vertices, all of which are above
2^53 and equal 1+(q^f−1)/2^i for i=1,…,j+1 by lifting. A prime
dividing one to valuation one discards the placement, since that
vertex is larger than the tested prime. This is just an inexpensive
version of the reverse list test.

The [special-head search](smaller_modulus_head.log) visited 2,005,128
prefixes and the [branch from 5](smaller_modulus_five.log) visited
4,046,083. Neither reached the abundance target and both completed
without misses. Hence no ordinary row is one modulo 65535.
In particular the shared exponent e is at most 64. If it were
a multiple of 128, p^e would be one modulo 3,5,17 and ±1 modulo
257. The negative sign is excluded by the ban on ordinary
successors divisible by 257. This leaves e in 2,4,8,16,32,64.

For an audit allowing arbitrary ordinary heads, run
`python3 -B check_smaller_placement.py 16 1`. Its
[output](smaller_placement.log) records the first-tip test while
leaving the last head unchosen. Among 1,294,839 prefixes with
one head still to choose, 291,085 with an available payment slot
are controlled by reverse placement. Only 175 have a possible tip
intersection and another 1,187 have no unseen forced prime in the
two ordinary slots. The largest cutoff among these exceptions is
112,629,913. Cases whose two ordinary slots are already used admit
direct enumeration of the last head via products of allowed bases.

## Extending the computation to every ordinary head

**Computer-assisted finiteness claim.** There are only finitely many
unitary perfect numbers covered by at most six canonical paths.
The following computation uses the older exponent bound of
[FermatRelation](FermatRelation.md), independently of the reduction
to e≤64 above. It needs no assumption on a seventh path and makes
no claim about solutions with more than six paths. The previous
reductions include [SixFermat](SixFermat.md) and its cited inputs.
These computations and proofs require independent review.

Suppose there were an infinite sequence. Extract as above. Its five
ordinary paths have combined abundance tending to two from below
by [SixMoving](SixMoving.md). We show they cannot reach
G=2/(1+2^(−128)) for sufficiently late members. The bounded heads
are below 2^52. They pay at most two bounded bases and otherwise
only the seven possible unseen Mersenne bases by FermatRelation.
Take the fixed-base growing powers beyond 2^52 by extraction.
Thus any Mersenne recipient already seen while a head is still
missing counts towards the two bounded bases.

**Before the last head.** [The prefix code](check_smaller_frontier.py)
uses [the earlier exact cutoff](FourPureGap.md#prefix-rule) and
the reverse lists from [the placement code](check_smaller_placement.py).
For sorted prefixes with h heads missing and k free tips, write A
for their current abundance. The next value is at most

    1+floor(4(h+k)/(2−A(1+2^(−128)))).

A prefix at or above two cannot occur. All other visited prefixes
are explicitly tested to be below G. Until four heads are present,
the code tries all eligible prime powers up to the cutoff, except
that when both bounded slots are occupied, new heads are generated
via all products of allowed bases. Existing free tips are always
eligible to extend. The only possible odd rows outside residue one
modulo 3 are 3 and the exceptional 5 or 11, and the latter two
are pure extensions of 3.

With four heads, suppose the **next** row is the last head y. Each
unseen forced non-Mersenne base whose reverse lists cannot meet a
free tip supplies a necessary list for y. Intersect all these lists.
If no list applies and both bounded slots are used, generate y via
all products of allowed bases. If neither condition applies, allow
the whole interval through the cutoff. In all cases y must exceed
A/(2−A) because A(1+1/y)<2. The prefix code outputs A, this range
intersected with the size constraints, the free tips and any explicit
list. It recurses independently on every possible pure extension
**before** that last head. This covers all placements of the fifth
head, including arbitrarily many earlier pure steps within the cutoff.

**After the last head.** [The suffix code](check_smaller_tail.cpp)
allows all emitted free tips to extend and adds y as a free tip.
It ignores later payment constraints and possible repeated bases.
The file contains 9,806 records, of which 1,362 are unrestricted
intervals. Each lower endpoint exceeds 11, so all further rows
are 1 modulo 3. Through 112,630,000, covering all unrestricted
intervals, use an exact prime-power sieve. Larger final heads pass
without a primality test. For a later pure extension above the sieve
limit retain every square, every odd proper power on a Mersenne
base and every possible prime. This is sufficient by the
[lifting argument](FixedPowerArms.md#2-small-bases-on-a-pure-path).
For an odd proper power below 2^64 the Mersenne exponent is at
most 21, since (2^22−1)^3>2^64. The square test corrects its
initial estimate by integer comparisons. A base-two Fermat test
is only used to reject composites after the power checks.

Let U=2^110. Track floor and ceiling bounds l,u on U A by starting
with l=floor(U A), u=l+1. On inserting x add floor(l/x) to l
and ceil(u/x) to u. If l≥2U discard the prefix. Otherwise require
u<2U−1, which implies A<G. With k remaining tips including the
new head the cutoff is at most

    1+floor(4kU/(2U−u−1)),

because A·2^(−128)<1/U. Every extension from any tip through
this bound is tested. The code aborts if the cutoff reaches the
64-bit limit. The initial rational division uses arbitrary
precision, the interval calculations and modular products use
unsigned 128-bit arithmetic. At most five tips occur, the input
abundance is below two and each update is taken from u<2U.
The precision and cutoff failure branches were never reached.

The [prefix replay](smaller_frontier.log) produced 8,444 restricted
lists and the interval records above. The [suffix replay](smaller_tail.log)
tried 12,503,007 final heads and visited 21,963,555 prefixes with
lower bound below two. None reached the target. This contradicts
the required limiting abundance, proving the claim subject to the
earlier reductions and computational checks. It is not an enumeration
of all six-path examples.

### Reproduction

From this directory with Python 3, SymPy, Boost and Clang, keeping
assertions enabled, run

    python3 -B check_smaller_frontier.py /tmp/all_frontier.dat
    shasum -a 256 /tmp/all_frontier.dat
    clang++ -O3 -std=c++20 -I/opt/homebrew/include -fsanitize=undefined -fno-sanitize-recover=all check_smaller_tail.cpp -o /tmp/full_6u
    /tmp/full_6u < /tmp/all_frontier.dat

The intermediate file has SHA-256
`c3e531b023ad371f5a11b0d704e9716bc80da8364df352e5f1670064a239ef99`.

### Exact arithmetic cross-check

[The second suffix check](check_six_exact.cpp) uses the same prefix file.
It stores A as an unreduced fraction a/b and checks the strictly positive
integer 2^129 b − (2^128+1)a at each prefix below two. It takes the
cutoff directly from this integer. Above the sieve bound it retains
all perfect powers by integer binary search, since any odd proper
power below 2^64 is an h-th power for a prime h≤37. This removes
both the rounding argument and the lifting restriction in the suffix.
The [counts](six_exact.log) agree exactly. The prefix generation
and its mathematical assumptions are shared by both checks.

    clang++ -O3 -std=c++20 -I/opt/homebrew/include check_six_exact.cpp -o /tmp/check_six_exact
    /tmp/check_six_exact < /tmp/all_frontier.dat
