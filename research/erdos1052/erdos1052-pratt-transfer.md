# Pratt weights on the binary transfer: audit note

## Formal source and its precise scope

The exact Lean proof is at commit
[94f5b8f](https://github.com/lefttosolve2/open-math-agents/blob/94f5b8fcbf08423f43719791f55666dbe39236bc/proofs/Erdos1052.erdos_1052.R2.H2.R4.H2.R3.H1.lean).
It proves the H1 weight construction, with no `sorry`: for every prime `r`, a
completely additive weight `W r` satisfying

\[
 W_r(2)=[r=2],\qquad
 W_r(p)=[p=r]+W_r(p+1)\quad(p\text{ odd prime}),\qquad
 n\leq2^{W_2(n)}.
\]

The reduction at the same commit,
[R3.lean](https://github.com/lefttosolve2/open-math-agents/blob/94f5b8fcbf08423f43719791f55666dbe39236bc/reductions/Erdos1052.erdos_1052.R2.H2.R4.H2.R3.lean),
still assumes its separate finite statement H2.  Thus H1 is a proved lemma,
not a completed proof of Erdős 1052.

## Transfer identities (conditional on the existing compressed ledger)

Use the binary group and notation of
`research/erdos1052/erdos1052-compressed-suppliers.md`, especially its
definition of \(D=D_{2^a}\), \(c=c_{2^a}\), and the assigned simple forest
\(F_{2^a}\).  The group identity there gives

\[
2^a A_{2^a}=2^cD,\qquad1<A_{2^a}<2.
\]

Since \(D\) is odd, this implies exactly

\[
c=a-\lfloor\log_2D\rfloor. \tag{1}
\]

For `r=2`, every simple odd forest node \(p\) has
\(W_2(p)=W_2(p+1)\).  Adding these equations across the forest cancels the
simple factors of the binary successor and of every simple successor.  Its
remaining 2-adic contribution is \(c\) and remaining odd contribution is
\(W_2(D)\).  Hence

\[
 W_2(2^a+1)=c+W_2(D)
 =a-\lfloor\log_2D\rfloor+W_2(D). \tag{2}
\]

For a repeated base \(r\in R\), no node of this simple forest equals \(r\).
Thus \([p=r]=0\) at every cancelled node and the same telescoping gives

\[
 W_r(2^a+1)=W_r(D). \tag{3}
\]

These are not unconditional identities for an arbitrary factorisation of
\(2^a+1\): they depend on the assignment/unique-supplier hypotheses of the
compressed decomposition.  They also do not bound \(a\) by themselves.

## The proposed transfer \(D=3^5=243\)

Here \(\lfloor\log_2D\rfloor=7\), \(W_2(3)=2\), and therefore

\[
 W_2(2^a+1)=a+3,\qquad W_3(2^a+1)=5. \tag{4}
\]

For the local core \(3^5,31,61\), the simple rows 31 and 61 are residual,
so neither is a node of the binary forest. The same cancellation gives
\(W_{31}(2^a+1)=W_{61}(2^a+1)=0\), since neither occurs in the expansion
of \(D=3^5\). This is a necessary-filter statement, not an assertion that
the factors named below form a UPN.

An independently replayed GP verifier,
[the PARI/GP replay](erdos1052-pratt-transfer.gp), factors
\(2^a+1\) and recursively every successor appearing in the weight recursion
for \(1\leq a\leq80\).  It calls PARI/GP `isprime` on every returned factor;
its default is a *proven* primality test (the script was also run successfully
with output `[14, 20, 25]`).  Thus, subject to trusting PARI/GP's arithmetic,
this is an exact finite computation rather than a probable-prime scan.  It
finds that (4) leaves only

\[
a=14,20,25.
\]

The \(W_2\)-condition alone leaves
\(14,18,20,21,22,23,25,30\) in this range.  The computation has no claim
beyond the stated finite range. Run `python3 erdos1052-pratt-transfer-replay.py`
to reject a PARI error as well as a missing final check.

## Direct supplier checks for the three survivors

Each survivor contradicts *the exact transfer \(D=3^5\)*, not merely the
weight equations.  The reason is that any newly repeated prime appearing in
the binary group's successor product is a divisor of \(D\).

* \(a=14\): \(2^{14}+1=5\cdot29\cdot113\), while
  \(29+1=2\cdot3\cdot5\).  The binary group product contains \(5^2\), so
  5 is repeated and \(5^2\mid D\), impossible for \(D=3^5\).
* \(a=20\): \(2^{20}+1=17\cdot61681\), and
  \[
  61681+1=2\cdot30841,\quad
  30841+1=2\cdot7\cdot2203,\quad
  2203+1=2^2\cdot19\cdot29.
  \]
  If any displayed intermediate is repeated, it already introduces a prime
  other than 3 into \(D\).  Otherwise they are simple; then
  \(19+1=2^2\cdot5\) and \(29+1=2\cdot3\cdot5\), putting \(5^2\) in
  \(D\).  Either way \(D\ne3^5\).
* \(a=25\): \(2^{25}+1=3\cdot11\cdot251\cdot4051\),
  \(4051+1=2^2\cdot1013\), and
  \(1013+1=2\cdot3\cdot13^2\).  If 1013 is not already repeated, it is
  simple and its successor puts \(13^2\) in \(D\); either case contradicts
  \(D=3^5\).  (The occurrences of 3 in this binary group total exactly five,
  which is consistent with the proposed transfer.)

Consequently, conditional on the compressed-supplier setup and the checked
finite factorisation/weight scan, there is no binary exponent \(a\le80\) for
the exact transfer \(D=3^5\).  The later [uncapped abundance-gap certificate](erdos1052-uncapped-243-gap.md) supplies an independent upper bound \(a\le60\) for this core, closing it when combined with the finite scan here.
