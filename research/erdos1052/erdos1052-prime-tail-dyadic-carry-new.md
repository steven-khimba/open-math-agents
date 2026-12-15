# Consecutive tail equality forces a dyadic carry collision

The rational-product overlap argument for several pure prime tails leaves a
specific hard event: two consecutive residuals can both equal the reduced
denominator.  This note records an exact obstruction at that event.  It is
independent of the fixed residue classes modulo 3 and 5 used in
`erdos1052-prime-tail-residue-overlap-new.md`.

The result does **not** rule out consecutive equality in general.  It says
that equality forces a squarefree Mersenne factorisation by noninitial path
primes and a hierarchy of dyadic carry congruences.  In particular the least
current creation cost among the untouched tails must occur an even number of
times.  Thus a unique least cost excludes equality and shortens the generic
overlap block.

## Set-up

Let `h >= 4` be even.  Consider `h` disjoint pure prime tails

\[
 q_{i,n+1}=2^{u_{i,n}}q_{i,n}-1,\qquad u_{i,n}\ge1,
\]

in the limiting simple forest.  Suppose their positive normalised limits
have rational product `J/E` in lowest terms, and use the residuals and merged
states of `erdos1052-many-path-overlap.md`.

Assume two consecutive sufficiently late states have

\[
 D_k=D_{k+1}=E.                                      \tag{1}
\]

The update from state `k` to state `k+1` changes one path with cost `u`.
Let the current nodes on the other `n=h-1` tails be

\[
 q_1,\ldots,q_n.
\]

Because the tails are disjoint simple paths, these are distinct primes.  At a
sufficiently late state each is noninitial.  Write its immediately preceding
prime and its latest creation cost as `p_i` and `v_i`, so

\[
 q_i=2^{v_i}p_i-1,\qquad p_i\text{ prime and odd}.    \tag{2}
\]

Put `m=min_i v_i`.

## Exact Mersenne factorisation

Write `L=prod_i q_i` for the untouched product.  Subtracting the residual
identity before and after the updated path gives the standard exact relation

\[
 \boxed{L=2^u-1}.                                     \tag{3}
\]

For completeness, if the updated current node is `q` then before the update

\[
 E qL-J2^T=E.
\]

After replacing `q` by `2^u q-1` and `T` by `T+u`, the new residual is

\[
 E\bigl((2^u q-1)L-2^u(qL-1)\bigr)=E(2^u-L).
\]

Equation (1) is therefore equivalent to (3).

Consequently `2^u-1` is squarefree with exactly `h-1` prime factors, and
every one of those factors satisfies

\[
 \operatorname{oddpart}(q_i+1)=p_i\text{ prime}.      \tag{4}

This is substantially stronger than a congruence condition on the product:
every Mersenne factor must itself be a noninitial pure-path node.

## The dyadic carry congruence

Since `p_i>=3`, equation (2) gives

\[
 q_i=2^{v_i}p_i-1>2^{v_i+1}.
\]

Using (3) and `n>=3`,

\[
 2^u=L+1>L>2^{\sum_i(v_i+1)}.
\]

In particular

\[
 u-m\ge 2m+4.                                        \tag{5}
\]

Now expand (3) after substituting (2).  Since `n=h-1` is odd,

\[
 2^u=L+1
 =\sum_i2^{v_i}p_i
  -\sum_{i<j}2^{v_i+v_j}p_ip_j+\cdots .              \tag{6}
\]

Let `1<=t<=m`.  Divide (6) by `2^m` and reduce modulo `2^t`.  Every term of
degree at least two has valuation at least `2m-m=m>=t`, while (5) makes the
left side divisible by `2^t`.  Hence

\[
 \boxed{
 \sum_{i=1}^{h-1}2^{v_i-m}p_i\equiv0\pmod{2^t}
 \quad(1\le t\le m).
 }                                                     \tag{7}

The first carry condition, `t=1`, is especially simple.  Terms with
`v_i>m` vanish modulo two and every `p_i` is odd, so

\[
 \boxed{\#\{i:v_i=m\}\text{ is even}.}               \tag{8}

Thus the least latest creation cost among the untouched tails can never be
unique at a consecutive-equality event.  Formula (7) retains more information
when several tails tie: their predecessor primes and the next cost layers
must cancel through every dyadic precision up to `2^m`.

## Conditional block improvement

An `h+2`-step near-equality run in the terminology of
`erdos1052-many-path-overlap.md` contains two overlapping `h+1`-step blocks,
so for sufficiently late states it forces (1).  Suppose that along a suffix
of the merged pure tails the following spacing property holds:

> immediately before every update, the latest creation costs on the other
> `h-1` tails have a unique minimum.

Then (8) excludes every sufficiently late `h+2`-step near-equality run.
The Lyapunov argument of the overlap theorem therefore applies with block
length

\[
 B=h+2                                                   \tag{9}
\]

instead of the generic `h+3` in the even-path dyadic-denominator case.  With
the notation and `epsilon` of that theorem this gives

\[
 z_k=O(\rho_{h,h+2}^k),\qquad
 \rho_{h,h+2}=\lambda_h
 \left(1-\frac{\varepsilon}{h\lambda_h}\right)^{1/(h+2)}
 <\lambda_h.                                           \tag{10}

This improvement is independent of whether the fixed numerator satisfies
the surviving modulo-3 and modulo-5 conditions.

## Scope

The unique-minimum property in the preceding section is not known
unconditionally.  Costs on different tails can tie, and (7) describes rather
than excludes the required ties.  Therefore this note does not prove that the
rational product of two or more prime-tail limits is irrational.

What it adds is an exact arithmetic bottleneck for the surviving equality
event:

* a squarefree `h-1`-factor Mersenne number;
* every factor a noninitial pure-path prime as in (4); and
* a full dyadic carry system (7), beginning with the even-minimum
  multiplicity (8).

Any completion of the multiple-tail route must realise these simultaneous
conditions infinitely often, or prove that sufficiently long near-equality
blocks cannot occur for another reason.
