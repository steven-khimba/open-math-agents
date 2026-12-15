# Independent review of the four-terminal spectrum theorem

Reviewed `ten/frontier-new/four.md`, `language23.cpp`, `language3.py`,
`language71.cpp` and `language3_71.py` against the earlier three-terminal
spectrum proof.  The theorem survives this review:

```text
upper box dimension of the h-terminal pure spectrum
    <= h log_2(71/60).
```

For `h=4`,

```text
4 log_2(71/60) = 0.9714260955... < 1,
```

so the four-terminal abundance spectrum has measure zero.  The result is an
unconditional paper theorem once the finite integer certificates are
accepted; it does not use abc.

## Unary recurrence and ratio induction

After the modulo-three and modulo-five reductions, a unary prime step has
cost `v` in one fixed class `c=1` or `3` modulo four.  Its digit word is a
concatenation of the tiles

```text
0000,        0^(c-1)1.
```

The first tile maps a residue `x` to `16x`.  The marked tile maps it to
`2^c x-1` and is allowed only when that residue is coprime to the selected
modulus.  For stopped words crossing length `n`, the exact recurrence is

```text
V_n(x) = V_(n-4)(16x)
       + [gcd(2^c x-1,m)=1] V_(n-c)(2^c x-1),
```

with `V_n=1` for `n<=0`.

Both implementations realise this recurrence correctly.  The circular four
buffers in the C++ program hold the lags `n-4` through `n-1`; the sentinel
state contributes zero to a forbidden marked tile.  The Python indexing
`prev[-c]` is `V_(n-c)`.  Four consecutive elementwise inequalities

```text
60 V_n(x) <= 71 V_(n-1)(x)
```

propagate indefinitely because both recurrence lags are at most four.  The
same induction works for the earlier ratio `44/37`, and
`44^4<2*37^4`.  The stronger replay proves

```text
71^4 = 25411681 < 25920000 = 2*60^4.
```

I independently compiled and ran the C++ programs with assertions and
warnings enabled, ran both Python programs with assertions, and compared the
outputs byte-for-byte with the saved logs.  All comparisons passed.  The
reported four consecutive `71/60` inequalities occur at lengths 178--181 for
class one and 115--118 for class three.

The C++ arithmetic is safe.  Every stored vector was checked below half the
unsigned 64-bit maximum when created, so the following addition cannot
overflow; the ratio comparison is performed in 128 bits.

One cutoff correction is essential.  The class-one modulus contains
`17,19,23`, so physical primes through **23**, rather than merely through 13,
must be treated as finitely many exceptions.  `four.md` already uses the
correct cutoff.  Since physical primes along a unary chain strictly increase,
this changes only a constant number of transitions and polynomially many cost
choices.

Modulo five the rank can increase at most three times.  Removing those
transitions and the finite small-prime exceptions splits a unary word into a
bounded number of constant-class runs.  Choosing their switch locations and
exceptional costs contributes only a polynomial in the total bit length.
Thus the uniform unary count is

```text
O(poly(n) (71/60)^n)
```

from every initial residue.

## Moving forks and the global box count

Truncate a pure forest with at most `h` terminals at primes `2^K`.  Downward
closure is preserved.  Every vertex lies on an upward path from a terminal,
and along such a path `p'-1>=2(p-1)`.  The omitted log abundance is therefore
`O_h(2^-K)` uniformly, including when fork positions move with `K`.

The truncation has at most `h` roots.  The sum of `children-1` over branching
vertices equals terminals minus roots, so there are at most `h-1` branching
vertices.  Suppressing unary vertices leaves one of finitely many shapes with
`O(h)` vertices and unary runs.

For every vertex,

```text
p+1 = 2^v product(children).
```

Multiplying these identities cancels each nonroot exactly once and gives

```text
sum v = log_2(product roots) + log_2(abundance)
      <= hK + O(h).
```

Choose the bounded shape, terminal and fork costs, and the total lengths of
the boundedly many unary runs.  For fixed `h` these choices are polynomial in
`K`.  Terminal values are determined by their costs; moving fork values are
then determined recursively from their children and costs; unary words
determine the intervening labels.  There is no uncounted free label at a
moving fork.

The product of the unary word bounds is at most

```text
O_h(poly(K) (71/60)^(hK)).
```

All continuations of one truncation lie in an abundance interval of length
`O_h(2^-K)`.  Hence the upper box dimension is at most
`h log_2(71/60)`.  This global count is stronger than taking a countable union
over fixed fork prefixes and explicitly covers moving forks.

## Arithmetic corollaries

The prime-transfer count follows from the same uniform cover.  In a dyadic
interval `[Q,2Q)`, a cover at `K=log_2 Q` has mesh `1/Q`; after the single
charged ancestor path is erased, the error is `O(1/Q)`.  Each enlarged
interval contains `O_h(1)` grid points, giving

```text
O_h(poly(log Q) Q^(h log_2(71/60)))
```

candidates.  For four terminals the exponent is approximately `0.97143`.

The composite-transfer extension with indirect prime divisors at least
`Q^theta` also checks: only `O_theta(1)` charged paths are erased, their total
log abundance is `O_theta(Q^-theta)`, and a mesh of that size contains
`O(Q^(1-theta))` integer-grid points per interval.  The resulting exponent is

```text
1-theta + theta h log_2(71/60).
```

These are sparsity and measure-zero theorems.  They do not exclude every
transfer, handle unbounded terminal count, or resolve Erdős 1052.
