# A finite-group obstruction to recurrent prime paths

Let \(p_0<p_1<\cdots\) be primes satisfying
\[
  p_{i+1}+1=c_i p_i .
\]
Assume all \(c_i\) are units modulo \(p_0\). A word is recurrent
at its starting position if, for every \(k\), its first \(k\)
letters appear together again arbitrarily far along the word.
Then the word \(c_i\bmod p_0\) is not recurrent.

For a pure supplier path, the coefficients are \(c_i=2^{g_i}\)
and \(p_0\) is odd. The word of gaps \(g_i\) therefore cannot be
recurrent either. Neither word can have an eventually recurrent
suffix when the modulus is reset to the prime at the start of
that suffix. This excludes every uniformly recurrent gap word
and, in particular, every gap word from a minimal symbolic
system. A finite list of allowed gaps is unnecessary.

## The finite-group proof

For a sequence of letters \(w_i\) acting in a finite group \(G\),
let \(A(n)\) be the action of the first \(n\) letters, applying
later letters on the left. If the word starting at \(n\) agrees
with the first \(m\) letters, then \(A(n+m)=A(m)A(n)\).

Call \(g\in G\) a return action if the original word has
arbitrarily long, arbitrarily late prefix matches at positions
\(n\) with \(A(n)=g\). If the word is recurrent, at least one
return action exists by finiteness of \(G\). For two return
actions \(u,v\) and a requested prefix length \(k\), choose a
\(k\)-match at \(m\) with \(A(m)=v\). Next choose an
\((m+k)\)-match at \(n\) with \(A(n)=u\). The match at \(n+m\)
has length \(k\) and action \(vu\). Thus the nonempty set of
return actions is closed under multiplication and contains
the identity, by taking a positive power of any of its elements.

Use the affine action \(x\mapsto c_i x-1\bmod p_0\).
A positive-time identity return sends the starting residue
0 back to 0. The associated larger prime \(p_n\) would
therefore be divisible by \(p_0\). The finite group argument,
the affine application and the pure-gap corollary are
[checked in Lean](PrimeRayRecurrence.lean). The finite-group
step is the discrete case of recurrence lifting in a compact
group extension. [Furstenberg, *Poincaré recurrence and number theory*](https://people.dm.unipi.it/dinasso/Furstenberg%20-%20Poincare%20recurrence%20and%20number%20theory%20%281981%29.pdf)

## A finite bound using nested prefix matches

The contradiction already follows from \(p_0\) nested
matches, without identifying a repeated group action. Take
\(r=p_0\) positive positions \(n_1,\ldots,n_r\) such that at
\(n_i\) the multiplier word matches its initial prefix for at
least \(\sum_{j<i}n_j\) letters. Assume the prime path reaches
index \(\sum_{i=1}^r n_i\). Put \(G_i=A(n_i)\). By induction
and the action identity, the action at the sum of any
subcollection of positions is the product of its \(G_i\)'s
in increasing order of their indices.

For \(1\le i\le r+1\) form the suffix products
\(T_i=G_i\cdots G_r\), with \(T_{r+1}=1\).
Two of the \(r+1\) residues \(T_i^{-1}(0)\) coincide.
If their indices are \(i<j\), then
\(T_i=(G_i\cdots G_{j-1})T_j\) shows that
\(G_i\cdots G_{j-1}\) fixes 0. The prime at the positive
index \(n_i+\cdots+n_{j-1}\) is then divisible by \(p_0\).
In particular, a given uniform recurrence bound for the
multiplier residues gives an explicit maximum length for a
finite prime path following that word.

## Application to arbitrary supplier paths

The result applies to a path inside the full forest,
including paths that pass through branch vertices and
charged vertices. In this case \(c_i\) includes the power of
2, the charge, and the factors from the other children.
These are units modulo the starting ordinary prime \(p_0\):
the initial shift contains \(p_0\) exactly once, and
any further occurrence of \(p_0\) as a child would give it a
second supplier. Thus every infinite path rules out recurrence
of its multiplier residues at every starting prime along it.
The other branches may be arbitrarily numerous.

For the ordinary gap word of a pure prime path, every suffix
has a prefix occurring only finitely often. Extend that
prefix to distinguish it from the finitely many other
occurrences. This is possible because two identical suffixes
would make the word eventually periodic, also excluded by
the recurrence argument. Consequently every suffix begins
with a finite word occurring exactly once in the entire
gap word. In the discrete-alphabet shift space, each
such suffix is isolated in the closure of the shift orbit.

These results exclude recurrent symbolic descriptions of
escaping paths. They leave general nonrecurrent paths and
forests with arbitrarily many finite components possible.

## Why the binary-product examples encounter a composite

In the [two-ray fixed-sieve examples](parallel-ray-obstructions.md),
each mantissa has the form
\(C\prod_{n\in I}(1+2^{-d2^n})\), where \(I\) is one
of the two parity classes and \(C\) is even. Its binary
digits are disjoint copies of the digits of \(C\), at
offsets that are sums of the allowed powers \(d2^n\).

Given a length \(k\), take an allowed power \(A=d2^n\)
much larger than \(k\) and the binary length of \(C\).
The allowed powers below \(A\) sum to less than \(A/3\).
Those above \(A\) start at \(4A\). Thus the first \(k\)
fractional digits reappear immediately after offset \(A\):
the relevant subset sums there are exactly \(A\) plus
the small subset sums from the start. The digit at \(A\)
is the last digit of the copy of \(C\), hence is zero.
It is a mark, so this is also a recurrence of every
finite prefix of the gap word. When the start is an
actual prime, its residue must therefore occur again
at a later endpoint. That endpoint is composite.

For instance, the model with \(C=240\) and \(d=300\)
has no fractional one in its first 24 bits. Its initial
24 unit shifts reach
\(1+240\cdot2^{24}=241\cdot16707601\).
