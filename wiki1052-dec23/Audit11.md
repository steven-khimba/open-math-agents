# Independent audit of the half bound

I found no contradiction in [Half10](Half10.md) under the stated
truncated height hypothesis. This is a written audit of a conditional
bound. It does not settle Erdős #1052.

I checked the statement of [Theorem A, lines 238–249](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249).
It includes the required smooth projective rational-point case with
reduced geometric normal crossings boundary and any ample height.
The discriminant term vanishes over the rationals. I have not verified
the proof of that theorem. Every use below is on a fixed total model
over the rationals. Taking an ultralimit first for each positive rational
error and only then sending that error to zero suffices.

## Two points worth spelling out

**Critical values.** One can avoid the transfer of Rolle's theorem
on the circle. In the notation of Half10, all zeros of the Laurent
polynomial g lie among the roots of Z^(2d)+1. They are simple because
y/q has no poles away from the pole pair, and y has simple zeros.
Neither 1 nor −1 occurs. In the algebraic closure of the ordered
real closure the roots come in inverse pairs, since complex conjugation
takes roots of unity to their inverses. With pole orders h at both ends,

    g(Z) = a ∏ (Z + 1/Z − u_j) = G(Z + 1/Z),

where the h distinct u_j are real and strictly between −2 and 2.
In increasing order the signs of G′ at consecutive roots alternate.
The polynomial intermediate value property gives h−1 real derivative
roots, exhausting the degree, including the case h=1 with no roots.
The other critical points can only be ±1. Thus every finite critical
value away from the two poles is real. For positive C, g²+C has
exactly 4h simple zeros. The divisor of these zeros is linearly
equivalent to twice the polar divisor of g. The remaining log
canonical term is trivial on the genus-zero generic fibre by degree.
This proves the required degree computation over the original field.

**Comparing two dependent transcendental children.** Saturation alone
need not supply a large linear system on the old model. Here is a
relative argument for the appeal to [Mixed9](Mixed9.md). Take a
saturated smooth model (X,D) for the finitely many old data, exposing
y,Y. After adjoining q and the algebraic-over-that-line Q, resolve to
π:W→X with reduced boundary B supporting the full inverse image of D
and the zeros and poles of q,Q. In particular

    N¹(B) ≤ N¹(D) + o(H)

because the only extra primes could come from q,Q and they already
divide y,Y. The line bundle

    M = K_W+B − π*(K_X+D)

has height at most o(H) by the upper inequality upstairs and saturation
downstairs. The maps taking a local top log form ω on X to

    π*ω ∧ dlog q,     π*ω ∧ dlog Q

are global sections of M. Pullback of a boundary parameter is a unit
times a monomial locally along the normal crossings boundary, so
these maps have no unaccounted poles. The first is generically
nonzero. Their ratio therefore has height o(H) and is in F. This is
the logarithmic derivative in q holding the old field fixed.
One includes coefficients of the dependence in the old data before
this calculation. Taking the norm and the order at q=0 shows that
the constant is rational. Clearing the denominator yields the
monomial A in K, the relative algebraic closure of the old field.
Its nonzero height rate follows at a prime with nonzero exponent.
In particular A⁴−1 is nonzero and can now be exposed on an old
model before applying the single-line mark estimate anew. There is
no need for it to have been exposed in the derivative calculation.

For the single-line estimate with a moving C, include C from the
beginning in the small parameter base. Work on the product of the
old model and a line. Over the open where C is a unit, the mark
x²+C is étale and transverse to the pulled-back old boundary.
Resolve any remaining bad fibres without modifying this open.
The discrepancy from the product log canonical formula is supported
over the excluded small base locus. Its positive and negative parts
are bounded by the pullback of a fixed effective divisor there,
costing o(H). The count gains at most the new primes of q²+C,
so saturation forces full radical outside old support.

## Other checks

* In the independent-parent argument the first conic form dp/y²
  has simple poles at the two y zeros and is regular at infinity.
  Multiplication by p adds at most simple poles there. The second
  form dP/Y has no finite pole. Their relative wedges with a base
  generator, or the first forms wedged with dlog q and the base
  generator, give the four stated sections up to a common base
  twist. Their projective height is log p+h(b). The count bound
  log y+o(H) suffices since log y=log p+o(H). The norm in u forces
  b√E rational. E is nonsquare even in F by termwise evaluation.
* For dependent parents the two Pell units have divisors on the same
  two geometric points. The resulting equality of square classes
  implies equal squarefree integers termwise. The descent in
  [PellSupply](PellSupply.md) excludes D>2. For D=2 the growing
  prime index is eventually coprime to d, so the binomial test in
  [Pell10](Pell10.md) applies. A monic factorisation over F(√2)
  would specialise to one of the same degrees over ℚ(√2).
  In [ThirdStep10](ThirdStep10.md) the two positive odd L values
  make 2L²+1 nonsquares even over ℚ(√2), by residue 3 modulo 8
  and odd valuation of the denominator in (2L²+1)/2 at 2.
  Simultaneous sign reversal therefore works even when the two
  quadratic extensions coincide.
* For fixed J, comparable children have exponent two by the radical
  deficit. Their new squarefree labels have log asymptotic to their
  full log heights, excluding membership in A₀. A group with a
  positive S payment has comparable heights by the grouped support
  bound **and** the full radical estimate, which turns valuation
  weight into distinct support. In an unbounded-size contradiction
  sequence the minimum tends to infinity by the chosen size cutoff.
  The two counting tools need only fixed tuple sizes. For Tool II
  choose the threshold for log B/W first, then the S threshold and
  finally the label and size cutoffs.
* A closed child receives its whole power from one supplier, hence
  is smaller than the supplier's full odd power and is inside the
  prefix. Each exceptional child loses at most one parent. A second
  simple child is unreserved by choice, and a simple grandchild has
  a simple parent so cannot be reserved by any repeated row.
  Consequently (1−2/(J+1))m ≤ 2U + O(2^(εk)), which gives the
  proposed coefficient. In the matching variant use all odd rows,
  since the last supplier can be simple.

I reran `python3 check_half10.py` and reproduced 376 shifted
numerators and 50,362 forests, with 110 branching choices and 498
second-step charges. Those finite tests do not address the geometric
hypothesis, uniform cutoffs or the unrestricted finiteness question.
