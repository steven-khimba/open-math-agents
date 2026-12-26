# The odd-supplier return valuation is at most one third

Assume

\[
 b^e+1=kq,
\]

where `b` and `q` are odd primes, `e>=2`, `k` is even, and `b>=7`.
Put

\[
 f=v_b(q+1)=v_b(k+1)>0,
 \quad B=b^f,
 \quad d=(k+1)/B,
 \quad h=(q+1)/B.
\]

The equality of valuations is the exact gcd identity already proved in
`FiveGrowth.md`.  Thus `d` is odd, `h` is even, and

\[
 b^e+1=(dB-1)(hB-1).                                      \tag{1}
\]

## Lemma 1

One always has

\[
                         e\ge 3f+1.                       \tag{2}
\]

Indeed, `k>=B-1` and `q>=2B-1`.  If `e<=2f`, then (1) gives

\[
 B^2+1\ge b^e+1\ge(B-1)(2B-1)>B^2+1,
\]

because `B>3`.  Hence `e>=2f+1`.  Expanding (1) now shows that `B`
divides `d+h`; write `d+h=cB`.  After cancelling `B^2`, one gets the
exact system

\[
 d+h=cB,\qquad dh=b^{e-2f}+c.                              \tag{3}
\]

Since `dh>=d+h-1`, (3) gives

\[
 b^{e-2f}\ge c(B-1)-1\ge B-2.                              \tag{4}
\]

This excludes `e<3f`.  If `e=3f`, the other elementary inequality
`d+h<=dh+1` gives `c(B-1)<=B+1`, hence `c=1`.  Equations (3) then give

\[
 (d-1)(h-1)=2,
\]

so `{d,h}={2,3}` and `B=5`, contrary to `B>=7`.  This proves (2).

It follows that the supposedly almost-saturated branch `f=e-1` in
`FiveGrowth.md` cannot occur.  In fact

\[
             f\le (e-1)/3,\qquad e-f\ge (2e+1)/3.          \tag{5}
\]

Consequently its explicit abc inequality (9), in the `f>0` branch,
always has left side at least

\[
             (1-\eta)(2e+1)\log b/3.                       \tag{6}
\]

There is no exceptional near-cycle left to analyse.

## Lemma 2, small-cofactor sharpening

There is a useful dichotomy

\[
 e\ge4f
 \quad\hbox{or}\quad
 k+1>{B^{3/2}\over\sqrt2}.                                 \tag{7}
\]

To prove it, suppose `e<4f` and put `g=e-3f`, so `1<=g<f`.  Set
`m=min(d,h)`.  Eliminating the other root from (3) gives the exact
divisibility identity

\[
 (mc-b^g)(mB-1)=m^3+b^g.                                  \tag{8}
\]

The first factor on the left is a positive integer.  If `m^2<=B/2`,
then (8) implies

\[
 mB-1\le m^3+b^g\le mB/2+B/b,
\]

which would give `m<1` for `b>=7`.  Thus `m>sqrt(B/2)`.  In particular
`d>sqrt(B/2)`, and `k+1=dB>B^(3/2)/sqrt(2)`.

Hence a genuinely small cofactor improves (5) to `f<=e/4`.

## Explicit abc growth corollary

Use the [rational abc statement](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L461-L467)
with fixed loss η, and the notation of [FiveGrowth](FiveGrowth.md).

Let `C_eta=2^Z` for the explicit rational abc constant used in
`FiveGrowth.md`.  Division of the eliminated shift by `B` gives the
coprime equation

\[
 b^{e-f}+d=kh.                                               \tag{9}
\]

Therefore

\[
 \operatorname{rad}(h)
 \ge { (kh)^{1-\eta}\over C_\eta b\operatorname{rad}(dk)}.  \tag{10}
\]

For the next bounds suppose that q+1 supplies neither 5 nor 13, so that all odd primes in h are repeated bases.
If

\[
 R=\prod_{r\mid h,\ r\text{ odd}}r,
 \qquad P=\prod_{r\mid h,\ r\text{ odd}}r^{e_r},
\]

then `rad(h)=2R` and `P>=R^2`.  Since (2) gives
`kq=b^e+1>bB^3`, (10) yields

\[
 R>{(kq)^{2(1-\eta)/3}
       \over 2C_\eta b^{(2+\eta)/3}\operatorname{rad}(dk)}, \tag{11}
\]

and hence

\[
 P>{(kq)^{4(1-\eta)/3}
       \over 4C_\eta^2b^{2(2+\eta)/3}\operatorname{rad}(dk)^2}. \tag{12}
\]

Equivalently, this is the requested explicit bound on the escape prime
in terms of the other rows:

\[
 q<{1\over k}\left(
       2C_\eta b^{(2+\eta)/3}\operatorname{rad}(dk)\sqrt P
       \right)^{3/[2(1-\eta)]}.                              \tag{12a}
\]

Thus, for subpolynomial `b rad(dk)`, the rows forced by `q+1` have
physical product superlinear in `q`.  This is stronger than the previous
joint `log(E_D) log(H_D)` statement.

The dichotomy (7) sharpens this further.  In its first branch,
`B<(kq)^(1/4)`, so

\[
 R>{(kq)^{3(1-\eta)/4}
       \over 2C_\eta b\operatorname{rad}(dk)}.              \tag{13}
\]

In particular this branch improves (12a) by replacing its exponent
`3/[2(1-eta)]` on the parenthesis by `4/[3(1-eta)]` and replacing
`b^((2+eta)/3)` by `b`.

In its second branch,

\[
 B<\bigl(\sqrt2(k+1)\bigr)^{2/3},
\]

and therefore

\[
 R>{\left(kq/[2^{1/3}(k+1)^{2/3}]\right)^{1-\eta}
       \over 2C_\eta b\operatorname{rad}(dk)}.              \tag{14}
\]

So either the return valuation is at most one quarter of `e`, or the
repeated radical is almost linear in `q`, up to the displayed cofactor.

## Six-simple two-shift ledger

If `q+1=Ls` with one free simple prime `s`, put `M=s+1` and

\[
 A=k(L+1)+1,\qquad G=\gcd(b^e,A).
\]

Eliminating both `q` and `s` gives

\[
 b^e+A=kLM.                                                  \tag{15}
\]

After division by `G`, explicit abc gives

\[
 \operatorname{rad}(M)
 \ge {\bigl(kL(s+1)/G\bigr)^{1-\eta}
       \over C_\eta b\operatorname{rad}(AkL)}.              \tag{16}
\]

Here `G<=A<2kL` for `k,L>=2`, so a convenient weaker form is

\[
 \operatorname{rad}(s+1)
 >{((s+1)/2)^{1-\eta}
       \over C_\eta b\operatorname{rad}(AkL)}.              \tag{17}
\]

At the first shift, (10) reads `s R_1` in place of `R`.  Thus the sixth
simple prime cannot cheaply absorb the first abc radical.  If it does,
the exact second shift (15) forces a nearly full radical in `s+1` whenever
the two cofactors `k,L` have small radical.  This gives a precise
two-level expansion alternative, though not yet an absolute bound on `q`.

The finite sanity checker `check_cycle_valuation.py` verifies all
exact identities and inequalities for the positive-`f` supplier tuples
with `7<=b<80` and `e<=12`.

## Binary supplier has the same one-third barrier

There is an analogous strengthening of the binary part of
`FiveGrowth.md`.  Write

\[
 2^a+1=kq,\qquad t=v_2(q+1)=v_2(k+1),
\]

and put `B=2^t`, `d=(k+1)/B`, `h=(q+1)/B`.  Here `d,h` are odd.  In
the five-simple branch `q>=67`, so `h>1`.  Indeed `h=1` would make
`q=2^t-1` a Mersenne prime.  Then `t` is an odd prime, while
`q | 2^a+1` would give `t | 2a` but `t` not dividing `a`, an
impossibility.  Thus `h>=3`.

The exact identity

\[
 2^a+1=(dB-1)(hB-1)                                       \tag{18}
\]

now repeats the proof of Lemma 1.  Size gives `a>=2t+1`, and hence

\[
 d+h=cB,\qquad dh=2^{a-2t}+c.                              \tag{19}
\]

For `B>=8`, (19) excludes `a<3t`.  Equality `a=3t` would again give
`c=1` and `(d-1)(h-1)=2`, impossible because both `d,h` are odd.
The cases `t<=2` already obey the same conclusion for `a>=10`.
Therefore

\[
                         a\ge3t+1.                          \tag{20}
\]

So the binary abc inequality (6) also always has `a-t>2a/3`; it has no
hidden large-`t` degeneration.

The small-cofactor dichotomy survives as well:

\[
 a\ge4t
 \quad\hbox{or}\quad
 k+1>{B^{3/2}\over\sqrt2}.                                 \tag{21}
\]

For the proof use (8) with `b=2`.  If `a<4t` and `m^2<=B/2`, it forces
`m<=1+2/B`, hence `m=1`; but then `B-1` would divide and be at most
`1+2^g<=1+B/2`, impossible for `B>=8`.

Finally, division of the eliminated shift by `B` gives

\[
 2^{a-t}+d=kh.
\]

If the odd divisors of h are repeated bases and `R=rad(h)`, explicit
abc and (20) imply

\[
 R>{(kq)^{2(1-\eta)/3}
       \over C_\eta 2^{(2+\eta)/3}\operatorname{rad}(dk)}.  \tag{22}
\]

The alternatives in (21) give the same three-quarter versus
almost-linear sharpening as (13)--(14), with the corresponding binary
constant.  Thus both possible suppliers of `q` satisfy the same robust
one-third return barrier.

## Exact binary valuation when 4 divides a

If 4 divides a and q divides 2^a+1, write the multiplicative
order of 2 modulo q as 2d. Then d divides a and a/d is odd,
so 4 divides d and 8 divides q−1. In particular

    t=1,   h=(q+1)/2,   d₀=(k+1)/2,   2^(a−1)+d₀=kh.

The residual dyadic budget after the five simple rows is a−7.
If every odd factor of q+1 is repeated, (10) with the binary
base gives the sharper estimate

    rad(h) ≥ (kq)^(1−η) / (2^(2−η) C_η rad(d₀k)).

Here kh>kq/2 and h is odd. The product of the full powers at
these recipients is at least rad(h)². With a single extra
simple recipient s, the same radical bound applies to s times
the product of the remaining distinct recipients.
