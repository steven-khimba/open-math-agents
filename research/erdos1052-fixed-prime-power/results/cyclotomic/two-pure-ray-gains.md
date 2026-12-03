# Two pure prime rays cannot have the bounded repeated-3 S-unit gain

Let two disjoint infinite ordinary prime rays have arbitrary
starting primes \(p,q\ge5\) and pure upward recurrence
\(r'=2^g r-1\). There is no assumption on their gaps or their
mantissa ratio. There is also no requirement that the selected
starts be leaves of the larger supplier forest.

The combined gain of the two selected rays cannot be
\[
                        3^J/2^D\in(1,2),\qquad 1\le J\le19 .
\]
This is a statement about the gain of the two rays themselves.
An arbitrary extra finite gain changes the target for the two
rays and does not automatically preserve its S-unit form.

The [exact replay](check_two_pure_ray_gains.py) reduces the
problem to 18,745 pairs of distinct starting primes. It
closes every pair by depth at most 22, with at most 12 live
intervals at any level. It uses exact rational arithmetic
and trial division only.
[Recorded counts](two-pure-ray-gains.out)

## Bounding the two starting primes

Write the ray mantissa starting at \(p\) as \(\lambda\).
Its gain, including the starting prime, telescopes to
\[
    G_p=\frac{p+1}{\lambda},\qquad p-1<\lambda<p .
\]
The strict lower bound follows because an infinite prime
ray cannot have an eventually unit gap word. Thus
\((p+1)/p<G_p<(p+1)/(p-1)\).
If \(p<q\) and the target joint gain is \(R>1\), then
\[
                     R<\left(\frac{p+1}{p-1}\right)^2 .
\]
This bounds the smaller prime. For \(R=3^J/2^D\in(1,2)\),
the choice \(D=\lfloor\log_2(3^J)\rfloor\) is unique.

Fix the smaller prime \(p\) and put \(x=(p+1)/R\).
The exact gain relation gives \(\lambda=xG_q>x\).
If \(x\ge p\), this start is impossible. If \(x<p-1\),
then \(\lambda-x>p-1-x\). Otherwise consider the right
roundings of the rational \(x\) at binary positions
\(t=1,2,\ldots\):
\[
                              u_t=1+\lfloor2^t x\rfloor .
\]
At every odd rounded prefix of the actual mantissa there
is a prime of the ray. In particular every marked prime
at \(t>0\) is 1 modulo 3: its preceding pure-ray prime
is ordinary and \(p_{\rm next}+1=2^g p_{\rm preceding}\).
Find a position \(t>0\) where \(u_t\) is odd and is
either composite or not 1 modulo 3. If
\[
                           \lambda-x<u_t2^{-t}-x,
\]
the true rounded prefix would agree with that inadmissible
value. Thus \(\lambda-x\) is at least the positive
clearance \(u_t2^{-t}-x\).

A finite bad prefix exists for every positive rational
right-shadow target once the ray's possible start window
has been respected. At and after clearance of the dyadic
denominator, some rounded reference state is odd.
For a rational with an odd denominator greater than one,
this follows because a tail of only even rounded states
would have all-one binary digits and hence be dyadic.
For a dyadic reference the right-rounded states are
eventually always odd. If the chosen odd state is prime
rather than already invalid, the
[prime-shadow return](paired-ray-reciprocal-shadows.md)
then yields a larger composite with the same parity.
For the targets used in the replay the direct bad-prefix
test is much shorter than this general guarantee.

With \(\varepsilon>0\) equal to either lower clearance
above, the larger prime satisfies
\[
        \frac{\varepsilon}{x}\le G_q-1<\frac{2}{q-1}.
\]
This makes the starting-pair enumeration finite. Its
product-gain bounds further discard any pair whose two
open individual gain intervals cannot contain \(R\).

## Exact coupled prefixes

For a fixed starting pair put
\(K=(p+1)(q+1)/R\). The partner mantissa is \(K/\lambda\).
Begin with the open interval
\[
             \lambda\in(p-1,p)\cap(K/q,K/(q-1)).
\]
At depth \(t\), split every surviving interval at any
point at which \(2^t\lambda\) or \(2^tK/\lambda\) is an
integer. There is at most one split point of each kind
inside a single interval from the preceding depth:
each floor was fixed there at depth \(t-1\).
Endpoints can be discarded because a pure prime-ray
mantissa is irrational, as is \(K/\lambda\).

On each resulting open interval, evaluate the rounded
prefixes at its rational midpoint. For either ray an odd
rounding gives a marked prime, which must be prime and
1 modulo 3. The starting primes and all subsequent
marked primes on both rays are also required to be
different, including at unequal depths. These are necessary
conditions for the two disjoint rays. The interval sweep
retains every possible pair, so an empty layer certifies
that none exists.

The same bounding and sweep routines accept any prescribed
rational target in \((1,2)\). The finite bad-prefix criterion
continues to bound both starts, but emptiness of the
coupled sweep is a separate check for each chosen target.

## Negative powers and known finite terminal factors

The [extended exact replay](check_two_pure_ray_external_gains.py)
also excludes the S-unit targets with \(-19\le J\le-1\).
There are 11,009 additional starting pairs, all eliminated
by depth 25 with at most 15 live intervals.

More generally, let a **disjoint** finite spectator forest
have gain \(2^u3^v/P\), where \(P\) is its ordinary
terminal product. If the combined gain of spectator forest
and the two rays is \(2^w3^J\), the ray pair alone has
gain \(2^{w-u}3^{J-v}P\). The replay tests the case
\(P\in\{7,11,13,17\}\) and \(|J-v|\le19\), normalizing the
power of two to put the target in \((1,2)\). It excludes
all these targets, with the following counts.

| \(P\) | Starting pairs | Maximum depth |
|---:|---:|---:|
| 7 | 25,309 | 23 |
| 11 | 16,613 | 26 |
| 13 | 34,825 | 24 |
| 17 | 35,448 | 22 |

This is a calculation for those known terminal factors.
For a different prescribed factor one can use the same
exact bounds and interval sweep. The calculation does
not treat an unbounded or unspecified terminal product.
[Recorded extended counts](two-pure-ray-external-gains.out)

## One-sided separation under marked closure

Fix a starting prime \(p\). If a sequence of mantissas for
pure prime rays from \(p\) converges to an irrational
number, the limit still describes a pure prime ray from
\(p\). Indeed, at every fixed position the floor prefix
of the irrational limit is locally constant, so every
odd rounded value is a prime as before. There are infinitely
many marks, and their successive values have the usual
pure recurrence. For a sequence of two disjoint rays with
both limits irrational, their limit rays are still disjoint,
by the same finite-prefix argument at any two specified
marked positions.

A rational limit of such mantissas must be dyadic, and
must be approached from below. For a nondyadic rational,
the two-sided shadow contradiction applies after clearing
the dyadic denominator. For a dyadic boundary approached
from above, its right-rounded shadow applies. In each case
choose any odd rounded shadow position after clearance.
A composite there immediately contradicts the shadow.
For a prime there the exact modular return gives a later
composite. The fixed finite set of tested positions also
gives a positive rational lower bound on the forbidden
accuracy.

Consequently, suppose disjoint rays from fixed starts
\(p,q\) cannot have a specified rational mantissa product
\(K\). Their attainable products cannot approach \(K\)
strictly from above. Otherwise choose a convergent
subsequence of their mantissas. If both limits are
irrational, the limit gives the excluded disjoint exact
pair. If one is rational, then both are rational because
the product is \(K>0\). They are dyadic and both approached
from below, so their products are eventually below \(K\),
again a contradiction. Equivalently, if their fixed
rational joint gain \(R\) is excluded, attainable joint
gains are separated from \(R\) on the lower side.

This separation can be made effective from a finite sweep.
Suppose the exact product \(K\) is excluded by depth \(N\).
At that depth the possible open pairs of dyadic cells each
have a product range \((a_1a_2,b_1b_2)\). All prefixes and
the pair's disjointness up to that depth are constant on
the cell pair. A cell pair admitting values above \(K\)
cannot have \(a_1a_2<K\), since then \(K\) would lie in its
open product range. If \(a_1a_2>K\), integer separation with
denominators \(\operatorname{den}(K)\) and \(2^{2N}\)
gives an explicit positive buffer. If \(a_1a_2=K\), each
actual mantissa in these cells lies above the dyadic lower
boundary \(a_i\). Apply the uniform right-shadow test
at depth \(N+1\) to \(a_i\), and then at its prime return
if needed, to get a positive explicit buffer for that
boundary. There are only finitely many cells. This gives
a finite procedure for an actual one-sided interval of
excluded gains, not only exclusion of exact equality.

For example, any family of **three** disjoint pure rays
with a joint S-unit gain tested above has uniformly
bounded starting primes. Order them by size. If the
largest escaped to infinity, pass to a subsequence
fixing whichever of the other starts remain bounded.
At least one must remain bounded since otherwise every
gain tends to one. If exactly one remains bounded, its
gain approaches the prescribed rational gain from below,
giving a forbidden right-shadow approach of its mantissa.
If two remain bounded, their paired gain approaches the
excluded rational pair gain from below, which the
one-sided separation rules out. This proves finiteness
of the possible start triples, and does not claim that
the triples themselves are excluded. The same argument
applies if the escaping parts are an arbitrary collection
whose combined gain tends to one, and at most two
disjoint pure rays have fixed starts.

The one-sided separation is in fact uniform over the starting
primes for each excluded rational gain \(R>1\). If a sequence
of disjoint pair gains approached \(R\) from below, both starts
could not escape, since the gain would tend to one. With one
start fixed and one escaping, the fixed ray gain approaches
\(R\) from below, contrary to its rational right-shadow bound.
With both starts fixed, the preceding pair separation applies.

An effective version first restricts the pair gains to
\(((R+1)/2,R)\), to bound the smaller start \(p\). For each
such \(p\), put \(x=(p+1)/R\) and take a rational right-shadow
clearance \(c_p>0\). For a pair of gain \(G<R\) with other
ray gain \(G_q\),
\[
                  \lambda_p=xG_qR/G>x .
\]
This forces \(G_q\ge(1+c_p/x)G/R\).
If \(R-G\le Rc_p/[2(x+c_p)]\), then
\(G_q\ge1+c_p/(2x)\), bounding \(q\) as well.
There are now only finitely many starting pairs, to which
the effective fixed-start buffers apply. Thus arbitrary
spectators whose gain tends to one cannot fill in the
forbidden gain from below by varying the two pure rays.
