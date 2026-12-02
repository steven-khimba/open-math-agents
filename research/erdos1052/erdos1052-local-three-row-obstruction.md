# An unbounded local model for a high-cost simple prime

For every integer \(c\ge2\), there are primes \(q,p\) such that the following partial residual valuation ledger holds:

- \(q\) is simple and \(2^c\mid q+1\).
- The repeated row \(p^3\) supplies exactly one copy of \(q\) and exactly two copies of 3.
- The repeated row \(3^2\) receives those two copies, and \(q+1\) supplies no additional factor of 3.
- The dyadic cost of \(p^3\) is one, and \(p>q>3\).

Choose a prime \(q\equiv-1\pmod{2^c}\), \(q\equiv1\pmod3\). The Chinese remainder theorem and Dirichlet's theorem give infinitely many. Then choose a prime
\[
 p\equiv6q-1\pmod{36q^2}.
\]
The residue is coprime to \(36q^2\), so Dirichlet's theorem again applies. In particular \(p>q\), \(v_2(p+1)=1\), \(v_3(p+1)=1\), and \(v_q(p+1)=1\). For odd exponent 3, lifting gives \(v_q(p^3+1)=1\) and \(v_3(p^3+1)=2\). Also \(v_2(p^3+1)=v_2(p+1)=1\). The stated condition on \(q\) gives \(3\nmid q+1\).

The ledger includes just these named supplies. Other prime factors of the three successors still need destinations, and the incoming supply to \(p^3\) still needs to be realised by the binary forest or other residual rows. In particular this is not a construction of a unitary perfect number. It demonstrates that forcing a third residual base for an odd repeated supplier cannot alone force that base to grow with the dyadic cost of \(q\). In this construction the third base stays equal to 3, and its complete incoming exponent of two can already be supplied by \(p^3\).

Examples \((c,q,p)=(4,31,34781),(6,127,761),(8,1279,7673)\) verify the displayed congruences and valuations.
