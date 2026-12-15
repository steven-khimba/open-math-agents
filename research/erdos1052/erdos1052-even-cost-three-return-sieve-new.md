# Arithmetic sieves for three-unit return forests

The equality classification in
[`erdos1052-even-cost-three-forest-rigidity-new.md`](erdos1052-even-cost-three-forest-rigidity-new.md)
shows that every three-unit nonexporting forest below an even primitive
recipient has two simple leaves

\[
 x=2p^u-1,\qquad y=2p^v-1,                           \tag{1}
\]

where `u,v` are distinct positive integers.  Across `S` such forests all
`2S` exponents are distinct.  This note uses the primality of the leaves,
rather than injectivity alone, to strengthen their total return.

The conclusions are arithmetic sieves and a root-order phase restriction.
They sharpen the quadratic self-return burden but do not bound the source
exponent uniformly.

## The auxiliary-prime sieve

Fix an odd prime `q` with `q` not dividing `2p`, and put
`d=ord_q(p)`.  If the congruence

\[
 2p^h\equiv1\pmod q                                  \tag{2}
\]

has a solution, its solutions form one residue class modulo `d`.  Whenever
`h` lies in that class, `q` divides `2p^h-1`.  If the latter number is prime,
it must equal `q` itself.  Since `2p^h-1` is strictly increasing in `h`,
there is at most one exceptional exponent in the entire residue class.

Thus any finite collection of auxiliary primes gives a rigorous periodic
sieve for the return exponents, with at most one explicitly checkable
exception per auxiliary prime.  If `U_Q(p)` is the set of positive exponents
surviving the chosen primes `Q`, including every genuine equality exception,
and

\[
 b_1<b_2<\cdots
\]

enumerates it, then `S` equality forests satisfy

\[
 \boxed{V_{p,p}\ge\sum_{i=1}^{2S}b_i.}               \tag{3}
\]

This is valid because their `2S` leaf exponents are distinct members of
`U_Q(p)`.  Adding auxiliary primes can only improve (3).

## A doubled bound when `p=2 mod 3`

Suppose `p=2 mod 3`.  For odd `h`,

\[
 2p^h-1\equiv0\pmod3.
\]

It cannot equal 3, since that would give `p^h=2`.  Therefore every prime
leaf in (1) has even exponent.  The least `2S` distinct positive even
integers have sum `2(1+...+2S)`, so

\[
 \boxed{V_{p,p}\ge2S(2S+1).}                         \tag{4}
\]

This doubles the earlier bound `S(2S+1)` for this residue class of source
primes.

## An exact two-prime bound for `p=3`

For `p=3`, take the auxiliary primes 5 and 7.  Modulo 5,

\[
 5\mid2\cdot3^h-1\quad\Longleftrightarrow\quad
 h\equiv1\pmod4.
\]

The equality `2*3^h-1=5` occurs only at `h=1`; every later member of this
class is composite.  Modulo 7,

\[
 7\mid2\cdot3^h-1\quad\Longleftrightarrow\quad
 h\equiv4\pmod6,
\]

and equality with 7 never occurs.  Hence the surviving exponent set is

\[
 \{1\}\cup\{12j+a:j\ge0,
             \ a\in A\},\qquad
 A=(2,3,6,7,8,11,12).                                \tag{5}
\]

For a positive integer `m`, write

\[
 m-1=7q+s,\qquad0\le s<7,
\]

and let `P_s` be the sum of the first `s` entries of `A`, with `P_0=0`.
The sum of the least `m` elements of (5) is exactly

\[
 B_3(m)=1+42q^2+7q+12qs+P_s.                         \tag{6}
\]

Consequently `S` equality forests below a repeated 3-row obey

\[
 \boxed{V_{3,3}\ge B_3(2S).}                         \tag{7}
\]

For example `B_3(2),B_3(4),B_3(6),B_3(8)` are
`3,12,27,50`, compared with the unsieved values `3,10,21,36`.
Asymptotically,

\[
 B_3(2S)=\frac{24}{7}S^2+O(S),                       \tag{8}
\]

where the unsieved bound is `2S^2+O(S)`.  Further auxiliary primes give
valid stronger finite sieves; (7) records only the transparent 5-and-7
version.

## The primitive root forbids mixed parity at higher dyadic phase

There is a separate restriction which uses the root, not just leaf
primality.  Suppose `p=3 mod 4`, the fork root is

\[
 r=2(2p^u-1)(2p^v-1)-1,                              \tag{9}
\]

and `u,v` have opposite parity.  Direct expansion gives

\[
 v_2(r-1)=3.                                         \tag{10}
\]

Also `r=1 mod p` and `r=1 mod 4`.  Quadratic reciprocity therefore yields

\[
 \left(\frac p r\right)=\left(\frac r p\right)=1.
\]

It follows that `ord_r(p)` divides `(r-1)/2`, and hence its dyadic valuation
is at most two.  An even primitive layer has

\[
 \operatorname{ord}_r(p)=2^{t+1}d,
 \qquad d\text{ odd}.
\]

Thus, when `t>=2`, mixed parity is impossible: the two return exponents in
each equality fork have the same parity.  Even without any auxiliary-prime
sieve this improves the aggregate integer bound to

\[
 V_{p,p}\ge S(2S+1)+(S\bmod2),                       \tag{11}
\]

because a set of `2S` distinct positive integers partitionable into
same-parity pairs must contain even numbers of odd and even elements.  The
least such set is `1,...,2S` when `S` is even, and replaces `2S` by `2S+1`
when `S` is odd.

For `p=3`, (10) can be imposed in addition to the set (5): minimise the sum
of `2S` elements of (5) subject to even counts of each parity.  This is an
exact finite order-statistic refinement of (7).  The simpler closed form
(7) remains valid for every `t>=1`.

## Combining the sieve with the cost deficit

The established exterior input is positive, so `e>V_{p,p}`.  Therefore
(4) and (7) also give

\[
 p\equiv2\pmod3\quad\Longrightarrow\quad
 e>2S(2S+1),                                         \tag{12}
\]

\[
 p=3\quad\Longrightarrow\quad e>B_3(2S).             \tag{13}
\]

In the all-simple, no-non-source-export branch of the rigidity theorem, put

\[
 K=k\tau(n),\qquad L=\max(0,4K-a).
\]

At least `L` forests must have cost exactly three.  Since the right sides
above increase with `S`, this yields the explicit necessary conditions

\[
 p\equiv2\pmod3\quad\Longrightarrow\quad
 e>2L(2L+1),                                         \tag{14}
\]

\[
 p=3\quad\Longrightarrow\quad e>B_3(2L).             \tag{15}
\]

Here (15) is read only when `L>=1`; at `L=0` it is vacuous.  These formulas
quantify the choice: avoiding fourth dyadic units forces a larger source
self-return, and hence a larger source exponent.

## Scope

The argument uses only leaf primality, the equality-forest shape and, for
(11), the exact primitive order at the root.  It is compatible with the
audited `p=13`, `(u,v)=(2,8)` cost-three witness: `13` is `1 mod 3`, and
both exponents have the same parity.

No fixed finite sieve has positive reason to control the source exponent
uniformly.  These bounds strengthen the cost--self-return tradeoff and can
make finite phases cheaper to exclude, but they do not prove Erdős 1052.

[`erdos1052-even-cost-three-return-sieve-replay.py`](erdos1052-even-cost-three-return-sieve-replay.py)
checks the residue classes, formula (6), the parity minimum in (11), and the
displayed witness compatibility by exact arithmetic.
