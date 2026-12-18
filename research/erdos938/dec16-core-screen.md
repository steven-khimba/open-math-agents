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

The \(b=1\) representation of the middle square is excluded by starting at \(b=4\). The endpoint cores \(2\) and \(3\) are the known outer terms. Their neighbouring representatives are spaced about \(5.7x\) and \(10.4x\) there, while the interval width is \(2d<4x+2\), so no other representative of core \(2\) or \(3\) lies inside.

## Current coverage

The seven shard logs `dec16-core-screen-row9-shard*.log` exhaust \(4\le b\le10^{11}\) for the interval with \(m=-26070825378230067\). The corresponding run for the \(m=-2088409215474645372\) interval is queued. A completed run will be summarised here with its exact bound.
