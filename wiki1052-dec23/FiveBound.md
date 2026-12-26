# A fixed-`a` escape bound for the fifth simple prime

Put

\[
 T_a={65\,2^a\over64(2^a+1)}>1,
 \qquad m=a-8,
\]

and let `E_m` consist of all products of at most `m` factors

\[
       1+1/x,\qquad x\text{ an odd integer},\quad x\ge121.
\]

(Allowing arbitrary odd integers and repeated values only enlarges the
set of actual residual products.)  Define the one-sided gap

\[
 \delta_m(t)=\inf\{t-P:P\in E_m,\ P<t\}.
\]

**Discrete gap lemma.**  For every fixed `m` and `t>1`,
`delta_m(t)>0`.  Moreover it is effectively computable.

Proof.  Otherwise choose `P_j<t` tending to `t`, pad each product to
`m` factors by factors equal to 1, and order the finite denominators.
Pass successively to a subsequence on which each denominator is either
constant or tends to infinity.  The constant factors have product
`t`.  (All factors tending to infinity tend to 1.)  If there is a
nonconstant factor, the original product is eventually strictly
larger than `t`; if there is none, it is eventually equal to `t`.
Both contradict `P_j<t`.  The same argument is an algorithm: products
far from `t` may be discarded, and closeness to `t` bounds the least
remaining denominator; recurse on the quotient target.

For completeness, the following recursion gives a completely explicit
rational lower bound `g_m(t) <= delta_m(t)`.  Set `g_0(t)=t-1`.  Given
`g=g_(m-1)(t)`, put

\[
 B=\lceil2t/g\rceil
\]

and take `g_m(t)` to be the minimum of `g/2` and

\[
 (1+1/x)g_{m-1}\bigl(t/(1+1/x)\bigr)
\]

over odd `121<=x<=B` for which the new target exceeds 1.  Indeed, for
`P=P'(1+1/x)<t`, if `x>B` then
`t-P >= g-P'/x >= g/2`; otherwise apply the inductive bound to
`P'<t/(1+1/x)`.  This is a finite exact-rational computation, and
`g_m(t)>0`.  Substituting `g` for `delta` in the bound below remains
valid.  As a deliberately relaxed numerical check, at `a=10`, `m=2`
this recursion gives `g_2(T_10)=2.67529965...e-5`, hence `q<=56888`.

Now suppose the five simple odd primes are `{3,5,7,13,q}`.  The exact
residual identity is

\[
 B_{res}=T_a{q\over q+1},\qquad
 \sum v_2(X+1)=a-6-v_2(q+1).
\]

The unique copy of `q` is supplied either by `2^a+1` or by one
residual row `X`.

* In the binary case, immediately `q <= 2^a+1`.
* Otherwise `q | X+1`.  Since `X` is odd, `2q | X+1`, hence
  `X>=2q-1`.  There are at most `a-7` residual rows, because
  `v_2(q+1)>=1`, so after deleting `X` their abundance `P` belongs to
  `E_{a-8}`.  Exact cancellation gives

\[
 P=T_a{q\over q+1}{X\over X+1}<T_a.
\]

Furthermore

\[
 T_a-P
 =T_a{q+X+1\over(q+1)(X+1)}
 ={T_a\over q+1}\left(1+{q\over X+1}\right)
 \le {3T_a\over2(q+1)}.
\]

The gap lemma therefore yields the explicit effective bound

\[
 \boxed{\quad q\le Q(a):=
 \max\left\{2^a+1,
 \left\lfloor {3T_a\over2\delta_{a-8}(T_a)}-1\right\rfloor
 \right\}.\quad}
\]

Thus the fifth simple prime cannot escape while `a` stays fixed.  Any
unbounded sequence in the remaining five-simple branch necessarily
has `a -> infinity`.  The proof uses no assumed supplier tree, and the
gap can be sharpened drastically by replacing `E_m` with the actual
prime-power, residue, distinct-base and dyadic-budget conditions.

The coefficient `3/2` is sharp for this elementary argument: equality
in its limiting inequality occurs at the least possible supplier row
`X=2q-1`.
