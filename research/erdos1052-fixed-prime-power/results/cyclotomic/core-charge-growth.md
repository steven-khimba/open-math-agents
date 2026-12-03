# The binary side needs logarithmically growing charge

Fix an odd repeated prime \(q\) and a putative unitary-perfect balance with exponent \(e\ge2\) at \(q\). Let \(w\) be the total number of copies of \(q\) supplied on the binary side, including any from the binary seed itself. The ordinary core forest therefore spends \(e-w\) charges. If \(c=v_2(q^e+1)\), and \(B\) is the sum of shift 2-valuations in the ordinary core forest, then
\[
 e-w\le 2^B\bigl((c+1)\log_q2+\log_q3\bigr)
       <(1+q^{-e})\,(\log_q12)\,q^w. \tag{1}
\]
In particular
\[
 w\ge \log_q e-\log_q\!\bigl(1+(1+q^{-2})\log_q12\bigr).
\]
There is no bound on the number of roots, leaves, or fork vertices in this argument.

## Truncating the high charge labels

Write \(j_1\le\cdots\le j_L\) for the positive charge labels in the ordinary core forest, counted once per vertex. Let \(S_k=\sum_{i\le k}j_i\), with \(S_0=0\), and \(\Delta=B-L\ge0\). There is nothing to prove if \(L=0\).

For each \(k\), evaluate the root trees recursively. Keep the actual multiplier \(2^bq^j\) at neutral vertices and at the first \(k-1\) charged vertices, and replace it by zero at the other charged vertices. A zero multiplier means that the entire value at that vertex is \(-1\), independent of the children below it. All truncated vertex values are odd integers and hence nonzero.

The resulting root values agree modulo \(q^{j_k}\) with the actual roots, since every changed multiplier is divisible by \(q^{j_k}\). The root product, multiplied by \(2^c\), is \(q^e+1\) before truncation. Thus \(q^{j_k}\) divides \(2^c\) times the truncated root product minus 1. This latter integer is odd and nonzero.

The active multipliers have total dyadic sum at most \(\Delta+k-1\), since each removed charge vertex had dyadic valuation at least 1. At any active vertex,
\[
 \left|2^bq^j\prod_i x_i-1\right|
 \le(2^b+1)q^j\prod_i|x_i|
 \le3^b q^j \prod_i|x_i|
\]
because the child values are nonzero and \(b\ge1\). An inactive multiplier gives a factor \(-1\), of absolute value 1. Taking absolute values of the odd divisible integer bounds it by \(2^{c+1}3^{\Delta+k-1}q^{S_{k-1}}\). Therefore
\[
 j_k\le S_{k-1}+T_k,\qquad
 T_k=(c+1)\log_q2+(\Delta+k-1)\log_q3. \tag{2}
\]
This holds with repeated equal labels as well, since the argument uses only divisibility of every omitted label by the threshold power of \(q\).

From \(S_k\le2S_{k-1}+T_k\) and the geometric sums
\(\sum_{k\ge1}2^{-k}=1\), \(\sum_{k\ge1}(k-1)2^{-k}=1\), we obtain
\[
 S_L\le2^L\bigl((c+1)\log_q2+(\Delta+1)\log_q3\bigr)
      \le2^B\bigl((c+1)\log_q2+\log_q3\bigr).
\]
The second inequality uses \(2^\Delta\ge1+\Delta\). The complete core forest has gain
\[
 \frac{2^{B+c}}{q^w(1+q^{-e})}<2.
\]
Combining this with \(2^{1-c}((c+1)\log_q2+\log_q3)\le\log_q12\) for integers \(c\ge1\) proves (1). Finally \(e=w+S_L\) and \(w\le q^w\) give the asserted logarithmic lower bound.

## Structure when the binary charge stays near that lower bound

Fix a constant \(C\) and suppose that \(w\le\log_q e+C\) on an escaping sequence. Then
\[
 B-L=O_{q,C}(1),\qquad L=\log_2 e+O_{q,C}(1).
\]
Indeed \(2^B=O_{q,C}(e)\), while the sharper bound retaining \(2^L=2^B/2^\Delta\) above gives
\(e-w=O_{q,C}(e(\Delta+1)2^{-\Delta})\). Thus \(\Delta\) is bounded, and the same bounds pin down \(L\). In particular only boundedly many neutral vertices occur in the core forest, and the charged vertices have only bounded total excess in their shift 2-valuations above 1.

There is also a visibility constraint. Order equal charges with ancestors before descendants. In the truncation at index \(k\), a retained charge below an omitted charged ancestor cannot affect any truncated root. Hence (2) remains true with \(S_{k-1}\) replaced by the sum of the retained charges visible from some root above all omitted vertices. Write \(\epsilon_k=S_{k-1}+T_k-j_k\ge0\). If a retained charge \(j_i\), \(i<k\), is blocked by an omitted ancestor, then \(\epsilon_k\ge j_i\). Also
\[
 \frac{S_L}{2^L}=\sum_{k=1}^L2^{-k}(T_k-\epsilon_k).
\]
As \(\Delta\) is bounded, this gives a bounded total \(\sum 2^{-k}\epsilon_k\).

The same recurrence gives \(S_k\le C_1\,2^k\). Iterating forward from \(k\) and using \(S_L/2^L\gg_{q,C}1\) yields \(S_k\ge c_1 2^k-O_{q,C}(k+1)\) with \(c_1>0\). Compare this lower bound to the upper bound at \(k-h\) for a sufficiently large fixed \(h\). Since the labels are sorted,
\(h j_k\ge S_k-S_{k-h}\gg_{q,C}2^k\) for all sufficiently large \(k\). Hence \(j_k\asymp_{q,C}2^k\) there. If \(j_i\) has any strictly larger charged ancestor, it is blocked at \(k=i+1\), and the corresponding weight \(2^{-(i+1)}\epsilon_{i+1}\) is bounded below by a positive constant for large \(i\). Distinct such \(i\) use distinct indices \(k\), so only \(O_{q,C}(1)\) vertices can have a strictly larger charged ancestor.

These conclusions concern the regime of bounded additive distance from the logarithmic lower bound. They do not give an upper bound on the binary charge.

## Neutral-leaf budget at any excess charge

Keep \(J=e-w>0\). Before replacing \(2^L\) by \(2^B\), the proof gives the useful inequality
\[
 \frac{2^\Delta}{\Delta+1}\ll_q\frac{q^w}{J},
 \qquad \Delta=B-L.
\]
Put \(G=w\log_2q-\log_2 J\). Taking logarithms gives \(\Delta\le G+\log_2(\Delta+1)+O_q(1)\). First absorb \(\log_2(\Delta+1)\le\Delta/2+O(1)\), then substitute this preliminary bound back into the logarithm. This yields
\[
 \Delta\le G+\log_2\bigl(2+\max(G,0)\bigr)+O_q(1).
\]
Every neutral ordinary leaf is a Mersenne prime and contributes its full exponent to \(\Delta\). Those exponents are distinct primes. Thus the number of neutral core leaves is bounded by the largest number of distinct primes whose sum fits under the right side. This controls the leaf count in terms of the excess binary charge, even when that excess is allowed to grow.
