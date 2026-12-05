# Direct transfer and unmatched mass in signed binary halves

Use the [signed-half ledger](erdos1052-split-layer-paired-ratio.md) at
\(a=2m\), with \(m\ge9\) odd. Let
\[
 S_\pm=2^m+1\pm2^{(m+1)/2},\qquad G_\pm=S_\pm/c_\pm,
\]
where \(c_\pm\) are the factors assigned elsewhere in the seed.
Write \(T_\pm=J_\pm I_\pm\) as direct and indirect repeated
payments and put \(U=c_+J_+\), \(V=c_-J_-\). Then \(U\mid S_+\),
\(V\mid S_-\), and \(U,V\) are coprime. Let
\(Q=T_+c_+/(T_-c_-)=P/R\) in lowest terms, and write \(N_\pm,C_\pm\)
for the simple row counts and their dyadic costs.

## Capacity required to match the opposite half

The exact relation \(RUI_+=PVI_-\) gives
\[
 V/\gcd(V,R)\mid I_+,\qquad U/\gcd(U,P)\mid I_-.
\]
Each cut satisfies \(I_\pm=(S_\pm/(U\text{ or }V))A_\pm/2^{C_\pm}\),
where \(A_\pm\) is the corresponding simple abundance. Since
\(A_\pm<2\), the two divisibilities yield
\[
 UV<2\min\!\left(
   \frac{S_+\gcd(V,R)}{2^{C_+}},
   \frac{S_-\gcd(U,P)}{2^{C_-}}
 \right).
\]
In particular, with \(h(Q)=\log\max(P,R)\),
\[
 \log(UV)\le m\log 2+h(Q)-(\log 2)\max(C_+,C_-)+O(1).
\]
A balanced ratio cannot accommodate two direct factors whose
logarithmic masses together exceed that of one signed half.
When \(h(Q)\) is bounded and the height-gap estimate gives \(L\)
small simple rows, \(\max(C_+,C_-)\ge L/2\) gives a further
polynomial saving in \(m\) in the upper bound on \(UV\).

## A sparse half forces an unbounded ratio

If either half has at most one simple row, its cost is at most
one. The signed ratio identity then gives
\[
 N_++N_-\le C_++C_-\le |C_+-C_-|+2
                     \le h(Q)/\log2+O(1).
\]
Indeed \(|\log(A_+/A_-)|<\log2\) and
\(|\log(S_-/S_+)|=O(2^{-m/2})\).
The [exact sparse-half exclusion](erdos1052-split-layer-paired-ratio.md#exact-exclusion-of-adjusted-balance-when-one-side-has-a-lone-row)
rules out \(Q=1\). There is therefore no least-row charge in the
height gap, which gives
\[
 m\ll 9^{N_++N_-}\bigl(1+h(Q)+\log(4(N_++N_-)+20)\bigr).
\]
Taking logarithms now gives
\[
 h(Q)\ge \frac{\log 2}{\log 9}
             \bigl(\log m-\log\log m-O(1)\bigr).
\]
For \(h(Q)>\log m\) this last bound is immediate, and otherwise
the logarithm of the parenthesis is \(O(1)+\log\log m\).
Both conclusions allow arbitrary receiving support.

## A parity restriction at adjusted equality

Suppose \(Q=1\), neither forest contains simple 3,
and neither half pays repeated 3. Every simple prime in either
forest is then \(1\bmod3\), since a prime congruent to 2
would have to supply 3. Since \(S_+\) and \(S_-\) have opposite
nonzero residues modulo 3, the exact ratio identity reduces to
\[
 (-1)^{N_+-N_-}=(-1)^{C_+-C_-+1}.
\]
Thus \((C_+-N_+)+(C_--N_-)\) is odd. Some simple row
must have even \(v_2(p+1)\), which is impossible if all row
costs are one. In general adjusted equality requires a simple
3, or equal positive payments to repeated 3, or an even row cost.
The factors \(c_\pm\) in the one-five split do not affect
the valuations at 3.

## Certified finite replay

The [PARI/GP replay](erdos1052-signed-pratt-certified.py)
excludes adjusted equality at all 49 odd prime indices through
229. The factorisation hints come from
[the Cunningham Project, Table 2LM](https://homes.cerias.purdue.edu/~ssw/cun/).
PARI/GP checks the exact products and proves the primality of
each factor, including those in the recursive plus-Pratt weights.

The optional scan from 233 through 401 certifies 19 further
exclusions. Ten indices reached the factorisation time limit
and remain unclassified by this scan. They are 271, 281, 283,
307, 331, 337, 353, 367, 389 and 397.

Restricting the weights to Mersenne terminals would lose genuine
information. At \(m=19\) both signed halves have five occurrences
of terminal 3 and no other Mersenne terminal in their recursively
expanded prime products. They also agree at prime 5, but their
weights at prime 23 are zero and two. The full multiplicities
therefore exclude equality in this case.
