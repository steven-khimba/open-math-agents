# Charged seed roots determine the binary exponent

Suppose the fixed-core H2 balance holds at \(a=2^t m\ge5\),
with \(m\) odd and repeated part \(q^e\). A *charged binary
terminal* is an ordinary prime dividing \(2^a+1\) whose
complete ordinary descendant subtree supplies a positive
number of copies of \(q\). Write \(s=v_q(2^a+1)\). For every
charged binary terminal \(p\), let \(u_p\) be the odd part
of \(\operatorname{ord}_p(2)\). If \(s>0\), also let \(u_q\)
be the odd part of \(\operatorname{ord}_{q^s}(2)\). Put
\(u=\operatorname{lcm}(u_p,u_q)\) with missing terms omitted
and an empty least common multiple equal to 1.

The charged order lcm satisfies \(u=m\) at every binary
height. For compressed exponents at least five this uses
the [odd-multiple exclusion](nested-finite-witnesses-odd-multiples.md).
The four smaller compressed exponents are handled below.

For any of the displayed moduli \(n\), the element
\(2^a\) is \(-1\pmod n\). In the cyclic group generated
by 2 this is the unique element of order two. Thus
\(\operatorname{ord}_n(2)=2^{t+1}v\), where \(v\) is
odd and divides \(m\). Also \(2^{2^t v}\equiv-1\pmod n\).
Hence the candidate exponent \(d=2^t u\) is an odd
divisor drop from \(a\) that retains every charged
binary terminal and all seed charge. Since
\(2^d+1\mid2^a+1\), the seed valuation of \(q\) is
exactly \(s\) at both exponents.

Assume that \(d<a\). The ordinary components removed
in the divisor drop have distinct terminal roots
whose product is
\[
 Q=\frac{2^a+1}{2^d+1}.
\]
All removed components have charge zero. If their
dyadic span is \(B\), their gain is \(2^B/Q\). The
gain is strictly between 1 and 2, since the removed
forest is nonempty and its gain is at most the full
ordinary gain. Writing \(a=dr\) for odd \(r>1\) gives
\[
  2^{a-d-1}<Q<2^{a-d}.
\]
Therefore \(B=a-d\). Retaining all other ordinary
components supplies exactly the ordinary seed
factors still required at \(d\). The total \(q\)
valuation in the balance is unchanged. The dyadic
valuation decreases by \(a-d\), as the balance
at exponent \(d\) requires. This reconstructs a
witness at \(d\). If \(d\ge5\), the two witnesses
contradict the odd-multiple exclusion.

After the small cases below, the conclusion is that any
proper divisor \(d\) with odd quotient \(a/d\) loses some
effective binary charge upon passing to the inherited seed
\(2^d+1\). This includes charge from the seed itself and
charge from all of its ordinary subtrees. In particular
two distinct fixed-height witnesses each spend some
effective charge outside their common inherited seed.

## The compressed exponents below five

The compression preserves both the seed valuation of
\(q\) and every ordinary binary shift charge. Write
\(w\) for this effective binary charge. In any balance
with exponent at least one, \(w>0\). If \(w=0\), the exact
binary gain would be \(2^B/(2^a+1)\), where \(B\) is the
binary span. The restriction of gain to \([1,2)\) forces
\(B=a+1\). The complementary core gain would then be
\(1/(1+q^{-e})<1\).

At \(d=1\) the seed 3 forces \(q=3\) for positive \(w\).
The neutral removed forest therefore has no ordinary
3. Cover its vertices by the upward paths from its
distinct Mersenne leaves. The gain cap for the paths
from 7 and 31 is \((4/3)(16/15)\). For all possible
higher leaves, starting at Mersenne exponent 7,
the sum of the reciprocal path caps is at most
\(4/189\), by summing over odd Mersenne exponents.
Thus the removed gain is at most
\[
  (4/3)(16/15)(189/185)=12096/8325<16/11.
\]
But its exact gain is \((1+2^{-d})/(1+2^{-a})\),
at least \(16/11\) since \(a\ge5\).

At \(d=3\) the seed 9 forces \(q=3\). Every removed
vertex exceeds 8, since its gain is individually
smaller than \(1+1/8\). The total logarithmic gain
of the Mersenne paths is at most \(4/45\), by
summing over odd Mersenne exponents at least 5.
The logarithm of the required gain is at least
\(1/8-1/128-1/512=59/512\), since \(a\ge9\).
This is again too large.

At \(d=4\), select any prime \(\ell\mid a/d\). If
\(4\ell<a\), retaining the seed at \(4\ell\) also
preserves the full effective charge, since it is
intermediate between the seeds at \(d\) and \(a\).
Neutral contraction would make \(4\ell\) an H2
witness, contradicting the odd-multiple exclusion.
Thus \(a=4\ell\). The omitted forest is a neutral
prime-power packet with base exponent \(A=4\),
which the [small base case](seed-packet-bounds.txt)
excludes.

At \(d=2\) the seed 5 gives positive effective charge
only for \(q=3\) or 5, and in either case \(w=1\).
When \(q=3\) and \(e\) is odd, the core has dyadic
span zero because \(v_2(3^e+1)=2\), impossible since
\(e\ge2\). For even \(e\) the span is one, forcing a
single ordinary root \(p=(3^e+1)/2\) with
\(p+1=2\cdot3^{e-1}\). Thus \(e=2\); the core seed
then supplies 5, duplicating the binary supply.
[Core dyadic span formula](high-height-gain-allocation.md)

For \(q=5\) the core span is two. A single ordinary
label, with span two, would give
\[
 (5^e+1)/2+1=4\cdot5^{e-1},
\]
forcing \(e=1\). Otherwise the core has two
span-one vertices. If they form one chain,
with shift charges \(j,k\) from the leaf upward,
the root is \(2\cdot5^k(2\cdot5^j-1)-1\).
If they are separate leaves, their root product
is \((2\cdot5^j-1)(2\cdot5^k-1)\), with \(j,k\ge1\).
In either case \(j+k=e-1\). Equating twice the
root product to \(5^e+1\) gives respectively
\[
 3\cdot5^{e-1}=4\cdot5^k+3
 \quad\text{or}\quad
 3\cdot5^{e-1}=4(5^j+5^k)-1.
\]
Both contradict the reduction modulo 5.
Thus none of the four possible small compressed
exponents occurs.

## Consequences at a fixed binary height

There are at most \(e\) charged binary terminals.
At a fixed binary height, suppose a family of witness
exponents tends to infinity. The seed entry \(u_q\)
ranges over a finite set because \(s\le e\).
Finitely many bounded actual charged terminal
labels cannot supply the least common multiples
of the unbounded odd parts. Consequently some
charged terminal labels are unbounded. This is a
condition on actual terminal labels in the finite
witnesses. A vertex present in a stabilized limit
can still have its terminal ancestor escape as
the exponent grows.

More quantitatively, if there are \(k\ge1\) charged
binary terminals, put \(u_q=1\) when the seed term
is absent. The order divisibility \(2^{t+1}u_p\mid p-1\)
and the least common multiple identity give
\[
 \prod_p(p-1)\ge 2^{k(t+1)}\frac{m}{u_q}.
\]
In particular at least one charged terminal satisfies
\[
 p\ge1+2^{t+1}(m/u_q)^{1/k}.
\]
