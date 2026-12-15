# Endpoint rigidity for arbitrary-cost ordinary paths

This note records what an odd successor factor at the bottom of an
ordinary prime path does, and does not, force when the dyadic costs vary.
It also gives two restrictions not tied to one endpoint factor: a
periodic cost word cannot repeat indefinitely, and the total cost of a
nonempty seed-rooted ordinary path cannot be divisible by the seed
half-order.

These are local restrictions. They do not prove that arbitrary-cost
ordinary paths have uniformly bounded length.

## The exact endpoint automaton

Let \(y=x_0\) be an odd prime and let

\[
 x_i=2^{c_i}x_{i-1}-1,
 \qquad c_i\ge1,\qquad 1\le i\le n,
 \tag{1}
\]

be odd primes. Thus every row above \(y\) has exactly one odd simple
child and no repeated odd output.

## The two endpoints determine the path

Put \(z=x_n\) and \(C=\sum_{i=1}^n c_i\). Composing (1) gives

\[
 z=2^C y-A,
 \qquad
 A=1+\sum_{j=2}^{n}2^{c_n+\cdots+c_j},
 \tag{2}
\]

where the sum is empty when \(n=1\). The exponents in \(A\) are
strictly increasing reverse cumulative costs, so

\[
 0<A\le2^C-1.
\]

Consequently

\[
 \boxed{
 \frac zy<2^C<\frac z{y-1}.
 }
 \tag{3}
\]

The ratio of the two interval endpoints is \(y/(y-1)<2\). Hence the
interval contains at most one power of two, and the endpoints \(y,z\)
determine \(C\) uniquely.

They then determine \(A=2^Cy-z\) uniquely as well. If the one-bit
positions of \(A\) are

\[
 0=s_0<s_1<\cdots<s_{n-1}<C,
\]

the costs, read upwards from \(y\), are

\[
 C-s_{n-1},\
 s_{n-1}-s_{n-2},\ldots,\
 s_2-s_1,\
 s_1.
 \tag{4}
\]

For \(A=1\), this list consists only of \(C\). Thus the two endpoint
values determine the entire cost word and every intermediate integer.
Primality of those intermediate integers remains an additional test.
This rigidity does not bound how many endpoint pairs may occur as the
binary exponent varies.

## The exact successor-factor automaton

Fix an odd prime \(q\mid y+1\), and put

\[
 m_q=\operatorname{ord}_q(2),\qquad R_i=x_i\bmod q.
\]

Since \(y+1\ge2q\), one has \(y>q\), and every \(x_i\) is larger than
\(q\). Therefore primality requires \(R_i\ne0\) for every \(i\). The
states obey the exact recurrence

\[
 \boxed{
 R_0=-1,\qquad
 R_i=2^{\,c_i\bmod m_q}R_{i-1}-1\pmod q,
 \qquad R_i\ne0.
 }
 \tag{5}
\]

This is a finite directed automaton on the nonzero residues modulo
\(q\), with cost labels reduced modulo \(m_q\). At a nonzero state
\(R\), a zero next state occurs precisely when

\[
 2^c\equiv R^{-1}\pmod q.
 \tag{6}
\]

Because \(q\) is prime, the inverse in (6) exists. If
\(R^{-1}\in\langle2\rangle\subseteq(\mathbb Z/q\mathbb Z)^\times\),
exactly one cost class modulo \(m_q\) is forbidden; otherwise no cost
class is forbidden.

The prime \(q\) here is a factor of the endpoint successor, not the
endpoint \(y\). The automaton is the same whether \(q\) is a repeated
receiver or is globally eligible to be a simple child. The latter
requires \(v_q(y+1)=1\) and no other supplier of \(q\). Only in the
repeated case does \(q\) necessarily divide the binary transfer \(D\).
For a composite odd packet \(Q\mid y+1\), one must use the product
automaton over the prime factors of \(Q\). No inverse modulo \(Q\) is
asserted unless the current state is known to be coprime to \(Q\).

## The automaton alone gives no length bound

For every odd prime \(q\), the automaton (5) has an infinite zero-free
cost word. Take the first \(q-2\) costs divisible by \(m_q\). Their
multipliers are one modulo \(q\), so the states descend through

\[
 -1,-2,\ldots,1\pmod q.
\]

Thereafter take cost one forever. The state \(1\) is fixed because
\(2\cdot1-1=1\).

For \(q=3\), equation (5) gives an exact description. The bottommost
cost \(c_1\) must be even. It moves the state from \(-1\) to \(1\).
Every later cost must be odd, and then the state remains \(1\).
Consequently a fixed endpoint receiver \(3\) places a parity pattern on
the costs but no residue-theoretic bound on their number or size.

This does not prove that arbitrarily long actual-prime paths exist.
That would require simultaneous primality of a growing family of affine
forms and is comparable to open prime-chain questions. It proves that
no universal length bound can follow from the endpoint-\(q\) automaton
alone.

## Repetition of a cost block is bounded

Although an arbitrary accepted word may be long, one fixed block cannot
repeat indefinitely from an actual prime endpoint. Let a nonempty block
of \(s\) costs have total cost \(B\). Its composition is an affine map

\[
 F(X)=2^B X-E
 \tag{7}
\]

with a positive integer \(E\). Suppose this same block is repeated
\(k\) times starting at the prime \(y\), and every intermediate row is
prime.

Modulo \(y\), the map \(F\) is a permutation. The orbit of zero therefore
returns to zero after some \(t\le y\) iterations. Since the actual
endpoint is zero modulo \(y\), the row after \(t\) blocks is divisible
by \(y\). It is strictly larger than \(y\), so it is composite. Hence

\[
 \boxed{
 k<t\le y,
 \qquad k\le y-1.
 }
 \tag{8}
\]

In particular the repeated part contains fewer than \(sy\) edges and
has dyadic cost less than \(By\).

The same proof applies to an eventually periodic word. Start at the
actual prime \(u\) immediately before the periodic part; then the number
of complete periods is less than \(u\). This is an effective
finite-path version of the standard fact that an eventually periodic
ordinary prime path is impossible. It does not bound a nonperiodic
accepted word.

## Seed order and the total path cost

Now suppose the top \(z=x_n\) is a simple binary seed root:
\(z\mid2^a+1\). Put

\[
 d=\frac{\operatorname{ord}_z(2)}2,
 \qquad
 C=\sum_{i=1}^n c_i.
\]

Then \(d\mid a\), \(a/d\) is odd, and \(z\mid2^d+1\). Composing (1)
gives

\[
 z=2^C y-A,
 \tag{9}
\]

where

\[
 A=1+\sum_{j=2}^{n}2^{c_n+\cdots+c_j},
 \qquad
 0<A\le2^C-1.
 \tag{10}
\]

The sum is empty when \(n=1\).

In particular,

\[
 z\ge2^C(y-1)+1,
 \qquad
 d\ge C+\left\lceil\log_2(y-1)\right\rceil.
 \tag{11}
\]

There is also an exact nonalignment:

\[
 \boxed{d\nmid C.}
 \tag{12}
\]

This is the immediate size consequence of (11), not a separate order
obstruction: \(y\ge3\) gives
\(d\ge C+\lceil\log_2(y-1)\rceil\ge C+1\). The divisibility statement
concerns the total dyadic cost of the whole ordinary path from the seed
root. It is not a claim that \(d\) fails to divide an individual edge
cost or the cost of an internal subrun.

## An arbitrary ancestry prefix

The size part of (11) survives above an internal arbitrary-cost ordinary
run. Let the run have total cost \(C\), endpoint \(y\), and top \(r\).
Compress the ancestry prefix from its seed root \(z\) to \(r\) as

\[
 z=Pr-V,\qquad v_2(P)=H,\qquad0\le V\le P-1,
\]

where \(H\) is the dyadic cost on the prefix path. The path recurrence
gives \(r\ge2^C(y-1)+1\), hence

\[
 d\ge H+C+\left\lceil\log_2(y-1)\right\rceil.
 \tag{13}
\]

If \(C_{\rm bin}\) is the total binary-forest cost,
\(b=\lceil\log_2D\rceil\), and

\[
 C_{\rm rest}=C_{\rm bin}-H-C,
\]

the exact balance \(a+1=C_{\rm bin}+b\) gives

\[
 \boxed{
 C_{\rm rest}+b
 \ge1+\left\lceil\log_2(y-1)\right\rceil.
 }
 \tag{14}
\]

Unlike the multiplier-two result, (14) controls endpoint size rather
than the number of edges. The automaton cycles show why no length term
can be inserted without additional hypotheses on the cost word.

## A seed-compatible fixed-factor counterexample

The following actual-prime path ends at a row whose odd successor factor
is \(3\). Read from the endpoint upwards:

\[
\begin{aligned}
383
&\xrightarrow{\,2\,}1531
\xrightarrow{\,1\,}3061
\xrightarrow{\,1\,}6121
\xrightarrow{\,1\,}12241\\
&\xrightarrow{\,13\,}100278271
\xrightarrow{\,25\,}3364780425347071\\
&\xrightarrow{\,9\,}1722767577777700351\\
&\xrightarrow{\,21\,}3612905471271659846500351\\
&\xrightarrow{\,17\,}473550745930518999400494006271\\
&\xrightarrow{\,37\,}65084318936575494103416491621694845222911\\
&\xrightarrow{\,1\,}130168637873150988206832983243389690445821.
\end{aligned}
\tag{15}
\]

An arrow labelled \(c\) means that the next prime is \(2^c\) times the
previous prime minus one. All twelve displayed integers are prime, and

\[
 383+1=2^7\cdot3.
\]

The cost word is

\[
 (2,1,1,1,13,25,9,21,17,37,1),
\]

which has the exact even-then-odd pattern required by the \(q=3\)
automaton.

For the top prime \(z\), exact computation gives

\[
\begin{aligned}
 \operatorname{ord}_z(2)
 &=26033727574630197641366596648677938089164\\
 &=2^2\cdot3\cdot43\cdot487\cdot146655361
   \cdot706414735435175008818378197.
\end{aligned}
\tag{16}
\]

At

\[
 a=\frac{\operatorname{ord}_z(2)}2
  =13016863787315098820683298324338969044582,
\]

one has \(2^a\equiv-1\pmod z\), with no lift modulo \(z^2\).
None of the eleven lower primes in (15) divides \(2^a+1\). Thus \(z\)
is a valuation-one seed factor and is locally eligible to be a simple
seed root, without a duplicate seed receipt at any lower displayed row.
An outside odd supplier in a global completion could still make \(z\)
repeated.

The following PARI/GP replay reproduces the primality, edge, exact-order,
seed-valuation, and lower-collision checks.

    ck(b,s)=if(!b,error(s));
    vals=[383,1531,3061,6121,12241,100278271,\
    3364780425347071,1722767577777700351,\
    3612905471271659846500351,\
    473550745930518999400494006271,\
    65084318936575494103416491621694845222911,\
    130168637873150988206832983243389690445821];
    costs=[2,1,1,1,13,25,9,21,17,37,1];
    for(i=1,#vals,ck(isprime(vals[i]),"composite"));
    for(i=1,#costs,\
      ck(vals[i+1]+1==2^costs[i]*vals[i],"bad edge"));
    z=vals[#vals];
    o=znorder(Mod(2,z));
    ck(o==26033727574630197641366596648677938089164,\
       "bad order");
    a=o/2;
    ck(lift(Mod(2,z)^a)==z-1,"not minus one");
    ck(lift(Mod(2,z^2)^a)!=z^2-1,"unexpected lift");
    for(i=1,#vals-1,\
      ck(lift(Mod(2,vals[i])^a)!=vals[i]-1,"lower seed hit"));
    print("verified");

This is a certified local component, not a unitary perfect number. The
prime \(3\) may be designated as a repeated receiver, in which case the
path stops at \(383\); if \(3\) is simple instead, it is the endpoint's
simple child. The calculation does not complete the other seed factors,
the exponent and suppliers at a repeated \(3\), or the global abundance
and valuation balances. It proves that a fixed endpoint factor, exact
top seed order, valuation-one seed factor, and absence of lower seed
collisions are compatible with an eleven-edge variable-cost ordinary
path.

The fixed-multiplier sieve in
[charged unary chains](erdos1052-charged-unary-prime-sieve-new.md)
therefore cannot be extended by treating varying dyadic costs as though
they were one fixed multiplier. Any unrestricted closure must use
information beyond the endpoint automaton and top seed compatibility.
