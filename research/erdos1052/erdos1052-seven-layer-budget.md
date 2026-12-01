# Cyclotomic return budgets for powers of seven

Consider binary transfer \(T=7^e>1\) and binary exponent \(a=2m\)
with \(m\) odd. Write \(r=\omega(m)\) and \(n=\tau(m)-2^r\).
Then \(r\ge1\), and
\[
 e\ge 5n+7\cdot2^r-8-5\min(2,2^r-1).
\]
For example, three distinct odd prime factors in \(m\) require
\(e\ge38\), four require \(e\ge94\), and five require \(e\ge206\).
Every nonsquarefree divisor of \(m\) raises the bound by five.
The result allows arbitrary forks and terminals. The
[exact replay](erdos1052-seven-layer-budget.py) checks the finite
arithmetic and the abundance bounds it uses.

## Prices of the individual layers

The seed layer indexed by 1 is the isolated simple component
\(5\to3\), with abundance \(8/5\) and zero return. All other simple
rows have no 3 and together have abundance less than \(5/4\), since
the entire simple binary forest has abundance less than two.
The [abundance gap omitting 3](erdos1052-seed-normalized-gaps.md)
sharpens the total for the noninitial layers to less than 1.182.

For each divisor \(d>1\) of \(m\), let \(7^{h_d}\) be its return.
The [cyclotomic layer identity](erdos1052-compressed-suppliers.md#the-budget-of-a-layer)
writes its abundance as \(2^j 7^{h_d}e^{-g_d}\) for some integer
\(j\), where
\[
 g_d=\sum_{c\mid d}\mu(d/c)\log(1+4^{-c}),\qquad
 \sum_{d>1} h_d=e.
\]
For squarefree \(d\), the \(c=1\) term contributes
\((-1)^{\omega(d)}\log(5/4)\). The rest has absolute value less
than \(\sum_{c\ge3,\ c\text{ odd}}4^{-c}=1/60\) and sign opposite
to the term at 1. Indeed, the first nonzero remaining term,
at the least prime divisor of \(d\), dominates the geometric tail.
For nonsquarefree \(d\), all nonzero terms have \(c\ge3\), so the
same geometric estimate bounds the whole logarithm.

Using \(e^{-1/60}\ge59/60\) and \(e^{1/60}\le60/59\), this gives
the exact overestimates below. The third column lists the only
possible small return exponents for abundance in \([1,1.182)\).

| Layer | Interval containing \(e^{-g_d}\) | Allowed returns |
| --- | ---: | --- |
| Squarefree, even number of primes | \([4/5,48/59]\) | \(h_d=3\) or \(h_d\ge8\) |
| Squarefree, odd number of primes | \([59/48,5/4]\) | \(h_d=1\) or \(h_d\ge6\) |
| Nonsquarefree | \([59/60,60/59]\) | \(h_d=4,5\) or \(h_d\ge10\) |

For the third row the numerical test also permits \(h_d=0\).
That case is already excluded for both signs by the prior
[positive-layer](erdos1052-pure-prime-square.md#positive-layers-must-spend-transfer-at-even-reduced-exponent)
and [negative-layer](erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2)
arguments for nonsquarefree \(d\) at dyadic part two.

## Combining the budgets

Call a squarefree layer cheap when it spends 3 units in the even
case or 1 in the odd case. Either choice gives layer abundance
at least \(343/320\). Three such layers would exceed the total
cap 1.182, so at most two can be cheap. A nonsquarefree layer
spending four units has abundance at least
\((2401/2048)(59/60)\). This permits neither another four-unit
nonsquarefree layer nor any cheap squarefree layer. These constraints
use the product of the individual abundances, because distinct
layers have disjoint simple forests.

There are \(2^{r-1}-1\) noninitial squarefree indices with even
parity and \(2^{r-1}\) with odd parity. Their baseline return is
\(8(2^{r-1}-1)+6\cdot2^{r-1}=7\cdot2^r-8\). A cheap layer saves
five units. The \(n\) nonsquarefree indices have baseline at least
\(5n\), with at most one unit saved, and that saving allows no cheap
squarefree layer. Taking the smaller lower bound gives the claim.

The mantissa gives a further restriction. Put \(C=343/320\). If
\(W\le(8/5)C^2\), at most one squarefree layer can be cheap. If
\(W\le(8/5)C\), there can be no cheap layer and no four-unit
nonsquarefree layer. In the bound above, replace
\(\min(2,2^r-1)\) by at most one or zero respectively.

Finally, a cheap negative squarefree layer at \(d\) with \(3\nmid d\)
must contain simple 13. In this case the geometric remainder starts
at 5 and has absolute log at most \(1/960\). Its abundance is at
least \((35/32)(959/960)>1.086\), above the verified cap for a forest
omitting 3 and 13. There can therefore be at most one cheap negative
layer with \(3\nmid d\), and none if \(3\mid m\), since in the latter
case simple 13 already belongs to the layer at \(d=3\).

## Odd binary exponents

If the binary exponent is itself odd, set \(m=a\) and retain the
same definitions of \(r,n\). Then
\[
 e\ge 4n+2(2^r-1)-1.
\]
The initial layer supplies isolated simple 3 and contributes no
return. The remaining simple forest has abundance less than \(3/2\),
so the same exact gap bounds it by 1.182. All noninitial layers
are [already known to spend return](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer).

For squarefree index, the leading term of \(g_d\) is now
\(\pm\log(3/2)\) and the opposite-signed tail is bounded in absolute
value by \(\sum_{c\ge3,\ c\text{ odd}}2^{-c}=1/6\). Thus the
positive and negative squarefree corrections \(e^{-g_d}\) belong
to \([2/3,4/5]\) and \([5/4,3/2]\), respectively. A one-unit
return therefore contributes at least \(7/6\) or \(35/32\),
respectively. Two such layers exceed the total abundance cap.
For nonsquarefree index the leading term has \(c\ge3\) and
dominates the opposite-signed remainder, giving correction in
\([8/9,9/8]\). The replay excludes returns of one, two or three
units in this last interval. Summing the layer budgets gives the
inequality.
