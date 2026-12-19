# Cross-check with the Erdős 939 work

The 939 project (`../erdos939`) proves finiteness for primitive sums of 4-full numbers using the gap inequality of [Radicals, gaps and consecutive products](../output/abc-six/research/ABCSix/Radicals.pdf) together with an external height theorem. This note records what does and does not transfer to 938.

## The gap inequality on the 938 triple

The one-square triple is \(27A^2,\ X^2,\ 8C^2\) with \(27A^2+8C^2=2X^2\). Take \(u=27A^2\), \(v=8C^2\). The gcd \(g=\gcd(u,v)\le\gcd(A,C)^2\) is bounded on the conic. The gap inequality reads
\[
H\le gK_q\operatorname{rad}(uv\,|u-v|)^q.
\]
Here \(H=X^2+d\), \(\operatorname{rad}(uv)\le6AC\), and \(6AC\le X^2/\sqrt6\). Hence
\[
X^{2-2q}\le K'_q\,d^q .
\]
For \(q>1\) the exponent \(2-2q\) is negative, so this gives no constraint: it is weaker than \(d\ge1\). At \(q=1\) it only gives \(d\ge1/K'_1\).

This is the point of contrast with 939. There the three terms are 4-full, so \(R^4=abc/L\) with a bounded coefficient product \(L\), and the same calculation produces \(c^{4-3q}(4D)^q<K_q^4\). The exponent \(4-3q\) is positive for \(q<4/3\), which yields a bound on \(c\). The 938 triple is only 2-full, with the optimal defect \(\operatorname{rad}(uvw)^2\le uvw/6\), so the exponent is \(2-2q\) and the gain disappears.

## The second gap identity

For \(a+b=c\) the note uses \(c^2-4ab=(b-a)^2\). On the 938 triple the same identity is exact:
\[
(27A^2-8C^2)^2=4(X^4-216A^2C^2).
\]
It constrains the three known terms but does not involve an intervening powerful number.

## The balanced-range loss

The shared Erdős Problems wiki page (`powerful_numbers_and_products`, also linked from 939's `chan-transfer.md`) records the L24 bound \(R(N)\le N^{2/5+o(1)}\) for ordered sums of two powerful numbers and notes that repeating fixed-core counts cannot remove the balanced-range loss. The same \(2/5\) exponent is the cost of an exhaustive scan of the 938 interval: for \(S=U^{1/5}\) every powerful number below \(U\) has a square factor or a cube factor at most \(S\), so a full scan needs about \(x^{2/5}\) iterations. The 938 barrier therefore matches a known bound rather than an implementation weakness.

## The S-unit machinery

The coefficient-bound, tree and descent arguments in 939 assume a fixed finite support. The squarefree cube factor of a 938 intruder varies, so those methods do not apply directly.

No finiteness argument for 938 transfers from the 939 work.
