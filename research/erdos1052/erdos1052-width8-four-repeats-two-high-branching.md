# Two high rows cannot both branch in a four-repeat fixed set

Consider the [closed, strongly connected four-repeat set](erdos1052-width8-four-repeats.md) with exactly two high rows. If both high rows have at least two distinct odd recipients, the supply graph is impossible. The argument does not use a numerical lower bound on the total dyadic cost.

## The only possible graph

Call a row branching if it has at least two distinct odd recipients. By [high-row reciprocity](erdos1052-k3-all-repeated-exclusion.md), an edge into a high row forbids the reverse edge. If no edge joins the two high rows, they each supply both low rows. The low rows then cannot supply either high row, contrary to strong connectivity.

Label the high rows $X,Y$ so that $X$ supplies $Y$. By reciprocity $Y$ cannot supply $X$, and being branching it must supply both low rows. The row $X$ supplies at least one low row. It cannot supply both, since then neither low row nor $Y$ would be able to give $X$ an input. Write $B$ for the low row supplied by $X$ and $A$ for the other. The only possible supplier of $X$ is $A$, which makes the exponent of $A$ odd. This low odd row must have at least two recipients: the odd part of its base plus one is nontrivial, and a primitive recipient lies outside that factor. Since $A$ cannot return supply to $Y$, it also supplies $B$. The low row $B$ receives from both high rows, so its only possible recipient is $A$. Its exponent is therefore even, by the same primitive-recipient observation.

The edges are exactly $X\to Y,B$, $Y\to A,B$, $A\to X,B$ and $B\to A$. In particular $B$ has three distinct suppliers.

## The low rows cannot supply as required

Write $A=a^e$, $B=b^f$ and $X=x^g$. The capacity at $b$ requires $f\ge3$ from its three suppliers. Since $f$ is even, $f\ge4$. Its sole odd recipient $a$ gives $b^f+1=2a^h$ for $h\ge1$. The primitive layers at the least and greatest orders in $b^f+1$ force $f$ to be a power of two: if $f=2^j m$ with $m>1$ odd, the distinct orders $2^{j+1}$ and $2f$ give two different odd recipients. Thus $4\mid f$.

Apply [Cohn's classification](https://doi.org/10.1017/S0017089500031207) to $(b^{f/2})^2+1=2a^h$. It gives $h\le2$, except for $b^{f/2}=239$, which is impossible since $239$ is prime and $f\ge4$. At $h=2$, divisibility of $f$ by four yields the [impossible quartic](erdos1052-width8-zero-high-even-common-recipient.md) $(b^{f/4})^4+1=2a^2$. Consequently $h=1$ and $b^f=2a-1$.

The low odd row $A$ has recipients $b,x$. Exactly one is in the baseline $a+1$, since a primitive recipient lies outside it. There is only one possible nonbaseline recipient, so the distinct higher primitive layers force $e$ to be prime. There are two possibilities.

- If $a+1=2b^r$, then $b^f+3=4b^r$ forces $b=3$. The left side has 3-adic valuation one, so $r=1$ and $f=2$, contrary to capacity at $b$.
- Otherwise $a+1=2x^r$ and the primitive recipient is $b$. With $H_e(a)=(a^e+1)/(a+1)$, lifting gives $H_e(a)=b^v x^\epsilon$, with $\epsilon=1$ when $e=x$ and zero otherwise. Since $x\le(a+1)/2$ and $e\ge3$,
  \[
  b^v\ge\frac{a^2-a+1}{x}\ge\frac{2(a^2-a+1)}{a+1}>a.
  \]
  But the other two suppliers of $b$ each send at least one copy, giving $v\le f-2$. Therefore $b^v\le(2a-1)/b^2<a$, a contradiction.

Thus in the two-high case at least one high row has a sole odd recipient.

## Exact graph check

This replay enumerates the graphs from the connectivity, reciprocity and branching hypotheses. It treats $0,1$ as high and declares a low vertex unable to send to a high when it is even. A low odd vertex must have outdegree at least two. The two allowable edge sets differ only by labels.

```python
from itertools import product

vertices = range(4)
high = {0, 1}
low = {2, 3}
possible = [(p, q) for p in vertices for q in vertices if p != q]

def reaches_everywhere(graph):
    for origin in vertices:
        reached = {origin}
        for _ in vertices:
            reached |= {q for p, q in graph if p in reached}
        if len(reached) != 4:
            return False
    return True

labelled = []
for choices in product((False, True), repeat=len(possible)):
    graph = {edge for edge, keep in zip(possible, choices) if keep}
    degree = {p: sum(q == p for q, _ in graph) for p in vertices}
    if any((q, p) in graph for p, q in graph if q in high):
        continue
    if any(degree[p] < 2 for p in high) or not reaches_everywhere(graph):
        continue
    for odd_lo in ({2}, {3}, low):
        if any(degree[p] < 2 for p in odd_lo):
            continue
        if any(p in low - odd_lo and q in high for p, q in graph):
            continue
        if (0, 1) in graph:
            labelled.append((graph, odd_lo))

assert len(labelled) == 2
for graph, odd_lo in labelled:
    assert len(odd_lo) == 1
    a = next(iter(odd_lo))
    b = next(iter(low - odd_lo))
    assert graph == {(0, 1), (0, b), (1, a), (1, b), (a, 0), (a, b), (b, a)}
```
