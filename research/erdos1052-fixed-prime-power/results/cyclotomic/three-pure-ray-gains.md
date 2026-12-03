# Three leaf-rooted pure rays cannot have the bounded repeated-3 S-unit gain

Let three disjoint infinite ordinary prime rays have pure
upward recurrence \(p'=2^g p-1\). Suppose their starting
primes are ordinary leaves in the repeated-3 setting.
Equivalently, each starting prime has the form
\(2^k3^j-1\ge5\), with \(k\ge1\) and \(j\ge0\).
The three rays cannot have joint gain
\[
                     3^J/2^D\in(1,2),\qquad 1\le |J|\le19 .
\]
This theorem concerns the gain of the three rays themselves.
An external finite forest can change the ordinary factors of
the target. The test allows arbitrarily long gaps.
It does not assert the same full exclusion for arbitrary
prime starts that are not ordinary leaves.

The [exact replay](check_three_pure_ray_gains.py) uses
only integer trial division and exact rational arithmetic.
It certifies each third-start bound by an empty layer of a
two-ray prefix band. It then eliminates every triple by
a separate three-ray prefix sweep.

| Range | First two starts | Triples tested | Maximum depth | Maximum live width |
|---|---:|---:|---:|---:|
| \(1\le J\le19\) | 296 | 1,012 | 28 | 44 |
| \(-19\le J\le-1\) | 266 | 1,028 | 24 | 55 |

The largest third-start bound is \(786431\), and the
largest band depth needed to obtain a bound is 18.
[Positive exponents](three-pure-ray-leaf-gains.out)
[Negative exponents](three-pure-ray-leaf-negative-gains.out)

## Bounds for the first two starts

Let \(p<q<r\) be the starts and let \(R\) be the target.
For a pure ray from \(s\), its gain \(G_s\) and mantissa
\(\lambda_s\) satisfy
\[
           G_s=(s+1)/\lambda_s,\qquad
           \frac{s+1}{s}<G_s<\frac{s+1}{s-1}.
\]
Thus \(R<((p+1)/(p-1))^3\), giving a finite first-start
bound. Fix \(p\), set \(x=(p+1)/R\), and note
\(\lambda_p=xG_qG_r>x\). If \(x\ge p\) there is no
configuration with this first start.

Otherwise the true mantissa is strictly above
\(z=\max(x,p-1)\). Scan the right-roundings
\(u_t=1+\lfloor2^t z\rfloor\) until one is odd and is
either composite or not 1 modulo 3. If the true mantissa
were smaller than \(u_t2^{-t}\), it would have that
same inadmissible marked value at depth \(t\). Hence
\[
                       G_qG_r\ge u_t2^{-t}/x .
\]
This is a fixed number greater than one. Since
\(G_qG_r<((q+1)/(q-1))^2\), the second start is bounded
as well. The rewind to \(z\) uses only a rational
right-shadow; all scanned bad prefixes in the replay
are explicit. Every noninitial marked prime in a pure
ordinary ray is neutral, because its predecessor is an
ordinary prime different from 3.

## Bounding the third start by a coupled pair band

Fix the first two starts and put \(K=(p+1)(q+1)/R\).
The exact gain relation implies
\[
                            \lambda_p\lambda_q=K G_r .
\]
If \(r\ge m\), their product therefore lies in the open
band
\[
                     \left(K,\ K\bigl(1+2/(m-1)\bigr)\right).
 \tag{1}
\]
To rule this out, start the pair rectangle sweep in the
open mantissa windows \((p-1,p)\) and \((q-1,q)\).
At depth \(t\), a prefix \(a\) records the open interior
of a dyadic cell with endpoints \(a/2^t,(a+1)/2^t\).
The interior assumption loses no actual mantle because
each prime-ray mantissa is irrational.
At each step retain both children unless the new
prefix is even and its odd round-up is composite or
not 1 modulo 3. Retain the set of all actual marked
primes on both coordinates for that rectangle and
discard any repeated prime, even at different depths.
Discard a rectangle if its open product interval misses
(1). The latter condition is checked by multiplying its
integer endpoints and clearing denominators.

The replay starts at \(m=q+1\) and doubles \(m\)
until the band search certifies an empty layer.
This yields \(r<m\). A search stopped at a width or
depth limit does not give a bound; it only triggers the
next, narrower band. A final unresolved search would
make the replay fail, rather than count as an exclusion.
The observed band certificates avoid the much larger
general right-shadow bound at dyadic pair endpoints.
This is an effective one-sided pair separation, not an
assumption of a uniform gap from compactness.

## The triple sweep

Enumerate the ordinary leaf primes in \(q<r<m\)
by their explicit \(2^k3^j-1\) shape and trial division.
Do the same prefix sweep in three coordinates, now with
the exact product
\[
                   \lambda_p\lambda_q\lambda_r
                                 =(p+1)(q+1)(r+1)/R .
\]
For an open dyadic box the possible products form the
open interval whose endpoints are the products of its
corresponding lower and upper endpoints. All coordinates
are positive, so this interval rule is exact. The same
marked-prime and distinctness checks are necessary for
each ray pair and across all three rays. This retains
every possible triple. Its empty layers give the counts
in the replay.

The code's arbitrary-start mode uses all ordinary primes
rather than the leaf form. The band and triple tests are
the same, but the verified full range in this note is
the leaf-start range stated above.

## One-sided separation and a fourth-start bound

The exclusion persists to a uniform one-sided gap: for
each tested \(R\) there is an \(\epsilon_R>0\) such that
three disjoint leaf-rooted pure rays cannot have joint gain
in \((R-\epsilon_R,R]\), even with varying starts.

For fixed starts, an empty triple sweep at depth \(N\)
means no accepted open dyadic box has its product interval
containing the target mantissa product \(K\). An accepted box
that permits products above \(K\) must therefore have lower
product endpoint \(\ge K\). If its lower endpoint is strictly
larger, the finitely many dyadic endpoints give a positive
buffer. Equality can occur only at a dyadic boundary.
Every actual coordinate lies above its own lower dyadic
endpoint, and the [rational right-shadow test](two-pure-ray-gains.md)
gives a positive forbidden interval immediately above that
endpoint. Thus equality boxes also have a positive product
buffer. Taking the minimum proves the claimed finite-start
one-sided gap.

If a sequence of triple gains approached \(R\) from below
with varying starts, pass to a subsequence on which each
start is either fixed or escapes. If all three are fixed,
the previous argument applies. If some escape, their gains
tend to one. The remaining zero, one or two rays must carry
the limiting gain: zero is impossible because \(R>1\), and
one and two are excluded by their one-sided rational-shadow
and pair-separation results. Hence the gap is uniform.
The reasoning is effective: first restrict gains to a fixed
interval bounded away from one, bound the smallest start,
then use the one-ray right clearance to bound the second
start under a sufficiently close approach to \(R\). For the
now finitely many first pairs, their effective left gap from
\(R\) bounds the third start. Take a minimum of the fixed
triple buffers over the resulting finite list.

In particular any configuration of four disjoint leaf-rooted
pure rays with one of these joint gains has bounded starts.
If its largest start is \(r\), the other three jointly have
gain strictly below \(R\) and within \(2R/(r-1)\) of it.
Thus \(r\le1+2R/\epsilon_R\). This is a finite reduction for
four rays, separate from a four-ray exclusion certificate.

## Exact four-ray cases

The band construction also gives complete exclusions for
four disjoint leaf-rooted pure rays at **all** the same
\(1\le |J|\le19\) targets. The
[four-ray replay](check_four_pure_ray_gains.py) bounds the
first and second starts by the same individual-gain and
right-shadow arguments. For a known prefix of starting
primes \(p_1,\ldots,p_i\), set
\[
                        K_i=\frac{\prod_{j\le i}(p_j+1)}{R}.
\]
If the next start is at least \(m\), all the remaining
\(k=4-i\) ray gains have product less than
\(((m+1)/(m-1))^k\). Hence the prefix mantissa product
lies in the open band
\[
            \left(K_i,\ K_i\left(\frac{m+1}{m-1}\right)^k\right).
\]
The replay empties such a band for the known first two
starts to bound the third, and for the known first three
starts to bound the fourth. It then uses a four-coordinate
sweep for the exact target.

| Range | Quadruples tested | Maximum depth | Maximum live width |
|---|---:|---:|---:|
| \(1\le J\le19\) | 8,128 | 35 | 430 |
| \(-19\le J\le-1\) | 8,223 | 36 | 330 |

To accelerate the larger prefix checks, this replay discards
a marked value only upon a small divisor or a failed strong
Fermat test at a stated integer base. These are exact
compositeness witnesses: for a prime, Fermat's theorem and
the two roots of \(x^2=1\) guarantee the strong test.
Passing the tests is only permission to retain a candidate,
so an unrecognized composite cannot cause a false exclusion.
The starting leaf primes are still enumerated with exact
trial division.
[Positive four-ray counts](four-pure-ray-gains.out)
[Negative four-ray counts](four-pure-ray-negative-gains.out)


Because each tested four-ray target is now excluded by
a finite sweep, the identical one-sided separation argument
applies to four leaf-rooted rays. Any family of five such
rays with a tested exact gain must therefore have bounded
starts. The recursive band rule gives an explicit way to
compute bounds and test particular five-ray targets.

## All five-ray targets and the right frontier

The same exclusion holds for five disjoint leaf-rooted
pure rays at **all** the targets \(1\le |J|\le19\).
The [five-ray replay](check_five_pure_ray_gains.py)
bounds the first starts and sweeps the exact
five-coordinate product as above. It checks 250,081
quintuples in total, with maximum depth 45 and live
width 3,440. The largest enumerated start is
150,289,495,621,631. No empirical upper bound on the
size of a starting prime is used.

For some targets, the most efficient way to obtain an
upper bound on the next start is to compute a direct
one-sided gap for the already chosen prefix product
\(K_i\). Call a prime-compatible dyadic box active if
its lower endpoint product is at most \(K_i\) and its
upper endpoint product exceeds \(K_i\). Refine only
active boxes. A child whose upper endpoint is at most
\(K_i\) can be discarded. A child whose lower endpoint
exceeds \(K_i\) instead contributes that lower endpoint
to a running minimum \(L\), and need not be refined.
Every actual product strictly above \(K_i\) must
eventually leave the active layer one way or the other
if the layer empties. It cannot leave below or at the
target, or fail a necessary prime-prefix test. Thus it
is at least \(L>K_i\). If no right-departing child was
seen, there is no product above \(K_i\) at all.

Suppose \(r\) rays remain unchosen. The actual prefix
product equals \(K_i\) times their joint gain. The
calculated right-frontier bound therefore requires their
gain to be at least \(L/K_i\). Comparing with
\(((m+1)/(m-1))^r\) bounds the next start \(m\).

This frontier search follows only cylinders near the
exact target, so it avoids repeatedly sweeping a wide
nearby band when the next-start bound is very large.
The replay uses it for the exponents marked frontier.
In those rows the larger starting leaves are screened
with the same exact divisibility and strong Fermat
witnesses used for marked prefixes, retaining every
passing candidate. Neither these witness screens nor the
frontier search discard a prime or an admissible product.
The output shows which strategy to reproduce per exponent.
[Recorded five-ray counts](five-pure-ray-gains.out)
