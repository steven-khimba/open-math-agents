# First disagreements between finite root paths and their limits

Take a convergent sequence of pairs of finite pure
prime paths from fixed heads. Suppose the two total
costs \(S,T\) tend to infinity and the paths converge
prefix by prefix to two infinite prime paths.
Write \(P=p/2^S,\ Q=q/2^T\) for the normalized finite
roots and \(\alpha,\beta\) for their limiting values.
Assume the product defect is \(PQ-\alpha\beta=
O(2^{-S-T})\). The exact seed identity \(Dpq=2^a+1\)
with \(D\) fixed gives this condition: \(a-S-T=c\)
eventually because its power of two converges to the
positive number \(D\alpha\beta\).

## Cancellation at the first differing marks

Suppose all costs on each path \(i\) lie in an arithmetic
progression of positive integers with least cost \(d_i\)
and spacing \(m_i\). Put
\[
 U_i=(1-2^{-d_i})^{-1},\qquad L_i=1-2^{-m_i}U_i
\]
and assume \(L_i>0\). This assumption applies, for example,
to odd costs with \(d_i=1,m_i=2\). At the first
disagreement with the infinite word, let \(N_i\) be the
earlier of the two differing next cumulative costs. If
the finite word ends with a common prefix, take \(N_i\)
to be the first omitted infinite-path cost.

The path with earlier next cost \(N_i\) has remaining
normalized subtraction in \([2^{-N_i},U_i2^{-N_i}]\).
The other path's subtraction is at most
\(U_i2^{-(N_i+m_i)}\), or zero if it has stopped.
Consequently, for the normalized root error
\(\delta_i\), respectively \(P-\alpha\) and \(Q-\beta\),
\[
 |\delta_i|=b_i2^{-N_i},\qquad L_i\le b_i\le U_i .
\]
The sign identifies which word subtracts at the earlier
cost. If the finite root does not lie at the end of a
prefix of the infinite word, then \(N_i\) is at most
its finite total cost.

Suppose infinitely many pairs have a finite word that
is not a prefix. Pass to a subsequence on which the
same path has this property. Its error has magnitude
at least a fixed positive multiple of \(2^{-S}\) or
\(2^{-T}\), according to the path. Since both total costs
diverge, the exact defect \(2^{-S-T}/D\) is negligible
relative to this error. The identity
\[
 PQ-\alpha\beta=\beta\delta_1+(\alpha+\delta_1)\delta_2
\]
therefore forces the errors to have opposite signs for
large indices and \(|\delta_1|/|\delta_2|\to\alpha/\beta\).
Comparing with the first differing marks, the integer
differences \(N_2-N_1\) are bounded. Passing to a
subsequence of fixed difference gives the necessary
condition
\[
 \frac{\alpha}{\beta}\ \in\
 \bigcup_{k\in\mathbb Z}2^k[L_1/U_2,\,U_1/L_2].
\]
Outside these bands, all sufficiently late finite paths
must therefore end at genuine truncations of the two
fixed infinite paths.

## Two tails in the stable residue class 13 modulo 15

If both fixed heads are \(13\bmod 15\), all subsequent
costs are \(3\bmod 4\). Indeed primality modulo 3 forces
an odd cost, and a cost of \(1\bmod4\) would give a
multiple of 5 from a head of residue \(3\bmod5\).
A cost of \(3\bmod4\) preserves the residue \(13\bmod15\).
Thus \(U_1=U_2=8/7\) and \(L_1=L_2=13/14\). A moving
root off the limiting path requires
\[
 \frac{\alpha}{\beta}\in
 \bigcup_{k\in\mathbb Z}2^k[13/16,\,16/13].
\]

For example, with heads 13 and 73 the limits lie
between their heads minus \(1/7\) and their heads.
It follows that
\(8\alpha/\beta\in[720/511,364/255]\), strictly between
\(16/13\) and \(13/8\), a gap between adjacent bands.
Thus any family with this defect bound from these
heads ultimately consists of exact truncations of the
limiting paths. The band condition leaves the case of
ratios inside a cancellation band open.

## A restriction for roots of the actual binary seed

A prime root of \(2^a+1\) cannot be \(7\bmod 8\).
In that residue class 2 is a quadratic residue and
\((p-1)/2\) is odd, so \(\operatorname{ord}_p(2)\)
is odd. Thus a root having a pure unary predecessor
has final cost at most two.
In particular a tail that has already settled in the
stable class \(13\bmod15\) cannot take further steps to
a seed root. When a pure prime path aiming at the seed
is in the class \(1\bmod15\) above 5, it stays there
with costs \(1\bmod4\) except possibly on its last two
steps. An exit at a cost \(3\bmod4\) leads to residue
\(2\bmod5\), which cannot itself be the root since it
is \(7\bmod8\). The next step, of cost \(1\bmod4\),
enters the stable class \(13\bmod15\), so it must end
at the root. The final cost in either case is one.
If both paths take such exits, their prime roots are
congruent to \(-3\) modulo two to the power of their
respective exit costs plus one. The exact product then
bounds at least one of the exit costs by \(v_2(9D-1)-1\)
for \(a>v_2(9D-1)\).

For two such paths there is a useful conditional
separation. Suppose the first differing choices
are both in the class \(1\bmod4\), allowing one word
to have stopped. If the word with the earlier
differing mark either stops there or follows it with
a cost of at least five, its normalized subtraction is at most
\((1+2/32)2^{-N_i}=(17/16)2^{-N_i}\). The later word
still subtracts at most \((1/8)2^{-N_i}\), since
distinct costs differ by at least four. Thus
\(b_i\in[7/8,17/16]\) at those disagreements. If this
happens on both paths along an infinite sequence of
off-path roots, it requires
\[
 \frac{\alpha}{\beta}\in
 \bigcup_{k\in\mathbb Z}2^k[14/17,\,17/14].
\]
For example the class-\(1\bmod15\) heads 31 and 181
give \(8\alpha/\beta\in[240/181,62/45]\), strictly
between \(17/14\) and \(28/17\). In this example
sufficiently late off-path pairs must either disagree
at an exceptional exit or have a cost below five
immediately after the earlier differing mark on at
least one of the two paths. If neither path exits
the class, that cost must be one.
