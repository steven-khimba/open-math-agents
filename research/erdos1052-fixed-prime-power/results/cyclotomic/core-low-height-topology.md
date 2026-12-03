# A factorization-free descent restriction for the lowest core heights

Put \(e=2^s m\) with \(m\) positive odd, and \(N=(q^e+1)/2\).
Consider a fixed-core
witness and the ordinary supplier forest of the core seed.
The seed is squarefree away from 2 by the valuation balance,
and its odd prime factors are roots of this forest. Thus the
product of the ordinary roots is \(N\). Each root \(p\) obeys
\(p\equiv1\bmod2^{s+1}\) because \(q^m\) has order \(2^{s+1}\)
modulo \(p\).

Let \(\lambda\) be an odd prime with full order \(\lambda-1\)
for 2, and assume \(\lambda-2\le s\) and
\(N\not\equiv0,1\bmod\lambda\). At least one root
\(p\not\equiv1\bmod\lambda\) exists. If its descent is
uncharged and unary for the first \(\lambda-2\) shifts,
the successive ordinary vertices are
\[
  p_i=1+2^{-i}(p-1),\qquad 0\le i\le\lambda-2.
\]
At step \(i<\lambda-2\), the current vertex is \(1\bmod4\)
by the root congruence, so its dyadic shift valuation is one.
The only permitted odd factor of its shift is that one ordinary
child, which gives the displayed formula.

Since 2 is primitive modulo \(\lambda\), one of the
\(\lambda-1\) values \(p_i\) is a multiple of \(\lambda\).
Primality would imply \(p_i=\lambda\) and
\(p=1+2^i(\lambda-1)\). The replay tests every such possible
root compatible with its required dyadic congruence and
rules out its divisibility into \(q^e+1\).
Therefore this root must encounter a charged shift or a
fork by depth \(\lambda-3\). A charge-free vertex without an
ordinary child cannot terminate the descent early, since its
dyadic valuation is one and that would give \(p_i=1\).

| \(q\) | \(s\) | \(\lambda\) | \(N\bmod\lambda\) at \(m=1\) | Required condition | Event depth at most |
|--:|--:|--:|--:|:--|--:|
| 17 | 9 | 11 | 2 | \(5\nmid m\) | 8 |
| 17 | 10 | 11 | 5 | \(5\nmid m\) | 8 |
| 23 | 11 | 13 | 5 | \(3\nmid m\) | 10 |
| 41 | 20 | 11 | 2 | \(5\nmid m\) | 8 |
| 41 | 20 | 13 | 2 | \(3\nmid m\) | 10 |
| 41 | 20 | 19 | 3 | \(3\nmid m\) | 16 |

The arithmetic check uses the finite period of \(q^{2^s}\)
modulo \(\lambda\) and modulo each exceptional prime root.
It covers every indicated odd cofactor. The necessary
conditions on \(m\) already follow from the
[odd-cofactor certificates](odd-core-cofactor-exclusions.md)
at each of these heights, apart from the \(\lambda=11\)
test for the 41 core. Even there the other two tests apply
to every cofactor surviving the certificates.

In R1, the binary prime 5 supplies ordinary 3, so every
ordinary prime in the core forest is \(1\bmod3\). At the
first exceptional vertex on one of these descents, the
dyadic shift valuation is still one. If its charge \(j\) is
positive, reducing \(p_i+1=2q^jD\) modulo three shows that
\(j\) is even for \(q\equiv2\bmod3\), since all ordinary
children in \(D\) are \(1\bmod3\). Every row here has
that residue for \(q\). If less than two units of core charge are available,
there is necessarily a fork by the stated depth. This
includes the small-charge core lanes without requiring an
actual factorization of \(q^e+1\).

For \(q=41\) and \(m=1\), if exactly one root fails to be 1 modulo
at least one of the tested moduli, its residues are forced to
be \(2\bmod11\), \(2\bmod13\), and \(3\bmod19\).
Otherwise these tests identify separate root origins.
The charged-or-forked cases remain to be resolved.

    python3 check_core_low_height_topology.py

[Exact residue replay](core-low-height-topology.out).

## The 41 core with at most two units of charge

Assume R1, \(s=20\), and a surviving odd cofactor \(m\).
The modulus-13 test provides a root whose first charged
shift or fork occurs at depth \(i\le10\). If it is a charged
shift under the charge cap two, it spends exactly two units.
The vertex cannot itself be an ordinary leaf. Its shift
valuation is one, so a charged leaf there would be
\(2\cdot41^2-1\), which is not 1 modulo \(2^{11}\).
The actual vertex is 1 modulo \(2^{21-i}\).

If the charged vertex has one ordinary child \(r\), then
\(r\equiv41^{-2}\bmod2^{20-i}\). No charge remains.
As long as the subsequent descent stays unary, its dyadic
shift valuations are successively \(1,1,1,4\). The replay
checks the four valuations from the indicated residue for
every \(0\le i\le10\). The first three unit-shift vertices
cannot be ordinary leaves. At the fourth vertex, valuation
four is impossible even with several children, since all
ordinary primes of this packet are \(1\bmod3\) and its
charge is zero. Consequently the core must have a fork
at depth at most \(i+3\le13\).

## Exact shallow shapes at the smallest fixed exponents

At \(17^{512}\) and \(23^{2048}\) in R1 with at most one
unit of core charge, the forced early fork cannot be binary
with both child subtrees made of uncharged unit shifts down
to their leaves. The unit runs may have any length and one
leaf may carry the available charge. The branching vertex
is uncharged since its shift valuation is one and its
charge is even.

There is also a test that applies with at most 64 units of
core charge, at \(17^{512},17^{1024},23^{2048}\). The
first exceptional vertex on the forced descent cannot be
a charged leaf. If it is charged and unary, its child
cannot consist of an arbitrarily long run of uncharged
unit shifts down to a leaf. It must branch or contain a nonunit or charged
nonleaf shift below that first charged vertex.

The replay uses \(N=(q^e+1)/2\) without factoring it.
Every leaf is \(2^bq^j-1\), with \(b+j\) odd in R1.
When \(j=0\), its exponent must be prime. A neutral unit
step upward is \(u\mapsto2u-1\). The replay extends
each candidate leaf under this map until the candidate
exceeds \(N\) or fails a necessary residue or primality
test. These bounds cover runs of any length, including
an arm of length zero. It rejects 3 and 5, which have
their suppliers already on the binary side.

At depth \(i\), an exceptional vertex with odd shift
part \(D\) equals \(2D-1\). The seed root above it is
\(1+2^{i+1}(D-1)\). For a neutral binary fork, \(D\)
is the product of two distinct arm roots. For a charged
terminal, \(D=q^j\), and for a charged unary vertex it
is \(q^j\) times the arm root. The marked root must be
1 modulo \(2^{s+1}\) and cannot be 1 modulo the tested
\(\lambda\). For each candidate satisfying those
conditions and at most \(N\), the replay checks whether
it divides \(N\) exactly. No surviving tested shape
is a divisor. The residue and primality screens only
remove candidates that cannot occur in an actual witness.

```sh
GMP_DIR=$(brew --prefix gmp)
c++ -O3 -std=c++17 -I"$GMP_DIR/include" -L"$GMP_DIR/lib" \
    check_core_low_height_shapes.cpp -lgmpxx -lgmp -o /tmp/core-low-shapes

/tmp/core-low-shapes 17 9 11 8 1 fork
/tmp/core-low-shapes 23 11 13 10 1 fork
/tmp/core-low-shapes 17 9 11 8 64 charged
/tmp/core-low-shapes 17 10 11 8 64 charged
/tmp/core-low-shapes 23 11 13 10 64 charged
```

[Exact shape replay output](core-low-height-shapes.out).
