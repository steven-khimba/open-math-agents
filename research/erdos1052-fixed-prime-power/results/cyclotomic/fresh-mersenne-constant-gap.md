# A variable Fermat divisor in a fresh unary chain

Let the first label of a unary chain be the actual Mersenne prime
\(p_0=2^h-1\), with \(h>2\). Suppose its next steps use a fixed odd gap
\(b\), so \(p_{j+1}=2^b p_j-1\) throughout this first run. For \(h\ne b\),
put
\[
 d=2^{v_2(|h-b|)},\qquad M=2^d+1.
\]
Then the label at step \(2d-2\), if the run reaches it, is a proper
multiple of \(M\). In particular an actual prime run has at most
\(2d-3\) steps. The restriction is arithmetic at a modulus depending
on the starting exponent. It does not suppose that \(M\) is prime.

Indeed, the affine recurrence gives
\[
 (2^b-1)p_j
   =2^{bj}\bigl((2^b-1)p_0-1\bigr)+1.
\]
Modulo \(M\), we have \(2^d\equiv-1\). Since \((h-b)/d\) is an odd
integer, \(2^h\equiv-2^b\), including when \(h<b\) since 2 is a unit
modulo \(M\). Thus
\[
 (2^b-1)p_0-1=2^{h+b}-2^b-2^h\equiv-2^{2b}\pmod M,
\]
and \((2^b-1)p_j\equiv1-2^{b(j+2)}\pmod M\). This vanishes at
\(j=2d-2\). The factor \(2^b-1\) is coprime to \(M\). Otherwise the
order of 2 modulo a common prime would divide both odd \(b\) and the
power of two \(2d\), hence would be 1. This is impossible for a prime
modulus. We have \(d\ge2\) since \(h\) and \(b\) are odd, and
\(p_j\ge1+2^j(2^h-2)>M\) at \(j=2d-2\). This proves properness.
The exceptional case \(h=b\) cannot be disposed of by requiring just
one step. The example \(h=b=5\) gives the prime step \(31\mapsto991\).

For unit gaps this says that \(L\) initial consecutive steps from a
fresh Mersenne prime require
\[
 2^{v_2(h-1)} > (L+2)/2.
\]
In particular, if \(h-1\) has an odd factor, the initial unit run lasts
at most \(2(h-1)/3-3\) steps. A rough bound from eventually returning to
zero modulo the starting prime does not give this dependence on the
2-part of \(h-1\).

## A dyadic window corollary

Use the setting of [the unary carry bound](unary-window-binary-carries.md).
Suppose the exact tail gain is \(T=1+2^{-s}\), and every future vertex
through span \(U<2h\) is on one fresh unary chain with no old attachment.
At these spans its first-order coefficients are Boolean and are exactly
its marked spans. With
\[
 J=U-\log_2 h-O(1)
\]
when \(U\) stays a fixed fraction below \(2h\), the linear dyadic
truncation \(T_U\) satisfies \(0<T-T_U<2^{-J}\). For general \(U<2h\)
one can use \(J=U-2\log_2 h-O(1)\). Take an integer \(J\ge s+1\).
Then \(\lfloor 2^s T_U\rfloor=2^s T-1=2^s\), so there are no marks at
or before \(s\). The digits at positions \(s+1\) through \(J\) are all
ones. In particular \(h=s+1\), and every step from this leaf through
position \(J\) is a unit step. The variable Fermat divisor therefore
rules out the window whenever
\[
 J\ge h+2\cdot2^{v_2(s)}-2.
\]
For example, a window of length above \(2s/3+O(\log s)\) above
\(s\) would force \(s\) to be a power of two. A second modular step
improves this to an unconditional exclusion.

## Combining the variable divisor with fixed moduli

Let \(r\) be an odd prime with 2 primitive modulo \(r\). If \(p_0>r\)
and the initial unit run lasts at least \(r-2\) steps, then
\(r-1\mid h-1\). Indeed at the first \(r-1\) labels the residues are
\(1+2^{j+1}(2^{h-1}-1)\) for \(0\le j\le r-2\). Unless
\(2^{h-1}\equiv1\pmod r\), they include zero, since the powers of 2
run through all nonzero residues. Combining such moduli, let \(m\) be
the odd part of the least common multiple of their \(r-1\). An initial
unit run of at least \(\max(r-2)\) steps then has
\(2^{v_2(h-1)}\le(h-1)/m\), so its length is at most
\(2(h-1)/m-3\).

Already \(r=11\) gives \(m=5\), which excludes power-of-two
\(h-1\) from any initial unit run of length at least 9 when
\(p_0>11\). The set \(11,13,19,29\) gives \(m=315\). Their
orders are exactly \(10,12,18,28\), respectively, as checked by
reducing 2 to the full exponent and to its quotients by each prime
divisor. Thus for \(p_0>29\) any initial unit run of length at least
27 lasts at most \(2(h-1)/315-3\). In the dyadic window above, for
any fixed \(2/315<\delta<1\), a singleton fresh-chain window
extending through \(U=\lfloor(1+\delta)s\rfloor<2h\) is impossible
for large \(s\). This leaves later components unrestricted. In
particular every [exact finite-sieve dyadic model](unary-window-binary-carries.md)
with sufficiently large \(s\) contains a composite in its first unit
run, using the growing modulus in conjunction with these fixed primes.

In a dyadic lane with limiting gain \(R=q^w/2^D\) and all \(w\) charged
units in the cut, its exact tail is \(T=P_F/2^{S+D}\), using the notation
of the open-cut grid and writing \(P_F\) for the odd squarefree terminal
product. If \(T=1+2^{-s}\), reducing denominators gives
\(s=S+D\) and \(P_F=2^s+1\). Thus the minimal dyadic gain also
imposes an exact terminal product regardless of the early chains.
If \(s\) is a power of two, this product is a Fermat number. The cut
gain is then exactly \(R/(1+2^{-s})\), giving the finite packet
equality whenever the same fixed core and the same lane apply.

For a larger explicit set, trial division and direct modular powers over
primes up to 173 give
\[
 \{3,5,11,13,19,29,37,53,59,61,67,83,101,107,131,139,149,163,173\}.
\]
For exactly these primes in that range, 2 is primitive. Their \(r-1\)
least common multiple is \(18{,}697{,}125{,}202{,}856{,}100\), with odd
part \(m=4{,}674{,}281{,}300{,}714{,}025\). Thus a run of 171 initial
unit steps, from a Mersenne prime above 173, forces \(h-1\) to be a
multiple of that least common multiple. Whenever it occurs, its length
is at most \(2(h-1)/m-3\). The singleton dyadic window exclusion
therefore holds for every fixed \(\delta>2/m\), still well within the
first-order cutoff.

The elementary argument does not assert that primes with 2 primitive
are infinite. If they are infinite, their least common multiples have
unbounded odd part, since such primes are \(3\) or \(5\pmod8\) by the
quadratic character of 2. In that case the same calculation gives
\(o(h)\) initial unit steps as \(h\) grows. The stated finite bound uses
only the displayed prime checks.
