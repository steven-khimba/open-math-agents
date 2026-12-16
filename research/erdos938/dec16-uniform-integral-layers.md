# Integral, separated outer layers in degrees 24 through 34

## Result

Assume the fixed-cover and homogeneous radical hypotheses of
[dec16-uniform-newton-layers.md](dec16-uniform-newton-layers.md). Let
\(24\le n\le34\). Suppose the outermost valuation is integral and, after
scaling it to units, every lower root layer has valuation at least one.

The outer layer has total weight 46. Then:

1. a single residue group of weight 46 cannot contain any \(D\)-root;
2. two residue groups of weight 23 are impossible when \(n\ge25\);
3. when \(n=24\), two groups are impossible unless both have
   \((a,b)=(10,1)\), where \(a,b\) count their \(F,D\)-roots.

Thus, under this separation condition, every surviving integral outer layer
for \(25\le n\le34\) is one group of 23 \(F\)-roots and no \(D\)-roots.

Without separation, fractional gaps to the next Newton layer are an
additional escape. This note does not claim an unconditional unit-root
theorem.

## Centred moment bound

For a residue group centred at \(\beta\), with \(a\) roots from \(F\) and
\(b\) from \(D\), put

\[
h=\max(a,b),\qquad H=\max(h,2\min(a,b)).
\]

After scaling, group roots are \(\beta\) modulo \(\pi=\sqrt{23}\). The
separation hypothesis makes every lower-layer root divisible by \(\pi\).
For the reverse centred factors \(A,B\),

\[
\sum_{j\ge1}L((Z-\beta)^j)T^j
=-T\left(2A'/A+3B'/B\right).                         \tag{1}
\]

Modulo \(\pi^2\), this has degree at most \(h\). Once the individual group
functional vanishes modulo \(\pi^2\), coefficients beyond
\(\min(a,b)\) in the sole longer factor vanish modulo \(\pi^2\).
Expanding (1) modulo \(\pi^3\) then bounds its degree by \(H\), as in
[outside.md](outside.md).

## Simultaneous interpolation

For groups with bounds \(h_i\), isolate group \(i\) using the Chinese
remainder conditions

\[
P\equiv1\pmod{(Z-\beta_i)^{h_i+1}},\quad
P\equiv0\pmod{(Z-\beta_j)^{h_j+1}}\ (j\ne i),\quad
P\equiv0\pmod{Z^2}.
\]

If \(2+\sum_j(h_j+1)\le n\), the representative of degree below that
product is a combination of \(Z^2,\ldots,Z^{n-1}\). Its global weighted
moment vanishes, and lower root layers vanish modulo \(\pi^2\), so the
isolated group functional vanishes modulo \(\pi^2\).

Repeat with \(H_j\), \(Z^3\), and modulus \(\pi^3\). If

\[
\sum_j(H_j+1)\le n-3,                                  \tag{2}
\]

the isolated value is \(L_i(1)=23\) or 46 modulo \(\pi^3\), which is
nonzero because \(23=\pi^2\). This is a contradiction.

## Applying the bounds

For a weight-23 group:

\[
\begin{array}{c|rrrr}
(a,b)&(10,1)&(7,3)&(4,5)&(1,7)\\ \hline
H&10&7&8&7.
\end{array}
\]

For two groups, the preliminary modulo-\(\pi^2\) condition fits at
\(n\ge24\). The left side of (2) is at most 22, so it fits for all
\(n\ge25\). At \(n=24\), it fails only when both groups are \((10,1)\).

For one weight-46 group with \(b>0\):

\[
\begin{array}{c|rrrrrrr}
b&2&4&6&8&10&12&14\\ \hline
a&20&17&14&11&8&5&2\\
H&20&17&14&16&16&12&14.
\end{array}
\]

Both stages fit already at \(n=24\), giving a contradiction. The case
\(b=0,a=23\) has \(H=23\) and is deliberately not excluded.

## Remaining gap

An integral first slope does not force the next Newton slope to differ by an
integer. A lower layer can have scaled valuation strictly between zero and
one, so it vanishes in the residue field but can contribute before
\(\pi^2\). This invalidates the higher congruence unless that layer is first
annihilated. A possible repair is to multiply the tested moments by the
monic polynomial of all such near roots. In degrees 24 through 34 its degree
is at most 11, but that degree must be included in both Hermite budgets.
The half-integral case also requires working to the fifth power of the
quadratic-extension uniformiser. These refinements remain open here.
