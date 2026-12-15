# Experiment 7: binary carry density, including the dyadic hole

## Result

The fixed-odd-denominator cases already give the desired polynomial lower
bound.  The previously missing positive dyadic case also has a stronger
**linear** bound when there are two late exact-root paths.  This is the case
needed by the two-pure-arm reduction.

Let the marked positions of each positive odd offset be its nonzero binary
digits.  Assume consecutive marked positions have odd differences.  For a
late segment which ends at an exact seed root, the last path step costs one,
so positions 0 and 1 are both marked.

### New two-offset dyadic lemma

Let (N\ge4), and let (A,B) be positive odd integers such that

1. positions 0 and 1 are marked in each of (A,B);
2. consecutive marked positions in each integer differ by an odd number; and
3. (AB\equiv1\pmod {2^N}).

Then every position (0,1,\ldots,N-2) is marked in both (A) and (B).
Consequently

\[
 s_2(A)+s_2(B)\ge 2(N-1),
 \qquad s_2(A)s_2(B)\ge (N-1)^2.
\]

#### Proof

Suppose (r\le N-2) is the first position missing from either integer.  Thus
all positions below (r) are marked in both.  Modulo (2^{r+1}), write

\[
 A\equiv-1+(1+a_r)2^r,
 \qquad B\equiv-1+(1+b_r)2^r,
\]

where (a_r,b_r\in\{0,1\}).  Since (r\ge2), multiplication modulo
(2^{r+1}) gives

\[
 AB\equiv1-(2+a_r+b_r)2^r\pmod {2^{r+1}}.
\]

The product congruence forces (a_r=b_r).  By the choice of (r), both are
zero.  The preceding marked position is (r-1).  The odd-gap rule therefore
forbids position (r+1) from being marked in either integer: its gap from
(r-1) is two.  Hence, modulo (2^{r+2}),

\[
 A\equiv B\equiv -1+2^r,
 \quad
 AB\equiv1-2^{r+1}+2^{2r}\equiv1+2^{r+1}\not\equiv1.
\]

Here (2r\ge r+2).  This contradiction proves the claim.

The bound is sharp as a congruence statement: (A=B=2^{N-1}-1) has
(AB\equiv1\pmod {2^N}) and exactly (N-1) marks per factor.

## The other rational residues

Suppose (s) offsets satisfy

\[
 D\prod_{i=1}^s A_i\equiv(-1)^s\pmod {2^N},
\]

where (D>1) is fixed and odd.  Put (h=\operatorname{ord}_D(2)),
(B=(2^h-1)/D), and (C=2^h-1-B).  The complete binary blocks of
(-D^{-1}) are (B); apart from the exceptional lowest block, those of
(D^{-1}) are (C).  Since binary weight is submultiplicative,

\[
 s_2\!\left(\prod_i A_i\right)\le\prod_i s_2(A_i),
\]

comparison of the lowest (N) bits yields

\[
 \prod_i s_2(A_i)\ge c_DN-O_D(1)
\]

for an explicit (c_D>0).  AM--GM then gives the polynomial mark bound

\[
 \sum_i s_2(A_i)\ge
 s\bigl(c_DN-O_D(1)\bigr)^{1/s}.
\]

For (D=1) and odd (s), the residue is (-1), whose first (N) bits all
equal one, and the same conclusion holds with product bound (N).

The two-offset lemma closes the remaining (D=1), even-sign case for two
paths.  A corresponding theorem for four or more varying offsets is not
proved here.

## Why the exact-root final step is essential

If the mandatory mark at position 1 is removed, no growing lower bound is
possible from odd gaps alone.  For even (N), let

\[
 A=B=1+2^{N-1}.
\]

Both factors have two marks separated by the odd gap (N-1), yet
(AB\equiv1\pmod {2^N}).  Thus the new lemma uses genuine arithmetic from
the exact seed-root endpoint, rather than a generic property of pure paths.

## Reproducible check

Run:

```text
python3 ten/07_binary_carry_density.py --max-bits 24
```

The saved output is `ten/07_binary_carry_density.log`.  It exhausts all
admissible low-bit patterns for every even (N\le24), checks their inverses,
and obtains the sharp minimum (2(N-1)).  It also checks the periodic block
lower bounds for six sample odd denominators at 128 bits and replays the
constant-mark counterexample when bit 1 is omitted.

This computation is verification of the finite replay; the proof above is
uniform in (N).
