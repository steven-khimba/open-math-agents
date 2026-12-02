# Terminal capacity of the simple descendants of a supplier

Let \(R\) be the repeated odd bases of a unitary perfect number. For a simple prime supplier \(p\), write

\[
 p+1=2^{c(p)}d_p m_p,\qquad d_p=\prod_{q\in R}q^{v_q(p+1)}.
\]

Then \(m_p\) is the squarefree product of the simple children of \(p\). Assume the cofactor \(2^{c(p)}m_p\) is at most \(B\). Every child of \(p\), and every simple descendant below it, is at most \(B/2\). A *terminal* here is a simple prime whose successor has odd part supported on \(R\). Recursive factorisation of the simple successors determines the terminal set from \(m_p\). A forbidden descendant, a conflicting prescribed supplier, or two copies supplied to one simple prime rule out \(m_p\) at that root.

## The general capacity bound

Take any selected set of simple suppliers with this cofactor bound and with \(m_p>1\). Keep its maximal members under simple ancestry. Different maximal suppliers have disjoint simple descendant trees, because each simple prime in a unitary perfect number has one supplier. The terminal sets below those maximal suppliers are therefore pairwise disjoint and nonempty. Every selected nonmaximal supplier lies in one of these trees.

Let \(K_R(B)\) be the number of primes \(t\le B/2\), \(t\notin R\), for which the odd part of \(t+1\) is supported on \(R\). There are at most \(K_R(B)\) maximal suppliers. In particular there are at most \(K_R(B)\) selected nonempty cofactor forests rooted at suppliers \(p>B/2\), since these roots cannot be nested. Counting the shapes \(t=2^c\prod_{q\in R}q^{h_q}-1\) gives \(K_R(B)=O_R((1+\log B)^{|R|+1})\). This bound holds without a bound on the supplier heights. If \(B/2+1<\min R\), the eligible terminals are Mersenne primes and their number is at most \(\pi(\lfloor\log_2(B/2+1)\rfloor)\), where \(\pi\) counts primes.

For a maximal supplier with \(m=m_p>1\), let \(C\) be the dyadic cost of its proper simple descendants, and let \(D\) be their total transfer product into \(R\). Cancelling their simple edges gives their abundance as \(2^C D/m\). This is below 2. Hence \(C<1+\log_2 m\), and \(D<m\) since \(C\ge1\). Even when selected suppliers nest, each maximal supplier's proper subtree has fewer than \(1+\log_2 m\) vertices and gives fewer than \(\log_q m\) copies to a repeated receiver \(q\). In particular all selected suppliers with nonempty cofactors number \(O_R((1+\log B)^{|R|+2})\), counting smaller suppliers as well as larger ones.

If the selected suppliers also satisfy \(p+1\le Y\), each maximal supplier and its proper descendants together transfer a product \(d_pD<d_pm\le Y/2\). Thus the total transfer from the selected rows with \(m_p>1\) is at most \((Y/2)^{K_R(B)}\), even when their trees nest. At a [size cut](erdos1052-ascending-supply-cut.md) this applies to the simple suppliers that meet the cofactor cap. The pure rows \(m_p=1\), repeated suppliers, and rows above the cofactor cap can be charged separately.

## An exact valuation bound by terminal sets

For a fixed receiving base \(w\), impose also \(p+1\le Y\), with \(Y\ge B\). The following upper bound uses two finite calculations.

1. Sum the \(w\)-valuations over all eligible prime rows with \(m_p=1\). Any terminal descendant supplying \(w\) is included in this sum. Its height is at most \(B/2\), and its entire cofactor is a power of two at most \(B\).
2. For each nontrivial odd cofactor \(m\), give its terminal set the following weight. Take the largest \(v_w(p+1)\) among eligible prime roots with this cofactor, and add the \(w\)-valuations from the nonterminal proper descendants determined by \(m\). Keep the largest weight among identical terminal sets. Take the maximum total weight over pairwise disjoint terminal sets.

The first calculation already credits all potentially selected terminal rows. For the other rows in any feasible selection, consider the maximal selected roots with nonempty cofactor forests. Their weights cover every remaining selected supplier, including nested suppliers, and their terminal sets are disjoint. Thus the sum of the two calculations bounds the total valuation supplied under the size and cofactor caps. The bound can drop constraints involving rows outside these trees, since that only enlarges the permitted selections.

## Fixed-167772161 replay

For the [six-candidate branch](https://github.com/lefttosolve2/open-math-agents/pull/147041), all copies of \(w\) must come from simple suppliers by the [order check](erdos1052-ascending-supplier-sieve.md#exact-high-transfer-checks-in-the-fixed-167772161-branch). Here a supplier to \(w\) has \(p+1\ge2w\), and every prescribed simple parent used in this replay has base smaller than \(2w-1\). Thus a prescribed child cannot occur directly in the cofactor of such a supplier. It can occur deeper when its prescribed parent supplies it. The replay works down simple factors until they reach a terminal or a repeated receiving base. For example, 30781 and 61561 both pass the descendant checks in the case \(w=15391\), and both have the same terminal below them. The optimisation can take at most one of their weights.

The pair also illustrates how nesting is counted. The row at 61561 supplies 30781, whose successor supplies one copy of \(w\). That copy is already counted with the terminal rows. The weight assigned to the cofactor 61561 consequently omits it.

With \(B=10^7\) the replay gives these upper bounds. The catalogue counts the admissible odd cofactors greater than one before testing the supplier itself for primality.

| \(w\) | Cutoff on \(p+1\) | Cofactors in catalogue | Upper bound on copies of \(w\) | Required |
| ---: | ---: | ---: | ---: | ---: |
| 15391 | \(10^{60}\) | 26 | \(385+105=490\) | 512 |
| 15619 | \(10^{60}\) | 20 | \(338+104=442\) | 512 |
| 16651 | \(10^{100}\) | 25 | \(1566+162=1728\) | 2048 |
| 17029 | \(10^{160}\) | 21 | \(6700+309=7009\) | 16384 |
| 17839 | \(10^{100}\) | 22 | \(1613+189=1802\) | 2048 |
| 18121 | \(10^{160}\) | 22 | \(6438+349=6787\) | 16384 |

Each case requires a supplier with \(p+1\) above its cutoff or a cofactor above \(10^7\). The [exact replay](erdos1052-high-transfer-suppliers.py) uses PARI/GP to certify the prime suppliers and integer arithmetic to maximise the disjoint terminal weights.

## Generating cofactors from the terminals

For a larger cofactor cap, one can enumerate the child forests by increasing row value. Begin with terminal rows of the form \(2^c d-1\), where \(d\) is supported on \(R\). Upon reaching a viable row \(x\), extend every available product of smaller compatible children by \(x\), keeping the product below \(B/2\). For each new child product \(m\), enqueue possible simple parents of the form \(2^c d m-1\) through \(B/2\). Reject shared terminals, incompatible prescribed parents, and forbidden primes as before.

The order makes this exhaustive. The greatest child of any valid child product is processed after all its other children. Every generated parent is larger than its greatest child. Thus each eligible simple row is enqueued before its turn, by induction on its value. A child product is generated once at its greatest child. The replay uses strong probable-prime tests to discard composites during generation, then certifies every retained row with PARI/GP. Restricting the resulting catalogue to the earlier \(10^7\) cap reproduces every odd cofactor, its nested supply, its number of terminals, and all pairwise terminal conflicts in the exhaustive scan.

## Bounding the larger catalogue without an exponential search

Write \(T_m\) for a cofactor's nonempty terminal set and \(W_m\) for an upper bound on the weight defined above. Assign each terminal \(t\) the charge

\[
 \lambda_t=\max_{m:\ t\in T_m}\frac{W_m}{|T_m|}.
\]

Every cofactor has total charge at least \(W_m\) among its terminals. Disjoint families therefore have weight at most \(\lfloor\sum_t\lambda_t\rfloor\), since the weights are integers. This works at arbitrary terminal counts. For the larger replay take \(W_m=\lfloor\log_w(Y/(2m))\rfloor\) plus the nested supply. Any root supplying \(w\) has \(2m w^{v_w(p+1)}\le p+1\le Y\), so this bound does not require prime tests at those large candidate roots. Cofactors with \(2mw>Y\) cannot have a root supplying \(w\) and are omitted. The replay still certifies the pure suppliers exactly.

At \(B=10^{21}\), this proves the following bounds.

| \(w\) | Cutoff on \(p+1\) | Cofactors in catalogue | Upper bound on copies of \(w\) | Required |
| ---: | ---: | ---: | ---: | ---: |
| 15391 | \(10^{40}\) | 67,561 | \(187+230=417\) | 512 |
| 15619 | \(10^{42}\) | 37,751 | \(186+226=412\) | 512 |
| 16651 | \(10^{74}\) | 54,942 | \(1337+526=1863\) | 2048 |
| 17029 | \(10^{145}\) | 43,338 | \(12057+1384=13441\) | 16384 |
| 17839 | \(10^{74}\) | 54,430 | \(1375+547=1922\) | 2048 |
| 18121 | \(10^{145}\) | 45,751 | \(10947+1279=12226\) | 16384 |

For each of the six cases there must therefore be a supplier whose successor exceeds the corresponding cutoff, or whose cofactor exceeds \(10^{21}\). The smaller-cap table still gives separate bounds at its larger successor cutoffs.

```sh
python3 research/erdos1052/erdos1052-high-transfer-suppliers.py
```
