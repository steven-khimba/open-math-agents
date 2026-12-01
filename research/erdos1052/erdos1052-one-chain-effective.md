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
