# A sharper two-adic return bound

Put `x = 2^z`.  From

\[
  x p^v=1-(1-x)^f,
  \qquad p=2^d-1,
\]

and oddness of `v`,

\[
 p^v=(-1+2^d)^v\equiv-1+v2^d\pmod {2^{d+z}}.
\]

The correction vanishes after multiplication by `x`, so

\[
 (1-x)^f\equiv1+x\pmod {2^{d+z}}.                 \tag{1}
\]

The two-adic logarithm is an isometry on `1+4 Z_2`, and
`v_2(log(1-x))=z`.  Taking logs in (1) and dividing therefore gives

\[
 f\equiv \frac{\log(1+x)}{\log(1-x)}\pmod {2^d}. \tag{2}
\]

The quotient has expansion

\[
 \frac{\log(1+x)}{\log(1-x)}
 =-1+x-\frac{x^2}{2}+\frac{5x^3}{12}+O_2(2^{4z-3}). \tag{3}
\]

For a direct valuation proof, subtract the displayed cubic polynomial
times `log(1-x)` from `log(1+x)`.  The terms through degree four
cancel.  In every degree `m >= 5`, the four possible denominator
valuations are bounded by those of `m`, `m-1`, `2(m-2)`, and
`12(m-3)`.  The first contribution vanishes in odd degree; in its
first possible degree `m=6` it has valuation at least `6z-5`.  Using
`v_2(k) <= k-1` for the other three contributions gives valuation at
least `m(z-1)+2`.  Thus every term has valuation at least `5z-3`.
Division by `log(1-x)`, of valuation `z`, proves (3).

Dropping the cubic term recovers the proposed congruence modulo
`2^(3z-2)` and its least positive residue

\[
 L=2^{3z-2}-2^{2z-1}+2^z-1
  =(2^{z-1}-1)(2^{2z-1}+2)+1.
\]

Thus the proposed deduction

\[
 d\ge (z-1)(2^{2z-1}+2)
\]

is valid.

There is a stronger consequence from retaining the cubic term.  Since
`z` is odd, put `t=2^(z-1)`, so

\[
 3^{-1}\equiv(2t+1)/3\pmod t,
 \qquad 5\,3^{-1}\equiv(t+5)/3\pmod t.
\]

Modulo `M=2^(4z-3)`, the least positive residue in (3) is consequently

\[
 L_4=\frac{M+5\,2^{3z-2}}3-2^{2z-1}+2^z-1.
\]

For `z >= 4`, it lies strictly between `M/4` and `M`.  Hence

\[
 f\ge L_4>2^{4z-5}.                                \tag{4}
\]

[The preceding reduction](erdos1052-2adic-return.md) uses Bennett--Levin to give `v | 2^(z-1)-1` (with `v=1` harmless), so
`v < 2^(z-1)`.  Finally

\[
 2^{dv}>p^v=\frac{r^f+1}{r+1}
   >2^{(z-1)f-z}.
\]

Combining this with (4) and using integrality gives the stronger bound

\[
 \boxed{d\ge(z-1)2^{3z-4}}.
\]

Concrete checks at `(z,d)=(5,17),(7,25),(11,41),(13,49)` verify that
the displayed `L_4` satisfies `(1-2^z)^L4 = 1+2^z mod 2^(d+z)`.
This remains a necessary lower bound, not a contradiction.

Subsequent work combines the elementary bound with a published two-logarithm theorem to [exclude this branch](erdos1052-repeated-mersenne-exclusion.md).
