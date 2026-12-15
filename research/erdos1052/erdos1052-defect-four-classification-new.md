# The binary-forest defect four case is empty

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be a unitary perfect number with \(a\ge1\). Let \(F\) be its canonical
simple binary forest, stopped at repeated odd bases, and put

\[
 V=|F|,\qquad \Delta=a+1-V.
\]

Then

\[
 \boxed{\Delta\ne4.}                                \tag{1}
\]

Together with
[`erdos1052-defect-two-classification-new.md`](erdos1052-defect-two-classification-new.md)
and
[`erdos1052-defect-three-classification-new.md`](erdos1052-defect-three-classification-new.md),
this says that the unitary perfect numbers of defect at most four are
exactly \(6,60,90,87360\). It does **not** bound the defect of a general
unitary perfect number and therefore does not prove the global
binary-exponent conjecture.

## The four budgets and the two transfer parts

Write the complete odd transfer to repeated bases as \(D=D_0D_1\), where
\(D_0\) is supplied directly by the binary seed \(2^a+1\), and \(D_1\)
is supplied by rows of \(F\). Put

\[
 C=\sum_{p\in F}v_2(p+1),\qquad
 E=C-V,\qquad b=\lceil\log_2D\rceil,                \tag{2}
\]

with \(b=0\) when \(D=1\). Exact binary cancellation gives

\[
 a+1=C+b,\qquad \Delta=E+b.                         \tag{3}
\]

Consequently \(\Delta=4\) leaves exactly

\[
\begin{array}{c|c|c}
D&b&E\\ \hline
1&0&4\\
3&2&2\\
5,7&3&1\\
9,11,13,15&4&0.
\end{array}                                         \tag{4}
\]

Let \(r\) be the number of simple seed roots, let \(M\) be the number of
uncharged Mersenne leaves, let \(J_1=\Omega(D_1)\), and define

\[
 B=\sum_{p\in F:\,\Omega_o(p+1)>0}
       \bigl(\Omega_o(p+1)-1\bigr).
\]

Counting odd factors in all forest rows gives

\[
 \boxed{B=J_1+M-r.}                                 \tag{5}
\]

The seed and residual identities are

\[
 2^a+1=D_0\prod_{z\text{ seed root}}z,              \tag{6}
\]

and

\[
 D\prod_{x\text{ residual}}(x+1)
   =2^b\prod_{x\text{ residual}}x.                 \tag{7}
\]

Thus the residual rows have total dyadic cost \(b\) and abundance
\(2^b/D\). Distinct rows use distinct prime bases, and a simple base in
\(F\) cannot also be a residual repeated base.

## Transfer one

Take \((D,b,E)=(1,0,4)\). There are no residual rows, since their
abundance in (7) would have to be one. If \(F\) were empty, (6) would say
\(2^a+1=1\), so \(F\) is nonempty. Every leaf is a Mersenne-prime row.
The possible leaf values and excess costs are

\[
 3=2^2-1\ (1),\qquad7=2^3-1\ (2),\qquad31=2^5-1\ (4). \tag{8}
\]

Thus the leaf set is \(\{3\},\{7\},\{31\}\), or \(\{3,7\}\).

If there is one leaf, (5) gives one root and no branch, so the forest is
one path. Unrolling arbitrary positive row costs on this path gives

\[
 z=2^C-Q,                                           \tag{9}
\]

where \(z\) is the root and \(Q\) is a sum of exactly \(V\) distinct
powers of two. Here \(C=a+1\), \(V=a-3\), and \(z=2^a+1\). Equation (9)
would force \(Q=2^a-1\), whose binary popcount is \(a\), not \(a-3\).
Hence a one-leaf forest is impossible.

It remains to use the leaves 3 and 7. They spend three excess units, so
exactly one other excess unit remains. Equation (5) permits either two
unbranched roots or one root with one binary fork. With no excess on an
arm, the possible arm tops are \(3,5\) and \(7,13\), because the next
unit-cost parents are 9 and 25. If the remaining excess is placed on the
3-arm, its possible tops are

\[
 11,19,37,73.                                       \tag{10}
\]

Indeed \(4\cdot3-1=11\), while the alternative prefix gives
\(3\leftarrow5\leftarrow19\leftarrow37\leftarrow73\), after which
145 is composite. There is no corresponding 7-arm: the forced cost-two
parents are 27 and, after the unit prefix through 13, 51.

For two roots, the eight exhaustive possibilities are

| roots | \(V\) | \(a=V+3\) | product | \(2^a+1\) |
|---|---:|---:|---:|---:|
| \(11,7\) | 3 | 6 | 77 | 65 |
| \(11,13\) | 4 | 7 | 143 | 129 |
| \(19,7\) | 4 | 7 | 133 | 129 |
| \(19,13\) | 5 | 8 | 247 | 257 |
| \(37,7\) | 5 | 8 | 259 | 257 |
| \(37,13\) | 6 | 9 | 481 | 513 |
| \(73,7\) | 6 | 9 | 511 | 513 |
| \(73,13\) | 7 | 10 | 949 | 1025 |

For one fork, the remaining excess can occur above the fork, at the fork,
or on one of the two arms.

* Above the fork, the only prime unit-cost merge is
  \(2\cdot3\cdot7-1=41\). Its unit parent is 81, so the cost-two row must
  be immediate: \(4\cdot41-1=163\). The next unit parent is 325.
* At the fork, the four cost-two merges are \(83,155,139,259\). Only 83
  and 139 are prime. The unit parent of 83 is 165; above 139 one obtains
  277 and then \(553=7\cdot79\).
* On the 3-arm, merging the four tops in (10) with 7 and 13 gives
  \(153,285,265,493,517,961,1021,1897\). Only 1021 is prime, and its next
  unit parent is \(2041=13\cdot157\).
* The 7-arm case is empty by the calculation following (10).

For reference, the composite merge certificates in the third item are
\(153=9\cdot17\), \(285=15\cdot19\), \(265=5\cdot53\),
\(493=17\cdot29\), \(517=11\cdot47\), \(961=31^2\), and
\(1897=7\cdot271\); trial division through 31 verifies that 1021 is prime.

The complete one-fork candidates are therefore

| root | \(V\) | \(a=V+3\) | \(2^a+1\) |
|---:|---:|---:|---:|
| 163 | 4 | 7 | 129 |
| 83 | 3 | 6 | 65 |
| 139 | 4 | 7 | 129 |
| 277 | 5 | 8 | 257 |
| 1021 | 7 | 10 | 1025 |

No root in this table is the required seed. This excludes \(D=1\).

## Transfer three

Now take \((D,b,E)=(3,2,2)\).

First suppose the transfer is direct: \((D_0,D_1)=(3,1)\). If \(F\) is
empty, then \(a=3\), but (6) would give \(9=D_0=3\). All leaves in a
nonempty forest are uncharged, while the repeated base 3 cannot also be
simple. The only possible leaf is consequently 7, which spends both
excess units. Equation (5) gives one unbranched path. Its roots can only
be 7 and 13, and

\[
 3\cdot7\ne2^4+1,\qquad3\cdot13\ne2^5+1.            \tag{11}
\]

Now suppose the transfer is indirect: \((D_0,D_1)=(1,3)\). A Mersenne
leaf can only be 7.

If there is no Mersenne leaf, (5) gives one unbranched path whose leaf
consumes the unique transfer copy of 3. Unrolling from that charged leaf
gives

\[
 z=3\cdot2^C-Q,                                     \tag{12}
\]

where \(Q\) has exactly \(V\) distinct binary digits. Since
\(C=a-1\), \(V=a-3\), and \(z=2^a+1\), equation (12) requires
\(Q=2^{a-1}-1\). The right side has \(a-1\) binary digits, rather than
\(V=a-3\), a contradiction.

If there is a Mersenne leaf, it is 7 and spends both excess units. Every
other row has cost one. There are two structural possibilities.

* If the transfer copy of 3 is emitted internally, the only prime charged
  parent is \(2\cdot3\cdot7-1=41\); using the possible top 13 gives the
  composite 77, and the next unit parent above 41 is 81. The forest
  \(\{41,7\}\) has \(V=2,a=5\), but its root is not the seed 33.
* If the transfer is emitted at the charged leaf 5, the two leaves are 5
  and 7. The two-root forests are \(\{5,7\}\), with product
  \(35\ne33\), and \(\{5,13,7\}\), with product \(65=2^6+1\). The
  possible fork rows are the composites 69 and 129.

Only the latter two-root forest survives binary closure. Its residual
rows have abundance \(4/3\) by (7), and include \(X=3^e\) with \(e\ge2\).
If \(e\) is odd, then \(v_2(X+1)=2\), so there are no other residual
rows; the equation \(3(X+1)=4X\) forces \(X=3\), a contradiction. If
\(e\) is even, then \(v_2(X+1)=1\), and exactly one cost-one row \(Y\)
remains. The residual equation becomes

\[
 3(X+1)(Y+1)=4XY
 \quad\Longleftrightarrow\quad
 (X-3)(Y-3)=12.                                     \tag{13}
\]

Since \(X\ge9\), this forces \((X,Y)=(9,5)\), but 5 is already a simple
base in the forest. Thus \(D=3\) is impossible.

## Transfers five and seven

Take \(D\in\{5,7\}\), so \(b=3,E=1\). Exactly one forest row has cost
two and every other forest row has cost one.

If the transfer is direct, an empty forest has \(a=3,S=9\), contradicting
\(S=D_0\in\{5,7\}\). Every leaf of a nonempty forest is uncharged. It
must therefore be the single path ending at the Mersenne leaf 3; its roots
can only be 3 and 5. The four seed products are

\[
 5\cdot3=15,\quad5\cdot5=25,\quad
 7\cdot3=21,\quad7\cdot5=35,                       \tag{14}
\]

where the required seeds, in the same order, are \(17,33,17,33\).

It remains to take \(D_0=1,D_1=D\). If there is no Mersenne leaf, the
forest is a single path ending at a charged leaf. A cost-one charged leaf
would be \(2D-1\), and a cost-two charged leaf would be \(4D-1\). Thus

\[
\begin{array}{c|cc}
D&\text{cost one}&\text{cost two}\\ \hline
5&9&19\\
7&13&27.
\end{array}                                         \tag{15}
\]

Only 19 and 13 are prime. From 19 the unit chain gives \(19,37,73\) and
then 145; none of these roots equals its required seed \(17,33,65\).
From 13 the unit parent is already the composite 25, while its required
cost-two parent is the composite 51. Hence this case is empty.

If there is a Mersenne leaf, it is 3 and consumes the unique excess unit;
the charged row therefore has cost one. When it is internal, its child
can only be 3 or 5. The forced charged parents are

\[
 2\cdot5\cdot3-1=29,
 \quad2\cdot5\cdot5-1=49,
 \quad2\cdot7\cdot3-1=41,
 \quad2\cdot7\cdot5-1=69.                          \tag{16}
\]

The prime candidates 29 and 41 have composite unit parents 57 and 81,
and neither equals the required seed 33.

The remaining possibility is a charged leaf. For \(D=5\) it is the
composite 9. For \(D=7\) it is 13. The leaves are then 3 and 13. A
fork would be 77 or 129, both composite. With two roots the products are
39 and 65, of which only

\[
 5\longrightarrow3,\qquad13\longrightarrow7        \tag{17}
\]

closes at \(a=6\).

This binary skeleton still cannot complete to a unitary perfect number.
The binary and simple rows have abundance

\[
 \frac{65}{64}\frac43\frac65\frac{14}{13}=\frac74,
\]

so the residual rows must have abundance \(8/7\) and total dyadic cost
three. They include \(X=7^e\), \(e\ge2\).

If \(e\) is odd, then \(e\ge3\) and \(X\) itself has dyadic cost three.
But \(X+1\) is not divisible by 7 and the transfer supplies only one copy
of 7, so another row must supply at least one of the remaining denominator
copies of 7. That row has positive dyadic cost, exceeding the total budget.

If \(e\) is even, then \(X\ge49\), its cost is one, and its abundance is
at most \(50/49\). Two dyadic units remain. If they are spent by one row,
its abundance is at most \(12/11\): a cost-two prime-power row has odd
exponent, base \(3\pmod8\), and smallest available base at least 11. If
the units are spent by two cost-one rows, an even exponent gives a value
at least \(11^2\), whose abundance is less than \(30/29\). An odd
exponent forces its base to be \(1\pmod4\). Since the bases 3,5,7,13 are
unavailable, the first two possible such bases are at least 17 and 29.
Thus the two largest possible abundance bounds are \(18/17\) and
\(30/29\).
Therefore the residual abundance is at most

\[
 \frac{50}{49}
 \max\left\{\frac{12}{11},\frac{18}{17}\frac{30}{29}\right\}
 =\frac{27000}{24157}<\frac87.                     \tag{18}
\]

This excludes the last \(D=7\) skeleton.

## Transfers between eight and sixteen

Finally take \(E=0\) and

\[
 D\in\{9,11,13,15\}.
\]

Every forest row has cost one, and every forest leaf is charged. Since
\(\Omega(D)\le2\), it is enough to classify \(J_1=0,1,2\).

If \(J_1=0\), the forest is empty. Then \(V=0,a=3\), and (6) leaves only

\[
 (a,F,D)=(3,\varnothing,9).                         \tag{19}
\]

If \(J_1=1\), the forest is one unbranched chain with a single charged
leaf carrying a prime packet \(q\), and \(D_0=D/q\). If it has \(V\ge1\)
rows, its root is

\[
 z=1+2^V(q-1).
\]

Substitution into \(D_0z=2^{V+3}+1\) gives

\[
 2^V\bigl(8-D_0(q-1)\bigr)=D_0-1.                 \tag{20}
\]

For \(D=11,13\), one has \(D_0=1\), which would require \(q-1=8\).
For \(D=9\), the allocation \((D_0,q)=(3,3)\) forces \(V=0\). For
\(D=15\), the allocations \((5,3)\) and \((3,5)\) make the bracket in
(20) negative. Hence no nonempty forest occurs here.

If \(J_1=2\), necessarily \(D_0=1\) and \(D\in\{9,15\}\). With one
leaf, the two transfer copies can be placed together at the leaf or split
between two rows of its unary path.

* For \(D=9\), a combined packet gives the leaf 17, whose unit parent 33
  is composite. This yields the seed-compatible skeleton
  \((a,F,D)=(4,\{17\},9)\). Splitting the packets gives
  \(29\longrightarrow5\), followed by the composite 57; its root 29 does
  not equal the required seed 33.
* For \(D=15\), a combined packet gives 29 and then the composite 57, but
  already misses the seed 17. Splitting the packets gives either the
  composite leaf 9 or the forced parent \(49\longrightarrow5\), also
  composite.

With two leaves, \(D=9\) would require two copies of the same simple leaf
5, while \(D=15\) requires the composite leaf 9. Thus (19) and

\[
 (a,F,D)=(4,\{17\},9)                               \tag{21}
\]

are the only binary skeletons in the \(E=0\) regime.

Both skeletons require a residual row \(X=3^e\), \(e\ge2\), and residual
abundance \(16/9\). If \(e\) is odd, then \(X\ge27\), its dyadic cost is
two, and at most two other rows remain. Even allowing the two smallest
distinct-base values 5 and 7, the abundance is at most

\[
 \frac{28}{27}\frac65\frac87=\frac{64}{45}<\frac{16}{9}. \tag{22}
\]

If \(e\) is even, then \(X\ge9\), its cost is one, and at most three
other rows remain. Ignoring their cost congruences and allowing the three
smallest distinct-base values 5,7,11 gives

\[
 \frac{10}{9}\frac65\frac87\frac{12}{11}
 =\frac{128}{77}<\frac{16}{9}.                     \tag{23}
\]

Equations (22) and (23) exclude both residual completions. All four
budgets in (4) are now impossible, proving (1).

The exact finite path tables, fork candidates, and rational comparisons
are independently replayed by
[`erdos1052-defect-four-replay.py`](erdos1052-defect-four-replay.py).
That script checks the arithmetic only; the exhaustive structural
reduction is the written proof above.
