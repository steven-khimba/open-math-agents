# Independent review of the two-radical power saving

Reviewed target: [`ten/growth/two-radicals.md`](../growth/two-radicals.md).

Conclusion: the paper proof and its constants are sound.  Under the same
constant-form abc input as the preceding defect reductions, it proves

\[
             a\ll M^{1-2^{-32}}.
\]

The target note states the weaker exponent `1-2^-38`, so its headline has
additional margin.  This remains a conditional reduction from `a` to `M`,
not an upper bound for `M`.

## Primitive abc triples

At two consecutive good singleton steps use

\[
 e(x+1)=u+(e+f),\qquad ex=v+(f-e).
\]

The second difference is nonzero: equality `e=f` would give `ex=v`, while
the new full prime power `x` is coprime to the product `v` of the earlier
full powers.

After division by the gcd of either additive triple, its largest term has
log at least

\[
             (1-4\eta)H-1,qquad \eta=2^{-24}.
\]

The radical estimate in the first triple deserves explicit attention.
Although `u` and `x+1` may overlap before division, any common prime belongs
to the common divisor of the additive triple.  After primitive division,
the radical is at most

\[
             e\,(e+f)\operatorname{rad}(U_i).
\]

For the second triple, `gcd(v,x)=1`, and the corresponding bound is

\[
             e\,|f-e|\operatorname{rad}(V_i).
\]

The good-step estimates give `log e<=3 eta H` and
`log|f+-e|<=4 eta H` after enlarging one absolute starting threshold.
Applying abc with exponent `101/100` leaves a coefficient above `0.98`, so
the stated lower bound `0.95H` for both cumulative radicals is safe.

## Productive and heavy steps

If two consecutive positions were both unproductive, their cumulative new
odd-radical contribution would give

\[
 \log\operatorname{rad}(U_i)
 \le H_{i-2}+H_{i-2}/16+H_{i-1}/16
 <0.95H_{i-1},
\]

contradicting the abc lower bound.

If two heavy rows occur one or two positions apart, replacing each full
power by its base in `rad(V_i)` gives

\[
 \log\operatorname{rad}(V_i)
 \le H_{i-1}-\frac{15}{16}\log x_h+rac1{16}\log x_i.
\]

Goodness and the two-step upper growth give
`log x_h>=H_(i-1)/5`, while `log x_i<=H_(i-1)+2`.  The resulting coefficient
is at most `7/8+o(1)`, below `0.95`.

For a productive position with six good successors, all output paid to rows
through `i+5` divides both `U_(i+5)` and `V_(i+5)`, hence divides
`E_(i+5)`.  Its log is below `H_(i-1)/16`.  Some new odd prime therefore
goes beyond `i+5`, apart from the one possible use of the closing prime.
The receiving row is at least `x_(i+6)`, while its base is at most `x_i+1`.
The six near doublings force its physical exponent to be at least 16.
Selected receiver bases are distinct because each selected prime occurs for
the first time in the numerator radical.

## Counting and numerical margin

For good runs with total length `g` and number `N`, productive positions
with six successors number at least `g/2-4N`.  Heavy positions number at
most `g/3+2N`, and all `b` bad rows may also be heavy.  After the one closing
prime exception,

\[
 g/2-4N-1\le g/3+2N+b.
\]

Since `N<=b+1`, this gives

\[
             g\le42b+42,qquad k\le43b+42.
\]

Every bad row saves a factor `1-eta/2` from the naive doubling growth.
Therefore

\[
 G_{j_*}\ll2^k(1-\eta/2)^b
           \ll2^{(1-2^{-32})k},
\]

because

\[
 \frac{\eta}{86\log 2}\approx1.00\times10^{-9}
       >2^{-32}\approx2.33\times10^{-10}.
\]

At the stopping cut, `O<=2dV_(j_*)`, and
`k<=s+1<=log_2M+1`, so the entry cost is
`S<<M^(1-2^-32)`.  The remaining closed suffix contributes

\[
 O\left(\sqrt{S\log(2M)}+M^{5/8}\right),
\]

which is smaller and preserves the exponent.

## Scope

The proof uses abc at the fixed exponent `101/100`; the finite Lean files
check local arithmetic lemmas rather than the complete asymptotic assembly.
No unsupported finite computation is used in the paper argument.  To finish
Erdos 1052, one still needs an ordering for which `M=O(a)` or a stronger
independent upper estimate for `M`.

## Improved absolute parameters

The same proof supports the later parameter choice

\[
 \eta=1/512,qquad
 \text{productive threshold }H/8,qquad
 \text{heavy exponent }12,
\]

using four following good positions.  The numerical abc coefficient is

\[
 \frac{1-4\eta}{1.01}-7\eta
 =0.968691986\ldots>0.95.
\]

Internal output through the third following row has log at most
`16 eta (H+2)+2=H/32+O(1)<H/8`.  The next receiver has exponent at least

\[
 \frac{(1-\eta)(2-\eta)^4H}{H+3},
\]

whose limit is `15.9064...`, safely above 12.  For two heavy rows, the
radical coefficient becomes

\[
 1-\frac{11}{12}\frac15+\frac1{12}=0.90.
\]

The counting inequality `k<=43b+42` is unchanged.  Finally,

\[
 \frac{\eta}{86\log 2}
 =3.27646\ldots\times10^{-5}
 >2^{-15}=3.05175\ldots\times10^{-5}.
\]

After absorbing the `42`-row offset into the absolute constant, the analytic
growth estimate therefore permits the stronger exponent
`1-2^-15`.  A coarser integral block argument gives `1-2^-16`; both are
valid, with the former following from the displayed logarithmic margin.
