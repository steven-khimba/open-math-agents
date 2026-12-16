# Blocks avoiding one foreign core

Let \(x_n=A\lambda^n+B\lambda^{-n}\) be an integral Pell candidate sequence as in [the orbit model](dec16-pell-core-dynamics.md). Set
\[
U_h=\frac{\lambda^h-\lambda^{-h}}{\lambda-\lambda^{-1}}.
\]
The \(U_h\) are integers by the recurrence with trace \(C=\lambda+\lambda^{-1}\in\mathbb Z\), starting with \(U_0=0,\ U_1=1\).

Fix a foreign squarefree core \(b\ne D\) and a positive integer \(H\) such that \(c=2/b^{3/2}\le 1/U_{2H}\). Then infinitely many blocks of \(H\) consecutive indices avoid \(b\). More precisely, every chain of relaxed hits with successive gaps at most \(H\), starting at index \(n\), spans \(o(n)\) as \(n\to\infty\), uniformly in the choice of chain. Here a relaxed hit is \(y_n=\{x_n/(b\sqrt b)\}\in(0,c)\), a necessary condition for the core to place a powerful number in the slot.

For any three successive indices in such a chain with gaps \(h,k\), both exponential modes of \(x_n\) satisfy
\[
U_k x_i-U_{h+k}x_{i+h}+U_hx_{i+h+k}=0.
\]
The same linear combination of the \(y\)'s is an integer. It lies strictly between \(-1\) and \(1\), since \(U_k+U_h\le U_{h+k}\le U_{2H}\). The first inequality follows from the addition formula for \(\sinh\) at positive arguments. Hence the combination vanishes. The first two hits determine a linear combination of the two exponential modes, and the vanishing relation gives that same combination at every selected index.

If the chain spans \(L\), the values of this linear combination at offset \(t\in[0,L]\) are
\[
\frac{\lambda^{L-t}-\lambda^{-(L-t)}}{\lambda^L-\lambda^{-L}}\,y_n
+\frac{\lambda^t-\lambda^{-t}}{\lambda^L-\lambda^{-L}}\,y_{n+L}.
\]
There is a selected index at distance at most \(H\) from the midpoint, so at that index \(y_{n+t}\le 2c(1-\lambda^{-2})^{-1}\lambda^{-L/2+H}\) when \(L\ge1\). If a sequence of chains had spans at least \(\eta n\) for some \(\eta>0\), truncate each at its first hit of offset at least \(\eta n\). Its new span is at most \(\eta n+H\), so the bound at the selected midpoint decays exponentially in \(n+t\). This contradicts [exponential separation from zero](dec16-pell-foreign-core-separation.md) for arbitrarily large starting indices.

If fewer than infinitely many blocks avoided \(b\), all sufficiently late blocks of \(H\) indices would contain a relaxed hit. The late hits would then form an unbounded chain with successive gaps at most \(H\), contradicting the span bound. The conclusion concerns one fixed core. Other cores may place powerful numbers in the same blocks.
