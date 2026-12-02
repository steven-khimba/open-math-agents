# Exponent shapes at binary transfer 243

Let \(a=v_2(n)\) and suppose the binary transfer of a unitary perfect
number is \(D=3^5\). The only remaining shapes are

\[
 a=\ell,\qquad a=4\ell,\qquad a=8\ell,\qquad a=2^s\quad(s\ge7),
\]

where \(\ell\) is an odd prime. The restriction permits arbitrary binary
forests and applies to any residual core with this transfer. In particular
it applies to the residual chain \(3^7\to547\to137\to23\).

## The small-return abundance gaps

Write \(a=km\) with \(k\) a power of two and \(m\) odd. For each divisor
\(d\mid m\), apply the [layer identity](erdos1052-compressed-suppliers.md#the-budget-of-a-layer)
to the seed factor \(F_d=\Phi_d(-2^k)\) for \(d>1\) and
\(F_1=2^k+1\). Let \(3^{h_d}\) be its transfer, including any direct
seed factors of 3, and let \(A_d\) be the abundance of its simple
forest. The layers are disjoint, \(\sum h_d=5\), and

\[
 \prod_{d\mid m}A_d=\frac{243/128}{1+2^{-a}},\qquad
 A_d=2^{C_d-k\varphi(d)}3^{h_d}e^{-g_d},\qquad
 g_d=\sum_{c\mid d}\mu(d/c)\log(1+2^{-kc}).
\]

Put \(B=k d/\operatorname{rad}(d)\). The terms start at
\(c=d/\operatorname{rad}(d)\), so \(|g_d|\le 2^{1-B}\). For \(B\ge44\),
if \(h_d=1\) or 2, the unique dyadic normalisation allowed by
\(1\le A_d<2\) puts \(A_d=M_{h_d}e^{-g_d}\), with
\(M_1=3/2\) and \(M_2=9/8\). The resulting displacement is less than
\(2^{3-B}\) since \(e^x\le(1-x)^{-1}\) for \(0\le x<1\).

The [exact replay](erdos1052-transfer243-exponent-shapes.py) excludes
the intervals around \(M_1,M_2\) with respective radii \(2^{-35}\)
and \(2^{-24}\), using at most one or two copies of 3 respectively.
It allows simple 5 and any number of terminals or forks. Direct seed
copies can only decrease the number available to the simple forest,
so these exclusions apply regardless of where a layer spends its
copies. Consequently **a layer with \(B\ge44\) cannot spend exactly
one or two copies of 3**.

## Even exponents

For \(k\ge4\), every noninitial prime-power layer spends transfer by
the [negative-layer certificate](erdos1052-pure-prime-square.md), and
the positive layers all spend transfer. Any pure noninitial negative
layer would require \(315\mid d/\operatorname{rad}(d)\); this would
make \(m\) divisible by \(3^3 5^2 7^2\), giving at least seven charged
prime-power layers. Thus every noninitial layer spends transfer.

If \(k\ge64\), a pure initial layer would have abundance at least
\(2/(1+2^{-k})>243/128\), since its seed exceeds \(2^k\).
Now every layer spends at least three copies by the gaps above, so
there is only one layer and \(m=1\). The Pratt witness at \(a=64\)
rules out that endpoint. More generally, for \(D=3^u\) with
\(k\ge\max(64,1+\lfloor\log_2D\rfloor)\), this argument on the
initial and prime-power layers gives
\(3(1+\Omega(m))\le u\).

The phase \(k=2\) is already excluded by the
[split-layer certificate](erdos1052-three-five-split-layer-prices.md#the-small-prime-indices-at-powers-of-three).
The replay excludes \(k=32\) by a Pratt witness at exponent 32.
The initial layer at \(k=16\) spends exactly four copies. If \(m=1\)
this falls short of five. Otherwise the charged-layer count requires
\(m=\ell\) prime and \(h_\ell=1\). Its abundance must be

\[
 \frac{(3/2)(1+2^{-16})}{1+2^{-16\ell}}.
\]

For every odd prime \(\ell\), this is in the one-sided gap verified
by the replay, which omits the already occupied simple primes
\(7,11,83,331,65537\) from the initial layer.

At \(k=4,8\) the initial layer spends exactly two copies, leaving
three. Here \(m=1\) falls short of five copies. If \(\tau(m)=4\), the
three noninitial layers would each spend one copy. Any layer spending
one copy has abundance at least \(24/17\), since the
[Möbius product bound](erdos1052-compressed-suppliers.md#the-budget-of-a-layer)
gives \(e^{g_d}\le1+2^{-k}\le17/16\), which with \(\lvert g_d\rvert\le1/8\) forces
the normalisation \(A_d=(3/2)e^{-g_d}\). Two such layers
already exceed the total \(243/128\). The budget also rules out
\(\tau(m)>4\). If \(\tau(m)=3\), then \(m=\ell^2\) and
\(h_{\ell^2}\) must be 1 or 2. At \(\ell\ge11\) its reduced exponent
\(B=k\ell\) is at least 44, so the two gaps rule it out. At
\(\ell=3,5,7\) the replay gives witnesses at \(k\ell\), ruling out
all their odd multiples, including \(k\ell^2\). Thus \(m\) must be
prime in these two phases, and the same witnesses force \(m\ge11\).

## Odd exponents

The initial layer at \(k=1\) spends one copy directly. Every
noninitial layer [spends transfer](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer),
so \(\tau(a)\le5\). If a prime \(\ell\ge53\) divides \(a\), its
prime-index layer has seed \((2^\ell+1)/3\). Spending one or two
copies gives abundance respectively \((9/8)/(1+2^{-\ell})\) or
\((27/16)/(1+2^{-\ell})\). The replay excludes both intervals, so
\(h_\ell\ge3\). A distinct prime \(p\mid a\) would add separate
charges from \(p\) and \(p\ell\), exceeding the total. Any third
power of \(\ell\) in \(a\) would exceed it as well. If \(a=\ell^2\),
then \(h_{\ell^2}=1\) with reduced exponent \(B=\ell\ge53\), already
excluded by the gap at \(3/2\).

For any prime \(\ell\ge11\), the one-copy gap already gives
\(h_\ell\ge2\). Two distinct primes of this size would spend at
least five copies together with their product layer, before counting
the initial layer. The divisor bound therefore gives \(a\le7\cdot47\)
whenever \(a\) has distinct prime divisors. At a prime power with
\(\ell\ge11\), four copies of \(\ell\) would overrun the budget,
and three would force \(h_{\ell^3}=1\) with \(B=\ell^2\ge121\),
contradicting the one-copy gap. For \(a=\ell^2\) the layer at \(\ell^2\)
spends one or two copies. If \(\ell\ge37\), its normalisation has
the exact correction \((1+2^{-\ell})/(1+2^{-\ell^2})\), so its
distance from either centre is at most \((3/2)2^{-\ell}\), already
inside both gaps. This gives \(a\le31^2\). The replay excludes the
remaining higher powers at \(\ell=3,5,7\) by the Pratt witnesses
at 27, 25 and 49 respectively.

The [previous Pratt replay](erdos1052-pratt-transfer.md#direct-supplier-checks-for-the-three-survivors)
excludes all \(a\le80\) using only the transfer and simple-prime
uniqueness. For odd composites above 80 the new replay checks the
bounded list by seed factors at odd divisors, leaving only
\(13^2=169\) and \(19^2=361\). In both cases the initial and
prime-index layers together return exactly four copies of 3, so
the square layer has one copy left. Its abundance is

\[
 \frac{(3/2)(1+2^{-\ell})}{1+2^{-\ell^2}},\qquad \ell\in\{13,19\}.
\]

The replay verifies the complete closures of \(2^{13}+1\) and
\(2^{19}+1\). It then excludes each square-layer abundance in a
one-sided gap below \((3/2)(1+2^{-\ell})\), omitting the simple
primes already used by the prime-index layer. This rules out every
odd composite exponent.

The [next certificate](erdos1052-transfer243-localisation.md)
tests the remaining shapes by bounding charged rows and by sharper
layer abundance gaps. These restrictions have an exact arithmetic
replay and remain to be formalised in Lean.

```sh
python3 erdos1052-transfer243-exponent-shapes.py
```
