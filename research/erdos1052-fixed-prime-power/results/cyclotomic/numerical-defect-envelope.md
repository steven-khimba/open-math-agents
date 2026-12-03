# The defect envelope is set by the first omitted label

Consider an ordinary supplier forest for a fixed repeated prime \(q\) and fixed charge bound \(e\). Suppose its infinite gain is a fixed rational \(R\). For any finite downward-closed cut \(F\), let \(S\) be its span, \(J\) its charge, \(P\) its terminal product, and \(m\) its least omitted ordinary label. Define
\[
 2^s=2^S q^J/R,\qquad \delta=P-2^s>0,\qquad d=\log_2\delta.
\]
Exact cancellation gives \(R/\rho(F)-1=\delta 2^{-s}\). Then
\[
 0\le d-s+\log_2m\le O_e(\log(2+\log m)).
 \tag{1}
\]
There is no bound on terminal width, and \(F\) need not be a numerical cut.

## Proof and optimization over cuts

The missing factor at \(m\) gives \(R/\rho(F)-1\ge1/m\). For the upper bound, use the smaller numerical cut \(F_m\) of labels below \(m\). Every omitted vertex is on a path starting either at an omitted ordinary leaf or at the first omitted supplier of a terminal of \(F_m\). Along an upward path the next label is at least twice the current label minus one, so a path starting at \(r\) contributes at most \(2/(r-1)\) to the reciprocal sum.

The numerical cut has at most \(e+\log_2(m+1)\) terminals. Each has a distinct leaf in its disjoint descendant subtree. The charged leaves number at most \(e\), and the neutral leaves are distinct Mersenne primes. Among omitted leaves, the charged ones contribute \(O_e(1/m)\). The neutral ones also contribute \(O(1/m)\), by summing the powers \(2^{-k}\) for their distinct exponents \(k\ge\log_2(m+1)\). The paths starting directly above the cut contribute \(O_e((1+\log m)/m)\). Since \(\log(1+1/p)\le1/p\), the same upper bound applies to \(R/\rho(F)-1\), with a changed constant. This proves (1).

Among cuts with prescribed first omitted label \(m\), the numerical cut \(F_m\) minimizes \(s\), because \(S\) and \(J\) are monotone under inclusion. In any exhaustion, \(m\to\infty\), and (1) implies \(\log_2m\le s+O(1)\), because \(\delta\) is bounded below by the least positive unit of a fixed rational lattice. Thus the existence of arbitrarily late cuts with \(d=o(s)\) is equivalent to the existence of arbitrarily late numerical cuts with
\[
 s(F_m)=\log_2m+o(\log m).
\]
In one direction, replace each candidate cut by the numerical cut with the same \(m\); in the other, apply (1) directly. More generally, along cuts with the same growing first omissions, the numerical cut minimizes \(d/s\) up to an additive \(o(1)\), by (1).

After all charges occur, the actual next label above \(F_m\) satisfies \(m=2^bX-1\), where \(b=v_2(m+1)\) and \(X\) is the old terminal product consumed by \(m\). Let \(Y=P/X\) be the remaining terminal product. Since \(\log_2P=s+O(1)\), (1) gives
\[
 d=\log_2Y-b+O_e(\log(2+\log m)).
\]
An actual node consuming all but \(o(s)\) of the terminal logarithmic mass therefore produces a preceding small-defect cut. Large \(b\) can have the same effect with a larger spectator product.

## Finite Fermat packets with dispersed seed mass

The same argument applies to every proper cut of a finite packet with normalized target \(R\), full gain \(R/(1+2^{-E})\), and terminal product dividing \(2^E+1\). Every omitted label is at most the largest seed label, hence at most \(2^E+1\). In the tail estimate the normalization adds \(2^{-E}=O(1/m)\), so (1) is unchanged.

If all seed labels are at most \(2^{\alpha E+o(E)}\), where \(0\le\alpha\le1\), a proper cut with \(d=o(s)\) necessarily has \(s\le\alpha E+o(E)\). Indeed \(m\le2^{\alpha E+o(E)}\) and \(\log_2m=s+o(s)\), while \(s=O(E)\) for these packets. In the subexponential case \(\alpha=0\), every proper cut of span \(\Omega(E)\) has \(d/s=1-o(1)\). For a whole pure Fermat binary packet with exact seed product \(2^E+1\), the last cut still has \(\delta=1\). Thus a full exact normalization need not give any small-defect cut in the bulk of a dispersed witness.

## A rational product with no small-defect cuts without primality

Keep the exact odd unary law and distinct increasing labels, but allow a label to be composite. A two-ray model with rational total gain can then keep every late cut far from minimal.

Choose
\[
 \lambda_1=37/50,\qquad \lambda_2=32/37,\qquad \lambda_1\lambda_2=16/25.
\]
In ray \(i\) use the odd values of \(u_i(n)=\lceil2^n\lambda_i\rceil\), beginning at \(n=2\) for the first ray and \(n=3\) for the second. The first labels are \(3\) and \(7\), with their respective Mersenne shifts. Since both mantissas are non-dyadic, doubling an exponent changes \(u\) into \(2u\) or \(2u-1\). Consecutive odd marks with gap \(b\) therefore obey the exact ordinary supplier law \(u_{\rm new}=2^b u_{\rm old}-1\). There are infinitely many odd marks because an eventual permanent doubling would make the mantissa dyadic.

The same assertions hold for any \(\lambda_1\in(47/64,3/4)\) and \(\lambda_2=16/(25\lambda_1)\) when both are non-dyadic. Throughout this interval \(64/75<\lambda_2<1024/1175\). For two marks at the same exponent \(n\ge4\), the second argument of the ceiling function exceeds the first by more than 1. At exponent 3 their ceilings are 6 and 7. At distinct exponents every argument at the higher exponent exceeds every argument at the lower exponent by more than 1, using \(2(47/64)-1024/1175>1/2\) and the minimum exponent 2. Thus all odd labels in the two rays are distinct.

The gain through an odd mark \(n\) on ray \(i\) is exactly \(2^n/u_i(n)\). Therefore the total limiting gain is \(25/16\). For cuts through both rays at marks \(n,m\), put \(\theta_1=u_1(n)-2^n\lambda_1\) and \(\theta_2=u_2(m)-2^m\lambda_2\). The exact defect is
\[
 \delta=\lambda_1 2^n\theta_2+\lambda_2 2^m\theta_1+\theta_1\theta_2.
\]
For the displayed rational mantissas, \(\theta_1\ge1/25\) and \(\theta_2\ge1/37\) uniformly. Consequently \(d\ge\max(n,m)-O(1)\ge s/2-O(1)\). If one ray is absent from the cut, its whole gain is omitted and \(d=s-O(1)\). The [exact replay](check_numerical_defect_envelope.py) checks the finite-prefix identities and lower bound with rational arithmetic.

The same obstruction can hold with **both ray gains irrational**. Allow \(\lambda_1\) to vary in the interval above. For each fixed \(n\), the set where \(0<\lceil2^n\lambda_1\rceil-2^n\lambda_1<n^{-2}\) has measure \(O(n^{-2})\), by counting the dyadic grid intervals of length \(2^{-n}n^{-2}\). The same holds for \(\lambda_2\) viewed as a function of \(\lambda_1\), because this change of variable and its inverse have bounded derivatives on the respective intervals. The sums of these exceptional measures converge, so almost every parameter is in only finitely many of the exceptional sets. Excluding the rational parameters gives both mantissas irrational. For any one of these parameters, shrinking a positive constant to handle the finitely many small positions yields \(\theta_i\ge c/(n+1)^2\) on both rays. The exact defect formula gives \(d\ge s/2-O(\log(s+2))\) for every sufficiently late cut. The model preserves exact local shifts, distinct odd labels, and rational total gain. It does not impose primality, so it only rules out a small-defect existence argument using those preserved properties alone.
