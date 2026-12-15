# Exact classification at binary-forest defect three

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect with \(a\ge1\). Let \(F\) be its canonical simple
binary forest, stopped at repeated odd bases, and put

\[
 V=|F|,
 \qquad
 \Delta=a+1-V.
\]

Then

\[
 \boxed{\Delta=3\quad\Longleftrightarrow\quad N=87360.} \tag{1}
\]

This continues the exact classification at \(\Delta\le2\) in
[`erdos1052-defect-two-classification-new.md`](erdos1052-defect-two-classification-new.md).
It classifies one further defect level only. It supplies no upper bound on
\(\Delta\) for a general unitary perfect number and therefore does not
prove the global binary-exponent conjecture.

## The four defect budgets

Let \(D\) be the complete odd transfer from the binary group to repeated
odd bases. Write

\[
 C=\sum_{p\in F}v_2(p+1),
 \qquad
 E=C-V,
 \qquad
 b=\lceil\log_2D\rceil,                              \tag{2}
\]

where \(b=0\) for \(D=1\). Exact binary cancellation gives

\[
 a+1=C+b,
 \qquad
 \Delta=E+b.                                         \tag{3}
\]

Since \(D\) is odd, \(\Delta=3\) leaves exactly

\[
 \boxed{
 (D,b,E)\in\{(1,0,3),(3,2,1),(5,3,0),(7,3,0)\}.
 }                                                     \tag{4}
\]

Indeed \(b=1\) would require an odd integer strictly between one and two.

Let \(M\) be the number of uncharged Mersenne-prime leaves, let \(B\) be
the odd branching excess, and put \(J=\Omega(D)\). The exact Pratt
identity is

\[
 B=J+M-\Omega_o(2^a+1).                              \tag{5}
\]

When \(D=1\), every seed prime is simple and occurs to the first power, so
\(\Omega_o(2^a+1)\) is the number \(r\) of forest roots. There are also no
residual odd rows: the residual abundance would be \(2^b/D=1\), while any
nonempty collection of odd prime-power rows has abundance strictly greater
than one.

## Transfer one: one Mersenne leaf is impossible

Take \((D,b,E)=(1,0,3)\). Every leaf is Mersenne. Its row is
\(2^c-1\), where \(c\) is prime, and it spends \(c-1\) units of \(E\).
Distinct leaves have distinct exponents. Thus there are either one or two
leaves; in the two-leaf case they are necessarily

\[
 3=2^2-1,
 \qquad
 7=2^3-1.                                             \tag{6}
\]

First suppose \(M=1\). Equation (5) gives \(r=1\) and \(B=0\), so the
forest is one path. For arbitrary positive row costs, unrolling its row
equations gives

\[
 z=2^C-Q,                                             \tag{7}
\]

where \(z\) is the root and \(Q\) is a sum of exactly \(V\) distinct
powers of two. The exponents in \(Q\) are the strictly increasing suffix
sums of the row costs, including zero. Here

\[
 C=a+1,
 \qquad
 V=a-2,
 \qquad
 z=2^a+1.
\]

Consequently (7) would require

\[
 Q=2^a-1.                                             \tag{8}
\]

The right side has binary popcount \(a\), whereas \(Q\) has exactly
\(V=a-2\) nonzero binary digits. This is impossible.

## Transfer one: the exhaustive two-leaf forests

Now suppose \(M=2\). The two leaves in (6) spend all three excess-cost
units, so every other row has cost one. Equation (5) permits only

\[
 (r,B)=(2,0)\quad\text{or}\quad(1,1).                \tag{9}
\]

A cost-one chain above 3 can contain only the root candidates 3 and 5,
because the next parent is 9. A cost-one chain above 7 can contain only 7
and 13, because the next parent is 25.

If \((r,B)=(2,0)\), the four possible root pairs are

| roots | \(V\) | \(a=V+2\) | root product | \(2^a+1\) |
|---|---:|---:|---:|---:|
| \(3,7\) | 2 | 4 | 21 | 17 |
| \(3,13\) | 3 | 5 | 39 | 33 |
| \(5,7\) | 3 | 5 | 35 | 33 |
| \(5,13\) | 4 | 6 | 65 | 65 |

Thus the unique two-root forest is

\[
 5\longrightarrow3,
 \qquad
 13\longrightarrow7,                                \tag{10}
\]

at \(a=6\).

If \((r,B)=(1,1)\), there is exactly one binary fork. Its two immediate
children are chosen from \(\{3,5\}\) and \(\{7,13\}\). The four possible
fork-row values \(2xy-1\) are

\[
 41,\quad77,\quad69,\quad129.                      \tag{11}
\]

The last three are composite. For the sole prime value 41, the next
cost-one trunk parent is 81, also composite. Hence 41 would have to be the
seed root. Its forest has \(V=3\), so \(a=5\), but
\(2^a+1=33\ne41\). No one-root fork closes.

The following exact Python snippet reproduces both finite tables without
external packages:

```python
from math import isqrt

def isprime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, isqrt(n) + 1))

arms3 = [(3, 1), (5, 2)]
arms7 = [(7, 1), (13, 2)]

for x, u in arms3:
    for y, v in arms7:
        a_two = u + v + 2
        fork = 2*x*y - 1
        a_fork = u + v + 3
        print("two", x, y, x*y, a_two, 2**a_two + 1)
        print("fork", x, y, fork, isprime(fork),
              a_fork, 2**a_fork + 1, 2*fork - 1)
```

Its two-root output has the unique equality \(5\cdot13=2^6+1\). Its fork
output is precisely (11), and records the composite next parent 81 above
the only prime fork 41.

## Transfer three: the marker popcount is impossible

Take \((D,b,E)=(3,2,1)\). A Mersenne leaf would have to spend the sole
excess unit, so it would be the simple row 3. But the transfer factor 3 is
the base of a repeated row; the same prime cannot be both simple and
repeated. Hence \(M=0\).

Equation (5) gives \(\Omega_o(2^a+1)=1\) and \(B=0\). The forest is one
path. Its leaf must consume the unique transfer copy of 3; in particular
the transfer cannot instead be direct from the seed. Exactly one row has
cost two and all others have cost one. Unrolling from the charged leaf
gives

\[
 z=3\cdot2^C-Q,                                      \tag{12}
\]

where \(Q\) again has exactly \(V\) distinct binary digits. Now

\[
 C=a-1,
 \qquad
 V=a-2,
 \qquad
 z=2^a+1.
\]

Equation (12) would therefore require

\[
 Q=2^{a-1}-1,                                        \tag{13}
\]

whose popcount is \(a-1\), not \(V=a-2\). This case is impossible.

## Transfers five and seven

Finally take \((D,b,E)=(5,3,0)\) or \((7,3,0)\). Every forest row has
cost one, so there is no Mersenne leaf. Since \(J=1\), equation (5) makes
any nonempty forest a single path with one root and no branching. The
transfer cannot be direct, because its sole copy is required at the
charged leaf. If there are \(V=a-2\) rows, the root is

\[
 z=1+2^V(D-1).                                       \tag{14}
\]

The seed equation \(z=2^a+1\) forces \(D-1=4\), hence \(D=5\). But its
putative leaf is \(2D-1=9\), which is composite. Thus neither transfer
has a nonempty forest.

For an empty forest, \(V=0\) and \(\Delta=3\) force \(a=2\). The seed is
then 5, so the only binary possibility is \(D=5\). It cannot extend to a
unitary perfect number, as follows.

The binary group has abundance \(5/4\). If 5 is repeated, its prime-power
value is at least \(25\), its abundance is at most \(26/25\), and its
dyadic cost is one. The other odd rows have total dyadic cost two.

* If there is one other row, its cost is two and its abundance is at most
  \(4/3\). The total abundance is at most

  \[
  \frac54\frac{26}{25}\frac43=\frac{26}{15}<2.      \tag{15}
  \]

* If there are two other rows, both have cost one. Their prime-power
  values are \(1\pmod4\), use distinct prime bases different from 5, and
  are therefore at least 9 and 13 in increasing order. The total abundance
  is at most

  \[
  \frac54\frac{26}{25}\frac{10}{9}\frac{14}{13}
  =\frac{14}{9}<2.                                   \tag{16}
  \]

Every odd row has positive dyadic cost, so these two cases are exhaustive.
Thus the empty \(D=5\) skeleton is also impossible.

## The surviving number and verification

The forest (10) has \(V=4\) at \(a=6\), so \(\Delta=7-4=3\). Since
\(D=1\), it contains every odd row, and gives

\[
 N=2^6\cdot3\cdot5\cdot7\cdot13=87360.
\]

Direct multiplication verifies the unitary-perfect identity:

\[
 (2^6+1)(3+1)(5+1)(7+1)(13+1)
 =2\cdot87360.                                       \tag{17}
\]

The same example appears in the finite census in
[`erdos1052-two-primary-chain-census.md`](erdos1052-two-primary-chain-census.md)
and its complete successor ledger is replayed by
[`erdos1052-exact-ledger-check.py`](erdos1052-exact-ledger-check.py).
Those finite checks verify the example; the exhaustive budget and forest
analysis above proves the defect-three classification (1).

Together with the prior defect-two classification, this identifies the
first four known unitary perfect numbers at defects one, two, and three.
It makes no claim about \(\Delta\ge4\), and in particular is not a global
classification of unitary perfect numbers.
