# An unconditional bound on repetitions of a cube class

Fix a candidate sequence with \(x_i=U_i+U_i'\), \(U_i=A_0\lambda^i\), \(U_iU_i'=1/2\), and \(\lambda>1\) a norm-one quadratic unit. Here \(A_0=(x_0+y_0\sqrt D)/2\) comes from an integer norm-two solution. In particular \(2A_0\) and \(2/A_0\) are algebraic integers. Call a powerful integer other than the middle square strictly between \((x_i-2)^2\) and \(x_i^2-2\) an intruder. Its cube class is specified by the cube-free positive integer \(a\) in its unique representation \(a^2b^3\).

Fix any \(0<\kappa<1/2\). For all sufficiently large \(i\), take any set of at least two indices in \([i,i+\kappa i]\), all in one residue modulo three, at each of which an intruder of the same cube class occurs. If \(s\) is the span and \(g\) the gcd of their differences, then
\[
\lambda^{s-4g}\le120000 .
\]
The threshold is uniform in \(a\), and \(a\) can be different in every window. In the \(D=23\) candidate sequence, \(\lambda=(24+5\sqrt{23})^{23}\), so \(s\le4g\). Consequently all the indicated hits lie among at most five equally spaced slots. Over all three residues, any one cube class occurs at at most 15 indices in a window of length proportional to its starting index. This proves an unconditional bounded-multiplicity result. The [conditional separation result](recurrence.md) gives a tighter bound of three for fixed-length windows.

## Trace interpolation

Relabel the first selected index as \(i\). This only increases the allowable span \(\kappa i\). Write the selected indices as \(i+j\) with \(j=0,\ldots,s\) restricted to the given offsets. Put \(T_j=(U_{i+j}/a)^{2/3}\), and write the intruder as \(a^2 b_j^3\). For \(U_{i+j}\ge4\) its square root is between \(U_{i+j}-2\) and \(U_{i+j}\). The upper bound uses \(x_{i+j}^2-2=U_{i+j}^2-1+1/(4U_{i+j}^2)\). By the mean value theorem,
\[
b_j=T_j+e_j,\qquad -2T_j/U_{i+j}< e_j<0.
\]
Set \(\mu=\lambda^2\), \(L_j=\lambda^{2j/3}=\mu^{j/3}\) for the selected offsets. Then \(T_j=L_jT_0\). For each \(0<j<s\) in the set, the exact relation
\[
S_{(s-j)/3}b_0 - S_{s/3}b_j + S_{j/3}b_s=0,
\qquad S_d=\frac{\mu^d-\mu^{-d}}{\mu-\mu^{-1}}
\]
holds at sufficiently large \(i\). The coefficients are integers by the recurrence of \(S_d\) with integral trace. The combination vanishes for the \(T\)'s. Each coefficient is at most \(\lambda^{2s/3}/(\mu-\mu^{-1})\) and \(|e_j|\le 2A_0^{-1/3}\lambda^{-i/3}\), uniformly in \(a\). Thus the absolute value of the integer combination is \(O(\lambda^{(2s-i)/3})<1\) for all these relations at once, since \(s\le\kappa i\).

Thus every selected \(b_j=L_j\gamma+L_j^{-1}\gamma'\), with \(\gamma=(b_s-L_s^{-1}b_0)/(L_s-L_s^{-1})\) and prime denoting quadratic conjugation. Using the relation at zero and at \(j>0\) also gives
\[
(L_j-L_j^{-1})\gamma=b_j-L_j^{-1}b_0\in\mathcal O_K .
\]
The factors \(L_j-L_j^{-1}\) generate the same ideal as \(L_g-L_g^{-1}\). Indeed, up to units these are the factors \(\mu^{2j/3}-1\), and factoring out \(\mu^{2u/3}\) in the difference of the factors for offsets \(v>u\) reduces to the offset \(v-u\). The Euclidean algorithm therefore reduces the ideal to the gcd of the offsets. Put \(\Delta=L_g-L_g^{-1}\). Then \(\Delta\gamma\) is integral.

## The norm estimate

Define \(E_j=(a^2(L_j\gamma)^3-U_{i+j}^2)/U_{i+j}\). Since \(L_j^3=\lambda^{2j}\), we have \(E_j=\lambda^jE_0\). Also \(2\Delta^3 E_0\) is integral, because \(2U_i\) and \(2/U_i\) are integral. If \(E_0=0\), then \(\gamma=T_0\) and \(\gamma'>0\), since \(a^2(\gamma')^3=(U_i')^2\). This contradicts \(b_0<T_0\). Hence
\[
|N(E_0)|\ge 1/(4|\Delta|^6)\ge \tfrac14\lambda^{-4g},
\]
where \(N(\Delta)=-\Delta^2\).

For the upper bound put \(F_j=T_j/U_{i+j}\). At the final offset, solving the two endpoint equations gives
\[
|L_s\gamma-T_s|\le\frac{2F_s+2L_s^{-1}F_0}{1-L_s^{-2}}\le 6 F_s
\]
because \(L_s\ge2\) and \(F_s=L_s^{-1/2}F_0\). Dividing by \(L_s\) gives \(|\gamma-T_0|\le6F_0\), so \(b_0=\gamma+\gamma'\) implies \(|\gamma'|\le8F_0\). Once \(U_{i+s}\ge12\), the last-offset estimate gives \(|E_s|\le29\), by the difference of cubes and \(a^2T_s^3=U_{i+s}^2\). At the other embedding
\[
|E_0'|\le 2U_i a^2(8F_0)^3+1/(2U_i)<1025.
\]
Consequently \(|N(E_0)|=|E_sE_0'|\lambda^{-s}<30000\lambda^{-s}\). Combining the bounds gives the assertion.

In particular, for \(D=23\) a window of \(M\) obstructed indices in the stated range must use at least \(\lceil M/15\rceil\) cube classes. This controls even an adversarial choice of a fixed number of classes in each window. An unrestricted obstruction could still use a different class at every index.
