# The moving-kernel tail obstruction

## Setting

In the proposed 23-family, the composition argument supplies a systematic
powerful intruder on the subsequence of candidate indices
\(k\equiv3\pmod 7\).  In the notation of that argument, its form is

\[
 Q=A(t)^2(t^2-1)^3,
\]

where \(t\) runs through distinct solutions of

\[
 t^2-23s^2=2.
\]

The canonical squarefree core of \(Q\) is

\[
 \kappa(Q)=\kappa(t^2-1),
\]

where \(n=b^2\kappa(n)\) and \(\kappa(n)\) is squarefree.  This core escapes
every fixed cutoff.  That statement has both a quantitative abc proof and an
unconditional qualitative proof.

## Quantitative abc check

Use the identity

\[
 t^2(t^2-2)+1=(t^2-1)^2.
\]

The summands are coprime.  Put \(R=\operatorname{rad}(t^2-1)\).  Since
\(t^2-2=23s^2\),

\[
\begin{aligned}
 \operatorname{rad}\bigl(t^2(t^2-2)(t^2-1)^2\bigr)
 &\leq \operatorname{rad}(t)\operatorname{rad}(23s^2)R\\
 &\leq 23tsR\\
 &\ll t^2R.
\end{aligned}
\]

The constant form of abc therefore gives, for every \(\eta>0\),

\[
 t^4\ll_\eta(t^2R)^{1+\eta},
\]

and hence

\[
 R\gg_\eta t^{4/(1+\eta)-2}
   =t^{2-4\eta/(1+\eta)}.
\]

If \(t^2-1=b^2K\) with \(K\) squarefree, then

\[
 R=\operatorname{rad}(bK)\leq bK=\sqrt{(t^2-1)K}.
\]

Consequently

\[
 K\geq\frac{R^2}{t^2-1}=t^{2-o(1)}.
\]

Thus abc proves that these particular intruders have almost the largest
possible squarefree core.

## Unconditional escape from every fixed cutoff

The qualitative assertion \(\kappa(t^2-1)\to\infty\) along the Pell sequence
does not require abc.

Fix a positive squarefree integer \(K\).  The condition
\(\kappa(t^2-1)=K\) gives an integer \(a\) satisfying

\[
 t^2-Ka^2=1.
\]

Together with \(t^2-23s^2=2\), this is the affine part of the projective curve
in \(\mathbf P^3\)

\[
\begin{cases}
 T^2-23S^2=2W^2,\\
 T^2-KA^2=W^2.
\end{cases}
\]

This complete intersection of two quadrics is smooth.  Indeed, if the first
gradient were \(\lambda\) times the second, its four coordinates would give

\[
 (1-\lambda)T=0,\qquad S=0,\qquad \lambda KA=0,
 \qquad(\lambda-2)W=0.
\]

If \(\lambda=0\), the equations of the curve force all four coordinates to
vanish.  If \(\lambda\ne0\), then \(A=0\).  When \(W\ne0\), one has
\(\lambda=2\) and hence \(T=0\), contradicting the second quadric.  When
\(W=0\), that quadric again gives \(T=0\).  Either way only the forbidden all
zero tuple remains.  A smooth complete
intersection of two quadrics in \(\mathbf P^3\) has genus one.

Siegel's theorem therefore implies that the affine curve has only finitely
many integral points for this fixed \(K\).  For a fixed cutoff \(B\), there
are only finitely many squarefree \(K\leq B\), so only finitely many Pell
parameters \(t\) can satisfy

\[
 \kappa(t^2-1)\leq B.
\]

It follows that \(\kappa(t^2-1)\to\infty\) along any unbounded sequence of the
relevant distinct Pell solutions.

## Consequence for a tail argument

For every fixed kernel cutoff \(B\), all sufficiently large indices
\(k\equiv3\pmod7\) have a systematic intruder whose squarefree core exceeds
\(B\).  Hence the upper density, among all candidate indices, of candidates
spoiled by a kernel in the moving tail is at least \(1/7\).

This shows why pointwise distribution results for each fixed kernel cannot be
summed without a uniform tail theorem.  The obstruction moves to a new kernel
as the candidate index grows.  It does not by itself decide whether the other
six residue classes contain infinitely many consecutive progressions.
