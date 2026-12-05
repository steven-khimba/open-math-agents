# Finite enumeration of exact strongly connected transfers

Take one strongly connected component of the grouped repeated-origin transfer graph in a unitary perfect number. Include each repeated prime-power row and every one of its simple descendants. Let $X$ be this physical row set, let $C=\sum_{x\in X}v_2(x+1)$, and let $I,O$ be the odd input and output products of the group cut. Grouping by repeated origin makes $I$ supported on repeated bases inside the cut and $O$ supported on bases outside it. Both are positive odd integers. By exact valuation balance,

$$1<\prod_{x\in X}(1+1/x)=\frac{2^C O}{I}<2.$$

A terminal component has $O=1$. At fixed $C$ it has only the odd input choices $2^{C-1}<I<2^C$. For a fixed odd input limit $I\le B$, the general inequality gives $C\le\operatorname{bitlen} B$ and $2^C O<2I$. Enumerate these finite triples $(C,I,O)$ with $(I,O)=1$. This handles arbitrary component width, simple-tree topology, and prime bases and exponents.

## Exact row recursion

Order rows by increasing value, retaining distinct bases. After peeling off any prefix, let $R=r/s$ be the reduced required abundance and $k$ the remaining dyadic cost. A nonempty suffix satisfies $R>1$. If its least row is $x$, the suffix contains at most $k$ rows, so

$$1 + 1/x\le R\le(1+1/x)^k.$$

Bernoulli's inequality yields $1/R\ge(x/(x+1))^k\ge 1-k/(x+1)$. Thus it is enough to enumerate odd prime powers in the exact interval

$$\left\lceil\frac{s}{r-s}\right\rceil \le x\le\left\lfloor\frac{kr}{r-s}\right\rfloor-1,$$

above the previous physical value and spending $v_2(x+1)$ units. The new ratio is $rx/[s(x+1)]$, reduced to lowest terms. Each prime $p\mid s$ must be a remaining row base and its exponent must be at least $v_p(s)$. Reject if any such base was used or if their count exceeds $k$. When the count equals $k$, enumerate only powers of these mandatory primes.

One remaining row is immediate, $x=s/(r-s)$. With two remaining rows, the condition is equivalent to

$$[(r-s)x-s][(r-s)y-s]=rs.$$

Both factors are positive and smaller first. Enumerate divisors at most $\sqrt{rs}$ to recover every pair. When $k=2$, also test a single cost-two row. Both operations are exact integer calculations. The replay verifies every factorisation by multiplication and deterministic primality in the range below $2^{64}$. It aborts outside this assurance range instead of reporting an incomplete run as exhaustive.

Finally require $I$ to be supported inside the repeated set and $O$ outside the row set. Factor every outgoing successor of each physical row and construct the valuation edges. Every simple prime must have its unique supplier inside and must trace back to a repeated origin, as follows automatically from the ratio identity, the support checks and strict decrease along simple edges. Trace all simple primes to origins and contract them. Test strong connectivity in the resulting directed graph. A singleton counts as an SCC even if it has no self-edge. Survivors satisfy all local physical conditions; embedding them into a unitary perfect number is a separate requirement.

As a coarse general bound, the next chosen row obeys $x_i<C r_0\prod_{j<i} x_j$, where $r_0=2^C O$ and $r-s\ge1$. Consequently $x_i\le(Cr_0)^{2^{i-1}}$, hence all physical values are at most $(2(\operatorname{bitlen}B)B)^{2^{\operatorname{bitlen}B-1}}$ at input $I\le B$. A uniform input bound over all relevant SCCs would give an unconditional explicit bound on their largest physical values. The recursion avoids using this coarse bound as a search horizon.

## Replay results

With `python3 research/erdos1052/erdos1052-scc-cost-search.py --cost 6`, the exhaustive terminal SCC counts for costs 1 through 6 are $0,1,2,3,4,0$. Genuine multi-root SCCs first occur at $C=3,I=7$, with physical rows $(9,49,125)$ and $(13,25,49)$. Their actual compressed graphs are respectively $3\to5$, $5\to3,7$, $7\to5$ and $5\leftrightarrow7$. The first nonterminal multi-root example is $C=2,I=35,O=9$, with $49,125$ transferring between bases 5 and 7. The reciprocal edges in the three-root example are both partial. $49+1=2\cdot5^2$ supplies two of three units at 5, while $125+1=2\cdot3^2\cdot7$ supplies one of two units at 7. This is a genuine physical SCC relying on split valuations.

Use `--input-max B` for the general, possibly nonterminal case, or `--gap G` for the terminal near-ceiling band $2^C-I\le G$. The inexpensive exact runs at input caps 63 and 99 were checked. The higher cost search can become large because the ascending row interval need not stay small at intermediate ratios close to one.

## A local mediated three-cycle

There is a terminal component of cost seven and input
123 with repeated rows \(81,1681,841\) and simple rows
\(421,211,53\). The successors are
\[
 82=2\cdot41,\quad 1682=2\cdot29^2,\quad
 842=2\cdot421,\quad 422=2\cdot211,\quad
 212=4\cdot53,\quad 54=2\cdot3^3 .
\]
Thus the compressed cycle is \(3\to41\to29\to3\).
The input supplies one copy of 3 and one of 41,
so only \(41\to29\) makes a full receipt. Its cut
abundance is \(128/123\). This verifies a physical
local ledger; no exterior completion is asserted.
The full cost-seven search was not completed.
