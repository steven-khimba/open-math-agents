# Review of `growth/two-radicals.md`

## Verdict

The proof is valid under the stated constant-form abc input and the earlier closed-run estimate.  The constants support the stronger exponent `1-2^(-32)`, so the advertised `1-2^(-38)` is safe.

## Main checks

At consecutive good singleton additions, goodness gives

\[
 \log_2E_{i-1}\le\eta H+2,
 \qquad \log_2E_i\le3\eta H.
\]

The sum and nonzero difference of these defects have logarithm at most `4 eta H`.  The difference cannot vanish, since that would give `E_{i-1}x_i=V_{i-1}` although `x_i` is coprime to `V_{i-1}`.  After division by the common gcd, both ABC triples have a primitive largest term of logarithm at least `H-1-4 eta H`; their radicals are bounded by the small defect factors times respectively `rad U_i` and `rad V_i`.  ABC with exponent `101/100` leaves ample margin for both lower bounds `0.95H`.

Two consecutive unproductive positions give

\[
 \log_2\operatorname{rad}U_i
 \le H_{i-2}+H_{i-2}/16+H_{i-1}/16
 <0.95H_{i-1}.
\]

Two heavy positions one or two places apart give

\[
 \log_2\operatorname{rad}V_i
 \le H_{i-1}-(15/16)\log_2x_h+(1/16)\log_2x_i
 <0.95H_{i-1},
\]

using `log x_h>=H_{i-1}/5`.  These contradict the corresponding ABC bounds with exactly the endpoint qualifications stated.

For a productive position with six following good positions, all new packets paid through row `i+5` jointly divide `U_{i+5}` and `V_{i+5}`, hence `E_{i+5}`.  The next good step gives

\[
 \log_2E_{i+5}<H_{i-1}/16.
\]

Some new prime therefore goes beyond `i+5` or to the closing prime.  A later recipient `q^b` has

\[
 b\log_2q\ge(1-\eta)(2-\eta)^6H_{i-1},
 \qquad \log_2q\le H_{i-1}+3,
\]

so `b>=16`.  The chosen recipients are distinct because their primes are new in the cumulative successor product; the simple closing prime can be used once.

A good run of length `m` supplies at least `m/2-4` productive positions and contains at most `m/3+2` heavy positions.  Summing over `N<=b+1` runs gives

\[
 g/2-4N-1\le g/3+2N+b,
\]

hence `g<=42b+42` and `k<=43b+42`.

Every genuine bad row loses at least `1-eta/2` relative to binary doubling.  This covers nonsingleton-group rows, nongood singletons, and unused rows.  Thus

\[
 G_{j_*}\ll2^k(1-\eta/2)^b
 \ll2^{(1-2^{-32})k},
\]

because `eta/(86 ln 2)>2^(-32)`.  At stopping, `O<=2dV_{j_*}` and `S<=log_2O`; with `k<=s+1` and `2^s<M`,

\[
 S\ll M^{1-2^{-32}}.
\]

The suffix term `sqrt(S log(2M))+M^(5/8)` is smaller.

## Minor missing branch

If grouping stops before reaching the fixed large `H` threshold, then immediately `S<=log_2(2d)+H=O(log M)`.  Stating this before the run count would make the uniform argument explicit.

## Full-product corollary

For all full prime powers, including the binary power, `U_k=V_k=2n`, so `E_k=0` and grouping necessarily reaches `k`.  The same proof gives

\[
 \log_2 n\ll2^{(1-2^{-32})\omega(n)}.
\]

Three precautions are necessary and sufficient:

1. Treat the binary row as an exceptional step, since it is not coprime to the prefactor in `V_{i-1}` and the second ABC nonvanishing argument does not apply there.
2. Treat the first two rows and the last row as `O(1)` unpenalised exceptions.  After the first two, the prime two has already appeared in `U`; the last row lacks a following good step for the ABC bound.
3. If any of these exceptional rows is a good singleton, do not count it among genuine loss rows.  Its factor at most two is absorbed into the absolute constant.

There is no outside closing-prime destination in the full-product version.  Every productive source therefore forces a distinct later heavy row, and `H_k=log_2(2n)` completes the stated corollary.
