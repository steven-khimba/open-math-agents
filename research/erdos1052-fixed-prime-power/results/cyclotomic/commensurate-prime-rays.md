# A finite alphabet obstruction for commensurate prime rays

Consider two disjoint pure prime rays in the repeated-3
setting. A ray is pure if each upward recurrence is
\(p_{i+1}=2^{g_{i+1}}p_i-1\).
Assume both rays are eventually neutral, as they must be
if the core charge is finite. Let their limiting normalized
mantissas be \(\lambda_1,\lambda_2\). Their gaps need not be
bounded, and their product need not be rational.

Divide a rational ratio \(\lambda_1/\lambda_2\) by its
power of two, and swap the rays if necessary. Rescaling
by a power of two only shifts the indices at which digits
and primes are read. Thus the normalized slope is \(a/b>1\), with \(a,b\) positive,
odd and coprime. The case \(a=b=1\) is already excluded
by disjointness: after aligning the binary positions,
the marks and their prime values would coincide.

With just the neutral mod-3 condition, the ratios
\(3,\ 5/3,\ 11\) are impossible. Using the additional
ordinary prime tests modulo \(5,7,11\) excludes 104 of
the 106 normalized slopes with \(a\le31\).
The last two slopes, \(31\) and \(31/15\), are excluded
by additionally testing modulo 31 and 13, respectively.
The tests concern exact rational ratios. They impose no
conclusion on irrational ratios.

## The exact carry graph

Let \(z=\lambda_1/a=\lambda_2/b\). At position \(t\)
write \(2^t z=n+y\), \(n\) integral and \(0\le y<1\).
Put \(m=ab\) and \(c=\lfloor my\rfloor\). For either
scale \(s=a,b\), the binary prefix integer on the
corresponding ray is
\[
             \lfloor2^t s z\rfloor=s n+\lfloor s c/m\rfloor .
 \tag{1}
\]
Indeed the breakpoints of both scalings are on this
common grid, because both \(a\) and \(b\) divide \(m\).

At positive binary positions an even prefix integer gives
an odd round-up, which is an actual marked prime of its
ray. This follows from the
[exact binary mark description](paired-ray-reciprocal-shadows.md).
For a late neutral prime in the repeated-3 setting the
prime is 1 modulo 3. Thus an even value in (1)
must be 0 modulo 3. It cannot be \(-1\) modulo any prime
in a fixed additional sieve once the prime labels exceed
that sieve. An odd prefix is at an unmarked position and
imposes no prime test.

For an additional sieve \(\mathcal S\), store the state
\[
        (n\bmod L,c),\qquad L=6\prod_{p\in\mathcal S}p.
\]
Retain only states satisfying those even-prefix tests for
both scales. The update rule for doubling \(2^t z\) is
\[
  2c+f=me+c',\qquad e\in\{0,1\},\quad
  0\le c'<m,\quad f\in\{0,1\},
  \qquad n'\equiv2n+e\pmod L.
\]
Here \(f=\lfloor2\{my\}\rfloor\) and
\(e=\lfloor2y\rfloor\). Each \(f\) determines the successor
and the actual binary digit \(e\).
This gives a finite exact graph containing every late
trajectory for that slope.

If every strongly connected component has at most one
internal outgoing edge per vertex, every infinite
trajectory is eventually periodic. To see this, one
eventually stays in a single component and its internal
walk is deterministic. The binary digits \(e\) of \(z\)
are then eventually periodic, so \(z\) and both
mantissas are rational. Each pure prime-ray mantissa is
irrational by the prime-return argument of
[reciprocal shadows](paired-ray-reciprocal-shadows.md).
This contradicts existence of the two rays.

As a small hand-check, for \(a/b=3/1\) and empty additional
sieve the only cyclic components are
\[
   \{(0,0)\},\qquad\{(5,2)\},\qquad\{(1,2),(3,2)\}.
\]
There is one internal successor per state. The first
component has only zero digits \(e\) and the other
two only one digits. Thus in this case the late
neutrality condition by itself forces a constant tail.

## Reproducible finite cases

The [exact replay](check_commensurate_prime_rays.py) builds
the carry graph, computes its strongly connected components
by two depth-first traversals, and checks whether any
component still branches. The 106 tested slopes are all
coprime odd pairs \(1\le b<a\le31\). The extra primes
\(5,7,11\) remove 94, 6, and 1 of the remaining slopes,
respectively, after the three mod-3-only exclusions.

Further sieve steps can be run by lifting the residue
\(n\bmod L\) only in the branching components. A path
whose projection eventually stays in a nonbranching component
already has periodic binary digits. It cannot become a
candidate for an irrational \(z\) by adding a sieve.
[Recorded output](commensurate-prime-rays.out)

## An analytic individual gap bound for integer slopes

Suppose the normalized slope is an odd integer \(a>1\).
Every sufficiently late gap on the ray of smaller mantissa
is at most \(\lceil\log_2 a\rceil\).
At one of its marks write \(2^t\lambda_2=n+y\) with \(n\)
even. If its next gap is \(g\), then
\[
                        1-y<2^{1-g}.
\]
The bound is strict because equality would require an
eventually unit ray. If \(g\ge1+\lceil\log_2 a\rceil\),
then \(y>1-1/a\) and the other ray has round-up
\[
                 1+\lfloor a(n+y)\rfloor=a(n+1).
\]
This is an odd integer larger than \(a\), so it would be
an actual composite marked prime.

For \(a=3\) this gives a second direct exclusion in the
repeated-3 setting: late gaps are odd, so they would all
be unit. More generally the same excludes every odd
integer \(3\le a\le15\) in the actual supplier forest.
The gap bound and neutrality leave only gaps 1 and 3;
the [local multiplier restriction](local-multiplier-terminal-geometry.md)
excludes an infinite path with these gaps once ordinary
5 has had its unique supplier, if any. This argument uses
the divisibility constraints of the actual rays beyond
the finite residue graph.
