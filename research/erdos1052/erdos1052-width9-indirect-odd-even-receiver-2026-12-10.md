# The saturated indirect odd square case requires an odd receiving exponent

In the [width-nine remaining fixed core](erdos1052-width9-two-three-repeats.md), suppose the least repeated base \(p\) reaches the other \(q\) indirectly, the exponent \(e\) at \(p\) is odd, and \(p\) supplies all three simple rows. Then an even exponent \(f\) at \(q\) leaves only \((p,q)=(5,7)\) or \((13,239)\). Neither supports \(e=r^2\) for any odd prime \(r\).

All simple receiving capacities were used by \(p\), so the row at \(q\) has only the odd recipient \(p\). If \(f\) is even then \(q^f+1=2p^h\), with \(f\) a power of two by the primitive-order count. In particular \(p\equiv1\bmod4\) and \(p\) is non-Mersenne. Put \(X=q^{f/2}\). The classical classification of \(X^2+1=2p^h\) leaves \(h\le2\) and \((X,p,h)=(239,13,4)\). The odd-exponent part is Størmer's theorem, and the exception for exponents divisible by four is Ljunggren's theorem. For remaining even \(h>2\), writing \(h=2m\) with \(m\ge3\) odd reduces to the odd-exponent theorem with base \(p^2\). [Classification and attribution](https://publikacio.uni-eszterhazy.hu/2473/1/AMI_49_from199to201.pdf)

The case \(h=1\) is impossible by \(q>p\) and \(f\ge2\). If \(h=2\), then \(f=2\), again by \(q>p\). The complete Pell recurrence for \(q^2+1=2p^2\) starts at \((q,p)=(1,1)\) and maps \((q,p)\) to \((3q+4p,2q+3p)\). The existing width-nine bound \(p\le10^{13}\) makes this check finite. The prime pairs are exactly \((p,q)=(5,7),(29,41),(44560482149,63018038201)\).

In each Pell pair \(p\equiv5\bmod8\). The odd part of \(p+1\) is therefore \(3\bmod4\). It is a product of distinct Mersenne baseline primes, each \(3\bmod4\), by the [saturated indirect argument](erdos1052-width9-odd-origin-saturation-2026-12-10.md). There are at most two baseline primes, because an odd exponent greater than one requires a higher-order recipient. Thus there is exactly one baseline prime. The second and third Pell pairs have composite odd parts of \(p+1\) and are excluded. The other possibility in the classification is exactly \((p,q,f,h)=(13,239,2,4)\).

For \(e=r^2\), saturation forces \(p^r\equiv-p-2\bmod q\) and \(p^{r^2}\equiv p\bmod q\). At \((5,7)\) the first congruence would make \(5^r\) zero modulo 7. At \((13,239)\) the order of 13 modulo 239 is 238. The first congruence forces \(r\equiv135\bmod238\); the second forces \(r^2\equiv1\bmod238\). These residues are incompatible.

Replay from the repository root:

    python3 -B experiments/w9_indirect_odd_even_receiver.py

The saturated indirect case with a prime least exponent still needs the two surviving pairs when the receiving exponent is even. The saturated indirect square case with an odd receiving exponent remains open beyond the [fixed-prime resultant exclusions](erdos1052-width9-indirect-odd-square-resultants-2026-12-10.md).
