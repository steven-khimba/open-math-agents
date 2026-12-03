# Uniform forbidden binary words in sums and differences of prime rays

Let \(\lambda_1,\lambda_2\) be the mantissas of any two
eventually neutral pure prime rays in the repeated-3
setting. Their gap words, initial primes, and relative
positions are arbitrary. Their product need not be rational,
and the two rays need not have a rational ratio.

After a finite initial segment, the binary digits of
\(\lambda_1+\lambda_2\) contain neither of the words
\[
                        0011000101000,\qquad 0101000010000 .
\]
The binary digits of \(\lambda_1-\lambda_2\) contain neither of
\[
                     010010100111010011,\qquad 101101011000101100 .
\]
For a negative difference use the digits of its fractional part.
For a dyadic output use the terminating expansion from the floor
operation. The assertion holds uniformly at every sufficiently
late position, without requiring the trace to approximate a
specific rational line.

In particular, for all sufficiently large \(t\), the fractional
part of \(2^t(\lambda_1+\lambda_2)\) avoids the two explicit
dyadic intervals
\[
   [1576/8192,1577/8192),\qquad [2576/8192,2577/8192).
\]
Thus an irrational trace cannot have a dense doubling orbit.
This is a finite forbidden-word assertion, beyond a bound on
the dimension of the set of possible traces.

## The exact carry graph

Let \(n_i=\lfloor2^t\lambda_i\rfloor\) and
\(f_i=\{2^t\lambda_i\}\) for the two rays. At a positive
position, an even \(n_i\) is a mark, with actual prime
\(p_i=n_i+1\). Once the ray is neutral, this forces
\(n_i\equiv0\pmod3\). Once both the prime and its
preceding pure-ray prime exceed 5, it also forces
\(n_i\not\equiv-1,-2\pmod5\).
The first residue would make \(p_i\) composite; the
second would make \(p_i+1=2^g p_{\rm preceding}\)
divisible by 5. There are finitely many early exceptions.

For \(\sigma\in\{1,-1\}\), put
\[
       c=\lfloor f_1+\sigma f_2\rfloor,\qquad
       N=n_1+\sigma n_2+c .
\]
Here \(N\) is the binary prefix integer of
\(\lambda_1+\sigma\lambda_2\). The carry \(c\) is in
\(\{0,1\}\) for the sum and \(\{-1,0\}\) for the
difference. If the two ray digits are \(e_1,e_2\) and
the output digit is \(e\), then doubling gives
\[
 \begin{split}
 n_i'&=2n_i+e_i,\\
 c'&=2c+e-e_1-\sigma e_2 .
 \end{split}
\]
Thus retain the state \((n_1\bmod15,n_2\bmod15,c)\).
There are 450 possible states, and no restriction on the
incoming state is needed. Try both digits of each ray and
the prescribed output digit. When a ray digit is zero,
its successor is marked and must obey the mod-3 and
mod-5 tests. Keep only the permitted carry values.
Every actual pair follows this graph, though a finite
walk in the graph need not come from actual prime rays.

The [exact replay](check_trace_forbidden_words.py)
starts with all 450 states and propagates each displayed
word. In every case the final state set is empty.
[Recorded state counts](trace-forbidden-words.out)

## Interaction with a rational product

If the product of the mantissas is a given rational \(R\),
write \(S=\lambda_1+\lambda_2\) and \(D=\lambda_1-\lambda_2\).
Then \(S^2-D^2=4R\). So an exact cylinder sweep can impose
both the sum and difference word restrictions on this
quadratic curve as well as the ray restrictions on its
original coordinates. The conclusion applies to arbitrary
irrational \(S,D\), without sourcing dyadic approximations
to either quantity. It complements the
[near-rational affine transfer](paired-trace-cylinder-sweep.md),
which imposes a different restriction when a dyadic trace
approximation happens to be unusually accurate.
