# A coupled binary cylinder sweep for rational ray products

Let \(\lambda_1,\lambda_2>0\) be the mantissas of two
pure prime rays in the repeated-3 setting, and assume
their product \(R=A2^\kappa/B\) is rational, with positive
coprime odd \(A,B\). Both rays are eventually neutral.
There is no bound on their gaps, and they need not advance
synchronously. Put \(S=\lambda_1+\lambda_2\).

Let \(C=w/2^n\) be a dyadic approximation to \(S\) with
\[
                            |S-C|\le 2^{-T}.
\]
There are fixed constants \(K,t_0\) depending on the rays
and \(R\), but independent of the approximation, such that
at every integer depth
\[
                  \max(n+1,t_0)\le t\le T/2-K,
 \tag{1}
\]
exactly one ray has a mark. Furthermore:

- If \(3\mid w\), it is the same ray throughout (1).
- If \(5\mid w\), (1) consists of at most two consecutive
  intervals on each of which the marked ray is constant.
- If \(11\mid w\), all but at most 208 positions of (1)
  are in its first and last constant-mark intervals.

In particular, when \(3\mid w\), one ray lacks marks for
the entire interval (1). When \(5\mid w\) or \(11\mid w\),
one ray lacks marks for at least half that interval, up to
a fixed additive constant. The same statements apply to
dyadically rescaled mantissas, so the two positions read
in the underlying rays may have different offsets.

## Why rational product forces complementary marks

At a fixed \(t\), put \(X_i=2^t\lambda_i\) and
\(n_i=\lfloor X_i\rfloor\), and write
\(X_1+X_2=N+\delta\), where \(N=2^tC\) is an even integer
at \(t\ge n+1\) and \(|\delta|\le2^{t-T}\).
If \(n_1+n_2\ne N-1\), one of two cases occurs:

1. Both fractional parts sum to \(\delta>0\). Then
   \[
        0<X_1X_2-n_1n_2\le S\,2^{2t-T}.
   \]
2. Both distances upwards to the next integer sum to
   \(-\delta>0\). Then
   \[
        0<(n_1+1)(n_2+1)-X_1X_2
                               \le(S+1)2^{2t-T}.
   \]

The inequalities follow by expanding the products using the
fractional parts, respectively their complements. They are
strict because the actual mantissas are irrational. Yet
\(X_1X_2=2^{2t}R\) has reduced denominator \(B\) for
\(2t+\kappa\ge0\). Its nonzero distance from an integer
is therefore at least \(1/B\).
Choose \(K\) so \(B(S+1)2^{-2K}<1\), and choose \(t_0\)
to clear the fixed dyadic denominator and to exceed all
charged vertices on the rays. The two cases are impossible
through (1). Thus \(n_1+n_2=N-1\) is odd, and exactly
one prefix is even. By the
[prime-ray rounding identity](paired-ray-reciprocal-shadows.md),
the even prefix gives the marked ray.

This argument uses the exact rational product and both
same-direction roundings. It does not approximate the inverse
curve by its tangent or require either binary word to recur.

## No switch modulo 3

Suppose \(3\mid w\). At every position in (1), the marked
prefix is 0 modulo 3 by neutrality, and the other prefix
is \(-1\) modulo 3. If the other ray took over at the next
position, its new binary digit would be zero. Its new
prefix would consequently be twice the old prefix, hence
1 modulo 3. This is inconsistent with a neutral marked prime.
So no switch occurs.

## Runs modulo 5 and 11

Both rays have only odd late gaps, since they are neutral
and a pure step has multiplier \(2^g\). Hence every complete
interior run of one marked ray has even length: the other
ray has a gap one greater than this run's length.

Suppose \(\ell\in\{5,11\}\) divides \(w\). The sum of the
two prefixes is \(-1\) modulo \(\ell\) throughout (1).
In a run of even length \(h\) beginning with marked
prefix residue \(r\bmod\ell\), the successive marked
residues are \(2^j r\) for \(0\le j<h\). They must avoid
\(-1,-2\): the associated prime exceeds \(\ell\), and
its shift \(p+1\) cannot be divisible by the fixed \(\ell\)
after the preceding pure-ray prime also exceeds \(\ell\).
Increase \(t_0\) to reach this point.
At the switch the new marked residue is
\[
                           r'=-2-2^h r\bmod\ell .
 \tag{2}
\]
At \(\ell=5\), no even run has an admissible switch.
Indeed \(r\in\{0,1,2\}\). For \(r=0\) the switch goes
to \(-2\). For \(r=2\) the second marked residue is
\(-1\). For \(r=1\) the only possible even run length
is 2, whose switch is \(-1\). Thus (1) has no complete
interior run and at most two runs in all.

For \(\ell=11\), \(r=0\) cannot switch. At nonzero \(r\),
the order of 2 is 10, so a complete run has even length
at most 8. The whole switch table from (2) is below.
An entry \((r',h)\) includes its run length.
\[
\begin{array}{c|l}
r & (r',h)\\ \hline
0 & \varnothing\\
1 & (5,2),(4,4)\\
2 & (1,2)\\
3 & (8,2),(5,4),(4,6)\\
4 & (4,2)\\
5 & \varnothing\\
6 & (7,2),(1,4)\\
7 & (3,2),(7,4),(1,6)\\
8 & \varnothing
\end{array}
\]
The only directed cycles are the self-loops at 4 and 7.
At most eight nonloop transitions occur, for at most 64
positions in complete interior runs. In consecutive loops at
4, the marked runs alternate between rays with length 2.
On either ray the first primes of its runs follow the
affine map from gaps \(1,3\):
\[
                              p\mapsto16p-9.
\]
It is nonzero translation modulo 5. There are at most four
such consecutive starts per ray, hence at most eight
loop runs, for 16 positions. Similarly the length-four
runs at 7 use gaps \(1,1,1,5\), with affine map
\(p\mapsto256p-225\), a nonzero translation modulo 17.
There are at most 16 starts per ray, hence at most 32
loop runs, for 128 positions. The complete interior
runs account for at most \(64+16+128=208\) positions.
This proves the assertion.

## Consequences for trace approximations

The same run arguments apply to an exact dyadic trace
without assuming a rational product: the floor sum is then
\(N-1\) everywhere from the start. In particular, if a
dyadic trace of two repeated-3 prime rays exists, its odd
numerator is coprime to \(3\cdot5\cdot11\). This excludes,
for example, positive quadratic conjugate mantissas with a
dyadic trace divisible by one of those primes.

Under a rational product, suppose each ray has outgoing
gap \(o(s)\) at its late marks \(s\). Then along dyadic
approximations of depths \(n\to\infty\) whose numerators
are divisible by 3, 5 or 11,
\[
                 -\log_2|S-C|\le(2+o(1))n .
\]
Indeed a precision \((2+\eta)n\) would force a missing-mark
interval of length comparable to \(n\) beginning at depth
\(O_\eta(n)\), contradicting the sublinear gap hypothesis.

There is also a bound without a sublinear gap hypothesis
when \(3\mid w\). The ray absent throughout (1) has its last
mark \(s\) at or before the beginning of that interval.
By the [individual reciprocal shadow bound](paired-ray-reciprocal-shadows.md),
its outgoing gap is \(O(p)\) for its prime \(p\asymp2^s\).
Together with the interval length, this gives \(T=O(2^n)\).
Using the actual order \(\operatorname{ord}_{Bp q}(2)\)
in that bound improves the estimate whenever this last
prime has unusually small order.

The [exact replay](check_paired_trace_cylinder_sweep.py)
checks 8,486 complementary prefix positions and both finite
switch tables. [Recorded output](paired-trace-cylinder-sweep.out)

## Exact rounding under general negative rational affine shadows

The same argument transfers binary prefixes to an arbitrary
negative rational affine approximation, not just a dyadic trace.
Let \(C,m\) be rational with \(m>0\), and assume
\[
             \bigl|\lambda_2-(C-m\lambda_1)\bigr|\le2^{-T}.
\]
Define
\[
  D=\operatorname{lcm}\bigl(
       \operatorname{oddpart}(\operatorname{den}(C/m)),
       \operatorname{den}(1/m)\bigr),
\]
where \(\operatorname{den}\) means reduced positive denominator.
At every depth \(t\) that clears the dyadic denominator of
\(C/m\), and clears the fixed dyadic denominator of \(R\)
after doubling \(t\), one has
\[
 \left\lfloor2^t\lambda_2\right\rfloor
     =\left\lfloor2^t(C-m\lambda_1)\right\rfloor
 \quad\text{if}\quad 2t+\log_2D<T-O(1).
 \tag{3}
\]
The constant may depend on the mantissas, \(B\) and \(m\),
with \(C\) in a bounded interval. A symmetric statement
follows by exchanging the two mantissas.

Indeed, a discrepancy crosses a dyadic grid point
\(r_2=j/2^t\) between the two quantities. Put
\(r_1=(C-r_2)/m\). If the actual second mantissa is above
that grid point, both \(r_i\) are below the corresponding
actual mantissas. If it is below the grid point, both
\(r_i\) are above. The inequalities are strict, since the
actual mantissas and their nonconstant rational affine
images are irrational. Also
\[
   |\lambda_2-r_2|\le2^{-T},\qquad
   |\lambda_1-r_1|\le2^{-T}/m .
\]
Thus the products differ strictly, by at most
\(O(2^{-T})\), once \(T\) is large enough that \(r_1,r_2>0\).
But \(2^t r_2=j\) is integral and
\(2^t r_1=2^t C/m-j/m\) has denominator dividing \(D\).
The difference \(2^{2t}(R-r_1r_2)\) is a nonzero rational
with denominator dividing \(BD\); it cannot have magnitude
less than \(1/(BD)\). This proves (3).

For a fixed rational line this gives an exact finite
state description up to an explicit depth even in a nearby
actual pair. For example, write \(m=a/b\) with positive
coprime integers \(a,b\), let \(z=\lambda_1/b\), and
at depth \(t\) write \(2^t z=n+y\) and
\(2^t C=u_t+\rho_t\) with integral parts separated.
The two rounding formulas in (3) have prefixes
\[
          bn+\lfloor by\rfloor,\qquad
          u_t-an+\lfloor\rho_t-ay\rfloor .
\]
If \(V\) is the odd denominator of \(C\), all the
breakpoints for the two fractional expressions lie on
the \(1/(abV)\) grid after clearing the dyadic part
of \(C\). Record the grid cell of \(y\), \(n\) modulo
the desired prime sieve modulus, and the periodic rational
phase \(2^t C\) modulo that sieve modulus. Doubling these
states yields an exact carry graph. Irrationality of \(z\)
ensures no grid endpoint is reached. The finite-width
argument above describes part of that graph for the special
line of slope \(-1\) and dyadic intercept.

## Exact rational traces with small odd denominators

The carry graph of slope \(-1\) also excludes an exact
rational trace, independently of whether the product is
rational, for any reduced odd denominator in the set
\[
             \{3,5,9,11,15,19,23,25,27,33,35,45,49,75,81\}.
\]
The assertion is for every numerator and every dyadic
factor in the denominator, after reduction.

Here is the finite test. Let \(V\) be the odd denominator
of a putative trace, use the signed prime sieve modulo 5
and the neutral condition modulo 3, and take \(L=30\).
Record the floor \(n\) of \(2^t\lambda_1\) modulo \(L\),
the carry \(c=\lfloor V\{2^t\lambda_1\}\rfloor\), and the
phase \(d\) such that \(2^tS\equiv d/V\pmod L\).
For sufficiently large \(t\), \(d\) ranges over an orbit
of even residues modulo \(LV\) under multiplication by
2, with \(\gcd(d,V)=1\). The other prefix modulo \(L\) is
\[
                 \left\lfloor d/V\right\rfloor
                         -n-\mathbf 1_{\,c\ge d\bmod V}.
\]
The indicator is exact because an irrational mantissa
never hits a grid boundary. An even prefix \(u\) on
either ray is permitted only if \(u=0\pmod3\) and
\(u\ne-1,-2\pmod5\), by the same late prime and pure-shift
conditions used above. An odd prefix is unmarked.

Double the state by trying both possible fractional bits
\(f\in\{0,1\}\): write \(2c+f=Ve+c'\), and set
\(n'=2n+e\bmod L\), \(d'=2d\bmod LV\). Retain edges
whose endpoint satisfies both sieve tests.
The [exact replay](check_rational_ray_trace.py)
enumerates all phase orbits for the listed denominators.
There is no strongly connected component with more than
one internal successor at a vertex. Thus every infinite
path is eventually periodic, including the actual binary
digits \(e\) of the first mantissa. This would give a
rational mantissa, excluded by the prime-ray return
argument. [Recorded output](rational-ray-trace.out)
