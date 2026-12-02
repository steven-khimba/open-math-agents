# Binary seed cofactor bounds in the fixed-167772161 branch

Use the [six-candidate hypotheses](https://github.com/lefttosolve2/open-math-agents/pull/147041) with repeated odd bases \(r=3967\), \(z=167772161\), and \(w\in\{15391,15619,16651,17029,17839,18121\}\). The [fixed-seed reduction](erdos1052-six-candidate-three-cuts.md) gives \(a=v_2(n)=2^{23}m\) for odd \(m\). The [binary order sieve](erdos1052-six-candidate-source-phases.md#the-binary-index) excludes \(3\mid m\) from the forced prime \(1107296257\), whose simple successor supplies 17.

## Immediate simple children of a seed root

In all six cases, if a simple prime \(p\mid 2^a+1\) supplies at most 64 direct copies of repeated bases, its immediate simple children have product greater than \(5\cdot10^{20}\).

To prove this, the order of 2 modulo \(p\) has dyadic part \(2^{24}\). Consequently \(p\equiv1\pmod8\), and quadratic reciprocity for 2 then places the order in \((p-1)/2\). In particular \(p\equiv1\pmod{2^{25}}\), so \(v_2(p+1)=1\). Write

\[
 p+1=2M r^i z^j w^h,
 \qquad i+j+h\le64,
\]

where \(M\) is the squarefree product of the immediate simple children. Every allowable simple prime other than 5 is \(1\bmod3\). The root exceeds 19 and therefore cannot be 5 or supply 5, since 5 has prescribed parent 19. Thus \(p\equiv M\equiv1\pmod3\). As \(r,w\equiv1\pmod3\) and \(z\equiv2\pmod3\), reduction modulo 3 gives \(j\equiv0\pmod2\). The root congruence and \(z\equiv1\pmod{2^{25}}\) give

\[
 M r^i w^h\equiv1\pmod{2^{24}}.
\]

With \(M\le5\cdot10^{20}\), the [existing cofactor catalogue](erdos1052-cofactor-terminal-capacity.md#generating-cofactors-from-the-terminals) at even cofactor cap \(10^{21}\) contains every eligible \(M>1\). Its prescribed-parent filter is valid here: the retained list of prescribed parents consists of primes below \(2^{25}\), so the root cannot be any of them. Include \(M=1\) in the replay. The displayed congruence selects the possible pairs \((i,h)\) and the parity of \(j\) determines the trial values of \(p\). If \(p\) is prime, the required order phase is equivalent to

\[
 2^{\,2^{23}\operatorname{oddpart}(p-1)}\equiv-1\pmod p.
\]

| \(w\) | Nonempty child products in catalogue | Candidate root values |
| ---: | ---: | ---: |
| 15391 | 67,561 | 1,482 |
| 15619 | 37,751 | 372 |
| 16651 | 54,942 | 442 |
| 17029 | 43,338 | 289 |
| 17839 | 54,430 | 587 |
| 18121 | 45,751 | 338 |

Five cases have no candidate that passes the primality filters and the phase test. At \(w=15391\) the sole survivor is the certified prime \(2166068409878446081\), with \(M=1083034204939223041\) and \((i,j,h)=(0,0,0)\). Its exact order for 2 is \(2^{24}\cdot3\cdot5\cdot7\cdot29^2\cdot731033\). If this prime divides the seed then \(3\mid m\), already excluded. This proves the claimed bound for any odd binary index, including prime indices.

### Terminal root special case

When \(M=1\), the paired congruences modulo 4 and \(2^{24}\) alone give the following exact minima for \(i+h>0\), in order of increasing \(w\): \(1758,6838,1002,4562,2506,3734\). To compute them, adjust the signs of \(r,w\) so the bases are \(1\bmod4\), and take discrete logarithms to base 5 in that subgroup of units modulo \(2^{24}\). The logarithm of \(-r\) has valuation five, so for each \(h\) with \(32\mid h\log_5(\pm w)\) the equation specifies \(i\) modulo \(2^{17}\). The sign test is unchanged by that modulus. The choice \((i,h)=(2^{17},0)\) ensures that only \(h<2^{17}\) need be checked for a smaller sum. The pure \(z\) candidate \(2z^j-1\) at every even \(j\) from 2 through 64 fails the displayed order phase test directly.

## Further forbidden binary index divisors

On the [same progression of candidate seed primes](erdos1052-six-candidate-source-phases.md#the-binary-index), factor the odd part of each eligible simple root's successor. Recurse on simple children outside the union of possible repeated supports. A forbidden child, a conflicting prescribed parent or two copies supplied to a simple recipient rules out the root. The prior sieve found 38,725 divisors by looking at the root and its small immediate children. The recursive replay finds witnesses for another 3,881 exact indices, including 213 new prime indices. This count can include composite indices already ruled out by a proper divisor.

The first three new prime indices are 401, 503 and 617. The first is forced out by \(80731963393\to388931\), and the second by \(42279087636481\to561347\), where the final child is \(2\bmod3\). The third has the path \(186327760897\to93163880449\to5\), which contradicts the prescribed parent of 5. The script certifies each of the 8,129 distinct witness primes with PARI/GP and reruns the modular order and path checks.

Run the [replay](erdos1052-six-candidate-binary-seed-cofactors.py) with Python 3, SymPy and `gp` available.

```sh
python3 research/erdos1052/erdos1052-six-candidate-binary-seed-cofactors.py
```

The cofactor condition supplies a lower bound on the size of simple child factors. The existence of roots with unbounded cofactors and the uniform bound on the binary exponent remain open.
