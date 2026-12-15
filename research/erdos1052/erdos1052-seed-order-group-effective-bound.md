# An effective bound from seed order groups and exterior width

This argument is due to V-sion-V's [Left to Solve R3.H2 public board note
#1279740](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052.R3.H2&since=1279739),
posted 4 December 2026.  The note ID and text are currently returned by that
live endpoint.
The proof below audits that note, uses the slightly weaker independently
checked gap from `erdos1052-prime-product-gap-carrier-new.md`, and makes the
empty-core and special-exponent cases explicit.  No novelty is claimed.

Let

\[
 n=2^a\prod_{p\in\mathcal P}p^{e_p}
\]

be unitary perfect, and assume `a>=1`.  (Unitary perfection in fact excludes
an odd `n`: if there were `r` odd prime-power rows, the left side of the
unitary-divisor identity would have 2-adic valuation at least `r`, while its
right side has valuation one; hence `r=1`, and then `p^e+1=2p^e` is
impossible.)  Write

\[
 a=2^u m,\qquad m\text{ odd},\qquad k=\tau(m),
\]

and let

\[
 t=\#\{p\in\mathcal P:p\nmid2^a+1\}.
\]

Thus `t` counts the odd prime bases exterior to the binary seed.  For every
integer `N>=0`, put

\[
 \Delta(N)=\frac1{2(8\max(1,N))^{2^N}},                  \tag{1}
\]

and define integers `L_j`, for `0<=j<=k`, by setting `L_0=t` and, for
`0<=j<k`,

\[
 H_j=\left(\frac{16k}{\Delta(L_j)}\right)^2,\qquad
 L_{j+1}=L_j+\lceil H_j\rceil+1.                         \tag{2}
\]

Then

\[
 \boxed{
 a\le\left\lceil\log_2\frac4{\Delta(L_k)}\right\rceil.
 }                                                       \tag{3}
\]

This is coarse, but finite and directly computable from `k,t`.

## The finite-product gap covers the physical rows

If `x_1<...<x_r` are distinct odd integers and

\[
 A=\prod_{i=1}^r(1+x_i^{-1})<2,
\]

then the proof of the finite prime-product gap applies unchanged:

\[
 2-A\ge\frac1{2(8r)^{2^r}}.                              \tag{4}
\]

Indeed, write each prefix in lowest terms as `N_i/Q_i`.  Its positive
integer numerator gap gives `2-N_i/Q_i>=1/Q_i`.  If the next `x` exceeds
`8rQ_i`, the remaining logarithmic tail is at most `r/x` and cannot close
half that gap.  Otherwise

\[
 Q_{i+1}\le xQ_i\le8rQ_i^2,
\]

and induction gives `Q_i<=(8r)^(2^i-1)`.  Primality is not used.  Applying
this to the distinct row values `x=p^{e_p}` proves that any subproduct of
at most `N` physical odd-row abundances has deficit at least `Delta(N)`.
The empty product is one, so the assertion also holds at `N=0`; this is the
reason for `max(1,N)` in (1).

## Seed order groups

For `p|2^a+1`, put

\[
 h(p)=\frac{\operatorname{ord}_p(2)}2.
\]

Since `2^a=-1 mod p`, the order divides `2a` but not `a`.  Hence

\[
 \operatorname{ord}_p(2)=2^{u+1}d,\qquad
 h(p)=2^u d\quad(d\mid m).                              \tag{5}
\]

There are at most `tau(m)=k` order groups.  Fix one value `h`.  Every prime
in the group divides `2^h+1` and is `1 mod 2h`.  If there were at least
`h+2` such bases, their product would be at least `3^(h+2)>2^h+1`.
Thus the group contains at most `h+1` distinct bases.  Listing them
increasingly as `p_1,...,p_s`
also gives `p_i>=2hi+1`, and therefore

\[
 \sum_{p:h(p)=h}\frac1p
 \le\frac1{2h}\sum_{i=1}^{h+1}\frac1i
 \le\frac{1+\log(h+1)}{2h}
 \le\frac1{\sqrt h}.                                    \tag{6}
\]

The last inequality follows from
`1+log(h+1)<=2 sqrt(h)` for `h>=1`.

## Iterating the tail cut

Start with the `t` exterior rows as the retained core.  Later, retain some
complete seed order groups as well.  If the stage-`j` core has at most
`L_j` rows and abundance `A_j`, then it is a subproduct of the full odd
abundance and (1)--(4), including the empty-core case, give

\[
 A_j\le2-\Delta(L_j).                                    \tag{7}
\]

Suppose every omitted group has `h>H_j`.  The logarithm of the omitted
abundance is at most

\[
 \sum_{\substack{h\text{ omitted}\\h>H_j}}
   \sum_{p:h(p)=h}\log(1+p^{-e_p})
 \le\frac{k}{\sqrt{H_j}}
 =\frac{\Delta(L_j)}{16}.                               \tag{8}
\]

For `0<delta<=1`,

\[
 (2-\delta)e^{\delta/16}
 \le(2-\delta)(1+\delta/8)
 \le2-\delta/2.                                         \tag{9}
\]

Thus the full odd abundance has deficit at least `Delta(L_j)/2`.

Otherwise an omitted group has `h<=H_j`.  Adjoin the whole group.  It adds
at most `h+1<=ceil(H_j)+1` rows, so the new core has at most `L_(j+1)`
rows.  There are at most `k` groups.  After at most `k` enlargements either
(8) applies or all groups have been retained.  Since the `L_j` increase
and `Delta` decreases, in both cases

\[
 2-\prod_{p\in\mathcal P}(1+p^{-e_p})
 \ge\frac{\Delta(L_k)}2.                                \tag{10}
\]

Unitary perfection gives the exact left side

\[
 2-\frac{2^{a+1}}{2^a+1}=\frac2{2^a+1}.
\]

Equation (10) implies `2^a<4/Delta(L_k)`, proving (3).

## Power-of-two and odd-prime exponents

The general recursion is not the sharp way to read the two simplest
exponent shapes.  If `a` is a power of two, there is one group, with
`h=a`.  Set

\[
 \delta=\Delta(t),\qquad H=(16/\delta)^2.
\]

Either `a<=H`, or the sole group is already in the tail covered by (8).
Therefore

\[
 a\le\max\left\{H,\left\lceil\log_2(4/\delta)\right\rceil\right\}. \tag{11}
\]

If `a` is an odd prime, the only groups have `h=1` and `h=a`.  The first
consists solely of `3`; retain it at the outset and apply the same argument
with `delta=Delta(t+1)`.

Since

\[
 (16/\Delta(N))^2
 =1024(8\max(1,N))^{2^{N+1}},                            \tag{12}
\]

along any unbounded sequence restricted to either of these two exponent
shapes, the corresponding bound implies

\[
 t\ge\log_2\log a-O(\log\log\log(a+3)).                 \tag{13}
\]

Thus the `log log a` exterior-width consequence mentioned in board note
#1279740 is valid in these two cases, but it uses their special order-group
descriptions.  The coarse `k`-step recursion alone gives a much weaker
inversion and should not be used to justify (13).
