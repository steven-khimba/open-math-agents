# A quantitative gap for finite products

This note gives an elementary gap below two which depends only on the
number of integer factors. It requires no distinctness, primality, forest closure or
successor relations. Applied to the binary simple forest, it gives a
general lower bound on its dyadic cost near the residual ceiling. Combined
with `erdos1052-growing-transfer-vanishing-carrier-new.md`, it also forces
a growing low-row population separate from the large transfer carriers.

## The abstract product gap

Let

\[
 A=\prod_{i=1}^n\left(1+\frac1{x_i}\right)<2,
 \qquad 2\le x_1\le\cdots\le x_n,
\]

where the `x_i` are integers and `n>=1`. Then

\[
 \boxed{\quad
  2-A\ge\frac1{2(8n)^{2^n}}.
 \quad}                                                   \tag{1}
\]

Write the product through `x_k` in lowest terms as `N_k/Q_k`, with
`Q_0=1`. Every prefix is below two, so

\[
 2-\frac{N_k}{Q_k}\ge\frac1{Q_k}.                        \tag{2}
\]

Suppose the next integer `p=x_{k+1}` is greater than `8nQ_k`. The remaining
product `R` satisfies

\[
 \log R\le\frac np,
 \qquad R\le1+\frac{2n}{p},                              \tag{3}
\]

where the second inequality uses `n/p<1/8`. Since the prefix is below
two,

\[
 2-A\ge\frac1{Q_k}-2(R-1)
 >\frac1{2Q_k}.                                          \tag{4}
\]

Otherwise `p<=8nQ_k`, and reduction after inserting `(p+1)/p` gives

\[
 Q_{k+1}\le pQ_k\le8nQ_k^2.                             \tag{5}
\]

As long as the second case continues, induction gives

\[
 Q_k\le(8n)^{2^k-1}.                                    \tag{6}
\]

If the first case ever occurs, (4) and (6) imply (1). If it never occurs,
apply (2) to the full product and use (6) at `k=n`. The displayed constant
is deliberately weaker than the resulting endpoint constants.

## Total odd-row count

For a unitary perfect number with binary exponent `a` and `k>=1` odd
prime-power rows, apply (1) to the complete odd abundance
`A=2^(a+1)/(2^a+1)`. Its exact gap is `2-A=2/(2^a+1)`, so

\[
 2^a+1\le4(8k)^{2^k},\qquad
 a<2+2^k\log_2(8k).                                    \tag{6a}
\]

Every odd row contributes at least one unit to the exact dyadic balance,
so `k<=a+1`. Hence, for `a>2`, (6a) also gives the explicit bound

\[
 k>\log_2(a-2)-\log_2\log_2(8(a+1)).                 \tag{6b}
\]

Thus any sequence with `a` tending to infinity has at least
`(1-o(1))log_2 a` distinct odd rows. This is an immediate application of
the finite-product gap, not a uniform bound on `a`; growing support is
still possible.

## Binary simple cost near the residual ceiling

Let `F` be the binary simple forest of a unitary perfect number, let

\[
 C=\sum_{p\in F}v_2(p+1),\qquad
 b=a+1-C,\qquad G=2^b-D>0,
 \qquad L=\log(D/G).
\]

Its abundance is

\[
 A_F=\prod_{p\in F}\left(1+\frac1p\right)
 =\frac{2^CD}{2^a+1}.
\]

For `C>=1`, exact subtraction gives

\[
 2-A_F=\frac{2^CG+2}{2^a+1}\le4e^{-L}.                 \tag{7}
\]

The number `n` of simple rows is at most `C`. Applying (1) and increasing
the right side with `n<=C` yields

\[
 \boxed{\quad
 L\le\log 8+2^C\log(8C).
 \quad}                                                   \tag{8}
\]

Consequently, as `L` tends to infinity,

\[
 C\ge\log_2L-O(\log\log(L+3)).                           \tag{9}
\]

If `C=0`, the simple product is one and (7) is replaced by the direct
observation that `L` is bounded; thus this edge case cannot occur in a
sequence with `L` tending to infinity.

## Separation of abundance and transfer carriers

Now assume the carrier regime

\[
 L\longrightarrow\infty,
 \qquad C\log(C+2)=o(L).
\]

Put `x=L/C` and take the sharper carrier cutoff (with `e` denoting
Euler's number)

\[
 P=C^2\exp\left(\frac{x}{\log(x+e)}\right).
\]

The carrier hypothesis gives `x -> infinity` and `log C=o(x)`. Hence

\[
 \frac{C\log(2P)}L
 =\frac{\log2+2\log C}{x}+\frac1{\log(x+e)}=o(1),
\]

so the exact carrier inequality still places `(1-o(1))L` of repeated
output above this cutoff.

Let `A_low` be the product over all simple rows at most `P`, and let `m`
be their number. There are at most `C` rows above `P`, so their total log
abundance is at most `C/P`. Therefore

\[
 2-A_{\rm low}
 \le (2-A_F)+2C/P
 \le4e^{-L}+
 \frac{2}{C}\exp\left(-\frac{x}{\log(x+e)}\right).      \tag{10}
\]

The first term is negligible relative to the second under the carrier
hypothesis. For sufficiently large `x` the right side is below one, so
the low prefix is nonempty. Applying (1) to `A_low` consequently gives

\[
 2^m\log(8m)\ge
 \frac{x}{\log(x+e)}+\log C-O(1),                       \tag{11}
\]

and hence

\[
 \boxed{\quad
 m\ge\log_2(L/C)
      -O(\log\log(L/C+3)).
 \quad}                                                   \tag{12}
\]

At the same cutoff, the carrier theorem puts `(1-o(1))L` of repeated
output on charged rows above `P`, whose total abundance tends to one.
Thus this regime necessarily has two disjoint populations: a growing
low-row prefix supporting abundance close to two, and large charged rows
carrying almost all transfer beyond the gap scale.

## Scope

The double-exponential constant in (1) is coarse, but it is uniform in
the integer values and needs no forest hypotheses. Estimate (12) grows only
logarithmically and does not control the topology, receiving support, or
successors of either population. It therefore sharpens the description of
the carrier obstruction without bounding the binary exponent.
