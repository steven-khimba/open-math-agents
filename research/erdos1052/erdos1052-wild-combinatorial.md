# Wild combinatorial experiments for transfer 243

These are obstruction/near-miss experiments, not a solution of Erdős 1052.

## 1. Seven terminals are locally possible with exactly five 3-charges

There is a one-root prime tree with terminal set

\[
  \{5,7,11,17,23,127,8191\}
\]

and root

\[
  r=313190174989,
  \qquad
  r+1=2\cdot5\cdot7\cdot11\cdot17\cdot23\cdot127\cdot8191.
\]

PARI/GP `isprime` returns 1 for every displayed node.  The terminal rows are

\[
5+1=2\cdot3,
\;7+1=2^3,
\;11+1=2^2\cdot3,
\;17+1=2\cdot3^2,
\;23+1=2^3\cdot3,
\;127+1=2^7,
\;8191+1=2^{13}.
\]

Thus the 3-adic row budget is exactly (1+1+2+1=5), all odd simple
children have unique suppliers, and there are seven terminals.  The dyadic
row cost is (U=31), and the forest abundance is

\[
   \frac{2^{31}3^5}{r}=1.666203374618403\ldots .
\]

It is not a binary group: the ledger would demand (a=U+7=38), but
(r\nmid 2^{38}+1).  This is a counterexample only to a proposed local
graph/charge proof of a six-terminal bound.

## 2. A much closer seven-terminal all-prime near miss

The following rows form a one-root prime tree.  PARI/GP `isprime` returned 1
for all 22 nodes.

```text
5+1 = 2*3
7+1 = 2^3
11+1 = 2^2*3
13+1 = 2*7
17+1 = 2*3^2
23+1 = 2^3*3
43+1 = 2^2*11
79+1 = 2^4*5
103+1 = 2^3*13
127+1 = 2^7
157+1 = 2*79
313+1 = 2*157
1087+1 = 2^6*17
1471+1 = 2^6*23
8191+1 = 2^13
210943+1 = 2^11*103
1048447+1 = 2^7*8191
12050431+1 = 2^13*1471
24100861+1 = 2*12050431
164102143+1 = 2^19*313
8588877823+1 = 2^13*1048447
85070712438629989940090808676830070657+1
  = 2*43*127*1087*210943*24100861*164102143*8588877823
```

Its terminals are again (5,7,11,17,23,127,8191).  Its exact budgets are
(V=5) and (U=119).  Writing its root as (R), its exact abundance is

\[
 A=\frac{2^{119}3^5}{R}
  =\frac{161501201487867278557812557824061865984}
  {85070712438629989940090808676830070657},
\]

and

\[
 \frac{243}{128}-A
 =\frac{29332140075900042059106989788323699}
 {10889051192144638712331623510634249044096}
 =2.693727815060714\ldots\times10^{-6}.
\]

The root row has (v_2(R+1)=1), as is necessary for every root when (a)
is even.  The global ledger would require (a=U+7=126), but

\[
 R-(2^{126}+1)=120708395374074247156818888017792.
\]

Hence this also fails precisely at the exact seed equation.  It shows that
seven terminals, exact local transfer, unique supply, primality, the correct
root 2-adic class, and fairly close abundance can occur together. Any uniform gap based only on these local conditions would have to be no larger than this example’s gap; a smaller positive gap is not ruled out.

For a (V=5) one-root forest, the seed has no factor 3, so (a) is even and
the seed equation would force (R=2^a+1) prime.  Therefore (a) must be a
power of two.  In particular the one-root subcase beyond the existing
(a\le80) check can survive only at Fermat exponents. Fermat primality is necessary but does not construct a forest; all other constraints remain.

## 3. Individual unary irrationality cannot close the two-tail escape

The power-of-two unary recurrence alone permits two individually irrational
abundances with rational product exactly (243/128).

For an irrational (x\in(0,1)), list the positions of its 1-bits as
(S_1<S_2<\cdots).  Given an odd (q_0), define

\[
 q_n=2^{S_n}\left(q_0-\sum_{i\le n}2^{-S_i}\right).
\]

Then every (q_n) is a positive odd integer and

\[
 q_{n+1}=2^{S_{n+1}-S_n}q_n-1,
 \qquad
 \prod_{n\ge0}(1+1/q_n)=\frac{q_0+1}{q_0-x}.
\]

Take two chains with initial values (q_0=5), (r_0=7), use the same
1-bit positions for both, and take limiting denominators

\[
 L_1=\frac{\sqrt{2129}-9}{9},
 \qquad
 L_2=L_1+2=\frac{\sqrt{2129}+9}{9}.
\]

They lie respectively in ((4,5)) and ((6,7)), and
(x=5-L_1=7-L_2\in(0,1)), so its binary 1-positions generate both
chains.  Their terms satisfy

\[
 r_n-q_n=2\cdot2^{S_n}.
\]

Moreover (q_n/2^{S_n}>L_1>4), so
(q_n<r_n<q_{n+1}).  The two integer tails are therefore disjoint.  Their
abundances are individually irrational, while

\[
 L_1L_2=\frac{2048}{81},
 \qquad
 \frac6{L_1}\frac8{L_2}=\frac{243}{128}.
\]

The generated integers quickly become composite (for example the first
chain begins (5,9,17,67,133,\ldots), the second
(7,13,25,99,197,\ldots)).  Thus this is not a prime-forest counterexample.
It rigorously shows that the remaining rational-product-of-tails case cannot
be eliminated from recurrence shape plus individual irrationality alone;
one must exploit primality (or some equivalent stronger arithmetic input).

## Failed global-bound hypotheses

* A fixed positive entropy/defect cost per terminal fails: an uncharged
  terminal (2^b-1) has Pratt defect (b-\log_2(2^b-1)), which tends to zero
  exponentially.
* The five units of 3-charge do not alone force a terminal cap of six: the first explicit tree above already has seven terminals. This example does not prove that the terminal count is unbounded.
* Near-target abundance plus valid local graph arithmetic is not enough: the
  second explicit tree satisfies both and misses only the exact seed balance.
