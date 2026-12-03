# Residue bounds for terminals close to powers of two

Let \(D=aP-C2^\beta>0\) be the positive integer defect of a
[supplier cut](weighted-ray-cut-separation.md), with \(P\) the
product of its terminal labels, \(a,C\) positive integers and
\(\beta\ge0\). Suppose a terminal \(p\) has the form
\(p=2^k\pm\delta\), where \(k\ge3\) and \(\delta\) is a positive
odd integer. Write \(\beta=mk+r\), with \(0\le r<k\), and set
\(W=C\delta^m\). The upper-side bounds assume \(C\) odd; an even
part can instead be absorbed into \(\beta\). If
\[
                              W\delta\le2^{k-3},
\tag{1}
\]
we have the following bounds:

- If \(p=2^k-\delta\), then \(D\ge2^{k-2}/W\).
- If \(p=2^k+\delta\) and \(m\) is even, then \(D\ge2^{k-2}/W\).
- If \(p=2^k+\delta\) and \(m\) is odd, then \(D\ge W2^r\)
  when \(W2^r\le2^{k-1}\), and \(D>2^{r-1}\) otherwise.

These are local bounds on a marked terminal; there is no condition
on the number, charges or geometry of the other components. In
particular, no restriction on the number of binary digits of
\(\delta\) is needed.

## Folding one high block

Put \(N=2^k\), and write \(W2^r=AN+B\) with \(0\le B<N\).
Then \(B\le N-2^r\), \(A\delta\le (W\delta/N)2^r\), and
\(D\equiv-C2^\beta\pmod p\).

On the lower side \(C2^\beta\equiv B+A\delta\pmod p\). If
\(W2^r\le N/2\), then \(A=0\) and the positive opposite residue is
at least \(N/2-\delta\ge N/4\). Otherwise
\(2^r>N/(2W)\), so \(\delta<2^r/4\) and \(A\delta\le2^r/8\)
by (1). Thus \(0<B+A\delta<p\), and
\[
               p-(B+A\delta)>2^{r-1}>N/(4W).
\]
Here positivity also holds for \(B=0\), since then \(A>0\).

On the upper side \(C2^\beta\equiv(-1)^m(B-A\delta)\pmod p\).
Since \(W\) is odd and \(r<k\), we have \(B\ge 2^r\). Thus
\(Y=B-A\delta\) lies strictly between 0 and \(p\), and
\(Y>2^{r-1}\). For even \(m\) the opposite residue is \(p-Y\).
In the small case \(W2^r\le N/2\) this is at least \(N/2\);
otherwise it is at least \(2^r>N/(2W)\). For odd \(m\), the
least positive residue is \(Y\) itself, which equals \(W2^r\)
in the small case. This proves all three bounds.

## Consequences for small defects and binomial seeds

On the lower side, allowing failure of (1) gives the unconditional
alternative
\[
                    C\delta^m\max(D,\delta)\ge2^{k-3}.
\tag{2}
\]
This gives a large lower bound for \(D\) when \(\log\delta=o(k)\)
and the total cut exponent is \(O(k)\). For \(\delta=1\) it
recovers the [Mersenne terminal bound](rational-gain-fresh-leaf-density.md#independent-terminal-modulus-saving-for-any-forest-cut),
including when the cut exponent is much larger than \(k\).

For a neutral marked subtree with total span \(k\), least leaf
span \(h\) and terminal \(p\), cancellation gives
\(p=2^k-\delta\) and the [leaf path cover](limit-abundance.txt)
gives \(\delta\ll2^{k-h}\). If \(C\) is fixed, \(\beta=O(k)\)
and \(\log_2 D=o(k)\), (2) forces
\[
                        h\le \frac{m}{m+1}k+o(k).
\]
Indeed the logarithm of the left side in (2) is at most
\((m+1)(k-h)+o(k)\). Thus in a near-minimal cut, a marked subtree
carrying a positive proportion of the span cannot have all its
leaves close to its own span. This restriction does not assume
that any near-minimal cuts occur.

Independently, let an odd integer \(p=2^k\pm\delta>1\) divide
\(2^E+1\), and now take \(m=\lfloor E/k\rfloor\) and \(C=D=1\).
If \(\delta^{m+1}\le2^{k-3}\), then necessarily
\[
                     p=2^k+1,\qquad k\mid E,\qquad E/k\text{ odd}.
\tag{3}
\]
This uses only the congruence \(1\equiv-2^E\pmod p\). The lower
side and the even upper case would give \(1\ge2^{k-2}/W\ge2\).
On the odd upper side the large case has \(2^r>N/(2W)\ge4\),
also impossible. The small case therefore has \(W2^r=1\), giving
\(r=0\) and \(\delta=1\) since \(m\ge1\). If \(p\) is prime,
\(k\) must additionally be a power of two by the usual factorization
of \(X^d+1\) for odd \(d\). This classifies divisors close to powers
of two on either side under the explicit approximation threshold.
In particular, for a proper divisor of a Fermat seed with
\(E=2^t\), (3) is impossible. Every such divisor satisfies
\[\log_2\delta>\frac{k-3}{\lfloor E/k\rfloor+1}
                \ge\frac{k(k-3)}{E+k}.\]
The same bound applies at a lower dyadic center for any seed
divisor of \(2^E+1\), including in a primitive cyclotomic factor.
For neutral roots this improves the leading factor in the
elementary size bound in the [near-dyadic root sieve](near-dyadic-root-sieve.md#elementary-reduction-and-the-unary-subtree).

For a neutral unary root of span \(k\) with leaf exponent \(h\),
its internal span is \(k-h\) and the deficit is at most
\(O(2^{k-h})\). Consequently, a set of \(r\) such seed roots with
total span \(K\) spends at least
\[
                         \frac{K^2}{rE+K}-O(r)
\]
internal dyadic bits. Sum the bound \(k(k-3)/(E+k)-O(1)\),
and use Cauchy–Schwarz on \(\sum k^2/(E+k)\). This statement
allows all remaining seed roots and their subtrees to have
arbitrary shape.

## Charged centers

The same calculation works for \(p=Q2^k\pm\delta\), where \(Q\ge1\)
is odd, for example a power of the repeated prime. Multiply the
defect by \(Q^m\). Modulo \(p\) this clears the denominator in
\((Q2^k)^m\equiv(\mp\delta)^m\), so the residue still comes from
\(W2^r\). In the block proof use \(N=Q2^k\), assume
\(W\delta\le N/8\), and replace \(D\) by \(Q^mD\) in the three
bounds. Remainders modulo \(N\) are multiples of \(2^r\), and
the upper-side remainder is nonzero when \(W\) is odd, because
\(v_2(W2^r)=r<k\). The rest of the block proof is unchanged.
In particular the lower-side alternative is now
\[
                  C\delta^m\max(Q^mD,\delta)\ge Q2^{k-3}.
\]
The least-leaf bound still holds for charged subtrees with fixed
core budget and bounded \(m\), since \(\delta\ll Q2^{k-h}\)
for least leaf span \(h\) and the additional \(Q\) factors are bounded.

If \(C=D=1\) comes from \(p\mid2^E+1\), require both
\(\delta^{m+1}\le Q2^{k-3}\) and \(4Q^m\delta^m<Q2^k\).
Then the lower side and the even upper case contradict
\(Q^m<N/(4W)\). In the odd upper case with \(W2^r>N/2\),
the positive residue is greater than \(2^{r-1}>N/(4W)>Q^m\),
again a contradiction. In the small case the residue is
\(W2^r\), so equality with \(Q^m<p\) forces \(r=0\) and
\(\delta=Q\), since \(m\ge1\). Thus a prime near a charged center
with \(Q>1\) cannot lie in this range: the only remaining label
would be \(Q(2^k+1)\).

## Rational dyadic centers

More generally suppose \(U p=Q2^k\pm\delta\) with positive odd
\(U,Q\). The modulus \(U p\) divides \(UQ^m D\pm U W2^r\)
with the same signs as before: first reduce modulo \(p\), then
multiply the resulting divisible integer by \(U\). Apply the
same block bounds with weight \(UW\) and defect \(UQ^mD\).
No primality of the modulus was used in the block argument.

In particular, for a divisor of \(2^E+1\) assume
\[
       U\delta^{m+1}\le Q2^{k-3},\qquad
       4U^2 Q^m\delta^m < Q2^k,
       \qquad m=\lfloor E/k\rfloor .
\]
The only possible case is the odd upper side with a small block,
where the exact residue equality \(U\delta^m2^r=UQ^m\) forces
\(r=0\) and \(\delta=Q\). Thus \(E/k\) is odd and
\[
                            p=\frac Q U(2^k+1).
\]
For coprime \(Q,U\) and a prime \(p>Q\), this also forces \(Q=1\).
The statement permits a genuine proper prime divisor when
\(U>1\), namely a quotient of the smaller binomial.

[Exact modular replay](check_near_power_terminal_residues.py)
checks both sides, the parity split, and the binomial classification.
[Output](near-power-terminal-residues.out) ·
[Lean check of the high-block inequalities](NearPowerTerminalResidue.lean)
