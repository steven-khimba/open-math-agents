# Exclusion of the residual ledger at transfer 25

Consider the proposed residual rows
\[
                  5^3,\qquad 3^2,\qquad 7.
\]
Their successors give the exact residual balance
\[
 5^3+1=2\cdot3^2\cdot7,qquad
 3^2+1=2\cdot5,qquad 7+1=2^3.
\]
Thus the binary group would have to supply exactly the other two
copies of 5 needed at the row \(5^3\), and no copies of 3 or 7.
Equivalently its transfer is exactly \(T=25\), while the incoming
columns at 3 and 7 are already saturated.

This ledger is impossible even with an unrestricted binary forest.

Let \(a=v_2(n)\), and write \(a=km\) with \(k\) a power of two and
\(m\) odd. Since the binary group supplies no 3, the seed cannot be
divisible by 3. Hence \(a\) is even. If \(k\ge4\), the Fermat seed
factor \(2^k+1\) divides \(2^a+1\). It is \(2\bmod3\) and is not
divisible by 5. It is not divisible by 7 either, since the order of
2 modulo 7 is 3 whereas \(k\) is a power of two. As the binary
transfer is supported only at the repeated base 5, all its prime
factors would therefore be new simple binary roots. At least one is
\(2\bmod3\); its successor would supply a forbidden extra 3. Thus
\(k=2\) and
\[
                         a=2m,\qquad m\text{ odd}.
\]

The unrestricted split-layer certificate for transfer \(5^2\)
applies exactly to this phase. It allows arbitrary forks and
terminals. Its complete small-index replay leaves only
\[
                         a=10
\]
at transfer exponent two: the retained seed index is \(m=5\).
The certificate replays successfully with

```text
python3 research/erdos1052/erdos1052-three-five-split-layer-prices.py
```

At that exponent,
\[
                 2^{10}+1=5^2\cdot41,\qquad
                 41+1=2\cdot3\cdot7.
\]
The generic transfer-25 forest retained by the certificate makes 3
and 7 children of the simple root 41. That is unavailable in the
proposed global ledger: 3 is already the repeated row \(3^2\), and
7 already has its unique supplier in \(5^3+1\). The row 41 would
therefore oversupply both saturated columns. This excludes the last
binary exponent and hence the residual ledger.

The conclusion relies on the existing unrestricted split-layer
certificate, not on a bounded-arm or unary-path hypothesis.
