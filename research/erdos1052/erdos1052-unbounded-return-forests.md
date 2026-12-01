# Uncapped return gaps for forests with forks

Let \(T\) be the odd transfer from the binary group to repeated rows, and let
\(W=T/2^{\lfloor\log_2T\rfloor}\). The simple forest may branch. The terminal
cap counts rows with no simple child, including a one-row component. A support
listed below is the exact set of prime divisors of \(T\), with arbitrary positive
exponents on that support.

| Support | Maximum terminals | Forbidden mantissas | Transfer condition |
| --- | ---: | --- | --- |
| \(3\) | 4 | \([199/100,2)\) | \(T>129\) |
| \(5\) | 3 | \([399/200,1999/1000]\) | \(T>1025\) |
| \(3,5\); \(3,5,641\) | 6 | \([39/20,2)\) | \(T>33\) |
| \(3,5,7\); \(3,5,17\) | 7 | \([39/20,2)\) | \(T>33\) |
| \(3,7\) | 5 | \([39/20,2)\) | \(T>33\) |
| \(5,7\) | 5 | \([79/40,2)\) | \(T>65\) |
| \(3,17\) | 4 | \([79/40,2)\) | \(T>65\) |

The [exact replay](erdos1052-unbounded-return-forests.py) also verifies the
abundance gap \([2-2^{-52},2)\) at each of the 19 single-prime supports
in its table, with caps from three to six, and at support \(17,641\) with
four terminals. In those cases it forbids \(2-2^{-53}\le W<2\) when
\(T>2^{53}+1\).

## Arbitrarily many additional large receiving primes

For each support in the table with certified abundance gap \([19/10,2)\),
allow any number of additional prime divisors of \(T\) greater than 1,000.
Keep the terminal cap in that row. The enlarged family has no unitary
perfect number with \(49/25\le W<2\) and \(T>33\).

To prove this, remove each row whose successor supplies a prime \(q>1000\)
and remove every simple ancestor of such a row. It suffices to start at the
suppliers with no other such supplier below them. These are pairwise
incomparable in the forest, so there are at most \(k\) of them, using a distinct
terminal descendant for each. A supplier \(p\) has \(p+1\ge2q\), so its upward
path contributes at most \((p+1)/(p-1)\le1001/1000\). Shared rows above the
suppliers only reduce the abundance removed compared with the product of
these bounds.

The retained forest still has at most \(k\) terminals and its transfers are
restricted to the original support. Thus a full abundance in
\([48/25,2)\) would give a retained abundance in \([19/10,2)\), since
\((19/10)(1001/1000)^7<48/25\). This proves the enlarged abundance gap.
For \(W\ge49/25\), the conversion below then gives \(2^a<48\) and \(T\le33\).

## The horizon with forks

Sort the simple primes in increasing order. A row is the parent of its simple
children, which divide its successor and are smaller than the row. At a prefix
of abundance \(A<L\), let \(r\) count visible roots, \(t\) count terminals already
seen and \(k\) be the terminal cap. In the forest of unseen rows, each leaf
either has at least one visible child or is a new terminal of the full forest.
Each visible child used this way is a distinct visible root. There are therefore
at most \(r+k-t\) unseen leaves. At every branching vertex of the unseen forest,
keep one edge to a child. The retained edges partition the unseen rows into
one upward chain for each unseen leaf.

For a chain starting at \(w\), consecutive values obey \(v\ge 2w-1\).
The [chain product bound](erdos1052-direct-fermat-pure-forest.md#exact-abundance-and-leaf-bounds)
bounds its abundance by \((w+1)/(w-1)\). If every unseen row is above \(H\),
the total future abundance is at most
\((1-2(r+k-t)/H)^{-1}\), by multiplying the chain deficits. Taking
\(H>2(r+k-t)/(1-A/L)\) therefore bounds the first unseen row of any
continuation reaching \(L\).

For a next row \(p\le H\), choose a subset of visible children with product
\(C\). Its successor is \(2^u C M\), where \(u\ge1\) and \(M\) is supported on
the designated transfer primes. Enumerate every \(M\le(H+1)/(2C)\), including
1, and all allowed powers of two. A transfer prime is repeated and cannot
itself be a simple row. The total possible charge remains uncapped after every
step. The verifier retains only exact rational abundance values strictly below
the upper end of the gap. Its primality filters only reject composites.

## Converting the gaps

Write \(a=v_2(n)\). The [binary transfer identities](erdos1052-unbounded-five-unary-gaps.md#from-an-abundance-gap-to-nonexistence)
give simple abundance \(W/(1+2^{-a})\) and \(T\le2^a+1\). With a certified
abundance gap \([L,U)\) and \(L<W\le U\), these imply
\(2^a<L/(W-L)\). The composite rows in the table use \(L=19/10\) or
\(39/20\), giving \(2^a<38\) or \(2^a<78\), respectively. The bounds for
3 and 5 follow by the same calculation using \(L=99/50\) and \(997/500\).

Fixing all but one exponent on a support, the remaining exponent gives an
irrational rotation in \(\log_2 W\), since the logarithm base 2 of any odd
prime is irrational. Each listed window therefore excludes a positive-density
set of sufficiently large values of that exponent, provided the terminal cap holds.
