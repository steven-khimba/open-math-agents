# Exact transfers of complete layers at a prime-power index

Let \(n\) be unitary perfect, let \(a=v_2(n)=Q\ell^j\), with
\(Q\) a power of two and \(\ell\) an odd prime, and set
\(M_i=2^{Q\ell^i}+1\). Define the layers
\(L_0=M_0\) and \(L_i=M_i/M_{i-1}\) for \(1\le i\le j\).
Their product is the seed \(2^a+1\). Let \(D\) be the actual repeated
transfer of the binary supplier group, and \(C\) its dyadic cost.

If \(Q\ge64\) and \(D\) is exactly the product of a subset of the
\(L_i\), that subset must contain \(L_0=2^Q+1\). The number of
prime factors of a layer can be arbitrary.

## A transfer dividing the seed closes the simple forest

For a repeated base \(q\mid D\), the transfer counts its entire
seed valuation, in addition to its receipts from the simple forest.
If \(D\mid 2^a+1\), the valuations at every such \(q\) must therefore
agree. The simple forest sends nothing to repeated bases.
It is consequently a closed squarefree configuration in the
sense of [Hargrave's Theorem A](https://zenodo.org/records/24734755).

Put \(T=(2^a+1)/D\). The exact row-product identity gives
\(2^C=T A_F\), where \(A_F=\prod_{p\in F}(1+1/p)\) is the
simple forest's unitary abundance. The full unitary abundance of
\(n\) is 2, so the nonempty forest satisfies \(1<A_F<2\).

## The lowest retained layer forces a forbidden abundance

Suppose \(T\) contains \(L_0\). Set \(u_i=1\) for the retained
layers, \(u_i=0\) otherwise, and \(u_{j+1}=0\). Then \(u_0=1\) and
```math
T=\prod_{i=0}^j M_i^{u_i-u_{i+1}}=2^E\exp(\delta),\quad
E=\sum_{i=0}^j(u_i-u_{i+1})Q\ell^i,\quad
\delta=\sum_{i=0}^j(u_i-u_{i+1})\log(1+2^{-Q\ell^i}).
```
The first nonzero coefficient is +1. If its index is \(t\),
write \(b=Q\ell^t\). Its contribution exceeds \(2^{-b}/2\).
The remaining terms have absolute sum at most
\(\sum_{k\ge3b}2^{-k}=2^{1-3b}\). Thus
\(0<\delta<2^{1-Q}\). From \(A_F=2^{C-E}\exp(-\delta)\in(1,2)\)
we get \(C-E=1\) and \(2-A_F<2^{2-Q}\).
For \(Q\ge64\) this contradicts Theorem A's strict gap below 2,
which is greater than \(1/17,645,000,000\).

## Reattaching an exact shorter seed

More generally, if \(D=(2^a+1)/(2^b+1)\) for a positive \(b\)
with \(a/b\) an odd integer, the closed forest can be reattached
to \(2^b\). Its resulting abundance is
\((1+2^{-b})A_F=2^{C-b}\). This power of two is strictly between
1 and 3, even if the forest is empty. It is therefore 2.
[Graham's classification](https://www.fq.math.ca/Scanned/27-4/graham.pdf)
gives \(b\in\{1,2,6\}\). In particular an exact transfer of only
the top layer at \(j\ge1\) requires \(a/\ell\in\{1,2,6\}\).

Both arguments require exact allocation. They give no bound on
the factors of a layer split between simple and repeated rows.
