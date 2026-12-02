# Supply requirements when a simple seed prime is already supplied

Let \(n\) be unitary perfect, \(a=v_2(n)\), and \(e_p=v_p(n)\).
If an odd prime has exponent one and divides \(2^a+1\), no odd row
can send it another copy. This can force very large repeated exponents
on other seed primes. The following order tests and examples require
no bound on the number of rows.

## A bound on the dyadic phase of a forced exponent

Suppose distinct odd primes \(p_1,\ldots,p_R\) all have exponent one in
\(n\) and all divide \(2^a+1\). Let \(q\) be another odd prime dividing
\(n\) such that
\[
 \operatorname{ord}_{p_i}(q)=2^i\qquad(1\le i\le R).
\]
Then \(2^R\mid e_q\). Indeed, if \(s=v_2(e_q)<R\), the order modulo
\(p_{s+1}\) gives \(q^{e_q}\equiv-1\pmod {p_{s+1}}\), supplying a
second copy of that anchor. More generally, an order \(2^i d\) with
\(d\) odd forbids the simultaneous conditions \(v_2(e_q)=i-1\) and
\(d\mid e_q\).

This also gives a bound when the receiving exponents are larger than
one. Fix a set of sources with these same orders at the same anchors
and let \(B_i\) be the remaining capacity of \(p_i\) after supply from
outside this set. A source at phase \(i-1\) spends at least one unit of
\(B_i\), so at most \(\sum_i B_i\) of the sources can have phase less
than \(R\). More precisely, for a source \(q\) at phase \(i-1\) its
contribution is \(v_{p_i}(q^{2^{i-1}}+1)+v_{p_i}(e_q/2^{i-1})\) by
lifting the exponent.

Let \(h=v_q(2^a+1)\). The odd rows must supply at least
\[
 2^R\max(1,\lceil h/2^R\rceil)-h
\]
copies of \(q\), since \(e_q\ge h\) and \(e_q>0\). If
\(q\equiv5\pmod8\), every such supplier \(b^f\) has \(v_2(f)\le1\).
In fact, \(q\mid b^f+1\) implies the order of \(b\) modulo \(q\)
has 2-adic valuation \(v_2(f)+1\), which is at most \(v_2(q-1)=2\).
In the other direction, every odd prime divisor \(r\) of
\(q^{2^s}+1\), with \(s=v_2(e_q)\), occurs in the successor of
\(q^{e_q}\) and has \(\operatorname{ord}_r(q)=2^{s+1}\). Such an odd
divisor exists since \(q^{2^s}+1>2\) and has dyadic valuation one for
\(s\ge1\). Thus a collided seed with \(q\equiv5\pmod8\) and \(R\ge2\)
requires supply from rows with phase at most one and sends to a prime
\(1\bmod 2^{s+1}\). Two such collided seed rows cannot supply each other.

## Exact examples

At \(a=18\), the seed is \(5\cdot13\cdot37\cdot109\). Keeping 5 and
13 simple forces \(4\mid e_{109}\), since 109 has orders 2 and 4
modulo these two primes. So at least three copies of 109 must come
from odd rows with phase at most one. At the smallest permitted
exponent, \(109^4+1=2\cdot41\cdot1721441\). The special case with 3
and 7 also simple is the existing [transfer 4033 analysis](erdos1052-residual-4033.md).

The same phenomenon can be much larger. Take
\[
\begin{aligned}
(p_i) &= (5,13,113,593,2113,10177,45697,525313,1772033),\\
q &= 4728323318025527185996482328469,\\
A &= 1197211459095491634774161163260838643674282.
\end{aligned}
\]
The [exact replay](erdos1052-saturated-seed-phases.gp) proves that all
ten primes divide \(2^A+1\) exactly once and that the nine orders of
\(q\) are successively 2 through 512. The exponent \(A\) was chosen
as half the least common multiple of the ten orders of 2. If a
solution at \(a=A\) kept the nine anchors simple, it would therefore
need at least 511 additional copies of \(q\), all from low-phase
odd rows. The seed can impose this condition at a single repeated
row of dyadic cost one. This calculation certifies the displayed
seed factors and orders. A completion would still have to account
for the other seed factors and all successor valuations.

## A forced merge or a larger divisor of the binary exponent

Suppose 5 is simple and supplied by the seed, so \(a=2m\) with \(m\)
odd and \(5\nmid m\). If \(7\mid m\), the factorisation
\(2^{14}+1=5\cdot29\cdot113\) forces the base 29. Since it is
\(-1\bmod5\), its exponent must be even. The binary valuation is
\(1+v_{29}(m/7)\), by lifting the exponent. If there is no odd supplier
of 29, then \(v_{29}(m/7)\) is odd, in particular \(29\mid m\).

Now \(2^{58}+1=5\cdot107367629\cdot536903681\). The base
\(107367629\) is \(-1\bmod5\) as well, so it must have even exponent.
If it has no odd supplier either, then \(v_{107367629}(m/29)\) is odd.
Consequently either one of these two specified seed bases also has an
odd supplier, or \(7\cdot29\cdot107367629=21795628687\) divides \(m\).
The replay certifies the two factorizations used here.

## When the unique supplier of simple 5 is odd

Suppose now that both 3 and 5 are simple and that \(a\not\equiv2\bmod4\).
The binary seed cannot supply 3 because 5 already does. Thus \(a\) is
even, and in this branch \(4\mid a\). Write \(x=p^e\) for the unique
odd row supplying 5 and \(c=v_2(x+1)\). Since it cannot also supply 3,
\(x\equiv1\pmod3\). Every other base congruent to \(2\bmod3\) apart
from 5 must have even exponent, or its successor would also hit 3.

As \(v_5(x+1)=1\), reduction modulo 3 gives
\[
  \sum_{r\equiv2\bmod3,\ r\ne5}v_r(x+1)\equiv c\pmod2.
\]
If \(c\) is odd, the supplier therefore forces another repeated row
with even exponent, downstream at a prime \(2\bmod3\). If \(c\) is
even, \(e\) is odd and \(c=v_2(p+1)\). For \(c=2\), \(p\equiv3\pmod8\)
and the order of 2 modulo \(p\) has 2-adic valuation one, by the
quadratic character of 2 and \(v_2(p-1)=1\). For even \(c\ge4\),
\(p\equiv7\pmod8\) and the order is odd. Neither order can supply
\(p\) from \(2^a+1\) with \(4\mid a\), so all copies of \(p\) must come
from upstream odd rows. In particular a simple supplier of 5 which
itself divides the binary seed must have odd \(c\) and force the
even-exponent downstream row. It is \(49\bmod120\), since the seed
requires \(p\equiv1\bmod8\), and \(p\equiv1\bmod3\) and
\(p\equiv-1\bmod5\). The least prime in that class is 409, whose
order for base 2 makes it ineligible at \(4\mid a\). The next prime
is 769. It occurs to valuation one in the seed at \(a=192\), and
\(769+1=2\cdot5\cdot7\cdot11\), displaying the forced repeated
downstream base 11 if 3 is simple.
