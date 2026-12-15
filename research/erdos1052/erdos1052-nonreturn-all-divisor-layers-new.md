# Non-return across all divisible exponent layers

This note extends the prime-power layer counts in
[`erdos1052-prime-power-layer-nonreturn-dichotomy-new.md`](erdos1052-prime-power-layer-nonreturn-dichotomy-new.md)
and [`erdos1052-odd-prime-power-layer-terminal-dichotomy-new.md`](erdos1052-odd-prime-power-layer-terminal-dichotomy-new.md).
It uses the same physical group estimate and is a conditional restriction,
not a proof of a uniform bound.

Let `p^e` be a repeated odd row in a unitary perfect number, and write

\[
 e=2^t p^k n,\qquad t\ge0,\quad k\ge1,\quad (p,n)=1,\quad n\text{ odd}.
\]
Let `G` be its complete compressed group, `H=e-V_{p,p}>0` its exterior
input and `O_G` its odd output to repeated columns other than `p`. The
established estimate is `e < 3 H p^H / O_G`. Put

\[
 D=\{p^j u:1\le j\le k,\ u\mid n\},\qquad K=|D|=k\tau(n).
\]

For every `d` in `D`, Bang–Zsigmondy gives a prime `r_d` of exact order
`2^{t+1}d` for the base `p`. The possible exceptional indices are absent:
`2^{t+1}d>=6`, and the index-six exception is for base two, not odd `p`.
Since `2^t d` divides `e` with odd quotient, `r_d` divides `p^e+1`.
Distinct indices yield distinct recipients and

\[
 r_d\equiv1\pmod {2^{t+1}d},\qquad r_d>2^{t+1}d.
\]

In particular `r_d=1 mod p`. For every positive exponent `f`,
`r_d^f+1=2 mod p`; no such physical row can directly supply the source
column. All these recipients are already supplied by `p^e`.

Let `R` be the number of repeated `r_d`, and let `Y` count the simple
nonterminal `r_d` with at least one immediate repeated odd child. Let `T`
count simple terminal `r_d`. For each remaining simple nonterminal root,
select one immediate simple child. These children are pairwise distinct and
avoid all the `r_d`: a simple column has exactly one input occurrence, and
each root already receives an occurrence from the source. The selected
children are also distinct from the source, which is repeated. The selected
repeated-child occurrences are distinct even when their recipient bases
coincide, and none targets `p` because `r_d=1 mod p`.

Let `D_R` denote the product of the `R` smallest elements of `D`, with
`D_0=1`. The repeated roots and selected repeated-child occurrences are
all counted with multiplicity in `O_G`. Consequently

\[
 O_G>3^Y 2^{(t+1)R}D_R \quad(R>0),
 \qquad O_G\ge 3^Y\quad(R=0),
\]
and the following weak inequality holds uniformly, including `R=0`:

\[
 \boxed{\ k+\log_p n+\log_p D_R+Y\log_p3
 <H+\log_p(3H)-[t+(t+1)R]\log_p2.\ } \tag{1}
\]

The strictness in (1) follows from the strict group estimate even for
`R=0`. This is a minimum-product bound: using the actual indices of the
repeated roots strengthens it.

## Even source exponent

When `t>=1`, each root is `1 mod 4`, costs exactly one dyadic unit in its
physical row and is nonterminal. The source also costs one, and every
selected simple child costs at least one. Since the total odd-row cost is
`a+1`, where `a=v_2(N)`,

\[
 \boxed{\ a\ge 2K-R-Y,\qquad K=k\tau(n).\ } \tag{2}
\]

In particular `a>=K`; thus `k tau(n)<=a`. If `n>1`, this improves the
count `k` obtained from just the prime-power layers.

## Odd source exponent

When `t=0`, put `c_0=v_2(p+1)` and, for terminal indices `d`,
`r_d+1=2^{c_d}`. Counting as above gives

\[
 \boxed{\ a\ge c_0-1+2K-R-T-Y+
            \sum_{d\in\mathcal T}(c_d-1).\ } \tag{3}
\]

Moreover `d` is odd and `r_d=1 mod 2d`, so

\[
 d\mid 2^{c_d-1}-1,\qquad
 \operatorname{ord}_{d}(2)\mid c_d-1,
 \qquad c_d-1>\log_2 d. \tag{4}
\]

Thus the full divisor, including its `n`-part, constrains each terminal
cost. Terminal roots have `c_d>=2`, so (3) also implies the simpler
`a>=c_0-1+K`.

For an index-only version, put `L=tau(n)`, write `T=qL+s` with
`0<=s<L`, and define
`B_L(T)=Lq(q+1)/2+s(q+1)`. There are `L` indices at each `p`-adic
level, so (4) also gives

\[
 \sum_{d\in\mathcal T}(c_d-1)>B_L(T)\log_2p.
\]

The exact index product `D_R` in (1) is at least `p^{B_L(R)}`;
this is useful if one wants a formula depending only on `R` and `L`.

## Limitation

These inequalities strengthen the conditional `p|e` case, especially when
the coprime part of `e` has many divisors. They still allow `n=1` and
`k`, `H`, and `a` to grow together. They do not prevent long simple
nonterminal descendants from eventually returning to `p` or supplying
other repeated columns. No global bound follows.

An independent review checked the divisor parity, primitive orders, the
valuation-multiplicity accounting and the child-collision cases. The general
primitive-divisor idea and a special odd-source case already appear in the
research; the contribution here is this particular non-returning family
and its combined physical counts. A small exact arithmetic check covered
17 divisor layers; it is a sanity check, not a proof.
