# Exact exclusions for two proposed source kernels

Let \(n=2^a\prod_p p^{e_p}\) be unitary perfect, with \(a>0\). Write
\(A(w)=1+1/w\) for the abundance factor of a row \(w=p^{e_p}\). The
odd rows have total dyadic cost \(\sum_p v_2(p^{e_p}+1)=a+1\), and
\[
A(2^a)\prod_p A(p^{e_p})=2.
\]
At each odd base \(q\), the valuation of the seed \(2^a+1\) and the
incoming valuations from odd rows sum to \(e_q\). A saturated column
has its full valuation accounted for, so every other row must avoid
sending to it.

The [replay](erdos1052-source-kernel-checks.py) proves the numerical
inequalities below with rational arithmetic. Both searches upper-bound
all remaining abundance, including rows beyond their finite tables.
The exponent ranges of those rows are unrestricted.

## No \(a=18\) solution with both exact rows \(5^2,13^2\)

The seed is \(5\cdot13\cdot37\cdot109\).
Since \(5^2+1=2\cdot13\) and \(13^2+1=2\cdot5\cdot17\), the columns
5 and 13 are saturated. The outside rows at 17, 37 and 109 are
compulsory. Removing the seed and two exact rows leaves required
abundance \(2^{17}/(17\cdot37\cdot109)=131072/68561\). The three
compulsory rows cost at least one each, leaving at most 14 for
the other rows. At 109, exponents 1 and 3 supply 5 and exponent 2
supplies 13, so its abundance is at most \(A(109^4)\). At 37 use
\(A(37)\).

If 17 is repeated, exponents 2 and 3 send to 5 and 13 respectively,
so use \(A(17^4)\). There are three cases for 3.

- If absent, the full remaining budget of 14 is available.
- If simple, it costs two, and the optional rows with exponent one
  may send at most one copy of 3 in total.
- If repeated, exponent two sends to 5, so use \(A(3^3)\) at cost one.

Each bound is below the target, so 17 must be simple. Its successor
supplies \(3^2\), and exponent two at 3 is again forbidden. Give 3
abundance \(A(3^3)\) at cost one and give the rest budget 13. The upper
bound is again below the target.

The replay uses at most one row at each remaining prime \(p<5000\).
For a simple row it checks the vetoes at 5 and 13 and uses its exact cost.
A repeated row may take the relaxed option \(A(p^2)\) at cost one and
its possible deliveries are ignored. Each row at a larger base is
bounded by \(A(5000)\) at cost one, allowing as many fictitious copies
as the remaining budget permits. The result uses only the exact
exponents at 5 and 13 and \(a=18\), so it applies even without a
source-component hypothesis.

## The exact source component \(3^4,41\) requires \(a\ge495\)

Use the graph on the odd bases with an edge \(p\to q\) whenever
\(q\mid p^{e_p}+1\). Suppose the rows \(3^4,41\) form a strongly
connected component with no incoming edge from another odd row.
The power of 41 here is exactly one. Internally \(82=2\cdot41\)
and \(42=2\cdot3\cdot7\) supply one copy of each kernel base.
Thus the seed supplies \(3^3\) and no 41. By LTE,
\(a=9m\) with \(m\) odd and \(3\nmid m\). Every outside row
\(w\) satisfies \(w\equiv1\pmod3\) and \(w\not\equiv-1\pmod{41}\)
by saturation. The outside rows at 7 and 19 are required.
The 7 comes from 41, and its seed valuation is zero because 2 has
odd order modulo 7. The seed contains \(19^{1+v_{19}(m)}\) by LTE.

The outside rows have total cost \(a-1\) and product of abundance
factors
\[
\prod_{\rm outside} A(w)=\frac{2^{a-1}}{7S_a},
\qquad S_a=\frac{2^a+1}{27}.
\]
The alternating geometric sum for \(2^{9m}+1\) gives \(S_a\equiv m\pmod3\).
Since each outside factor is \(-1\) modulo 3, the number of outside
rows is even for \(m\equiv1\pmod3\) and odd for \(m\equiv2\pmod3\).

The cases used in the replay exhaust the possible exponents.

1. \(e_7\ge2\).
2. \(e_7=1\) and \(e_{19}\ge2\). The 7 column is saturated.
3. \(e_7=e_{19}=1\) and \(e_5\equiv0\pmod4\). Both columns are saturated.
4. \(e_7=e_{19}=1\), \(e_5\equiv2\pmod4\), \(e_{13}\equiv0\pmod4\).
5. \(e_7=e_{19}=1\), \(e_5\equiv e_{13}\equiv2\pmod4\), and \(e_{17}\) is even.

Indeed, simple 19 supplies 5, which must be even at its exponent to
avoid 3. Exponents \(2\pmod4\) guarantee the successor factors of the
square, as in the [phase propagation rule](erdos1052-phase-safe-propagation.md).
Then 5 supplies 13. Odd exponents at 13 would send to the saturated
column 7. If \(e_{13}\equiv2\pmod4\), 13 supplies 17, whose exponent
must be even to avoid 3. The last three cases are impossible when
\(19\mid m\) by the seed's valuation.

The replay takes the minimum feasible exponent of each parity for each
base, which maximises abundance at the same dyadic cost. The saturation
vetoes at 41 and at any simple 7 or 19 are periodic in the exponent.
For a base equal to a saturated prime the corresponding residue is
zero for every positive exponent, so it automatically avoids that
column. One full period, also respecting the case's exponent class and
the parity, suffices. Optional rows with values above 4000 can all be
counted as fictitious rows with cost one and abundance \(A(4001)\).
This relaxes both distinctness and saturation for those rows. The
dynamic programme keeps exact cost and row-count parity for selected
bases, then attaches up to the remaining budget of fictitious rows
with the required parity. Every actual completion fits a relaxed state.

The exact maximum in each eligible case through \(a=441\) falls below
the required product. There are 17 eligible values up to 441, and the
next is 477.

### A width bound without a cutoff on \(a\)

The necessary outside abundance \((27/14)\,2^a/(2^a+1)\)
increases in \(a\). In each of the five cases take the maximum
relaxed abundance at each compulsory base. Rank the relaxed
factors for all other bases with feasible row value at most
10000. Every remaining row contributes at most \(A(10001)\), so fill
any excess slots at that value. This comparison drops dyadic cost and
parity and permits unrestricted actual primes and exponents.

Using \(a=9\) in the target, exact rational products first give a
minimum of 475 outside rows in every case. Each such row costs at
least one, so \(a-1\ge475\), and the seed congruence gives
\(a\ge477\) independently of the finite exclusions. Use this
new lower bound in the target. The minimum numbers of outside
rows in cases 1 through 5 rise to 491, 1091, 1388, 1069 and 1011.
Now \(a-1\ge491\) and the first eligible \(a\ge492\) is 495.
Furthermore, a completion with \(a<1012\) must have repeated 7,
since the other cases require at least 1011 outside rows.

## Other exact source congruences

The same seed accounting gives these necessary conditions for other
proposed raw source components. All listed powers are exact. No
external odd row supplies any of the listed columns.

| Source rows | Necessary binary exponent | Outside consequence |
| --- | --- | --- |
| \(3^2,5^3\) | \(a=10m\), \(m\) odd, \(5\nmid m\) | The seed forces 41 and any odd exponent at 41 would send to saturated 3. |
| \(5^2,13^2\) | \(a=6m\), \(m\) odd, \(\gcd(m,65)=1\) | The rows force 17, which must be simple or have exponent at least four. If simple, it forces \(e_3\ge3\). |
| \(5^4,157^2,313\) | \(a=130m\), \(m\) odd, \(\gcd(m,3\cdot5\cdot157)=1\) | The 157 row forces 29, which must have even exponent to avoid 5. At least one of 3 and 17 is also repeated. |
| \(5^4,29,157^2,313\) | \(a=26m\), \(m\) odd, \(\gcd(m,3\cdot5\cdot7\cdot157)=1\) | At least one of 3 and 17 is repeated. |

For the first line \(5^3+1=2\cdot3^2\cdot7\) and \(3^2+1=2\cdot5\)
leave seed debt two at 5. The seed then contains \(2^{10}+1=5^2\cdot41\).
For the second, the debt is one at both 5 and 13.
For the third and fourth,
\(5^4+1=2\cdot313\), \(313+1=2\cdot157\) and
\(157^2+1=2\cdot5^2\cdot17\cdot29\).
The row \(29+1=2\cdot3\cdot5\) reduces the debt at 5 from two to one in
the fourth case. In the third case 313 must receive zero from the
seed, and in the fourth both 313 and 29 must receive zero. The orders
of 2 at \(5,13,157,313,29\) are respectively \(4,12,52,156,28\).
At an odd multiple of half the order \(d\), the seed valuation is
\(1+v_q(a/d)\) for these primes, by LTE and \(v_q(2^d+1)=1\).
In both of the last cases a simple 17 sends two copies of 3.
