# Audit of the genus ≥ 2 step in Path4

I found no fatal gap in lines 510–632, conditional on the earlier
saturation argument, the stated height conjecture and the field setup.
This audit concerns the terminal argument only.

## Descent and moduli

Use a descended curve C₀/H₀ together with the chosen isomorphism
C₀ × H ≅ C over H, respecting Y. This gives the specific embedding
M₀ = H₀(C₀) → M. In particular M₀ ⊗_{H₀} H injects into M by
localising the coordinate ring of a geometrically integral affine
open after base change. Thus a nonconstant rational function on C₀
remains nonconstant in M over H. Regularity of M₀/H₀ also gives
that M₀ ⊗_{H₀} J is a field for every finite extension J/H₀.

[Kovács–Patakfalvi, Corollary 6.19](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs_Patakfalvi__Projectivity.pdf#page=28)
supplies the finite cover carrying the stable family. The normalised
closure of the lifted point still maps finitely to coarse moduli, so
the restricted family has maximal variation. Its generic fibre is
smooth. The hypotheses of [Corollary 8.3](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs_Patakfalvi__Projectivity.pdf#page=40)
hold for positive-dimensional V, and bigness gives the required
section. In dimension zero a regular differential suffices.

For precision, in line 527 the function field inside J is that of the
**number-field model** of V from lines 548–552. The full algebraic
closure of the rationals cannot lie in J. Choose a lift over an
algebraic closure of H₀. Its image is generic in its closure over
the algebraic numbers. The family, section, model and generic
identification use finitely many coefficients. Adjoining the necessary
algebraic constants and images of finitely many generators, then
coefficients of the geometric isomorphism, costs a finite extension
of H₀. There is no need to realise J by rational sequences.

## Codimension-one comparison

Over the good open, base change of the finite étale cover is normal
and has generic field M₀J, hence gives the normalisation there. At a
prime above D the ordinary determinant contributes e−1 and the log
boundary contributes 1−e. Thus the log divisor of Ω pulls back to π*R.

At a node, interpret du/u as the rational representative of the
relative dualising generator on the generic smooth locus. It need
not be a regular Kähler differential at the node itself. Properness
extends the map over the discrete valuation ring, so the coefficient
of the dualising generator to power m is regular there. In the étale
chart, u is generically nonzero and writing u = z^r w for a
uniformiser z and unit w gives du/u = r dz/z + dw/w. Wedging with
θ kills differential terms from the base by separability of J/H₀.
Only one dz/z can survive each wedge, even if several boundary
components meet at the image. This proves div(b) ≥ −m π*R.

## Norm and heights

For E on X and F above E, write e_F and f_F for ramification index
and residue degree. The discrete valuation norm formula gives

    ord_E(b₀) = Σ_{F/E} f_F ord_F(b)
              ≥ −m ord_E(R) Σ_{F/E} f_F e_F = −md ord_E(R).

The same formula on the generic curves gives strictly positive order
at every point over Y = 0. Indeed every extension lies over Y = 0,
where dlog Y has a simple pole with nonzero residue in characteristic
zero and σ is regular. No cancellation or splitting assumption enters.

The sections 1 and b₀ of O_X(mdR) give h(b₀) ≤ md h(R) + O(1)
on the generic sequence. One may resolve the base ideal of this
pencil and subtract its effective fixed divisor, whose height is
bounded below away from its support. The generic sequence avoids
that support on an ultrafilter-large set. The comparison therefore
takes place entirely on rational models. Now b₀ ∈ k ⊂ H contradicts
the nonconstancy preserved by the chosen descent.
