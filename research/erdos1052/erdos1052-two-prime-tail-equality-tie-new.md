# Two-tail equality forces tied creation costs

The two-path rational-product argument leaves its hardest case when the
reduced denominator is a power of two and a sufficiently late three-step
near-equality block forces the residual to equal that denominator.  This note
records a further exact obstruction at a single equality state.  The latest
creation costs on the two tails must be equal, their predecessor primes must
satisfy a large dyadic congruence, and the two tails must occupy the same
eventual class modulo 5.  This shortens the overlap block in several of the
two-tail cases left open by the modulo-3 argument.

It does not exclude the remaining compatible equal-cost cases.

## Set-up

Let two disjoint pure prime tails have updates

\[
 q' = 2^u q-1,
\]

and positive normalised limits with reduced product

\[
 xy={J\over E},\qquad (J,E)=1.
\]

The cases in which `E` has an odd prime factor already have the stronger
explicit recurrence from `erdos1052-many-path-overlap.md`.  Assume here that

\[
 E=2^e.
\]

At a merged state after both tails have advanced, let `q_1,q_2` be the
current primes, `s_1,s_2` their cumulative positions, and `T=s_1+s_2`.  The
residual is

\[
 D=2^e q_1q_2-J2^T.
\]

Suppose a sufficiently late state has

\[
 D=E=2^e.                                             \tag{1}
\]

Then

\[
 q_1q_2-1=J2^w,\qquad w=T-e.                         \tag{2}
\]

Write the immediately preceding tail primes and the latest creation costs as

\[
 q_1=2^u r-1,\qquad q_2=2^v s-1.                    \tag{3}
\]

Both predecessor positions tend to infinity along the two infinite tails.

## Equality of the latest costs

If `u<v`, expansion of (3) gives

\[
 q_1q_2-1
 =2^u\bigl(2^vrs-r-2^{v-u}s\bigr).
\]

The factor in parentheses is odd, so

\[
 v_2(q_1q_2-1)=u.                                    \tag{4}
\]

But sufficiently late,

\[
 w-u=(s_1-u)+s_2-e>0,
\]

contradicting (2).  The case `v<u` is symmetric.  Hence every sufficiently
late equality state satisfies

\[
 \boxed{u=v=:m}.                                      \tag{5}
\]

Substituting (5) into (2) gives

\[
 2^m\bigl(2^mrs-r-s\bigr)=J2^w.                     \tag{6}
\]

Sufficiently late states also have

\[
 w-2m=(s_1-m)+(s_2-m)-e>0.
\]

Reducing (6), after division by `2^m`, modulo `2^m` therefore proves

\[
 \boxed{r+s\equiv0\pmod {2^m}}.                     \tag{7}
\]

In particular

\[
 2^m\le r+s.                                         \tag{8}
\]

Thus an equality residual cannot be realised by unequal latest costs, or by
a tied cost which is too large relative to the preceding primes.

## The eventual modulo-5 classes

The reviewed prime-tail residue argument proves that, after finite prefixes,
each pure prime tail is permanently in one of the classes

\[
 \begin{array}{c|c}
 q\pmod5&\text{every creation cost}\pmod4\\ \hline
 1&1\\
 3&3.
 \end{array}                                         \tag{9}
\]

Here the displayed cost is the outgoing cost at the displayed node.  At a
sufficiently late equality state each current node and its predecessor
are in the permanent class, so the incoming latest cost in (3) is the
predecessor's outgoing cost and has the same residue shown in (9).  Because
the incoming costs in (5) are equal, the two tails must lie in the same class.
Consequently a sufficiently late equality state is impossible when the two
tails have different eventual modulo-5 classes.

There are two same-class possibilities.  Reducing (2) modulo 5 gives:

* if both tails are in the `q=1 mod 5` class, then
  \[
  \boxed{15\mid J};                                  \tag{10}
  \]
  the factor 3 follows from the existing modulo-3 equality argument;
* if both tails are in the `q=3 mod 5` class, then
  \[
  \boxed{3\mid J,\quad5\nmid J,\quad
  J2^{T-e}\equiv3\pmod5}.                            \tag{11}
  \]

The last congruence fixes `T-e` modulo four once `J mod 5` is fixed.

## Consequence for near-equality blocks

For two tails, the general overlap proof shows that any sufficiently late run
of three near-equality steps forces one residual equality (1).  Therefore a
three-step run is excluded, and the strict Lyapunov block length improves
from the generic `B=4` to `B=3`, in any of the following cases:

1. `3` does not divide `J` (the earlier modulo-3 result);
2. the two tails have different eventual modulo-5 classes;
3. both tails have class `1 mod 5` but `5` does not divide `J`;
4. both tails have class `3 mod 5` but `5` divides `J`.

In the two remaining compatible classes, every equality state must still
satisfy the tied-cost and predecessor congruences (5)--(8), and in the class
`3 mod 5` it must occur in the fixed position class (11).

## Scope

The conditions are necessary, not sufficient.  Equal creation costs can
occur on different tails, and the divisibility in (7) is not presently known
to be impossible infinitely often.  Hence the note improves the two-tail
event-density bound in additional residue classes but does not prove that the
product of two pure prime-tail limits is irrational.

