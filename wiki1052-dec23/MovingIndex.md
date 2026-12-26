# A binary-index dichotomy with unrestricted sixth head

**Later results.** [SixDyadic](SixDyadic.md) eliminates the twice-odd branch. [SixPeriodic](SixPeriodic.md) leaves exactly two Fermat divisors. See [the combined argument](SixFermat.md).

In any infinite sequence of distinct unitary perfect numbers covered
by at most six canonical pure paths, put a=ν₂(n) and b=2^ν₂(a).
Then **eventually b=2 or a=b**. In particular every other binary
exponent occurs only among finitely many solutions. The largest
head Y may pay arbitrary primes. In particular its odd output C may
share a growing prime with 2^a+1.

In the branch b→∞ write a=bm. We prove below that the top over Y
is paid in full by the binary row, its base divides 2^b+1, the
path has at most eleven steps after Y and a different top receives
a growing prime shared between the binary row and C. At least one
further growing top receives no binary payment. No restriction on
the support of C is assumed.

## Counting bounded tops

Use [SixMoving](SixMoving.md) and extract subsequences as needed.
There are five bounded heads below 2^52 and Y tends to infinity.
The prime 3 is simple, supplied by the row 5 or 11, and all other
odd rows except 3 are 1 modulo 3. The five bounded heads pay at
least two different odd primes. Their paths have combined abundance
tending to two. The exponent a is even.

The top over Y grows. At least two of the other five tops grow
as well. Otherwise fix all the bounded paths and use their product
of abundances divided by two as the initial fraction in
[ChainSeparation](ChainSeparation.md). It is below one and the
one remaining ordinary path cannot approach the required limit,
since the Y path has reciprocal sum at most 2/(Y−1) and the
binary abundance tends to one. The same argument applies to
an empty remaining path.

Thus **at most three top powers are bounded**. Any fixed base
whose full power grows is a Mersenne prime at least 7 on an
ordinary path. Indeed the binary and five bounded heads pay
bounded valuations by the layer bound in [SixBounded](SixBounded.md).
The rest must come from C. The argument under
[fixed output primes](SixMoving.md#what-a-fixed-set-of-output-primes-would-require)
excludes a top over Y of this kind and proves the Mersenne claim
without assuming anything about other primes paid by C. Therefore
the top over Y has growing base.

## Excluding every fixed b≥4

Suppose b is fixed. Every prime of F=2^b+1 divides the binary
successor and is a top base. None is Mersenne because the order
of 2 there is 2b. Each therefore occurs at a bounded top. Every
payment by a bounded head goes to a bounded top or to a fixed
Mersenne base whose full power tends to infinity. In all finite
prefixes searched below the latter bases are **unseen**. Their
full powers eventually exceed every value in the finite calculation.
Only seven such primes below 2^52 can receive a payment.

This is the input needed for [SmoothPrime](SmoothPrime.md) and
[SmoothComposite](SmoothComposite.md). Their local exclusions
remain valid with three bounded tops plus any number of the unseen
Mersenne bases. We give the changes explicitly. Write M for the
seven possible primes 7,31,127,8191,131071,524287,2147483647.

* If F=p is prime, X=p^e is a square. If X is a head it cannot
  pay any member of M, since these are 3 modulo 4. Thus it can
  pay at most two other bounded bases. For two prescribed recipients
  the new search allows p, both recipients and all of M. For
  X=17^4 paying 41761 as a head, the proof that 41761 cannot occur
  to higher exponent still works. A head of base 41761 with exponent
  two needs three more bounded bases. With exponent three it still
  needs both 19 and 157 besides 17 and 41761. Larger powers cannot
  be heads and the other tests are local. When 41761 is a row below
  17^4, the required payment 7·19·157 allows only 17,19,157 and M.
  The large-power and proper-divisor tests are unchanged.
* If F has three primes, all other recipients belong to M.
  The [expanded ledger](check_moving_sets.py) allows M right from
  the start. With no Fermat prime admitted the largest cutoff with
  a vacant slot is 112,629,913. With one or two Fermat primes
  already admitted it is at most 222,400,523. Thus the same
  enumeration through 112,000,000 as in SmoothComposite covers
  all three. No set survives.
* If F has two primes, until the first payment into F the ledger
  allows M and **one arbitrary other prime**. A member of M whose
  base has already appeared can count as that arbitrary prime.
  [The new replay](check_moving_free.py) removes the bound of two
  paid primes in the earlier search. It allows up to eight, with
  at most one outside the unseen part of M. The last head still
  requires at least two recipients in total. The cutoff preceding
  the first payment into F is below 24 trillion after 1,172,791
  and 2,993,286 prefixes in the two profiles. The earlier list of
  thirteen candidates therefore applies. All small-power exclusions
  require two different non-Mersenne primes outside F, or use the
  fact that 3 is already paid. All large-power exclusions are local.
  At 641² the possible payment to 205441 leaves only the two
  Fermat primes, 205441 and M. Its ledger dies too.

The [sets log](moving_sets.log) and [free-prime log](moving_free.log)
give the results. Reproduce in this directory with Python 3 and
SymPy, assertions enabled, by running both linked scripts. They
supplement the earlier arithmetic certificates. Cases with more
than three prime factors of F are excluded by the bounded tops.
A Fermat prime power must be prime as in SixBounded. This proves
the dichotomy.

## When b tends to infinity

Now every base paid by the binary row tends to infinity, being
1 modulo 2b by its order. It is in fact 1 modulo 4b for large b
by the quadratic character of 2. Such a base p on an ordinary
path occurs to exponent 1 or a power of two. Indeed its full
power has a predecessor, and p is not Mersenne. Apply the lifting
argument in [FixedPowerArms, §2](FixedPowerArms.md).

Write G for the subgroup of order four in the nonzero residues
modulo 13. Every such p on an ordinary path belongs to G.
The first twelve reverse steps from its full power Z are forced
units since Z≡1 modulo 4b and its head is bounded. The values
1+(Z−1)/2^j at j=0,…,11 cannot be divisible by 13. They grow,
are not heads and a growing power of the fixed non-Mersenne
base 13 at a nonhead is excluded by the same small-base lemma.
As 2 has order twelve modulo 13, this forces Z≡1 modulo 13.
Its exponent is a power of two, proving the claim about p.

For b a power of two at least four, F is 4 or 10 modulo 13,
of order six. Its factorisation must therefore include the base
z of the top Z above Y. Also z is outside G. If the Y path had
at least twelve steps after Y, the same argument with its first
twelve reverse vertices, which would then all be nonheads, would
give z in G. Thus there are u≤11 steps and all are units.
Since Z≡1 modulo 4b, the head itself is 1 modulo 4 eventually.
Consequently

    C=(Y+1)/2,     Z=1+2^(u+1)(C−1).

Any common divisor of C and Z divides 2^(u+1)−1. As z grows it
cannot be paid by Y. Hence Z is paid wholly by the binary row.

That row is 2 modulo 3, while each full power it supplies is
1 modulo 3. There must be a base p≡2 modulo 3 receiving an odd
valuation from the binary row and another odd valuation from C.
Indeed such a binary recipient exists by the product modulo 3,
and it is growing so cannot be paid by any bounded head. It is
on an ordinary path, different from z. Its full exponent is an
even power of two. In particular p divides 2^a+1 and C.

Finally suppose all growing full powers are paid at least in
part from the binary row. Every fixed base then has bounded
exponent. Along a subsequence the product D of parts of C on
fixed bases is constant. Every other prime in C is 1 modulo
4b. As C≡1 modulo 4b/2^(u+1) this forces D=1. But now the
product of the growing full powers is exactly C(2^a+1). The
left side is 1 modulo 3 and the right side is 2 modulo 3,
since Y and C are both 1 modulo 3. This contradiction proves
the last assertion.

## In fact b tending to infinity forces a=b

We continue in the large-b branch. We first rule out z dividing m.
For each p in {13,19,37} let G_p be the subgroup of order d_p,
the largest power of two dividing p−1. Exactly as at 13, every
ordinary binary base is in G_p. Indeed 2 has order p−1, all these
bases are eventually 1 modulo arbitrarily large powers of two,
and each nonhead power at fixed non-Mersenne base p stays bounded.

Suppose z divides m. Put L=2^(bz)+1 and k=ν_z(F). Both F and L
divide the binary successor. By odd lifting the z-valuation of L/F
is one. In the quotient of the nonzero residues by G_p this gives

    F ≡ z^k,        L/F ≡ z,        F^d_p = (L/F)^(k d_p) mod p.

The last equality is an ordinary congruence. It is impossible
simultaneously for these three primes. The [small check](check_moving_index.py)
uses b modulo 36, z coprime to 36 modulo 36 and k modulo 9. These
suffice because each p−1 divides 36 and (p−1)/d_p divides 9. The
[648 initial states](moving_index.log) fall to 108, then 8, then
zero. Thus z does not divide m, and Z is the entire z-part of F.

No prime l dividing m is 2 modulo 3. Indeed the quotient
(2^(bl)+1)/F has no z factor, since l differs from z. Hence it lies
in G_13. For l equal to 2 modulo 3 the two values 4 and 10 exchange
places. The quotient would be 3 or 9, outside G_13={1,5,8,12}.

The factor F must have a second prime base. Otherwise F=Z gives
C=2^(b−u−1)+1. Every common prime of this with 2^a+1 would have
order with 2-part both 2b and 2 times the 2-part of b−u−1, impossible
for large b. Yet a common prime was proved above.

There are at least two bounded full top powers. Indeed if there were
at most one, the five smaller heads could pay only one arbitrary
prime and the unseen Mersenne bases. This is precisely what the
free-prime replay excludes, without any condition on b. There are
therefore at most four growing full powers, at least one of which
receives no binary payment. The binary successor has at most three
prime divisors in total.

If m>1, a prime divisor l of m introduces a prime outside F, of order
2bl. The quotient (2^(bl)+1)/F exceeds l and shares with F at most
a single copy of l. The same argument for each prime power l^i
dividing m, taking the quotient at successive indices, forces a
distinct prime of order 2bl^i. With only one available slot m must
itself be prime. Also F must have exactly two prime divisors, z and
one other prime p. As F is 2 modulo 3 and Z is 1 modulo 3, p is
2 modulo 3. Thus m is neither z nor p. Consequently

    (2^(bm)+1)/F = q^g

for a single new prime q of order 2bm for 2. In particular q is 1
modulo 4. Lifting at 2 in q^g−1 gives

    b = ν₂(q−1)+ν₂(g).

Since m divides q−1, this gives m≤(q−1)g/2^b. Using binary logs,

    g log q < bm ≤ b(q−1)g/2^b.

It follows that q>2^b, since log x divided by x is decreasing for
x≥3. But C≤(F+1)/2<2^b. Thus q receives nothing from C or the fixed
heads, so q^g is an entire ordinary top.

Finally q^g/2^(a−b) tends to one. Write this top as 2^S x−V
from its fixed odd head x≥3 with 0<V<2^S. The quantity a−b−S
is bounded. On a subsequence where it is fixed, 2^(a−b−S)
belongs to [x−1,x], hence equals x−1. This gives V/2^S→1, forcing
arbitrarily many initial unit steps on a path starting at x.
At the order of 2 modulo any prime dividing x, a second vertex
would be divisible by that prime. This contradiction proves m=1.

Consequently any infinite six-path sequence eventually has binary
exponent twice an odd number or a power of two. In the latter branch
the Fermat number has two or three distinct prime factors. The proof
does not exclude either remaining branch.
