# Cube-factor screening of one-square intervals

For the two unresolved square-compatible candidates of the \(3,2\) one-square conic, the exact interval scan needs about \(x^{2/5}\) iterations, where \(x\) is the middle square root. This note records a cheaper exhaustive screen over cube factors.

Let the candidate interval be \((L,R)\) around \(x^2\), and let \(B\ge1\). For every integer \(b\le B\), compute
\[
a=\left\lfloor\sqrt{\frac{R-1}{b^3}}\right\rfloor
\]
and test \(a^2b^3>L\). Every hit is a powerful number inside the interval. If no hit occurs for \(4\le b\le B\), then every powerful number \(a^2b^3\) inside the interval has \(b>B\), hence
\[
a<\frac{\sqrt R}{B^{3/2}}.
\]
This is a necessary screen, not a certificate: it does not cover \(b>B\).

## Implementation and validation

[`dec16-core-screen.cpp`](dec16-core-screen.cpp) uses GMP and takes the interval endpoints and a cube-factor range as arguments. [`dec16-core-screen-validation.log`](dec16-core-screen-validation.log) records:

- The known core-42 intruder interval reports `hit b=42 a=1249984968557688070888984`.
- The verified \(m=-51583555\) interval and both unresolved intervals report no hit for \(4\le b\le10^4\).

The \(b=1\) representation of the middle square is excluded by starting at \(b=4\), and the program also discards any hit equal to the middle square, which may have representations with \(b>1\). The endpoint cores \(2\) and \(3\) are the known outer terms. Their neighbouring representatives are spaced about \(5.7x\) and \(10.4x\) there, while the interval width is \(2d<4x+2\), so no other representative of core \(2\) or \(3\) lies inside.

## Current coverage

The seven shard logs `dec16-core-screen-row9-shard*.log` exhaust \(4\le b\le10^{11}\) for the interval with \(m=-26070825378230067\), with no hit. Three further shards `dec16-core-screen-row9-1e11-to-2e11-shard*.log` exhaust \(10^{11}<b<2\cdot10^{11}\), again with no hit. The exact tangent-strip screen of [`dec19-strip-run.py`](parallel-dec19/dec19-strip-run.py) then exhausts \(3\cdot10^{11}<b\le10^{14}\) in twelve chunks, with 14,173,508,670 exact product checks in total and no hit; it was validated against brute force on \(10^6\) values near \(3\cdot10^{11}\). The brute-force range \(2\cdot10^{11}<b<3\cdot10^{11}\) also completed with no hit. Hence every powerful number inside the interval other than the three known terms has \(b>10^{14}\) and
\[
a<\frac{\sqrt R}{(10^{14})^{3/2}}<4.4\cdot10^{10}.
\]
The strip queue continues above \(10^{14}\). The two-sided criterion needs \(A^2B^3\ge R\): with the completed \(a\le10^{10}\) screen, any \(B\ge2.65\cdot10^{14}\) would certify the interval.
The seven shard logs `dec16-core-screen-row10-shard*.log` likewise exhaust \(4\le b\le10^{11}\) for the interval with \(m=-2088409215474645372\), with no hit, and three further shards `dec16-core-screen-row10-1e11-to-2e11-shard*.log` exhaust \(10^{11}<b<2\cdot10^{11}\). Hence every powerful number inside that interval other than the three known terms has \(b>2\cdot10^{11}\) and \(a<4.2\cdot10^{18}\).

## Small square-factor screen

[`dec16-a-screen.cpp`](dec16-a-screen.cpp) is the complementary screen over the square factor: for each \(a\le A\) it computes \(b=\lfloor((R-1)/a^2)^{1/3}\rfloor\) and tests \(a^2b^3>L\). On the control interval \((107,109)\) it returns \(a=2,\ b=3\), recovering \(108=2^2\cdot3^3\). Neither unresolved interval has a hit for \(a\le10^7\), in agreement with [the independent GP scan](parallel-dec19/dec19-one-square-candidates.md). Four shards `dec16-a-screen-row{9,10}-1-to-1e10-shard*.log` exhaust \(a\le10^{10}\) for both intervals, with no hit. Hence any remaining powerful number in either interval has \(a>10^{10}\).

## Two-sided coverage

Screens on both factors combine exactly. If every \(a\le A\) and every \(b\le B\) has been tested and
\[
A^2B^3\ge R,
\]
then the interval contains no powerful number other than the known terms: any \(n=a^2b^3\le R\) with \(a>A\) and \(b>B\) would exceed \(A^2B^3\).

With the committed or running coverage of the first interval, \(B=3\cdot10^{11}\) requires \(A\ge2.63\cdot10^{14}\) to certify it, while \(A=10^{10}\) requires \(B\ge2.65\cdot10^{14}\). For the second interval, \(B=2\cdot10^{11}\) requires \(A\ge4.13\cdot10^{18}\), and \(A=10^{10}\) requires \(B\ge1.11\cdot10^{17}\). The cheapest split is near \(A\approx3.5\cdot10^{12}\), \(B\approx5.3\cdot10^{12}\) for the first and \(A\approx1.3\cdot10^{14}\), \(B\approx2.0\cdot10^{14}\) for the second, at cost of order \(x^{2/5}\). This is why the finite screens stop far short of a certificate.

## A conditional bound on the cube factor

Assume abc over \(\mathbb Q\): for coprime \(u+v=w\) and every \(\varepsilon>0\),
\[
w\le K_\varepsilon\,\operatorname{rad}(uvw)^{1+\varepsilon}.
\]
Let \(Q=a^2b^3\) be powerful in a candidate interval \((L,R)\) around \(X^2\), with \(L=27A^2\), \(R=8C^2\) and \(d=X^2-L=R-X^2\). Then \(|Q-X^2|<d\), and
\[
b\ll_\varepsilon d^{2+\varepsilon}X^{\varepsilon}
\]
for every \(\varepsilon>0\). The screen is therefore conditionally exhaustive at a finite bound.

Indeed put \(k=Q-X^2\), so \(0<|k|<d\) since the interval contains no other square, and apply abc to \(X^2+k=Q\) after dividing by \(g=\gcd(X^2,k)\). As \(g\mid k\), we have \(g\le|k|<d\), and the reduced sum gives
\[
Q\le g\,K_\varepsilon\,\operatorname{rad}(X^2kQ)^{1+\varepsilon}
\le K_\varepsilon\,d\,(X\,d\,ab)^{1+\varepsilon}.
\]
Since \(Q>L>X^2/4\) for \(X\ge8\), we have \(ab^{3/2}>X/2\). Dividing the displayed inequality by \((ab)^{1+\varepsilon}\) gives
\[
a^{1-\varepsilon}b^{2-\varepsilon}\le K_\varepsilon X^{1+\varepsilon}d^{2+\varepsilon}.
\]
Substituting \(a>X/(2b^{3/2})\),
\[
b^{1/2+\varepsilon/2}\le K'_\varepsilon X^{2\varepsilon}d^{2+\varepsilon},
\]
and raising to \(2/(1+\varepsilon)\) yields
\(b\le K''_\varepsilon d^{2+2\varepsilon/(1+\varepsilon)}X^{4\varepsilon/(1+\varepsilon)}\).

This is a conditional upper bound only. It does not exhibit a branch, and for the unresolved intervals \(d\) is a constant fraction of \(X\), so the bound is far above the computed range.

One consequence: if \(d<x^{1/5}\), then \(d^2<x^{2/5}\), and scanning only \(b\le K_\varepsilon d^{2+\varepsilon}X^\varepsilon\) certifies the whole interval at cost about \(d^2\). For larger \(d\) the balanced scan at \(x^{2/5}\) remains the best available. Both unresolved intervals have \(d\) a constant fraction of \(X\), so neither benefits.
