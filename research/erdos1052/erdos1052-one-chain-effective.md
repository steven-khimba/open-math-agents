# Effective finiteness when all but finitely many odd components lie on one path

Fix \(r\ge0\). There is an effectively computable
\(\Lambda_r<2\) bounding the odd abundance of every
unitary perfect number whose odd prime-power components,
apart from at most \(r\), lie on one simple ancestry path.
In particular there are only finitely many such numbers.
The exceptional prime-power bases and exponents can vary.

The proof uses a larger class of finite lists of odd
prime powers, with no base appearing twice. Mark an
increasing sequence of distinct simple primes in the
list, with consecutive members satisfying
\(p_{i+1}+1=m_i p_i\) for even \(m_i\ge2\).
All other list entries consume the budget of \(r\)
exceptions. Any full path in the supplier forest has
this property. Only lists of abundance less than 2
are needed for unitary perfect numbers.

## A finite search tree

Process each list in increasing order of its prime
power values. At a prefix of abundance \(A<2\), set
\(C=r+2\) and
\[
 H=\left\lceil \frac{2C}{1-A/2}\right\rceil+1.
\]
If the next entry is \(y>H\), the logarithmic abundance
from the remaining path primes is at most \(2/(y-1)\).
The first of those primes is at least \(y\), and the
bound follows by telescoping along
\(p_{i+1}-1\ge2(p_i-1)\). The remaining exceptional
entries contribute at most \(r/y\).
Thus the total abundance of any such continuation is
at most
\[
  \frac{A}{1-C/H}<2.
\]
Indeed \(C/(y-1)\le C/H<1-A/2\), and
\(\exp(t)\le(1-t)^{-1}\) for \(0\le t<1\).
The same bound covers lists ending at the prefix.

Otherwise enumerate the possible next odd prime powers
\(y\le H\), including their labels as path or exceptional
entries. Check the divisor condition at consecutive marked
primes and discard repeated bases, exhausted budgets and
prefixes with abundance at least 2. The resulting tree is
finitely branching. If it were infinite, König's lemma
would give an infinite branch. Its values \(y\) tend to
infinity. The condition \(y\le H\) forces the prefix
abundance \(A\) to tend to 2. At most \(r\) entries are
exceptional, so the branch contains an infinite marked
prime chain. Its abundance is 2 divided by the product of
the finitely many exceptional abundance factors, hence
rational. This contradicts
[irrationality for arbitrary even chain multipliers](erdos1052-one-terminal-chain.md#infinite-unary-prime-chains-have-irrational-abundance).

The maximal rational bound \(A/(1-C/H)\) over the
finitely many prefixes is a computable \(\Lambda_r<2\).
The algorithm is a termination argument and gives no
estimate for the size of the tree as \(r\) grows.
For \(a=v_2(n)\) the actual odd abundance is
\(2/(1+2^{-a})\). Thus \(2^a\le
\Lambda_r/(2-\Lambda_r)\). With the number of exceptions
fixed, the same finite tree argument gives finiteness of
the unitary perfect numbers once \(a\) is bounded:
there are at most \(a+1\) odd prime-power components,
and for each fixed target abundance and component count
one may bound the least remaining component before
recursing. Indeed, if \(k\) entries remain with target
\(T>1\), their least value \(x\) satisfies
\(T\le(1+1/x)^k\). If \(x>k\), the binomial series
gives \((1+1/x)^k\le(1-k/x)^{-1}\), hence
\(x\le kT/(T-1)\). This upper bound also covers \(x\le k\).

## Replayed bounds

The [exact Python verifier](erdos1052-one-chain-effective.py)
uses rational abundance arithmetic and trial division.

| Odd prime-power components off the path | Prefixes | Largest search horizon | Upper bound on \(a\) |
| ---: | ---: | ---: | ---: |
| 0 | 7 | 27 | 3 |
| 1 | 114 | 643 | 7 |
| 2 | 3,347 | 1,149,251,174 | 28 |

These are bounds from the relaxed list conditions. The
enumeration does not assume the full incoming valuation
balance, so it applies to every unitary perfect number
in the indicated class.

## Exact classification with at most two exceptions

For each retained \(a\), replay the list search at the
exact target \(T=2^{a+1}/(2^a+1)\), dividing the target
by the abundance factor of each chosen row. The range
starts at \(a=1\) by evenness of unitary perfect numbers.
For any
remaining target \(T>1\), every odd prime-power factor
contributes at least one unit of numerator valuation
at 2. Thus the number of remaining rows is at most
\(v_2(\operatorname{num} T)\). This yields the least-row
bound given above. The path-tail bound also gives
\(x\le1+(r'+2)T/(T-1)\) when \(r'\) exceptions remain,
since \(\log T\ge(T-1)/T\). If only one row can remain,
its value is forced to be \(1/(T-1)\).

A prime occurring in the reduced denominator must be
the base of a remaining component. If its denominator
exponent exceeds one, or the prime is at most the last
row already chosen, that component must be repeated
and consume an exception. Discard a state if a
denominator prime is already used, if there are more
required bases than available rows, or if there are
more forced repeats than available exceptions. When
the forced repeats exhaust the exception budget,
only those repeats can be labelled off the path.

The same verifier gives the complete lists:

| Maximum odd components off the path | Unitary perfect numbers |
| ---: | --- |
| 0 | 6, 60 |
| 1 | 6, 60, 90 |
| 2 | 6, 60, 90, 87,360 |

An accepted list has distinct bases and the exact
abundance target, so multiplying its prime powers
by \(2^a\) gives a unitary perfect number. Consecutive
marked simple primes really are linked in its forest:
the larger prime supplies the smaller, whose full
incoming valuation is one. Thus the marking certifies
the actual path condition as well as the abundance.
