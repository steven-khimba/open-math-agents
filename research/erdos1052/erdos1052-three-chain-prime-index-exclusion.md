# The large three-chain branch requires a prime Fermat seed

Let $N$ be unitary perfect with a cover of its odd full primaries
by at most three increasing divisibility chains, and let $a=v_2(N)$.
Put $L=22{,}732{,}654{,}077{,}552$. If $a>L^2$, then $a$ is a power
of two and $2^a+1$ is a Fermat prime.

This excludes the full large prime-index alternative left by the
[two-form reduction](erdos1052-primary-chain-terminal-supply.md#two-large-binary-suppliers-are-impossible-for-three-chains).
It applies to all exponents of the moving primary in $N$. The
exceptional large Fermat branch survives.

## Dyadic part 2

More generally, no three-chain solution with $a\equiv2\bmod4$
has $a\ge L+128$. Write $a=2m$ with $m$ odd. The Sophie Germain
factorization is
$$
2^{2m}+1=(2^m-2^{(m+1)/2}+1)(2^m+2^{(m+1)/2}+1).
$$
The two factors are odd and their difference is a power of 2,
so they are coprime. For $m\ge3$ each is at least $2^{m-1}$.

At most three distinct primes divide the seed, 5 is one of
them, and at most one terminal base exceeds $L$ when $a\ge69$.
These are the [terminal supply](erdos1052-primary-chain-terminal-supply.md)
and [two-reserved-slot](erdos1052-three-chain-three-supply.md#consequences-for-large-seed-primes)
bounds. If there is a large seed prime, take the signed factor
avoiding it. That factor has at most one prime other than 5.
If all seed primes are at most $L$, one signed factor has only
one distinct prime by coprimality and the three-prime budget.
In either case there is a signed factor $D$ supported on 5
and at most one other prime $s\le L$.

The full seed valuation of 5 is $1+v_5(m)$. If $s$ occurs,
let $d=\operatorname{ord}_s(2)/2$. The full seed valuation
at $s$ is $v_s(2^d+1)+v_s(a/d)$ by odd lifting, with
$d\le(s-1)/2$. The first factor in this valuation contributes
at most $2^d+1\le 2^{(L+1)/2}$. The extra powers of 5 and $s$
together divide $m$. Therefore
$$
2^{m-1}\le D\le5m\,2^{(L+1)/2},
\qquad 2^{(a-L-3)/2}\le5a/2.
$$
This already fails at $a=L+128$ and the ratio of the two sides
then increases with $a$.

For the prime-index alternative alone there is a shorter
argument: its seed is $5p^j$, with $m$ prime and $m>5$.
The two signed factors would both exceed 5 and one would
have to be supported entirely on 5, to exponent at most one.
The displayed bound also handles nonprime $m$.

## Dyadic parts 4, 8 and 16

At $a>L^2$ the [four-phase reduction](erdos1052-three-chain-two-shared-bases.md#only-four-phases-in-the-large-prime-index-branch)
has already restricted the prime-index case to $a=bm$, with
$b\in\{2,4,8,16\}$, $m$ prime, and seed
$$
2^a+1=(2^b+1)p^j,\qquad p>L.
$$
The phase 2 is excluded above. In the three remaining phases,
$r=2^b+1$ is prime. By Zsigmondy's theorem the final layer has
a prime of order $2a$, so it is the unique large seed prime
$p$ and $p>2a>2L^2$. No assumption that $j=1$ is needed for
the audits below.
[Zsigmondy's theorem](https://doi.org/10.1007/bf01692444).

There are two bounded shared bases by the
[two-shared-base theorem](erdos1052-three-chain-two-shared-bases.md).
Because $r,p$ are terminal and only three terminal slots exist,
the bounded pair contains $r$ and one other prime $s$. Both
occur to exponent at least two. The binary row gives at least
one copy of $r$ and no copy of $s$. At $a>L^2$ the
[profile at 3](erdos1052-three-chain-three-supply.md) fixes the
sole donor to 3 as 5 or 11.

### Recording the first payment to the remaining terminal

Start the usual increasing-prefix audit with one seed copy at
$r$, two reserved terminal slots and the profile at 3. Exclude
the simple row $r$. The real solution must eventually supply
$s$ from an odd row, because the binary seed has bases $r,p$.
Before the first such payment, all nonlink odd factors in
inspected rows are supported on $r$: the large $p$ exceeds
the successor cutoffs. The audit takes every possible next
row in each eligible chain below its abundance cutoff.
For each valid prefix there are three possibilities.

1. Its adjusted supply still uses only $r$. Keep the prefix
   in the first audit.
2. It first introduces a unique new terminal base $s$. Store
   the entire updated prefix under $s$ for a separate replay.
   Discard it if a simple row of base $s$ already appears,
   or if the new prefix and its remaining chain tails have
   abundance strictly below the target at $a=100$.
3. It first introduces more than one new base. Such a prefix
   exceeds the available terminal slots because $p$ is already
   reserved.

An actual supplier to $s$ cannot be the chosen link to a
smaller row of base $s$, since that would make $s$ nonterminal.
Thus the first payment appears in outcome 2. Recording the
whole prefix retains its selected links and existing
valuation payments. In the continuation use terminal support
$\{r,s,p\}$, one seed copy at $r$, zero at $s$, and reserve
a slot for $p$. Prime-power and exact overpayment checks
remain in force. No extra contribution to $s$ is inserted:
its first payment is already in the carried prefix.

The exact [replay](erdos1052-primary-chain-terminal-probe.py)
reports these finite support sets.

| $b$ | Donor to 3 | Bases $s$ to replay | Largest $s$ |
|---:|---:|---:|---:|
| 4 | 5 | 3,703 | 138,407 |
| 4 | 11 | 12,809 | 975,619 |
| 8 | 5 | 218 | 3,607 |
| 8 | 11 | 2,947 | 194,269 |
| 16 | 5 | 501 | 3,607 |
| 16 | 11 | 2,947 | 194,269 |

For $(b,\text{donor})=(16,5)$ the parallel research pass
found a simpler replay. Its [single-shared witness](erdos1052-three-chain-shared-supply.md)
is at most 3,607, so it can be neither 65,537 nor $p$.
Replay all 501 primes $7\le s\le3607$ directly from the
empty prefix, with zero initial credit to $s$.

In every first audit and every continuation the frontier empties,
all the successor cutoffs are below $2L^2$, and the recorded
upper abundance is below $2^{101}/(2^{100}+1)$. The known
inequality $p>2a>2L^2$ validates the reservation at every examined
prefix. An actual $a>L^2$ gives a larger odd abundance, so
neither stopping at a prefix nor leaving through a cutoff
can be a solution. This closes all six profiles.
Run `python3 erdos1052-primary-chain-terminal-probe.py --large-prime-index-exclusion` from this directory.
The audit uses exact rational arithmetic. Its primality test uses
the proven first twelve-base pseudoprime threshold of
[Sorenson and Webster](https://doi.org/10.1090/mcom/3134),
with exact trial division for inputs above the deterministic range.

The other alternative of the two-form reduction has $a$
a power of two and $2^a+1$ prime. In that case the
[shared-base and exponent restrictions](erdos1052-three-chain-two-shared-bases.md)
give three repeated odd terminal bases for sufficiently large
$a$, with the growing one equal to that Fermat prime.
In particular an unbounded family in the three-chain class
would imply infinitely many Fermat primes.

## The Fermat branch with moving exponent below $a$

There is a further consequence of the same replay. In a sufficiently
large Fermat-seed solution, write $p=2^a+1$ and $e=v_p(N)$.
If $e<a$, then $e=2$ and the donor to 3 is 11.

To see this, the [prime predecessor theorem](erdos1052-three-chain-unrestricted-terminal-descent.md#the-first-odd-transfer-and-its-following-row)
gives $p^e+1=Mq$ with $q$ prime and $M$ supported on 2 and
the two bounded terminal primes. For every fixed odd prime
$\ell$ in that support, the rational case of
[Yu's valuation bound](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/89/4/110761/p-adic-logarithmic-forms-and-group-varieties-ii)
applied to $p^e/(-1)-1$ gives
$v_\ell(p^e+1)=O(\log p\log(2e))$. In the large Fermat
branch $e$ is even, so $v_2(p^e+1)=1$. Consequently
$$
 \log q \ge e\log p-O(\log p\log(2e)).
$$
The constants are uniform over the finitely many bounded
terminal bases. For $e$ above a fixed bound the right side is
at least $\tfrac12e\log p$, giving $q>2^e+1$ for sufficiently
large $p$. For bounded $e$ the prime predecessor tends to
infinity with $a$ and yields the same conclusion.

Both $a$ and $e$ are powers of two. When $e<a$, $2e\mid a$,
so $p=2^a+1\equiv2\pmod{2^e+1}$ and $2^e+1\mid p^e+1$.
Because $q>2^e+1$, every prime factor of $2^e+1$ must
occupy one of the two bounded terminal slots.

If $2^e+1$ is prime then $2^e+1\le L$, which restricts $e$
to $\{2,4,8,16\}$ after checking $e=32$. If it is composite,
it has at least two distinct prime factors by the
[prime-power observation](erdos1052-three-chain-two-shared-bases.md#only-four-phases-in-the-large-prime-index-branch).
Both must be the bounded shared bases, one of which is at
most 194,269 by the [small shared-base witness](erdos1052-three-chain-shared-supply.md).
The [finite Fermat-divisor table](erdos1052-three-chain-two-shared-bases.md#only-four-phases-in-the-large-prime-index-branch)
then leaves $e=32$ or $4096$. The latter has three distinct
prime divisors of $2^e+1$. The former has factors 641 and
6,700,417, each paid at least once by the huge row $p^e$.
The [two-seed audit for those two factors](erdos1052-three-chain-two-shared-bases.md#excluding-all-exponents-of-dyadic-part-32)
only uses their guaranteed payments outside the inspected
prefix. With both paid by $p^e$ and the slot for $p$ reserved,
the same audit excludes this case.

For $e=4,8,16$, the prime $r=2^e+1$ itself is one
of the bounded shared bases and is paid by the huge $p^e$
row. The first-payment replays above use only the one
guaranteed copy of $r$ from outside the inspected prefix,
the absence of simple $r,s$, and the reserve for $p$.
They therefore apply directly and exclude all three $e$.
For $e=2$, the bounded terminal 5 is shared, so the donor
to 3 must be 11.

Thus the only sub-$a$ moving exponent left in the large
Fermat branch is the square case $e=2$ with donor 11.
