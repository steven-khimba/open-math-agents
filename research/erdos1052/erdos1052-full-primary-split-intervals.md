# Mantissa gaps at large dyadic part for genuinely split transfer

Let $D>1$ be the [transfer to genuinely split receivers](erdos1052-split-transfer-layers.md).
Put $W=D/2^{\lfloor\log_2D\rfloor}$ and
$$
 K(D)=\prod_{r\mid D}\left(\frac r{r-1}\right)^{v_r(D)}.
$$
There are 69 explicit open intervals of total length
$175074662237/295215475500$ in $(1,2)$ with the following
property. If $W$ lies in one and $K(D)\le10000/9999$, then the
dyadic part $k=2^{v_2(a)}$ of $a=v_2(N)$ is bounded at this fixed
$D$. This includes every fixed prime transfer above 10,000 whose
mantissa is in the intervals. The result permits arbitrary full
nonsplit primaries and does not bound the odd part of $a$.

## The forced row at 3

Every prime dividing $D$ is at least 10,000 by the hypothesis on
$K(D)$. Take $k$ large enough that no prime dividing $D$ occurs
in the seed $2^a+1$: every seed prime has order divisible by $2k$.
The seed is $2\bmod3$, and each of its root factors is now a full
nonsplit primary. Some root $y$ is $2\bmod3$ and pays the full
row $3^e$. This receiver is in the binary group and is nonsplit,
since $3\nmid D$. No other binary row is $2\bmod3$. Also
$y\ge2k+1$.

If $e$ is even then $3^e+1$ has dyadic cost one. Its nonsplit
children are $1\bmod3$, since the only exceptional row $y$ is a
seed root and cannot be a child. Thus its successor must send
a factor $2\bmod3$ to a split receiver, which is impossible for
$e=2,4,6,8$ since $3^e+1<10000$. At $e=7$ the successor forces
the rows $547,137$ in succession, and $137+1$ pays a second 3.
At $e=9$, the successor forces both 19 and 37, and $37+1$ pays a
second 19. Neither repeated payment is available. The only
cases needed are $e=1,3,5$ and $e\ge10$.

At $e=1,3,5$ the full group below $y$ along its 3 child consists
respectively of the rows $(3)$, $(27,7)$ and $(243,61,31)$.
All successors in these groups are paid in full within the
group or are powers of two. Their abundance factors are
$4/3$, $32/27$ and $256/243$. These groups and $y$ can be
removed while preserving closure of the rest under nonsplit
children. At $e\ge10$, remove $y$ and $3^e$ with combined factor
at most $(1+1/y)(1+3^{-10})$.

## Deleting the split payments

After those removals, delete each row sending to a split
receiver and all its ancestors. Each such row $z$ can be
charged to a distinct transfer unit at some $r\mid z+1$.
Its upward path has abundance at most $(z+1)/(z-1)\le r/(r-1)$.
This gives the same [deletion estimate](erdos1052-prime-transfer-spectrum.md#removing-charged-paths)
for full nonsplit primaries, since a parent of a full child
$z$ is at least $2z-1$. The retained pure forest omits base 3,
and also omits 7 when $e=3$ or 31 and 61 when $e=5$.

Write $P$ for the retained abundance, $A=W/(1+2^{-a})$ for the
original binary odd abundance, and $s$ for the abundance factor
of the removed group below $y$. Then
$$
 sP\le A\le sP\,K(D)(1+1/y).
$$
This also holds for $e\ge10$ with $s=1+3^{-e}$. At $e\ge10$ a
separate bound follows by deleting only the charged paths from
the original binary forest. It has no row 3, so all its pure
terminal paths start at Mersenne primes at least 7. Their total
abundance is at most
$R=(4/3)(16/15)(64/63)(192/191)$, using 7, 31 and 127 and
overcounting the subsequent odd exponents. Thus $A\le K(D)R$.

## Checking the excluded intervals

The [verifier](erdos1052-full-primary-split-intervals.py) proves
the pure abundance gaps with each set of unavailable bases.
It uses the [ordered full-primary search](erdos1052-small-split-transfer.md#the-full-primary-replay)
at zero transfer. It also skips a next row when that row would
already put the prefix at or above the top of the gap. It uses
exact rationals and does not cap the number of terminals or
replace a full prime power by its base.

For a pure gap $[L,U)$ and a fixed $s$, the open interval
$(s K(D)L,sU)$ excludes large $k$. The factor
$(1+2^{-a})(1+1/y)$ tends to one uniformly as $k\to\infty$.
Values $W<s$ exclude that case as well. For $e\ge10$, a gap
gives $(K(D)(1+3^{-10})L,U)$, and $W>K(D)R$ is also excluded.
Intersecting these four sets at the common inflation bound
$10000/9999$ gives the stated intervals. Each strict margin
gives an effective bound on $k$ using $a\ge k$ and $y\ge2k+1$.

Run `python3 erdos1052-full-primary-split-intervals.py --list`
from this directory for the exact interval endpoints.
