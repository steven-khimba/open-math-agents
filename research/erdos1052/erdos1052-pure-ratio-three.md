# Factors of three and five cannot relate two pure prime-path limits

Let \(\alpha,\beta\) be the normalised limits of two
[infinite pure unary prime paths](erdos1052-one-terminal-chain.md#infinite-unary-prime-chains-have-irrational-abundance).
Then
\[
  \frac{\beta}{\alpha}\ \ne\ c\cdot 2^d
  \qquad(c\in\{3,5\},\ d\in\mathbb Z).
\]
Swapping the paths gives the same exclusion for
\(2^d/c\). The result concerns the ratio of the normalised
limits, independently of whether their product is rational.

## Dyadic positions and marked primes

For the path with initial prime \(p_0\) and cumulative
dyadic costs \(S_i\), the binary digits of
\(p_0-\alpha=\sum_{i\ge1}2^{-S_i}\) have ones at the
positive positions \(S_i\). The limit is irrational.
At any positive integer position \(n\), the partial-value
integer is
\[
  \left\lceil2^n\alpha\right\rceil
  =2^n p_0-\left\lfloor2^n(p_0-\alpha)\right\rfloor .
\]
This integer is odd exactly at a marked position, and
at each such position it equals the corresponding path
prime.

Suppose \(\beta=3\cdot2^d\alpha\). For all sufficiently
large \(n\) put
\[
  P_n=\lceil2^n\alpha\rceil,\qquad
  Q_n=\lceil2^{n-d}\beta\rceil=\lceil3\cdot2^n\alpha\rceil .
\]
The shifted position \(n-d\) is positive on this suffix
for any fixed integer \(d\), so the parity of \(Q_n\)
still detects the second path's marks. A \(Q\)-event in
position \(n\) is an event in position \(n-d\) of the
original second path. The shift preserves all gaps.

## Carry states for a factor of three

Set \(k_n=3P_n-Q_n\). Irrationality gives
\(k_n=\lfloor3(P_n-2^n\alpha)\rfloor\in\{0,1,2\}\).
If \(\epsilon,\eta\) are the parities of \(P_{n+1}\) and
\(Q_{n+1}\), respectively, the ceiling recurrences give
\[
  P_{n+1}=2P_n-\epsilon,\qquad
  Q_{n+1}=2Q_n-\eta,\qquad
  k_{n+1}=2k_n-3\epsilon+\eta.
\]
Every sufficiently late marked prime in a pure path is
\(1\bmod3\). Its predecessor exceeds 3, so its successor
is coprime to 3, and primality excludes the residue zero
for the prime itself. Also every sufficiently late gap
between marks in either path is odd, since successive
primes are both \(1\bmod3\).

If \(\eta=1\) at a late transition, the marked prime
\(Q_{n+1}\equiv1\bmod3\) forces \(k_{n+1}=2\).
Consequently the only allowable transitions, labelled
by \((\epsilon,\eta)\), are
\[
 \begin{array}{c|c|c}
 k_n&(\epsilon,\eta)&k_{n+1}\\ \hline
 0&(0,0)&0\\
 1&(0,0)&2\\
 2&(1,0)&1\\
 2&(1,1)&2
 \end{array}
\]
There are infinitely many late \(Q\)-marks, so the state
reaches 2 via a marked transition. Any subsequent
excursion from 2 to 1 would mark \(P\), then take an
unmarked step back to 2, then mark \(P\) again. Those
successive \(P\)-marks would have gap 2. Hence the state
stays at 2 and both paths use every dyadic position
thereafter.

This forces successive \(P\)-primes to follow
\(P_{n+1}=2P_n-1\) indefinitely. Starting at a prime
\(P_n>3\), after \(t=\operatorname{ord}_{P_n}(2)>0\)
steps the value is divisible by \(P_n\), since it is
\(1-2^t\bmod P_n\). It is larger than \(P_n\), which
contradicts primality.

## Carry states for a factor of five

Use the same dyadic alignment, now with
\(Q_n=\lceil 5\cdot2^n\alpha\rceil\) and
\(k_n=5P_n-Q_n\in\{0,1,2,3,4\}\). The transition is
\(k_{n+1}=2k_n-5\epsilon+\eta\).

For either pure path, a late marked prime and its
predecessor exceed 5. The prime is \(1\bmod3\) as above,
and its residue modulo 5 belongs to \(\{1,2,3\}\),
since the prime and its successor are coprime to 5.
For odd costs congruent to 1 and 3 modulo 4, respectively,
the transitions modulo 5 are
\[
 \begin{array}{c|cc}
     &1&3\\ \hline
 1&1&2\\
 2&3&\text{forbidden}\\
 3&\text{forbidden}&3
 \end{array}.
\]
Thus on each sufficiently late tail all marked primes
are \(1\bmod5\) with gaps \(1\bmod4\), or all are
\(3\bmod5\) with gaps \(3\bmod4\).

At a late \(Q\)-mark the residue modulo 5 consequently
forces \(k_{n+1}=4\) or \(2\). Since these states are
even, \(\eta=1\) requires \(\epsilon=1\).
If \(k_{n+1}=2\), the simultaneous marked \(P\)-prime
would give \(Q_{n+1}\equiv5-2=0\bmod3\).
Hence all late \(Q\)-marks enter state 4 from state 4.

An excursion from state 4 must go through the states
\(4,3,1,2,4\). The first two transitions mark \(P\).
The next two are unmarked, and the next transition from
state 4 again marks \(P\). This would produce successive
\(P\)-gaps of 1 and 3, in conflict with its fixed class
modulo 4. Therefore after a late \(Q\)-mark the carry stays
at 4, both paths are marked at every step, and the same
unit-step contradiction applies.
