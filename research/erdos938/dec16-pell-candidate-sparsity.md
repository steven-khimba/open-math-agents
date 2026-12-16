# Conditional sparsity of all two-square candidates

Assume the constant form of abc. For every \(\varepsilon>0\), there are \(O_\varepsilon(X^\varepsilon)\) integers \(3\le x\le X\) for which \(x^2-2\) is powerful. This counts every candidate of the two-square branch before testing intervening powerful integers. No fixed Pell parameter is assumed.

If \(x\) were even then \(x^2-2\equiv2\pmod4\), so \(x\) is odd. Write \(x^2-2=u^2v^3\) with squarefree \(v\). The three positive terms in \(2+(x^2-2)=x^2\) are pairwise coprime. Their radical is at most \(2xuv\), and \(uv=\sqrt{x^2-2}/\sqrt v<x/\sqrt v\). The constant form of abc, with parameter \(\eta>0\), therefore yields

\[
x^2\le C_\eta(2x^2/\sqrt{v})^{1+\eta},
\qquad
v\ll_\eta x^{4\eta/(1+\eta)}.
\]

For each \(v\), the [least-seed classification](odd-pell.md) puts every positive solution of \(x^2-vy^2=2\) in one odd-power Pell orbit, with the growth base at least \((3+\sqrt 7)/\sqrt2>1\). Thus at most \(O(\log X)\) solutions occur for each \(v\), with an absolute constant. The impossibility of \(v=1\) follows directly from \((x-y)(x+y)=2\). Choose \(\eta\) so that \(4\eta/(1+\eta)<\varepsilon\), then absorb the logarithm.

This sharpens the distinction between the two counting questions. The [clean-slot theorem](dec16-two-square-slot-density.md) counts a positive proportion of all integers, even within a fixed arithmetic progression. The sparse candidate count above is compatible with every candidate landing outside those clean slots, and also with infinitely many candidates landing inside. Neither argument establishes the required intersection. For the original question a conditional upper bound \(O_\varepsilon(X^\varepsilon)\) on clean triples was already known locally; the argument here applies to the wider two-square candidate set.
