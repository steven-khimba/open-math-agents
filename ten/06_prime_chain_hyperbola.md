# Experiment 6: exact prime-chain boxes against the two-arm hyperbola

## Outcome

The experiment excludes all two-pure-arm limiting configurations in the
following closed top bands:

\[
\begin{array}{c|c|c}
\text{branch}&B=T_q/A_R& T_q\\ \hline
\text{odd}&
[405469/309825,\;16384/12393]&
[1621876/929475,\;65536/37179]\\
\text{even}&
[4089439/3280500,\;8192/6561]&
[8178878/4100625,\;65536/32805].
\end{array}
\]

The finite compositeness decisions are now accompanied by 320 explicit proper
factors, checked by a dependency-free verifier.  Subject to auditing the search
cover itself (or porting it to a proof assistant), the former necessary upper
bounds can therefore be sharpened to

\[
 T_q<\frac{1621876}{929475}=1.744937733666855\ldots
 \quad\text{(odd)},
\]

and

\[
 T_q<\frac{8178878}{4100625}=1.994544246303917\ldots
 \quad\text{(even)}.
\]

The old edges were respectively (65536/37179=1.7627155114\ldots)
and (65536/32805=1.9977442463\ldots).

This is a uniform interval exclusion, not an extrapolation from sampled
values.  It advances the two-pure-arm limiting branch but does not by itself
solve Erdős 1052.

## Exact interval construction

For a pure path state ((p,S)), put (x=p/2^S).  Every infinite continuation
has normalised limit in the outer interval

\[
 I(p,S)=\left[\frac{p-1}{2^S},\frac p{2^S}\right].
\]

For each immediate cost (1\le u\le U), the program keeps the child
(2^up-1) if it is prime.  It does **not** impose a finite jump cutoff.  All
costs (u>U), followed by every possible continuation, lie in the single
rigorous slab

\[
 \left[\frac p{2^S}-2^{-S-U},\frac p{2^S}\right].
\]

That slab is retained and tested against the target.  In the recorded run
(U=24), and every retained finite node was refined through depth 14.  No
large-jump slab and no depth-14 node survived.

For terminals (t_i=2^{\lambda_i}-1), the target hyperbola is

\[
 x_1x_2=\frac{2^{\lambda_1+\lambda_2}}B.
\]

All comparisons use Python `Fraction`; there is no floating-point pruning.
For a band (B\in[B_0,B_1]), a box survives only if its product interval
meets

\[
 \left[\frac{2^{\lambda_1+\lambda_2}}{B_1},
       \frac{2^{\lambda_1+\lambda_2}}{B_0}\right].
\]

## Coverage of every terminal

The program directly enumerates every Mersenne-prime terminal with exponent
at most 31:

\[
 7,31,127,8191,131071,524287,2147483647.
\]

The smaller-terminal bound (t\le1+8/(B-1)) leaves only (t=7) in the odd
band and (t=7,31) in the even band.  Every omitted terminal is at least

\[
 M=2^{32}-1=4294967295.
\]

For such a second terminal its arm abundance is contained in the deliberately
loose interval

\[
 1\le a_2\le1+\frac2{M-2}.
\]

The program therefore tests the first arm against the single interval

\[
 \frac{2^{\lambda_1}}{B_1}
 \le x_1\le
 \frac{2^{\lambda_1}}{B_0}\left(1+\frac2{M-2}\right).
\]

Those one-arm searches are empty as well.  Hence terminals beyond the finite
list are covered uniformly, rather than assumed away.

## Actual prime targets

As a pointwise cross-check, the same run used the three primes immediately
below each former upper edge at binary scale (2^{19}):

- odd: (924151,924139,924109);
- even: (1047391,1047379,1047373).

For every target, all six initially feasible enumerated terminal pairs and
the all-larger-terminal interval were empty.  These primes exceed the existing
exact-search range (q<524289), while lying just below, not above, the former
analytic upper edge.  A repository search found no prior exact exclusion of
these targets.  The point samples are weaker than the band result, but confirm
that it is testing previously open transfer values.

## Reproduction and proof boundary

Run:

```text
python3 ten/06_prime_chain_hyperbola.py \
  --jump-cap 24 --max-depth 14 --terminal-exponent 31 --targets 3 \
  --odd-band-denominator 75 --even-band-denominator 500 \
  --certificate ten/06_composite_witnesses.json

python3 ten/06_verify_composite_witnesses.py
```

The saved output is `ten/06_prime_chain_hyperbola.log`.

The interval arithmetic and the large-jump cover are exact.  `sympy.isprime`
is used only to decide which finite children can be discarded.  Every `False`
decision made in the recorded run is listed in
`ten/06_composite_witnesses.json` with a proper factor.  The standalone
verifier checks all 320 divisions without SymPy.  A false-positive prime
decision is harmless because it merely retains an extra branch.

The remaining proof boundary is the Python traversal and its correspondence
with the mathematical cover; it has not been formalised in Lean.  The improved
constants are therefore an independently checkable computational lemma, not
yet a formally accepted resolution of the global branch.
