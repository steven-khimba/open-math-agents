# Exact exclusion of the threshold-nine singleton at exponent 55

At binary exponent `a=55`, no unitary perfect number can lie in the
threshold-nine singleton-complement case

\[
 R=\{3^2\},
 \qquad (I_R,O_R,C_R,A_R)=(3^2,5,1,10/9).            \tag{1}
\]

In this case the physical row at base 5 is repeated and belongs to the
stopped system, so its exponent satisfies

\[
 e_5\ge2.                                             \tag{2}
\]

The exact fixed-exponent abundance enumerator excludes every completion
containing the row 9 and any row `5^e` with `e>=2`.  This permits every
remaining row count allowed by the dyadic budget, unbounded row sizes,
arbitrary supplier overlap, and arbitrary strongly connected components.

## Exact replay

Use the generic enumerator from
[`erdos1052-fixed-exponent-abundance.py`](erdos1052-fixed-exponent-abundance.py):

```python
enumerate_unitary_perfect_numbers(
    55,
    fixed=(9,),
    minima={5: 2},
)
```

It returns

```text
((), 42)
```

Thus the relaxed abundance problem has no solution.  Since every genuine
unitary perfect number in (1) is included in that relaxation, the singleton
case is impossible at `a=55`.

The search uses the exact identities

\[
 \prod_{x\text{ odd row}}\left(1+\frac1x\right)
   =\frac{2^{56}}{2^{55}+1},
 \qquad
 \sum_{x\text{ odd row}}v_2(x+1)=56.                \tag{3}
\]

It fixes the abundance and cost of the row 9.  The minimum at base 5 is
not a guessed finite exponent list: it represents every prime-power row
`5^e` with `e>=2`.  At each search prefix, the reduced denominator of the
remaining rational abundance forces the bases and minimum exponents of
compulsory future rows.  Monotone abundance ceilings give a finite next-row
interval, and eligible prime powers are then tested with exact rational
arithmetic.  The proof of this invariant is in
[`erdos1052-fixed-exponent-abundance.md`](erdos1052-fixed-exponent-abundance.md#search-invariant).

For reproducibility, the replayed enumerator source has SHA-256
`c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3`.
The hash identifies the source and is not itself evidence of correctness.

## Consequence and scope

Together with the exact residual-pair exclusion, this proves that at
`a=55` the threshold-nine complement cannot be either nonempty case:

\[
 R\ne\{3^2,5\},\qquad R\ne\{3^2\}.                  \tag{4}
\]

There is a stronger formulation which does not use the threshold-nine
classification.  Suppose directly that the physical exponent at base 3
were two.  Then

\[
 3^2+1=2\cdot5                                      \tag{5}
\]

forces a physical row at base 5.  Its exponent is either one or at least
two.  In the first case the exact pair search

```python
enumerate_unitary_perfect_numbers(55, fixed=(9, 5))
```

is empty after 353 states.  In the second case the 42-state singleton
search above applies.  These alternatives exhaust all positive exponents
at base 5.  Therefore

\[
 \boxed{a=55\quad\Longrightarrow\quad e_3\ne2}       \tag{6}
\]

for every unitary perfect number.

Equivalently, any still-hypothetical exponent-55 example must have empty
threshold-nine complement.  This does **not** exclude all examples at
`a=55`, because the empty-complement case still permits the base-3 row to
be simple or to have exponent at least three inside the stopped system.
It also does not extend uniformly to `55m`.

[`erdos1052-x9-a55-singleton-exclusion-replay.py`](erdos1052-x9-a55-singleton-exclusion-replay.py)
checks both sides of the exponent-at-5 split and hence the combined
conclusion (6). The separate
[`erdos1052-a55-search-shape-audit.py`](erdos1052-a55-search-shape-audit.py)
checks that this 42-state run uses 20 contiguous candidate scans and no
two-row shortcut; the written abundance-bound audit remains necessary.
