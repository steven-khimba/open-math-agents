# A phase-defect frontier at bounded binary transfer

Fix an odd binary transfer `D>1`, and let

\[
 J=\Omega(D),
\]

count its prime factors with multiplicity. The residual enumeration in
`erdos1052-compressed-suppliers.md` makes all odd components outside the
binary group finite at fixed `D`: with

\[
 b=1+\lfloor\log_2D\rfloor,
\]

there are at most `b` such rows, and every residual prime power is less
than \((2bD)^D\). The remaining unbounded object is therefore the
simple binary forest.

This note gives a quantitative frontier for its charged seed roots. It
allows arbitrary branching, depth, width and terminal count.

The exact component resultant and the qualitative conclusion that a
growing component needs an unbounded phase denominator or reverse
defect already appear in `erdos1052-component-seed-resultant.md`. The
new point here is to combine that resultant with fixed-transfer
charged-layer recovery: this selects a charged root of explicit size
and yields the uniform polynomial alternative (11), with constants
depending only on `D` and the chosen phase bound.

## The fixed direct part

Use the integer `B(D)` from the charged-layer determination theorem:

\[
 B(D)=\mathop{\rm lcm}_{\substack{r\mid D\\
                 \operatorname{ord}_r(2)\ \mathrm{even}}}
 \left(\frac{\operatorname{ord}_r(2)}2\,
 r^{v_r(D)-v_r(2^{\operatorname{ord}_r(2)/2}+1)}\right),       \tag{1}
\]

omitting a term when its exponent of `r` is negative and taking an
empty least common multiple to be one. This is fixed once `D` is
fixed.

Let `U` be the set of simple binary seed roots whose complete simple
descendant component supplies at least one repeated odd prime. Exact
charged-layer recovery and the elementary order bound give

\[
 a\le B(D)\prod_{z\in U}\frac{z-1}{2},
 \qquad |U|\le J.                                      \tag{2}
\]

The second inequality holds because each charged component spends at
least one valuation unit in `D`. Thus, whenever \(a>B(D)\), some
charged root `z` satisfies

\[
 z\ge1+2\left(\frac{a}{B(D)}\right)^{1/J}.              \tag{3}
\]

This step uses the full charged-root definition: the repeated output
may occur at any depth below `z`, not necessarily in `z+1`.

## Exact compression of the selected charged component

Take a root `z` satisfying (3), and retain its complete simple
descendant component. At each row, separate its repeated-prime output
from its simple children. Let

\[
 C=\text{the total dyadic cost},\qquad
 M=\text{the total repeated-prime output}.
\]

Then \(1<M\mid D\). Cancellation of all internal simple primes gives

\[
 \prod_{p\text{ in the component}}\left(1+\frac1p\right)
 =\frac{2^CM}{z}>1.
\]

Consequently the reverse defect

\[
 V=2^CM-z                                             \tag{4}
\]

is a positive integer. Put

\[
 g=\gcd(a,C),\qquad A=\frac ag.
\]

Since `D>1`, the total simple binary-forest cost is
\(a-\lfloor\log_2D\rfloor\le a-1\). Hence
\(1\le C\le a-1\) and \(A\ge2\). If \(j=C/g\), then

\[
 \frac Ca=\frac jA,\qquad 1\le j<A,\qquad \gcd(j,A)=1.       \tag{5}
\]

In particular \(A=2\) forces \(C=a/2\). The root is a divisor of
\(2^a+1\), while \(2^CM\equiv V\pmod z\). Raising the latter
congruence to the power `A` gives the exact resultant

\[
 z\mid V^A-(-1)^{C/g}M^A.                              \tag{6}
\]

The integer on the right is nonzero. If it vanished, its sign would
force `C/g` even and \(V=M\); equation (4) would then give
\(z=M(2^C-1)\). Since `z` is a simple prime root and `M` is supported
on distinct repeated bases, if \(C>1\), primality would force \(M=1\).
If \(C=1\), it would instead give \(z=M\), impossible because `z` is
simple and `M` is supported on repeated bases. Both cases contradict
the choice of a charged component. Hence

\[
 z\le V^A+M^A\le2\max(V,M)^A.                          \tag{7}
\]

In particular every charged component satisfies the pointwise bound

\[
 \boxed{\ \max(V,M)\ge (z/2)^{\gcd(a,C)/a}.\ }          \tag{8}
\]

## The phase-defect dichotomy

Let `h>=2` be any fixed integer. If

\[
 a>B(D)D^{Jh},                                         \tag{9}
\]

then there is a charged seed component satisfying (3) and at least one
of

\[
 \boxed{\quad \frac{a}{\gcd(a,C)}>h\quad}              \tag{10}
\]

or

\[
 \boxed{\quad
 V>\left(\frac{a}{B(D)}\right)^{1/(Jh)}.\quad}          \tag{11}
\]

Indeed, suppose (10) fails. Then \(A\le h\), and (7) gives

\[
 \max(V,M)\ge(z/2)^{1/A}\ge(z/2)^{1/h}
 >\left(\frac{a}{B(D)}\right)^{1/(Jh)}.
\]

By (9), the last quantity is greater than `D`. Since \(M\le D\), the
maximum must be `V`, proving (11).

Along any putative unbounded family with `D` fixed, select one charged
component satisfying (3) in each member. If the resulting phase
denominators \(A=a/\gcd(a,C)\) are unbounded, pass to a subsequence on
which \(A\to\infty\). If they are bounded, one fixed `h` bounds them
on the whole selected tail, and (11) gives \(V\to\infty\). Thus, after
passing to a subsequence, every unbounded fixed-transfer family has
one of the two precise behaviours

\[
 \frac{a}{\gcd(a,C)}\longrightarrow\infty,
 \qquad\text{or}\qquad V\longrightarrow\infty.
\]

More quantitatively, whenever the phase denominators stay at most `h`,
(11) supplies a polynomial lower bound of degree `1/(Jh)`.

For example, at `D=3` one has \(J=B(D)=1\). For every \(a>3^h\), a
charged seed component either has \(a/\gcd(a,C)>h\) or has

\[
 V>a^{1/h}.
\]

## Exact one-component configurations with unbounded phase

The large-phase alternative cannot be eliminated from the input, cost
and successor equations of one charged component. The following
construction uses actual prime rows and exact seed valuations.

Let `z` be an odd prime with

\[
 \operatorname{ord}_z(2)=2t,
 \qquad v_z(2^t+1)=1,
 \qquad z+1=2^CM,                                      \tag{12}
\]

where \(C\ge1\) and `M>1` is odd. For every odd positive integer `s`
with \(z\nmid s\), put \(a_s=ts\). Then

\[
 2^{a_s}\equiv-1\pmod z
\]

and LTE gives

\[
 v_z(2^{a_s}+1)=v_z(2^t+1)+v_z(s)=1.                  \tag{13}
\]

Thus `z` is an actual simple seed root at every exponent \(a_s\). Its
one-row complete component is

\[
 z+1=2^CM,
\]

so it has repeated output `M`, dyadic cost `C`, and reverse defect

\[
 V=2^CM-z=1.                                          \tag{14}
\]

Taking `s` through any unbounded sequence of odd integers coprime to
`z` gives

\[
 \frac{a_s}{\gcd(a_s,C)}
 \ge\frac{a_s}{C}\longrightarrow\infty.               \tag{15}
\]

All component data `z,C,M,V` stay fixed. Thus this is an infinite
family of exact one-component physical configurations refuting the
plausible strengthening that fixed transfer output and the exact
component input/cost ledger bound the phase denominator of every
charged seed component. It is not a family of complete binary forests
or unitary perfect numbers. At the component ledger level it is
compatible with any fixed total transfer divisible by `M`; it does not
allocate the remaining transfer or construct the other seed layers.

The smallest instance is

\[
 z=5,\qquad t=2,\qquad C=1,\qquad M=3.
\]

For every odd `s` not divisible by five, the exponent \(a_s=2s\) has
`5` as a simple seed factor and the exact charged component is

\[
 5+1=2\cdot3,\qquad V=1,\qquad
 \frac{a_s}{\gcd(a_s,C)}=a_s.                          \tag{16}
\]

If one tries to place this component in a candidate with total binary
transfer `D=3`, it consumes the entire transfer. The whole simple
binary forest would have abundance

\[
 \frac{3}{2(1+2^{-a_s})}.
\]

After deleting the component of abundance `6/5`, the remaining pure
forest would need exact abundance and cost

\[
 A_{\rm pure}=\frac{5}{4(1+2^{-a_s})},
 \qquad C_{\rm pure}=a_s-2.                            \tag{17}
\]

These scalar values are consistent with a positive remaining target
for \(a_s>2\); they do not construct the required pure forest. The
global charged-layer recovery theorem supplies the missing exclusion.
Because \(a_s\) is even, the seed supplies no direct factor `3`; hence
the row `5` exhausts `D=3`. With the sole charged root `5`, the least
common multiple of charged half-orders is `2`, forcing \(a=2\). In the
layer formulation, charged-layer pruning together with the odd-multiple
exclusion rules out adjoining further layers while keeping the same
exhausted transfer.

This example identifies the boundary of a universal component-local
attack: the input/cost identity, abundance and resultant do not bound
the phase denominator of every charged component. It does not show
that the selected growing root in (3) can realise (10), because `z` is
fixed here. Eliminating (10) for that selected root may use its detailed
local factorisation or Pratt structure, the other cyclotomic layers,
or the global allocation of the finitely many units in `D`.

## What this does and does not control

The dichotomy is stronger than merely locating a growing charged root:
it also forces arithmetic growth on the successor side of its entire
branching component unless the component cost loses every bounded
phase relation with `a`. It applies after the fixed residual
enumeration and is insensitive to how many simple rows or terminals
the component contains.

It is not a fixed-transfer finiteness proof. A large absolute defect
`V` need not consume a fixed amount of abundance, because the relevant
logarithmic charge is

\[
 \log\left(1+\frac Vz\right),
\]

and `z` may grow much faster than `V`. The alternative (10) is also not
contradictory: the seed exponent may have increasingly small gcd with
the component cost. Finally, the theorem controls a charged component,
not the unrestricted pure components carrying no factor of `D`.

Thus any successful bounded-transfer proof must close at least one of
two precise escape routes: bound the phase denominators of the growing
charged components and turn (11) into an abundance or factorisation
cost, or exclude the large-phase-denominator regime using the binary
layer structure.
