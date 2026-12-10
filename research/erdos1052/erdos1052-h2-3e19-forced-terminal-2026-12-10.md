# The repeated part 3¹⁹ forces a simple terminal at 17

Let \(n\) be unitary perfect with unique repeated odd prime power \(3^{19}\), and put \(a=v_2(n)\). Then **17 occurs as a simple prime of \(n\)**. Its successor \(18=2\cdot3^2\) uses two of the remaining copies of 3 and supplies no simple odd prime. This holds for every binary phase.

The forced closure of \(3^{19}\) consumes five copies of 3. Every simple prime in that closure has its full supply, so any other odd simple prime has successor free of the fixed simple primes. The fixed rows have dyadic cost 23, giving \(a\ge22\) from the global sum of the costs. Their odd abundance is \(2^{23}/3^{14}\) by multiplying their successors and cancelling the fixed simple primes. Consequently the simple primes outside the fixed closure contribute exactly

$$
 \frac{2\cdot3^{14}}{2^{23}}\frac{2^a}{2^a+1}>1.140.
$$

Their simple-successor edges form a finite forest. An outside prime followed downwards reaches a leaf \(q=2^k3^b-1\), where \(k\ge1\) and \(b\ge0\). Each such \(b\) is part of the at most 14 available copies of 3. Every vertex lies on an upward path from at least one leaf. Multiplying the abundance bounds for these paths gives an upper bound for the forest even when some vertices occur on multiple paths.

An upward path starting at \(x\) has abundance at most \((x+1)/(x-1)\) because each parent \(y\) satisfies \(y\ge2x-1\), hence \(y-1\ge2(x-1)\). The resulting extremal product telescopes. If the first parent is at least \(p\), use the smaller bound \((1+1/x)(p+1)/(p-1)\), which also allows the path to end at \(x\).

The [exact replay](../../experiments/h2_3e19_forced_terminal.py) splits the leaf bound at 512.

- For \(q<512\) it lists every prime \(2^k3^b-1\) with \(b\le14\), omitting the fixed rows and 17. It tightens each path bound by finding the first possible prime parent. A parent has the form \(2jq-1\) and cannot supply a fixed simple prime or supply \(q\) twice.
- A charged leaf above the cutoff contributes at most \(513/511\) per unit of capacity. A finite knapsack combines this tail with the small charged leaves, at most once per small leaf, over capacities 0 through 14.
- Uncharged leaves are Mersenne primes. At or above the cutoff their indices satisfy \(k\ge10\); even allowing all these integer indices, the sum of the path factors minus one is at most \(2/511\). Their product is therefore at most \(511/509\), using \(\prod(1+x_i)\le 1/(1-\sum x_i)\) for these nonnegative \(x_i\).

The resulting ceiling without 17 is strictly below 1.134, contradicting the required abundance. All comparisons use exact rational arithmetic.

For \(v_2(a)=2\) the binary seed supplies 17, since \(\operatorname{ord}_{17}(2)=8\). In other phases a simple prime outside the fixed closure must supply it. The first possible such parent is 67. There are at most 12 copies of 3 available after including the row at 17. For odd \(a\), LTE gives \(v_3(2^a+1)=1+v_3(a)\), so \(v_3(a)\le11\). The [separate divisor screen](erdos1052-h2-3e19-divisor-progressions-2026-12-10.md) tightens this last bound to one by excluding \(9\mid a\). These necessary conditions leave the overall \(3^{19}\) case open.
