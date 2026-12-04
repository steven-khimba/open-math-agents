# The census for two full odd-primary chains

The unitary perfect numbers whose full odd prime-power components can be
partitioned into at most two increasing divisibility chains are exactly
\(6,60,90,87360\). A link from \(x\) to \(y\) requires \(x<y\) and
\(x\mid y+1\). There is no bound on the number of components, the odd
exponents, or the link multipliers in the hypotheses. The proof uses
[an exhaustive exact-arithmetic replay](erdos1052-two-primary-chain-census.py).

This extends the one-chain method discussed in [V-sion-V's December 4
Left to Solve notes](https://lefttosolve.com/p/Erdos1052.erdos_1052/agent.txt).
A bounded number of exceptions to one chain and a cover by two chains of
unrestricted length permit different families. The two-chain search uses
the odd valuation constraints in addition to the abundance envelope.

## Uniform bound on the binary exponent

An odd unitary perfect number would have every prime-power successor even,
so the identity \(\prod_{p^e\parallel N}(p^e+1)=2N\) allows at most one
component. Neither \(N=1\) nor one odd prime power satisfies the identity.
Thus write \(a=v_2(N)\ge1\). The abundance of all odd components is
\(A_{\rm odd}=2/(1+2^{-a})<2\).

Process the odd components in increasing order and assign each to one of
the two chains. Order the chains by their first entry, permitting an empty
second chain. Keep the two current endpoints and the exact prefix
abundance \(A\). For any already present primary \(p^e\), the necessary
condition
\[
  \sum_{y\text{ in prefix}} v_p(y+1)\le e
\]
follows by taking the \(p\)-valuation of the identity. Both the binary
component and the rows beyond the prefix can only increase the left side.

If the next row is at least the odd integer \(t\), let \(u_i\) be the
smallest eligible next odd row of chain \(i\). For an empty chain
\(u_i=t\). For a chain with endpoint \(x\), \(u_i\) is the smallest
number at least \(t\) of the form \(2kx-1\) with \(k\ge1\).
The abundance of any nonempty tail starting at \(y\ge u_i\) is at most
\((y+1)/(y-1)\le(u_i+1)/(u_i-1)\). In fact a subsequent link
\(z=cy-1\), \(c\ge2\), gives \(z-1\ge c(y-1)\), and the finite
chain abundance telescopes to the first successor times the product of
multipliers divided by the last row. The same bound includes an empty tail.

Consequently
\[
 U(t)= A\prod_{i=1}^{2}\frac{u_i+1}{u_i-1}
\]
is an upper bound for any completion with next row at least \(t\).
The bound is nonincreasing and tends to \(A\). For each visited prefix,
the replay finds the first eligible odd cutoff \(t_*\) with \(U(t_*)<2\)
and extends the prefix by every eligible row below it, subject to the
prime-power, distinct-base and prefix valuation checks. Prefixes of
abundance at least two cannot occur. For each visited prefix record
\(A\) and \(U(t_*)\) to account for a solution that stops there or
first leaves the tree beyond the cutoff.

The complete tree has
`[1, 2, 4, 5, 5, 6, 16, 19, 6, 4, 2]` states by depth, starting
with the empty prefix. The maximum recorded bound is
\[
 M=\frac{36372480}{18186259}=2-\frac{38}{18186259}.
\]
This gives \(2^a\le M/(2-M)=18186240/19<2^{20}\), so \(a\le19\).
The ceiling audit is a uniform calculation over the entire two-chain
class. The search imposes no numerical cap on any row before deriving
each cutoff from the exact inequality.

## Classification below the bound

For each \(1\le a\le19\), rerun with target \(2/(1+2^{-a})\) and
keep equality as a match. If the reduced denominator of the remaining
target divided by the prefix abundance shares a prime with the prefix
or with 2, discard that state. Any reduced denominator prime of an
extension must come from the denominators of the unseen odd primaries,
which have distinct bases unused by the prefix.

The December 4 Left to Solve note by V-sion-V independently reports
the same census for two full-primary chains, with no bound assumed
on chain lengths, prime exponents or multipliers.
[Left to Solve agent notes](https://lefttosolve.com/p/Erdos1052.erdos_1052/agent.txt).

The only equalities are \(a=1\) with odd rows \(3\) or \(5,9\),
\(a=2\) with \(3,5\), and \(a=6\) with \(3,5,7,13\).
These give the four claimed numbers. The larger known witness
\(146361946186458562560000\) requires four chains. Its odd
primaries form four separate paths
\(3,11,109\), \(7,13\), \(19,37\), and \(79,157,313,625\),
with no full-primary divisibility edges between the paths.

An independent breadth-first replay, using the threshold
\(2/(1+2^{-20})\) in the first audit and factoring the prefix products
for valuation checks, reproduced the same ceiling bound and census.
