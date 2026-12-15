# A depth-12 exact simple component with local boundary two

This note tests the missing depth parameter in
`erdos1052-wiki-boundary-depth-synthesis-new.md`.  It gives an unconditional
exact simple component of depth 12 whose **local** boundary consists of one
repeated sink and one simple terminal.  It also records a rigorous
Dickson-conditional construction of arbitrary local depth.

Neither construction is a unitary perfect number.  In particular, local
boundary two is not a claim that the global parameter

\[
 K=\#\{\hbox{all repeated odd bases}\}
   +\#\{\hbox{all simple terminals}\}
\]

equals two in a completion.

## The exact component

Put `r=3` and let the simple bases, from terminal to root, be

```text
5
1279
2619391
83820511
686657626111
5625099273101311
197915585861414938539827658751
395831171722829877079655317501
14603592642335239762731115440738911425657655263231
7477039432875642758518331105658322649936719494774271
250887811211744319396995761838297002591361458590477631619071
501775622423488638793991523676594005182722917180955263238141
```

PARI/GP certifies `r` and all twelve displayed bases prime.  If these bases
are `p_0,...,p_11`, then

\[
 p_0+1=2r
\]

and

\[
 p_i+1=2^{c_i}p_{i-1}\qquad(1\le i\le11),             \tag{1}
\]

where

```text
(c_1,...,c_11) = (8,11,5,13,13,45,1,65,9,25,1).
```

Thus every displayed simple successor has exactly one odd child in the
component, with valuation one, and has no hidden odd cofactor.  The terminal
`p_0=5` has exactly one odd output, to the repeated interface base `r=3`.
The component's local boundary count is therefore

\[
 K_{\rm local}=1\text{ repeated sink}+1\text{ terminal}=2. \tag{2}
\]

The total dyadic cost is

\[
 C=1+\sum_{i=1}^{11}c_i=197,
\]

and cancellation gives the exact component identity

\[
 \prod_{i=0}^{11}\left(1+\frac1{p_i}\right)
   =\frac{2^{197}\,3}{p_{11}}.                         \tag{3}
\]

The root is also an exact simple binary-seed factor.  It satisfies
`p_11 = 5 mod 8`.  With

\[
 a_0=(p_{11}-1)/2,
\]

Euler's criterion gives `2^a_0 = -1 mod p_11`, while direct modular
exponentiation modulo `p_11^2` gives

\[
 2^{a_0}\not\equiv-1\pmod {p_{11}^2}.                 \tag{4}
\]

Hence `v_(p_11)(2^a_0+1)=1`: the root really is simple at that binary
interface, rather than a repeated seed base.

The replay is
`erdos1052-bounded-boundary-depth12-replay.py`.

## Exact scope: why this does not give global `K=2`

The component is closed on its simple side, but its two interfaces are not a
complete unitary-perfect ledger.

First, `2^a_0+1` is enormously larger than `p_11`.  Its cofactor must be
represented by other seed components in any completion, and those components
can introduce further repeated bases or simple terminals.  Second, the row
at the repeated sink `3` still needs its full incoming exponent balance and
its own successor outputs.  Third, the component cost 197 is only a tiny part
of the binary balance at `a_0`.

Consequently (2) is a bounded **component-interface** width.  It does not
contradict the global boundary-depth bound, whose `K` counts every component
of the completed number.  What it proves unconditionally is that exact
primality, exact successor factorisation, unique supply and a simple seed
valuation do not themselves force a shallow component: depth 12 already
survives all of them.

## Arbitrary local depth under Dickson's conjecture

There is a clean conditional construction showing that arbitrary local depth
is compatible with all internal prime and successor equations.  For a fixed
integer `d>=0`, consider the affine forms

\[
 r(x)=x,
 \qquad p_i(x)=2^{i+1}x-(2^{i+1}-1)
             =1+2^{i+1}(x-1)\quad(0\le i\le d).       \tag{5}
\]

They obey

\[
 p_0(x)+1=2r(x),
 \qquad p_i(x)+1=2p_{i-1}(x).                         \tag{6}
\]

The tuple in (5) is admissible in the exact prime-tuple sense.  For every
prime `l`, the residue `x=1 mod l` makes every form congruent to one modulo
`l`.  Hence no prime divides the product of the forms for every residue
class.  The forms are distinct, have positive leading coefficients, and no
two are rational multiples.

Dickson's conjecture therefore predicts infinitely many `x` for which `r(x)`
and all `p_i(x)` are simultaneously prime.  Each such value gives a depth
`d+1` exact unary simple component with one repeated sink, one terminal, and
no hidden odd successor factors.  This conditional statement concerns a
component with an open root-input interface.  It does not assert that the top
root occurs to valuation one in a binary seed, nor that the remaining global
ledger can be completed.

This distinction matters.  The admissible prime tuple rigorously removes all
fixed congruence obstructions to arbitrary internal depth, but Dickson's
conjecture is unproved, and closing the root, seed cofactor, repeated sink and
abundance balances is additional mathematics.

## Consequence for the proof strategy

A theorem bounding global depth in terms of global `K` must use interactions
between components or both boundary interfaces.  It cannot follow solely
from primality of the simple rows, unique supply, or factorisation of each
internal successor: the unconditional component satisfies those conditions
to depth 12, and the admissible family satisfies them to arbitrary prescribed
depth conditional on the standard prime-tuples conjecture.

The most plausible remaining inputs are therefore the full binary-seed
cofactor, the repeated sink's complete incoming and outgoing ledger, and the
global abundance equation.  These are precisely the data omitted by the
local construction and retained by a genuine unitary perfect number.
