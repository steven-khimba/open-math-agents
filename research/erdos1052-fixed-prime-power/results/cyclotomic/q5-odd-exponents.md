# Odd exponents for the core \(5^e\)

There is no admissible odd \(a\ge5\) if \(e\) is odd, if
\(v_2(e)=1\) and \(e\ge6\), or if \(3\le v_2(e)\le7\).
The second range follows from a uniform charge estimate,
independent of how large the odd part of \(e\) is.

For odd (a), ordinary 3 belongs to the binary seed.
Unique supply makes it an isolated ordinary vertex and
forces every other ordinary prime to be 1 modulo 3.
If \(e\) is odd then \(5^e+1\) also directly supplies 3,
a contradiction. If \(e=2^s u\) for \(u\) odd, then
\(5^{2^s}+1\) divides \(5^e+1\). For \(s=3,4,5,6,7\),
one of the ordinary supplier paths respectively starts
at 17, 29423041, 641, 769, or 257 and forces another 3.
The exact division and primality checks are in
[check_q5_odd.py](check_q5_odd.py).

For \(e\equiv2\bmod4\), the core demands 13, which demands 7.
The Mersenne chain from 7 therefore ends at 13 and contributes
exactly \(16/13\). Treat the remaining primes by covering them
with upward chains from Mersenne leaves or leaves of the form
\(p=2^k5^j-1\), \(k,j\ge1\). Modulo 3 the latter require (k+j)
odd. On an upward edge between ordinary primes (p,r) other
than 3, \(r+1=Mp\), with \(M\) even and congruent to 2 modulo 3.
Allow every multiplier \(M=2,8,14,\ldots\). This only enlarges
the possible chain contributions. If a chain begins at (p),
its complete gain is at most ((p+1)/(p-1)) by telescoping
the chain with minimal doubling. To sharpen this, inspect
the first two prime candidates \(r_1,r_2\) above (p).
Either it takes \(r_1\) and we repeat the calculation, or
its gain above (p) is at most \((r_2+1)/(r_2-1)\).
Use this refinement to depth three for the Mersenne starts
31 and 127 and for the charged starts below \(10^6\).
The other Mersenne starts have exponents at least 13, so their
combined contribution is at most \(12285/12281\).

For the remaining charged starts, set \(H=10^6\). There are
eight positive (j) with \(5^j\le H/2\). For each such (j),
summing \(2/(2^k5^j-2)\) over the powers of two beyond the cutoff
gives at most (4/(H-2)). The higher (j) contribute less than
(5/(H-2)) by summing both geometric series. The product bound
for these remaining upward chains is therefore at most
\((1-37/(H-2))^{-1}\). The conservative overcount allows overlap
during chain merges.

At \(a=5\), the seed includes 11, whose shift supplies another
3. At \(a=7\), the seed includes 43, whose shift supplies 11.
For all other odd \(a\ge5\) the binary correction is at most
\(513/512\). Since \(e\ge6\), the core correction is at most
\(1+5^{-6}\). The exact replay multiplies the chain bounds and
these corrections, obtaining a strict upper bound of
approximately 1.4925342211. The target after removing the isolated
3 is \(3/2\), so this is impossible.

The abundance estimate here leaves \(v_2(e)=2\) and \(v_2(e)\ge8\)
untouched. It also excludes \(e=2\) from its stated range because
the stronger core correction at that exponent is not covered.

## Restriction on even (a) when \(e\equiv2\bmod4\) and \(e\ge6\)

In this core class, every admissible \(a\ge5\) has \(v_2(a)=1\),
and the unique ordinary supplier of 3 is a prime below 257.

For \(2\le t=v_2(a)\le5\), the Fermat seed forces a duplicate
supplier of 3. The four paths and the exact divisibility checks
are in the replay. If \(t\ge6\), 5 does not divide the Fermat seed
\(2^{2^t}+1\), which is 2 modulo 3. It has a prime divisor (s)
congruent to 2 modulo 3, forcing 3 and using up its sole supplier.
The seed supplies (s) itself, so the chain (3,s) ends there.
All other ordinary primes are 1 modulo 3. Their chain contribution
is bounded by the same calculation as before, allowing their
paths to stop before reaching (s). A prime Fermat divisor
satisfies \(2^{t+2}\mid s-1\) for \(t\ge2\), by the order of 2
and its quadratic residuosity at primes 1 modulo 8.
Thus the contribution of the exceptional chain is at most
((4/3)(258/257)). The replay verifies that this, the same
residual cap and core correction, and the binary correction
at \(a\ge64\) have product strictly below 2.

When \(t=1\), the first seed factor 5 is the repeated prime
and need not supply an ordinary 3. If 3 is absent, the same
residual bounds give a product below 2. Hence its unique
supplier (s) exists. If (s) has an ordinary parent, that
parent is at least (4s-1): the parent is 1 modulo 3, so that
the even multiplier of a prime 2 modulo 3 cannot be 2.
Consequently the chain from 3 contributes at most
((4/3)(1+1/s)(1+2/(4s-2))). Cover all remaining vertices by
the same chains as in the odd argument, treating the chain
from 3 separately. The case \(a=6\) supplies 13 a second time
and is impossible. At \(a\ge10\), the normalized product cap
is less than 2 when \(s\ge257\), as checked exactly by the replay.

There are only six possible suppliers below 257. Starting from the
mandatory support \(\{7,13\}\), force the whole ordinary subtree of
each possible (s) below 257. Reject a duplicate ordinary prime
or a second prime congruent to 2 modulo 3. This leaves
\(\{11,23,29,47,59,113,149,191,227,239\}\).
For the path above (s), inspect the first two allowable prime
successors of the form (Ms-1) for \(M=4,10,16,\ldots\).
Above the first step, the refinement is again the one for
ordinary primes congruent to 1 modulo 3. In the two cases
where (s) consumes 19, bound the charged path through 19
by \(20/19\) before (s), and count the rest in the separate
3-path. The exact product comparisons reduce the list to
\[
  \{11,23,29,47,59,149\}.
\]

Using depth four in the same bound also excludes 149 for \(a\ge14\).
The first two possible ordinary parents of 149 are 1489 and 2383.
The exact cap using those two candidates and the binary correction
at \(a=14\) is strictly below 2. At \(a=10\) the binary seed
includes 41, whose shift demands 7, already in the core. Thus the
remaining supplier list is \(\{11,23,29,47,59\}\).

In fact \(5\nmid m\) when \(a=2m\) in this core class. Otherwise
\(2^{10}+1\) divides the seed and gives the same collision.
Then the 5-adic valuation of the seed is exactly one, by LTE.
Its ordinary prime factors multiply to 1 modulo 3 after removing
the factor 5. The ordinary core seed factors also multiply to
1 modulo 3 after removing their factor of 2. Since (s) is the
unique ordinary prime congruent to 2 modulo 3, it can belong
to neither seed and must have an ordinary parent.
Finally \(3\nmid e\) in this class: otherwise the core inherits
\(5^6+1\), which demands 601 and hence a duplicate 7.
