# Two bounded shared bases and four prime-index phases

In a full odd-primary cover by at most three increasing divisibility
chains, call an odd prime base shared if it divides the successors
of two distinct primary rows, including the binary row. Every shared
base belongs to a terminal, the largest row of a chain. A nonterminal
would already be supplied in full by its immediate larger chain row.

For $a=v_2(N)\ge69$, at least two distinct shared bases are at most
$11{,}366{,}327{,}038{,}776$. If 5 supplies 3, the stronger bound
$722{,}410{,}148{,}602$ holds already at $a\ge55$.
The [full-primary classification at 3](erdos1052-three-chain-three-supply.md)
gives the two profiles used here, with sole supplier 5 or 11.
All computations below use [exact finite prefix replays](erdos1052-primary-chain-terminal-probe.py).

## Forcing a second bounded shared base

Explore each profile with a budget of one shared base witnessed in
the prefix. An odd factor $r$ of a new successor $y+1$ can escape
being shared only if $r^{v_r(y+1)}$ is an earlier row and no previous
contribution has paid it. A failure witnesses a shared base, because
the full primary paid by one row would be less than $y$. Keep the
union of witnessed shared bases as the prefix grows.

Once the allowance of one witness is used, every further odd factor
of $y+1$ either belongs to the witnessed base or is supplied in full
to a still-unpaid earlier primary. Thus all possible extensions have
$$
y+1=2^k\,r^j\prod_{x\in U}x,
$$
where $U$ is a subset of the unpaid earlier rows with bases other than
$r$. Enumerating those subsets and the powers of 2 and $r$ gives the
complete set of extensions within the abundance cutoff, before
the usual chain and supply tests. Unpaid earlier rows can only be
current endpoints, because any internal row has a selected donor.

| Supplier to 3 | First empty depth | Largest inspected successor $C$ | Bound if at most one shared base is at most $C/2$ |
|---:|---:|---:|---:|
| 5 | 22 | 1,444,820,297,204 | $a\le54$ |
| 11 | 24 | 22,732,654,077,552 | $a\le68$ |

An odd factor of an inspected successor is at most $C/2$.
Therefore an actual solution with at most one shared base in
that range cannot be lost to the shared-base budget, even if it
has other shared bases above the range. If it stops at an examined
prefix or first leaves by choosing a row beyond its cutoff, its
odd abundance is at most the calculated cap $M$. The two caps are
$$
\frac{1463059111203549880266863704801280}
     {731529555601774967090267077296499},
\qquad
\frac{263723465977797583831040000000000000}
     {131861732988898791915823891843593309},
$$
respectively. They give $2^a\le M/(2-M)<2^{55}$ or $2^{69}$.
Run `python3 erdos1052-primary-chain-terminal-probe.py --two-shared-bases` to reproduce the bounds.

In the sufficiently large prime-Fermat-seed branch, the moving
prime $p$ exceeds both bounds and has even exponent in $N$.
Since the seed supplies only one copy, $p$ is also shared. Thus
all three terminal bases are shared and all three are repeated.
In particular, this branch is impossible with fewer than three
repeated odd bases.

## Excluding all exponents of dyadic part 32

Write $a=32m$ with $m$ odd. Then $2^a+1$ contains the two distinct
primes of $F=2^{32}+1=641\cdot6700417$. For $m>1$, Zsigmondy's
theorem supplies a third prime $q$ of order $2a$. It differs from
both initial primes, whose order is 64. By the three-terminal
budget these are all the prime factors of the seed.
[Zsigmondy's primitive divisor theorem](https://doi.org/10.1007/bf01692444).

First reserve one terminal slot for $q$ and start each profile with
one guaranteed copy of each prime of $F$. Both finite abundance
audits close at depth 13. The larger inspected successor cutoff
is $D=16{,}715{,}494$ and each cap $M$ gives $M/(2-M)<2^{35}$.
If $q>D$, it never occurs among inspected rows or their contributions,
so the reservation applies and contradicts $a\ge96$.

If $q\le D$, then $q\equiv1\bmod64$. A prime sieve and modular
exponentiation check that $2^{q-1}\not\equiv1\bmod q^3$ for all such
primes apart from the two fixed primes of $F$. Hence
$v_q(2^a+1)\le2+v_q(m)$ by lifting. The two fixed primes contribute
their original factors in $F$ and at most their factors in $m$,
also by lifting. Since these three primes are distinct,
$$
2^a+1\le F D^2 m\le F D^2 a<2^a+1.
$$
The strict inequality holds at $a=96$ and thereafter because
$(2^a+1)/a$ increases there. Finally the exact target at $a=32$
with the actual seed $641\cdot6700417$ has no match in either profile.
Run `python3 erdos1052-primary-chain-terminal-probe.py --prime-index-phases` to reproduce the exclusion.

## Only four phases in the large prime-index branch

Use the earlier [two-form reduction](erdos1052-primary-chain-terminal-supply.md#two-large-binary-suppliers-are-impossible-for-three-chains).
For $a>L^2$, with $L=22{,}732{,}654{,}077{,}552$, the
prime-index form is $a=bm$, where $b$ is a power of two, $m$ is
prime, and
$$
2^a+1=(2^b+1)p^j,\qquad p>L,
$$
with all prime factors of $2^b+1$ at most $L$.

If $2^b+1$ is prime, its base must coincide with one of the two
bounded shared bases. Otherwise it, $p$, and those two shared
bases would require four terminals. In particular
$2^b+1\le11{,}366{,}327{,}038{,}776<2^{44}$, so $b$ is a
power of two at most 32. Since $a$ is even and the phase 32 is
excluded, $b\in\{2,4,8,16\}$.

If $2^b+1$ is composite, it has at least two distinct factors.
Indeed it cannot be a proper prime power, by factoring $q^e-1$
when $q^e=2^b+1$: an odd prime divisor of $e$ produces an odd
geometric cofactor, while even $e$ gives two powers of two
differing by two and forces $b=3$. The two factors of $2^b+1$
and $p$ occupy all three terminals. Thus both initial factors
are the bounded shared bases, and one of them must be at most
194,269 by the [one-shared-base audit](erdos1052-three-chain-shared-supply.md).

An exact sieve through 194,269, testing whether the order of 2
is twice a power of two, yields only
$$
(b,r)=(1,3),(2,5),(4,17),(8,257),(16,65537),
       (32,641),(4096,114689)
$$
with $r$ a prime divisor of $2^b+1$. The first five initial
factors are prime. The phase 32 is excluded above, and
$2^{4096}+1$ has at least three distinct prime factors
$114689,26017793,63766529$, verified by the same replay.
With the large factor $p$ these would require four terminals.
[Brent's Fermat factor table](https://maths-people.anu.edu.au/~brent/pd/CWI98t4.pdf).

The composite case is therefore impossible. The four remaining
initial factors are $5,17,257,65537$ and each supplies a shared
terminal base. When the donor to 3 is 5, the phase $b=2$ is already
[excluded for large $a$](erdos1052-three-chain-shared-supply.md#twice-an-odd-binary-exponent-with-supplier-5).

## Bounding the other shared base by phase

The first shared base in the prime-index case is $2^b+1$. Credit
its known binary contribution and start the replay with that base
already occupying the single shared allowance. Reserve one terminal
slot for the large prime $p>L$, so it cannot appear in the prefix.
The previous proof applies unchanged to the second bounded base.

| $b$ | Supplier to 3 | First empty depth | Other shared base at most |
|---:|---:|---:|---:|
| 2 | 11 | 24 | 11,366,327,038,776 |
| 4 | 5 | 13 | 287,054,143 |
| 4 | 11 | 16 | 41,954,136 |
| 8 | 5 | 13 | 660,382 |
| 8 | 11 | 15 | 8,357,747 |
| 16 | 5 | 13 | 660,382 |
| 16 | 11 | 15 | 8,357,747 |

Each abundance cap gives $a\le68$ or less if no additional shared
prime occurs below the reported bound. The thresholds are therefore
sufficient for the large prime-index case $a>L^2$. For $b=16$ and
supplier 5, the one-shared-base audit strengthens the bound to
3,607, since its witness cannot be 65,537 or $p$.
Run `python3 erdos1052-primary-chain-terminal-probe.py --shared-base-by-phase` to reproduce the table.
