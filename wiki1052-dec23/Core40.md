# A uniform gap with one active path retained

In any unitary perfect number, retain the inactive odd paths and
cycles and **at most one arbitrary active path**. The product P
of the abundance ratios of all retained blocks satisfies

    P < 1.99999984.

This is an unconditional computer-assisted bound. The retained
active path has no assumed bound on length, head size or number
of recipients. Under the additional inputs of [Scales39](Scales39.md),
it follows that all sufficiently large solutions have **at least
three active paths**.

Use the [chain decomposition of lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md)
and the definitions of [Core39](Core39.md). An odd chain starts
at x and follows X ↦ 2X−1 to its last block y=p^e. It points to
the chain headed by 2p−1 if present, which requires e≥2 by
maximality. Each chain has at most one neighbour in either
direction. A path is active if its initial head x has (x+1)/2
composite with an odd factor. All other path starts are Mersenne
heads, including 3. Logs below are natural.

## Finite inactive part

Use the classification and cycle analysis of [Core39](Core39.md),
including [Szalay's Theorem 2](https://real-d.mtak.hu/729/7/SzalayLaszlo_doktori_mu.pdf#page=45).
The only possible cycles are the two loops with blocks (5,9)
and (13,25,49). A Mersenne head 2^t−1 has t prime, and for
t≥17 its chain cannot have a repeated end. Enumerate both loops
as optional, together with all choices of paths starting at
Mersenne heads with t<31. From each start allow each legal chain
prefix, stopping or following the companion when available.
Require distinct prime bases and product less than two. The even
block is always omitted, so every retained subproduct must be
strictly below two.

All Mersenne heads with t≥31 give isolated chains. A chain headed
by x has ratio below (x+1)/(x−1), hence log ratio below 2/(x−1).
Thus the omitted Mersenne log contribution is bounded by

    Σ_{t≥31} 2/(2^t−2) < 8/2^31.

We use the multiplier 1/(1−8/2^31) at the end, by exp(u)≤1/(1−u)
for 0≤u<1.

## Enumerating the additional path backwards

Start at the terminal chain of the additional path. Its head
can be any odd x≥5 other than a Mersenne head. Such a head is
either active, ending the backwards search, or free of the form
x=2q−1 for an odd prime q. In the latter case the next chain
backwards must end at q^e with e≥2. Write z for its head. Then

    z−1 ≥ (3/2)(x−1).                                            (1)

For q≥11 this is the [path growth estimate in Small33](Small33.md#a-bounded-number-of-paths),
using the [Mersenne exclusion](LowPowerReturns.md#why-the-mersenne-list-stops).
For q=3,5,7 the routine check_small_growth tests every eligible
odd z<3q−2. No chain from such a z reaches a repeated end of
base q without repeating the base of x. The Mersenne heads are
excluded here because the path must start at an active head.

Let v be the product already selected, including the finite
inactive part. Only search next heads up to

    H(v) = 1 + floor(24/(2−v)).

This rule also applies before choosing the terminal chain. If
the next head z exceeds H(v), (1) bounds the entire remaining
log contribution u on that path by

    u < 2/(z−1) Σ_{j≥0} (2/3)^j = 6/(z−1) < (2−v)/4.

The completed product w=v exp(u) is still less than two. Hence
w−v=w(1−exp(−u))≤2u and w<1+v/2. This gives a numerical upper
bound even for the branches omitted at the cutoff.

For a prescribed q, enumerate e from two upwards while

    q^e ≤ 1+e(q+1)H(v).

Indeed q^e−1=2^h(z−1) and lifting gives 2^h≤e(q+1). Once the
test fails it stays false by multiplication by q. Starting at
q^e, iterate y ↦ (y+1)/2 as long as y is odd. This lists all
possible odd predecessor heads. Check every allowed z by
generating its chain forwards to q^e and testing distinct bases
within and across all selected chains. This enumeration may
admit extra configurations since global payment compatibility
is not required. Extra configurations can only enlarge the bound.

## Result and replay

The [replay](core40.py) gives [these counts](core40.log).

* 9,210 choices of the finite inactive part.
* 201,117 terminal chains added with product below two.
* 13,554 reverse extensions tested, of which 174 reach or exceed
  two and 13,380 are retained. No further extension is retained.

The largest head cutoff is 205,345. The largest retained prefix
has inactive blocks 3, 5, 7, 13, 127, 8191, 131071, 524287,
1048573 and extra chain (199,397). Its ratio is

    v* = 1475739525896764129280 / 737869891662235082491.

Since v≤1+v/2 for every retained prefix, both the completed
branches and the omitted branches satisfy

    P ≤ (1+v*/2)/(1−8/2^31)
      = 396140847122683516331529076736 / 198070440099152780685434118405
      < 1.99999984.

All product comparisons and the final bound use rational arithmetic.
The code checks the witness by direct multiplication and aborts
before factoring a block outside the range below 2^64. To replay
from this directory with Python and SymPy installed, run

    python3 -B core40.py | diff -u core40.log -

This checks the enumeration, not the external classification or
the geometric inputs to the following consequence.

## Consequence for two active paths

Suppose an unbounded family has at most two active paths.
Under the conditional inputs of [Scales39](Scales39.md), along a
subsequence at least one active path has initial log head
comparable to a=ν₂(n) and contributes o(1) in log abundance by
the large-position argument there. The even singleton contributes
o(1) as well. Removing these leaves at most one active path
together with the inactive part, whose ratio would have to tend
to two. This contradicts the uniform gap above. This conclusion
counts active paths, not distinct prime recipients.
