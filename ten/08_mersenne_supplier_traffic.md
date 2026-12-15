# Experiment 8 — Mersenne supplier traffic

A simple Mersenne-prime row \(M_r=2^r-1\), with odd prime index \(r\), is a
terminal row because \(M_r+1=2^r\).  It cannot be supplied by the binary
seed: the order of 2 modulo \(M_r\) is the odd number \(r\).  It therefore
needs exactly one incoming odd row.

The useful new restriction is that this incoming row must have **odd
exponent**.  If \(M_r\mid p^e+1\), write

\[
 \operatorname{ord}_{M_r}(p)=2d.
\]

The group order is
\(M_r-1=2(2^{r-1}-1)\), whose 2-adic valuation is one.  Hence \(d\) is odd.
The plus divisibility says \(d\mid e\) and \(e/d\) is odd, so \(e\) is odd.
It also gives

\[
 d\mid 2^{r-1}-1.                                    \tag{1}
\]

Thus even-exponent repeated rows never feed a simple Mersenne terminal.
Every Mersenne terminal is funded by a simple row or by a repeated row of
odd exponent at least three.  This separates Mersenne traffic from all
even-exponent successor rows.

If one row supplies a set \(T\) of such terminals, exact column capacity
also requires valuation one at every target and

\[
 \prod_{r\in T}(2^r-1)\mid p^e+1,
\]

so

\[
 \sum_{r\in T}r+\sum_{r\in T}\log_2(1-2^{-r})
 < e\log_2p+1.                                       \tag{2}
\]

This is a genuine traffic-capacity inequality, although it does not bound
the number of terminals when \(e\log p\) is unbounded.

The replay scans every odd prime \(p<5000\), every exponent through 63 and
all Mersenne-prime indices below 32.  It verifies (1), records rows feeding
multiple terminals, and checks directly that the corresponding even-
exponent rectangle has no hits.  Run

```sh
python3 ten/08_mersenne_supplier_traffic.py
```

The experiment is diagnostic.  Its analytical contribution is the
odd-exponent source theorem and inequality (2).  The remaining escape is a
single large odd-exponent row carrying several Mersenne columns at once.
