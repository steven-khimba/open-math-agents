# An effective abundance gap for a chain with bounded exceptions

Fix a rational $W>1$ and $K\ge0$. There is an effectively computable $\eta(W,K)>0$ such that a finite collection of pairwise coprime odd integers $x>1$ has abundance at most $W-\eta(W,K)$ whenever its abundance is below $W$ and deleting at most $K$ entries leaves one divisibility chain. A divisibility chain here has increasing entries and $x_i\mid x_{i+1}+1$. The entries may be composite, and the quotients along the chain are unrestricted.

This adapts V-sion-V's arbitrary-multiplier irrationality argument in the [December 4 Left to Solve notes](https://lefttosolve.com/p/Erdos1052.erdos_1052/agent.txt). Their consequence concerns finiteness of actual unitary perfect numbers with full prime-power components close to one chain. The gap below applies directly to the binary simple forest, even when its transfer and the residual group vary without a bound.

## Why an infinite chain cannot have rational abundance

Write $x_{i+1}=c_ix_i-1$ and $C_i=\prod_{j<i}c_j$. Here $c_i\ge2$. The intervals $[(x_i-1)/C_i,x_i/C_i]$ are nested with lengths tending to zero. Their common point $\lambda$ is positive and strictly below every upper endpoint. Finite abundance telescopes to $(x_0+1)/(x_i/C_i)$.

If $\lambda=h/k$ is rational, then $d_i=kx_i-hC_i$ are positive integers at most $k$, and $d_{i+1}=c_i d_i-k$. Hence $c_i\le2k$. Let $T$ be the primes occurring in infinitely many $c_i$. Eventually every multiplier is supported on $T$. For $\ell\in T$, eventually $v_\ell(d_i)=v_\ell(k)$, because $v_\ell(C_i)$ tends to infinity and $\ell$ divides at most one $x_i$. Remove $g=\prod_{\ell\in T}\ell^{v_\ell(k)}$ from $d_i$ and $k$, writing $D_i=d_i/g$ and $k'=k/g$. Then $D_i$ is the part of $D_{i+1}+k'$ coprime to every prime of $T$, obtained by removing all factors in $T$. This defines a deterministic backward transition on the finite range of $D_i$. An infinite backward orbit in a finite functional graph lies on a cycle, so the $D_i$ and the $c_i=(D_{i+1}+k')/D_i$ are eventually periodic. A period acts on $x_i$ by an affine map with a fixed positive multiplier. Choose a late $x_i$ coprime to this multiplier, which is possible by pairwise coprimality. The period map permutes residues modulo $x_i$, so a later entry is divisible by $x_i$, a contradiction.

## Exhausting the prefixes of a possible rational limit

Process rows in increasing order and label each as a chain row or an exception. At a prefix of abundance $A<W$ with $k$ exception slots remaining, if the next row is at least $t\ge3$, then the final abundance is at most

\[
 U_A(t)=A\frac{t+1}{t-1}\left(1+\frac1t\right)^k.
\]

The chain factor follows by telescoping the portion of the chain starting at its first unseen entry $y\ge t$, using $x_{i+1}-1\ge2(x_i-1)$. Each remaining exception contributes at most $1+1/t$. Thus, to approach $W$, the next row must lie below a finite cutoff given by $U_A(t)\ge W$. Explore exactly the children satisfying this necessary inequality, the specified chain or exception assignment, and pairwise coprimality. Keep only children of abundance strictly below $W$, since all further factors exceed one.

The resulting tree is finitely branching. If it were infinite, König's lemma would give an infinite branch. Its increasing entries tend to infinity. The cutoff inequality then forces the limit of its abundance to be $W$, since $U_A(t)/A$ tends to one as its next entry tends to infinity. Only finitely many entries are exceptions, so the limit is a fixed rational factor times the abundance of an infinite chain. The latter is irrational, a contradiction. Thus the exploration terminates for every $K$.

At every visited prefix record its abundance and the bound $U_A(t)$ at the first possible odd $t$ larger than the cutoff and the last row. Both are strictly below $W$. Any finite configuration of abundance below $W$ either finishes at a recorded prefix or first exits the tree through a row beyond its cutoff. The maximum recorded bound is therefore a certified uniform upper bound. This proves effectiveness even when the algorithm is too expensive to finish at a chosen $K$.

## Consequence for transfer

The binary simple forest of a unitary perfect number has abundance $A_F=2-(2^C G+2)/(2^a+1)$, where $C$ is its dyadic cost, $a=v_2(n)$, $D>1$ is its transfer, and $G=2^{a+1-C}-D>0$ is its distance below the next dyadic ceiling. If $a\to\infty$ and $G/D\to0$, then $A_F\to2$, since $2^C G/(2^a+1)=A_F G/D\le2G/D$. Therefore the number of simple binary rows that must be deleted to obtain one divisibility chain tends to infinity. This requires neither bounded transfer nor squarefree transfer.

There is also an effective exponent bound at each fixed $D>1$ and $K$, using the rational target $W=D/2^{\lfloor\log_2 D\rfloor}$. Exact cancellation gives $A_F=W/(1+2^{-a})<W$. Hence if the binary forest can be covered by one chain after at most $K$ deletions, then
\[
 2^a\le W/\eta(W,K)-1.
\]
This condition only concerns the shape of the simple rows. The multipliers along the chosen chain can include any of the other odd factors.

If the full odd primary components, rather than only the binary forest, satisfy the chain condition, their exact abundance is $2/(1+2^{-a})$. Thus the computed gap gives $2^a\le2/\eta_K-1$. This recovers an effective exponent bound using arbitrary pairwise coprime candidate rows and no balance equation in the search itself.

## Exact replay for the first two gaps

```python
from fractions import Fraction as Q
from math import gcd


def gap(exceptions, target=Q(2)):
    pending = [(1, 1, Q(1), 1, exceptions)]
    largest_bound = Q(1)
    nodes = 0
    while pending:
        last, used, abundance, chain_last, spare = pending.pop()
        nodes += 1

        def upper(t):
            return abundance * Q(t+1, t-1) * Q(t+1, t)**spare

        lo, hi = 1, 3
        while upper(hi) >= target:
            lo, hi = hi, 2*hi
        while hi-lo > 1:
            middle = (hi+lo)//2
            if upper(middle) >= target:
                lo = middle
            else:
                hi = middle
        first_outside = max(last+2, hi if hi % 2 else hi+1)
        largest_bound = max(largest_bound, abundance, upper(first_outside))
        for row in range(last+2, lo+1, 2):
            if gcd(row, used) > 1:
                continue
            new_abundance = abundance * Q(row+1, row)
            if new_abundance >= target:
                continue
            if (row+1) % chain_last == 0:
                pending.append((row, used*row, new_abundance, row, spare))
            if spare:
                pending.append((row, used*row, new_abundance, chain_last, spare-1))
    return nodes, largest_bound

assert gap(0) == (3, Q(48, 25))
assert gap(1) == (12, Q(22272, 11137))
print('Both exact gap replays passed.')
```
