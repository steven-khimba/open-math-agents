# Exact smooth-cut certificates at larger prime caps

Let \(P\) be a prime cap on the exterior input \(I\) of
a nonempty downstream-closed collection, and let \(C\)
be its dyadic cost. The exact abundance is \(A=2^C/I>1\).
Assume the global residual gap satisfies \(D/G>L\), where
\(L=2P^{P^2}\). Then \(0<\log A<1/L\).
Since \(I\) is odd and \(I<2^C\), the sum of its prime
exponents is at most \(C\log 2/\log3<2C/3\).
Writing \(b=(b_p)\) for the signed coefficients in
\(\log A=\sum_{p\le P} b_p\log p\), we have
\[
  \lVert b\rVert_1\le 5C/3,\qquad
  \lVert b\rVert_2^2\le 13C^2/9 .
\]
The following fixed certificates exclude such a collection
through the indicated dyadic costs, rounded down.

| \(P\) | Excluded \(C\) through |
|---|---:|
| 7 | \(3\cdot10^{13}\) |
| 13 | \(2\cdot10^{37}\) |
| 23 | \(6\cdot10^{89}\) |
| 31 | \(10^{143}\) |

Since \(C\le a+1\), these are lower bounds on the required
binary exponent up to a shift of one. The cap applies to
the primes of the actual input, with larger bases allowed
in the collection and in its exterior.

## Exact verification

Choose an integer \(m>0\) and approximate \(m\log p\) by
an integer \(d_p\) with certified error at most
\(\varepsilon\) for each \(p\le P\). Form the lattice with
columns \((\mathbf e_p,d_p)\), where the first coordinates
are the standard basis vectors. A putative cut gives a
nonzero lattice vector of squared length at most
\[
 13C^2/9+(5C\varepsilon/3+m/L)^2 .
\]
A unimodular basis change preserves the lattice. If the
leading Gram determinants of that basis are \(D_j\), with
\(D_0=1\), every nonzero vector has squared length at least
\(\min_j D_j/D_{j-1}\): take the last nonzero integer
coefficient in the basis and project away the preceding
vectors. This bound can be checked by integer elimination.

The [replay](erdos1052-primal-smooth-lattice.py) either
proposes a basis change with PARI/GP or verifies the
[stored certificates](erdos1052-primal-cut-certificates.json)
without PARI/GP. The verification checks unimodularity,
Gram determinants and fixed-point log intervals using
the rational atanh series. Run from the repository root:

    python3 research/erdos1052/erdos1052-primal-smooth-lattice.py \
      --verify research/erdos1052/erdos1052-primal-cut-certificates.json

The same argument permits other bounds on the linear form.
If each physical row in a cut is at least \(L\), the log
abundance is at most \(C/L\), which replaces \(m/L\) by
\(mC/L\). For a singleton subtree with
\(Ar=q^e+1\) and \(U=rA_F\) smooth up to \(P\), assume
\(A\) is also supported up to \(P\) and all its physical
rows, starting at \(r\), are at least \(L\).
Then \(0<\log(AU/q^e)\le(\operatorname{bitlen}(2r)+1)/L\).
The unsigned log coefficients of \(AU\) sum to at most
\(\operatorname{bitlen}(2(q^e+1))\), since \(A_F<2\).
Those bounds give the singleton mode in the replay.
