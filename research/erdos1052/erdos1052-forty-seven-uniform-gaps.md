# Uniform mantissa gaps at transfer primes 47 and 97

Let \(W=T/2^{\lfloor\log_2T\rfloor}\) be the dyadic mantissa of the
binary transfer. The following windows are impossible. The listed
transfer primes have arbitrary positive exponents, and the simple
forest may have arbitrarily many branches and terminals.

| Prime support of \(T\) | Forbidden mantissas |
| --- | ---: |
| 47 | \([547259/297000,8192/4445]\) |
| 47 | \([330977/177600,2048/1085]\) |
| 97, or 47 and 97 | \([416179/222000,2048/1085]\) |

The two windows for 47 occupy about \([1.84262,1.84297]\) and
\([1.86361,1.88756]\). The [exact replay](erdos1052-forty-seven-uniform-gaps.py)
checks the abundance and threshold estimates. The larger window at
47 also tolerates additional large transfer primes as described below.
By irrational rotation of \(e\log_2 47\) modulo one, the two windows
for \(47^e\) cover about 1.87% of the exponent indices in natural density.

## The simple-7 path

All windows are contained in \([9/5,128/65)\). For the stated
supports the [known seed restrictions](erdos1052-seed-normalized-gaps.md#the-simple-3-component)
exclude dyadic parts 4, 8, 16 and 32. In the odd and high even
phases, normalize by dividing out the forced simple-3 component.
The no-3 abundance cap 1.331 for the remaining forest then gives
\(W<9/5\), using the extra factor \(130/129\) in the high even
phase. This leaves \(a=2m\) with \(m\) odd. The window requires
\(T>1025\) for these supports and thus \(a\ge14\) in this phase.

The initial component is \(5\to3\). Remove it and write \(B\)
for the remaining abundance, so \(W=(8/5)(1+2^{-a})B\).
Then \(B<16/13\). Consequently the remaining forest cannot contain
simple 13. It would also contain simple 7, and those two factors
already have product \(16/13\).

If 7 is absent, the exact search bounds \(B<1.07\). If 7 is
present, it cannot be a seed root since 2 has odd order there.
Its parent is at least 223: at no return, the smaller unary
options at odd costs are 13 and 55, which are excluded or composite.
A fork needs another simple child at least 31, since 19 would
resupply 5 and all remaining simple primes are 1 modulo 3.
A charged parent is at least \(2\cdot7\cdot47-1\).
The abundance of 7 and its parent's upward path is therefore
at most \((8/7)(224/222)=128/111\).

If 31 is absent, remove 7 and its simple ancestors. The retained
forest omits 3, 7 and 31, and the verifier bounds its abundance
by 1.010 at support 47 and 1.016 at the other two supports.
If 31 is present alongside 7, their own factors give
\(B\ge(8/7)(32/31)=256/217\). The gap between these alternatives,
and the formula for \(W\), gives the two larger windows.

## The narrow window at 47

If both 7 and 127 occur, their own abundance is at least
\(1024/889\). If both 7 and 31 occur it is even larger. Assume
7 occurs but neither 31 nor 127 does. Deleting its path leaves
abundance below 1.002. If its parent is other than 223, it is
at least 433. This follows by the same unary and fork bounds:
the next possible pure unary cost gives at least 895.

If its parent is 223, then 223 cannot be a seed root, since 2
has odd order there as well. Its own parent is at least 1,783.
The lowest-cost pure unary candidate 445 is composite, a fork
requires another child at least 31, and a charged parent would
exceed 1,783. So in either case the whole abundance is below
\[
 (8/7)(224/223)(1784/1782)(501/500)=42752/37125.
\]
This gives a gap ending at \(1024/889\) in \(B\), or the narrow
window in the table after restoring the initial component.

## Extra large receivers

Keep 47 in the transfer support and allow any additional primes
in a set \(R\) above 4,096. Require each to be 1 modulo 3 or have
odd order for base 2, and require
\(\prod_{q\in R}q/(q-1)\le1001/1000\). Then the window
\[
 \left[\frac{330977}{177600}\frac{275}{274},\,\frac{2048}{1085}\right]
\]
is impossible. Its lower endpoint is approximately 1.8704.

The restrictions on \(R\) preserve the seed-phase arguments.
When estimating each remaining abundance cap, also delete all
suppliers of \(R\) and their simple ancestors. The
[large-receiver deletion estimate](erdos1052-uncapped-terminal-tail.md#extra-large-receiving-primes-with-small-reciprocal-mass)
applies with retained return support \(\{47\}\). The replay bounds the
total deficit by \(1/275\): it counts five small terminals on
support 47, bounds the higher terminal tail, and adds at most
\(2(47/46)(1001/1000-1)=47/23000\) for the other terminals.
Thus each needed abundance cap rises by a factor at most
\(275/274\). The odd and high even phases still give \(W<9/5\),
and the larger-window argument still applies after inflating its
lower endpoint by this factor.
