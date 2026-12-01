# Pratt entropy and exact low-abundance dyadic-cost packets

This note is scoped to the completely additive Pratt weights used in the
current Erdős 1052 work.  It does **not** prove finiteness of unitary perfect
numbers, and it does not say that the individual odd-prime weight equations
are redundant.  It identifies the exact content of one positive linear
combination of them and gives two certified arithmetic packets showing why
that combination cannot by itself bound the binary exponent.  The same
packets are then excluded from the full transfer-243 ledger by individual
Pratt-weight collisions; this gives a useful first opposite-neighbour bridge.

## 1. Exact entropy identity

Let the weights supplied by the Lean proof at commit
[`94f5b8f`](https://github.com/lefttosolve2/open-math-agents/blob/94f5b8fcbf08423f43719791f55666dbe39236bc/proofs/Erdos1052.erdos_1052.R2.H2.R4.H2.R3.H1.lean)
be denoted by \(W_r\), one for every prime \(r\).  They are completely
additive and satisfy

\[
 W_r(2)=[r=2],\qquad
 W_r(p)=[p=r]+W_r(p+1)\quad(p\text{ odd prime}).       \tag{1}
\]

Then every positive integer \(n\) satisfies the exact formula

\[
 \boxed{\quad
 W_2(n)-\log_2 n
   =\sum_{\substack{r\ge3\\r\ \text{prime}}}
       W_r(n)\log_2\!\left(1+\frac1r\right).
 \quad}                                                \tag{2}
\]

The sum is finite.  To prove (2), complete additivity reduces the claim to
prime \(n\).  It is zero at 2.  For an odd prime \(p\), every prime factor of
\(p+1\) is smaller than \(p\).  Induction using (1) gives

\[
\begin{aligned}
 \sum_{r\ge3}W_r(p)\log_2(1+1/r)
 &=\log_2(1+1/p)
   +\sum_{r\ge3}W_r(p+1)\log_2(1+1/r)\\
 &=\log_2(1+1/p)+W_2(p+1)-\log_2(p+1)\\
 &=W_2(p)-\log_2p.
\end{aligned}
\]

In particular, the proved domination \(n\le2^{W_2(n)}\) is the positivity
of this exact odd-prime entropy sum.  Formula (2) is stronger explanatory
information than the inequality, but is not a new independent constraint.

## 2. What the identity says in one binary simple forest

Use the binary-group identity and notation of
[the compressed supplier decomposition](erdos1052-compressed-suppliers.md).  If \(D\) is the odd
binary transfer, \(F\) the set of simple primes in its assigned forest, and
\(c=a-\lfloor\log_2D\rfloor\), then

\[
 (2^a+1)\prod_{p\in F}(p+1)
   =2^cD\prod_{p\in F}p.                              \tag{3}
\]

Applying (1) to (3) gives, for every odd prime \(r\),

\[
 W_r(2^a+1)=W_r(D)+[r\in F],                           \tag{4}
\]

while

\[
 W_2(2^a+1)=c+W_2(D).                                 \tag{5}
\]

Substitution of (4) and (5) into (2) gives exactly

\[
 \sum_{p\in F}\log_2(1+1/p)
 =\log_2\!\left(\frac{D}{2^{\lfloor\log_2D\rfloor}}
                  \frac1{1+2^{-a}}\right),            \tag{6}
\]

which is the ordinary forest-abundance equation.  Thus this particular
weighted sum of all the Pratt identities is precisely abundance.  The
individual equations (4), especially the coefficients restricted to 0 or 1
outside the transfer, still encode additional no-collision and exact-closure
information; (6) does not erase that information.

For \(D=3^5=243\), the transfer part of (2) is

\[
 5\log_2(4/3)=10-\log_2 243=2.075187\ldots .           \tag{7}
\]

The required seed excess is
\(3-\log_2(1+2^{-a})\).  The remaining simple-forest entropy is therefore

\[
 \log_2(243/128)-\log_2(1+2^{-a})
   =0.924812\ldots-o(1).                               \tag{8}
\]

This quantifies why the scalar equation \(W_2(2^a+1)=a+3\) need not become
coercive as \(a\) grows.

## 3. Exact low-entropy packets with large dyadic cost

Suppose

\[
 M=2^t-1,\qquad q=2M-1=2^{t+1}-3                     \tag{9}
\]

are both prime.  If a simple seed factor \(q\) has no additional incoming
supply, its simple successor arm is

\[
 q\longrightarrow M,\qquad q+1=2M,\quad M+1=2^t.     \tag{10}
\]

It consumes \(1+t\) units of dyadic cost, but its log-abundance is only

\[
 \log_2(1+1/q)+\log_2(1+1/M)
   =t+1-\log_2q.                                      \tag{11}
\]

This is asymptotic to \(3/(2^{t+1}\log 2)\), exponentially small in its
cost.  If additionally \({\rm ord}_q(2)=q-1\), then

\[
 q\mid 2^a+1
 \quad\Longleftrightarrow\quad
 a\equiv(q-1)/2\pmod{q-1}.                            \tag{12}
\]

There are two useful certified examples whose Pratt trees avoid 3, 31 and
61 entirely:

| \(t\) | \(q\) | \(M\) | \({\rm ord}_q(2)\) | entropy in (11) |
|---:|---:|---:|---:|---:|
| 13 | 16,381 | 8,191 | 16,380 | 0.0002641895... |
| 19 | 1,048,573 | 524,287 | 1,048,572 | 0.0000041276... |

PARI/GP Pocklington--Lehmer N-1 certificates validate all four primes.  Exact order
computations give the orders in the table.  In each case
\(2^{(q-1)/2}\not\equiv-1\pmod{q^2}\), so the seed valuation is one whenever
the odd multiplier in (12) is not divisible by \(q\).

At the level of seed divisibility alone, the two congruences are
simultaneously realised by

\[
 a_0=2\,\operatorname{lcm}(2^{12}-1,2^{18}-1)
    =34,078,590.                                      \tag{13}
\]

Indeed \(a_0/8190=4161\) and \(a_0/524286=65\), both odd and coprime to
their corresponding \(q\).  Hence both \(q\)'s divide \(2^{a_0}+1\) exactly
once.  The same is true for infinitely many odd multiples of \(a_0\) that
avoid the two \(q\)'s.  This verifies only the displayed seed divisibility;
it does **not** make either arm compatible with the full transfer-243 ledger.

In fact, both examples are globally excluded in that ledger.  The existing
infinite Pratt sieve proves that

\[
 a\equiv10\pmod {20}\quad\hbox{or}\quad
 a\equiv14\pmod {28}                                 \tag{14}
\]

is impossible: the first class contains \(2^{10}+1=5^2\cdot41\), causing
duplicate 5-weight, and the second contains \(2^{14}+1\), whose Pratt trees
give three copies of 5.  For \(q=16381\), every seed exponent in (12) is an
odd multiple of 8190, and

\[
 8190=10\cdot819=14\cdot585.
\]

For \(q=1048573\), every such exponent is an odd multiple of 524286, and

\[
 524286=14\cdot37449.
\]

Thus the first packet lies in both forbidden progressions and the second
lies in the second one.  In particular
\(a_0\equiv10\pmod {20}\) and \(a_0\equiv14\pmod {28}\).  The packets are
examples of low entropy, but not surviving transfer-243 escape packets.

This calculation generalises.  Under (9) and the full-order hypothesis,
put \(h=(q-1)/2=2(2^{t-1}-1)\).  Every admissible seed exponent is an odd
multiple of \(h\).

* If \(t\equiv1\pmod4\), then \(5\mid2^{t-1}-1\), so \(h/10\) is odd and
  every admissible \(a\) is \(10\bmod20\).
* If \(t\equiv1\pmod3\), then \(7\mid2^{t-1}-1\), so \(h/14\) is odd and
  every admissible \(a\) is \(14\bmod28\).

If \(M=2^t-1\) is prime and \(t>3\), then \(t\) is an odd prime.  Therefore
any full-order double-Mersenne arm that survives these two transfer-243
collisions must satisfy the necessary condition

\[
                         \boxed{t\equiv11\pmod {12}}. \tag{15}
\]

This is only a restriction on one precise terminal-arm shape, not an
exclusion of all terminal Mersenne arms.

Run the standalone replay:

```sh
python3 erdos1052-pratt-entropy-dust-replay.py
```

## 4. Consequence for the proof strategy

The useful general bridge is an opposite-neighbour theorem.  The Pratt
recursion controls factors of \(q+1\), whereas membership
\(q\mid2^a+1\) controls the order of 2 through \(q-1\).  The two arms above
have negligible entropy and their *own* Pratt trees have zero 3-, 31- and
61-weight, but their forced seed exponents contain smaller divisor layers
that violate the no-duplicate condition.  Equations (14)--(15) are a
successful instance of coupling the two neighbours.

A route capable of closing the \(D=243\) branch therefore has to use one of
the following genuinely extra inputs:

1. extend the order/divisor-layer coupling behind (15) to every possible
   low-entropy \(q+1\) tree, not just the two-node arm (10);
2. prove that only boundedly many low-entropy terminal arms can occur in a
   single factorisation of \(2^a+1\); or
3. combine their exact seed congruences with the remaining high-entropy
   part of the forest, rather than adding only finitely many further
   \(W_r\) tests.

This dovetails with `erdos1052-fixed-transfer-dichotomy.md`: the first
escape there is an unbounded supply of Mersenne-prime terminal rows, and
(9)--(12) give exact finite arithmetic packets of precisely that type.
