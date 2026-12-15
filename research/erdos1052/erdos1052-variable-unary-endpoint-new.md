# Variable-cost unary chains above one repeated endpoint

This note records local restrictions on a pure binary unary chain above
an endpoint that supplies a fixed odd prime. It also gives a checked
finite example showing that the restrictions do not themselves produce
a contradiction. Nothing here constructs, or proves the existence of,
a unitary perfect number.

Let $q$ be an odd prime, let $x_0,\ldots,x_n$ be odd primes, with
$n\ge1$, and suppose

\[
 q\mid x_0+1,
 \qquad
 x_i=2^{c_i}x_{i-1}-1\quad(1\le i\le n),
 \qquad c_i\ge1.                                      \tag{1}
\]

Thus the chain is read upwards from the endpoint $x_0$ to $x_n$.
The equations in (1) are pure: the odd part of $x_i+1$ is exactly
the preceding simple child $x_{i-1}$. Repeated or additional simple
output at an interior row would require a different recurrence.

## The endpoint residue automaton

Put

\[
 r=\operatorname{ord}_q(2),\qquad s_i=x_i\pmod q.
\]

Since $q\mid x_0+1$, and $q,x_0$ are odd primes, $x_0+1$ is an
even multiple of $q$. Hence $x_0\ge2q-1>q$. The values in (1)
strictly increase, so every $x_i>q$. Primality therefore requires

\[
 s_0=-1,\qquad
 s_i=2^{c_i}s_{i-1}-1\ne0\pmod q.                    \tag{2}
\]

This is a finite directed automaton on $\mathbf F_q^\times$. Its
transition at step $i$ depends only on $c_i\bmod r$. It is important
not to infer that this automaton is acyclic. If a specified set of
cost classes gives an acyclic reachable subgraph from $-1$, then it
gives a finite residue bound on the chain. A reachable cycle, however,
gives arbitrarily long *residue-admissible words*, not arbitrarily long
prime chains.

There is an exact bound when all costs lie in one class. Suppose

\[
 c_i\equiv c\pmod r\quad(1\le i\le n),
 \qquad K=2^c\pmod q.
\]

If $K\ne1$, iteration of $f(s)=Ks-1$ from $s_0=-1$ gives

\[
 s_i=\frac{1-K^{i+1}}{K-1}.                          \tag{3}
\]

Writing $d=\operatorname{ord}_q(K)$, the first zero state is
$s_{d-1}$. It would make $x_{d-1}>q$ composite. Consequently

\[
 \boxed{\ n\le \operatorname{ord}_q(K)-2\ }
 \qquad(K\ne1).                                      \tag{4}
\]

The class $K=1$ must be treated separately. Here

\[
 s_i=-1-i\pmod q,
\]

whose first zero is $s_{q-1}$. Therefore

\[
 \boxed{\ n\le q-2\ }
 \qquad(K=1).                                         \tag{5}
\]

These are bounds only for a single common class modulo $r$. They
need not survive switching between classes.

### The exact parity pattern at $q=3$

For $q=3$, $s_0=-1=2$. If $c_1$ were odd, then

\[
 s_1=2s_0-1=0\pmod3,
\]

which is impossible. Thus $c_1$ is even, and then $s_1=1$.
At every later step, an even cost sends $1$ to zero, while an odd
cost sends $1$ back to $1$. Hence

\[
 \boxed{\ c_1\text{ is even, and }c_i\text{ is odd for every }i\ge2.\ }
                                                               \tag{6}
\]

This also displays the cycle that prevents a general automaton bound:
after one even-cost step, the nonzero state $1$ has an odd-cost
self-loop. In contrast, restricting every cost to the even class
gives at most one edge by (5), and restricting every cost to the odd
class permits no first edge by (4).

## A seed marker forces a unit-cost suffix

Assume in addition that the top prime is a binary seed root,

\[
 z=x_n\mid2^a+1,
 \qquad t=v_2(a),
 \qquad C=\sum_{i=1}^n c_i.                           \tag{7}
\]

The order of $2$ modulo $z$ divides $2a$ but not $a$, so its
2-adic valuation is $t+1$. In particular

\[
 z\equiv1\pmod {2^{t+1}}.                            \tag{8}
\]

Expanding (1) gives the exact marker identity

\[
 z=2^C x_0-T,\qquad
 T=\sum_{j=0}^{n-1}2^{u_j},                          \tag{9}
\]

where

\[
 u_0=0,\qquad
 u_j=c_n+c_{n-1}+\cdots+c_{n-j+1}\quad(1\le j<n).
\]

Thus (9) also covers $n=1$, when $T=1$. The marker positions satisfy

\[
 0=u_0<u_1<\cdots<u_{n-1}<C.
\]

Put $m=\min(C,t+1)$. Equations (8)--(9) give

\[
 T\equiv-1\pmod {2^m}.                               \tag{10}
\]

Below $2^m$, the sum has distinct binary marker bits and no carries.
Congruence (10) therefore forces its marker positions below $m$ to be
exactly

\[
 0,1,\ldots,m-1.
\]

It follows that

\[
 n\ge m,\qquad
 c_n=c_{n-1}=\cdots=c_{n-m+2}=1,                     \tag{11}
\]

where the asserted list of costs is empty when $m=1$. There are two
useful forms.

1. If $C\le t+1$, then $m=C$. Since $n\le C$ as every cost is
   positive, (11) forces $n=C$ and every $c_i=1$. This recovers
   the short-path congruence in
   [Primitive roots and attenuation of pure returning paths](erdos1052-primitive-relays.md#a-pure-unary-path-above-the-terminal).
2. If the costs are not all one, then necessarily

   \[
   C>t+1,\qquad n\ge t+1,\qquad
   c_n=c_{n-1}=\cdots=c_{n-t+1}=1.                   \tag{12}
   \]

Thus a long path beyond the short-path range still ends in $t$
consecutive unit-cost edges. This refines, for the special pure
power-of-two recurrence, the variable-multiplier identity in
[Fixed-multiplier charged unary chains](erdos1052-charged-unary-prime-sieve-new.md#the-seed-order-restriction).

For $q=3$, equation (6) makes the all-unit alternative impossible.
Every nonempty seed-rooted chain of the form (1) therefore satisfies
(12). This is a length and suffix constraint, not a contradiction:
the forced unit-cost suffix follows the safe state $1$ in the
modulo-three automaton.

## A certified six-prime $q=3$ fragment

The primes, listed from endpoint to seed root,

\[
 383,\quad1531,\quad3061,\quad6121,\quad12241,\quad24481
                                                               \tag{13}
\]

satisfy

\[
\begin{aligned}
 383+1   &=2^7\cdot3,\\
 1531+1  &=2^2\cdot383,\\
 3061+1  &=2\cdot1531,\\
 6121+1  &=2\cdot3061,                                \tag{14}\\
 12241+1 &=2\cdot6121,\\
 24481+1 &=2\cdot12241.
\end{aligned}
\]

Thus its edge-cost word is

\[
 (2,1,1,1,1),
\]

which has exactly the parity pattern in (6). At

\[
 a=6120=2^3\cdot765
\]

one has

\[
 \operatorname{ord}_{24481}(2)=12240=2a.             \tag{15}
\]

Consequently $24481\mid2^a+1$. Direct modular exponentiation also
certifies that its seed valuation is exactly one:

\[
 2^a\equiv-1\pmod {24481},
 \qquad
 2^a\equiv131511931\not\equiv-1
       \pmod {24481^2}.                               \tag{16}
\]

The corresponding residues at the five lower primes are

\[
 2^a\equiv256,1,1,1,1
 \pmod {383,1531,3061,6121,12241},                   \tag{17}
\]

so none of them divides the binary seed. Here $t=3$, $n=5$, and
$C=6>t+1$; the final four costs happen to be one, while (12) forces
the final three.

All primality, factorisation, order and modular assertions in
(13)--(17) were independently replayed in PARI/GP and Python/SymPy.

This is only a local seed-compatible fragment. It does not balance
the other factors of $2^{6120}+1$, fill the exponent of the repeated
base $3$, or satisfy the global abundance identity. Although the
lower rows do not also come from the binary seed, the calculation does
not exclude another odd row from supplying one of them; that absence
would be required before declaring them globally simple. Finally, one
finite fragment neither supplies an infinite family nor refutes an
asymptotic theorem using additional global constraints.
