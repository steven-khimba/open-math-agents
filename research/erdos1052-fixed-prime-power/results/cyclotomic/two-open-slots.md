# Two large open primes and a switching bound for two-leaf packets

Use the ordinary supplier forest and notation of ONE-FRONTIER.md.
The total charge is at most E, the full gain is G≤2, and the
fixed positive gain lane is the dyadic rational R=U/d>1 in
lowest terms. Put δ=|G−R|. The open primes of a prefix are
its primes whose supplier has not yet been processed. Distinct
ordinary primes exclude q.

For each fixed integer X≥3 there is a uniform finite B such that
if δ is sufficiently small, some prefix through primes ≤B has
at least two open primes greater than X. This holds irrespective
of the number of leaves or seed roots.

A packet with exactly two ordinary leaves also needs many
switches between its two open chains before the gain-accuracy
cutoff. Here a switch is a unary insertion that consumes the
smaller of two open primes, making the new largest prime.

## The uniform two-open-prime bound

For a prefix let D be the product of its open primes, N its
dyadic and q-power numerator, and A=N/D its gain. Even for
the empty prefix, whose gain is 1, |R−A|≥1/(dD). For nonempty
prefixes this follows since D is odd, nontrivial, and coprime to
N, whereas R is dyadic. In particular δ>0.

Set H=1/(2dδ). While D≤H, the prefix has A<R and the state

    W=UD−dN

is a positive odd integer at every nonempty prefix.
If k leaves have been processed and x is the next prime, the
tail bound of ONE-FRONTIER.md gives

    G−A ≤ T_k/(x−1),   T_k=4(k+E+3).

Rational separation implies x≤1+2dT_kD, including at the
step that crosses H. If p is the largest processed prime,
then x−1≥p and

    W=dD(R−A)≤1/2+dT_k D/p.

Stop at the first prime that creates two open primes above
X, or the first gain-accuracy crossing D>H.

Before either endpoint, once a prime exceeds X there is
exactly one open prime above X. Every subsequent vertex must
consume that prime, since the newly inserted vertex exceeds
X and stays open. Thus no new ordinary leaf is processed
after the first high prime and before the endpoint. Put

    k_X=E+π(floor(log₂(X+1))),   L=k_X+1.

There are at most k_X ordinary leaves ≤X, since at most E
are charged and every other leaf is a Mersenne prime with
prime exponent ≤log₂(X+1). The actual Mersenne count may
replace the prime count in this definition. Distinct small
open primes have disjoint descendant trees, so at most k_X
small slots can be open at once. The total leaves processed
before the endpoint are at most L. Any later step which
consumes a small open prime also consumes the high open
prime, so each such step uses up one of the at most k_X
original small slots.
A unary update of a small slot alone would leave the
previous high slot open and immediately be the desired
endpoint, regardless of whether the update is charged.
A charged update of the high slot is one of at most E
charged transitions. A charged fork also consuming small
slots can be counted in both bounds.

Let Q=X^{k_X}. Prior to the endpoints the open product is
at most Qp, including before the first high prime.
Use the constants

    T=T_L,    K=1+dTQ,    C=1+2dTQ.

The state satisfies W≤K, and the next prime satisfies x≤Cp.
For the empty prefix use p=1 for the latter bound, following
from D=1. The first prime above X, if it occurs, is therefore
at most CX. If the packet ends before any high prime, its
full gain separation gives δ≥1/(dQ).

Between the charged transitions and the transitions that
consume small slots, every insertion uses a neutral unary
shift of the high slot. The product V of the held small
open primes is fixed along such a run. Replacing p by
2^b p−1 replaces N by 2^b N and gives

    W_new + UV = 2^b W_old.

Thus the odd predecessor W_old and the shift b are uniquely
determined by W_new. With at most K states, a run is an
initial periodic block followed by at most K distinct
states, or consists entirely of distinct states. A period of
the predecessor cycle determines a fixed word of at most K
shifts. For entering prime P, the affine period map is a
permutation modulo P and within at most P applications
returns the entering prime to residue zero. Valid primes
therefore allow at most K(P+1) steps in a stationary run.

Set P_0=X and

    P_{j+1}=P_j C^{K(P_j+1)+1}.

Take B=P_{E+k_X+2}. The first iterate covers arrival at
the first high prime. The next E+k_X iterates cover neutral
runs and their charged or small-consuming endpoints.
The last iterate covers the run up to an event or crossing.
If the packet ends with neither event nor crossing, exact
rational separation applies to its full denominator.
At a cutoff crossing without event, the open product is
still ≤QB. If δ<1/(2dQB), both possibilities contradict the
definition of H or exact separation. Thus the two-high-slot
event occurs and its prime is ≤B.

For a single-prime seed, the two open primes must eventually
merge, and their least common supplier has two children
greater than X. The prefix is downward closed, so its
distinct open primes are incomparable. This gives an
effective high-fork bound with no bound on total leaves.

The same constants allow X to grow slowly with 1/δ. Enlarge
P_0 to max(X,64dTQ). The recurrence has P_{j+1}≤2^{2^{P_j}},
by the same elementary estimates used below for the switch
count. Since k_X≤E+log₂(X+1) and Q=X^{k_X}, for large X
we have P_0≤2^{2^X}. Also Q≤B. It follows that

    log₂*(QB) ≤ 3+log₂*X+2(E+k_X+2).

Thus any X for which the right side is below log₂*H is
admissible. Taking X exponential in a small constant times
log₂*H works by the elementary bound k_X≤E+log₂(X+1).
The prime-counting bound π(u)=O(u/log u) also allows
log X of order log₂*H times log(log₂*H).

## A switch count for the two-leaf branch

Assume a sequence has exactly two ordinary leaves, and stop
at its first prefix with D>H. The same argument applies before
a third leaf in a general packet, stopping at that leaf if it
comes first. While at most two leaves have been processed,
there are at most two open primes. The largest is the most
recently processed prime. A stable run extends this largest
prime by neutral unary shifts, holding either no other slot
or a single smaller prime y fixed.

If the starting largest prime is at most P, set

    K(P)=1+dT_2 P,   C(P)=1+2dT_2 P,
    F(P)=P C(P)^{K(P)(P+1)+1}.

In a run with held y (or y=1 for one slot), D≤Pp because
y≤P. The previous recurrence and bounds apply with Q=P.
Thus F(P) bounds the maximum prime through the neutral run
and its first interruption or cutoff endpoint. A switch,
a charged transition, the second leaf, or the unique two-way
fork can interrupt a stable run. The latter three occur
at most E+2 times in total.

For δ<(R−1)/2 the first leaf is no larger than
ceil(1+2T_0/(R−1)). Choose

    P_0=max(ceil(1+2T_0/(R−1)), 64dT_2).

If S switches occur before crossing or a third leaf, the
endpoint lies at most F iterated S+E+3 times on P_0.
For exactly two leaves there is always a crossing, since the
full denominator is ≥1/(dδ). Its open product is bounded by
the square of the maximum prime bound. An endpoint that is
a third leaf gives the alternative of three bounded leaves.

To get an explicit growth rate write A_0=dT_2. For P≥64A_0,
we have K(P)≤2A_0P, C(P)≤3A_0P≤P², and
K(P)(P+1)+1≤5A_0P². Therefore

    log₂ F(P) ≤ 11 A_0 P² log₂P ≤ 2^P.

The final inequality uses log₂P≤P/8 and P⁴≤2^P for P≥64.
Also P²≤2^P. Write log₂* for iteration of base-2 logarithm
until the value is at most 1. In the two-leaf branch the
number of switches obeys

    2S ≥ log₂* H − log₂* P_0 − 2E − 7.

In particular, arbitrarily accurate two-leaf witnesses
require unboundedly many alternating changes of the active
slot. The argument does not eliminate those alternations.

## The modulus of a stationary two-slot cycle

For an actually held ordinary prime y, the state is
W=Uyp−dN, so gcd(W,y)=1. Put M=Uy. On a stationary cycle
of neutral steps, summing the binary shifts gives a span
τ with (2^τ−1)W≡0 mod M. In particular ord_y(2) divides τ.
If y is itself a primitive seed root whose order exceeds
the total binary budget, no complete stationary cycle can
occur while it stays held.

More precisely the positive cycle states lie below M,
since the predecessor oddpart(W+M) is strictly smaller
for W>M, and the fixed state M is incompatible with
gcd(W,y)=1. Divide the states and modulus by gcd(W,M),
which stays constant along the cycle. The odd-part map
then traverses the inverse-doubling orbit of the reduced
residue, visiting precisely its odd representatives. The
total span of the cycle is exactly

    τ = ord_{M/gcd(W,M)}(2).

For y coprime to U and y>ord_U(2), this span is prime to y.
If y is non-Wieferich for 2, the valuation of 2^τ−1 at y is
exactly one. Hence one full cycle, with state W returned,
changes the active prime by (2^τ−1)dN/(Uy). This increment
is constant and nonzero modulo y under repetition, since
2^τ≡1 mod y. Within at most y full repetitions an active
prime is a larger multiple of y. This can replace the
entering-prime cap in a checked non-Wieferich stationary
run, but gives no bound on the number of switches.

## Exact deficit intervals for a two-ray local limit

Suppose a local limit consists, above its last fork and charge,
of two disjoint infinite unary rays, with current open primes
x,y and prefix numerator N. A ray with future neutral gaps
b_1,b_2,... has a current deficit

    α = Σ_{i≥1} 2^(-(b_1+...+b_i)),

from the formula for repeated x↦2^b x−1. It is positive and
less than 1. Equality to 1 could occur only if every future
shift were b_i=1, which cannot remain prime under return
modulo the starting prime. Its future gain equals x/(x−α)
after canceling the intermediate ordinary factors. Write β
for the held ray's deficit. If the limiting gain is R=U/d,
then exactly

    W/U = xβ+yα−αβ,    W=Uxy−dN.

A proposed update of x with first gap b requires
2^(-b)<α<2^(1−b), and transforms α to 2^bα−1. Intersect
the image of that interval under

    β = (W/U−yα)/(x−α)

with the admissible held-ray interval. The image is
monotone because its derivative has constant sign.
If the new x is x', the first held gap c must obey
2^c y−1>x', so a lower bound c_min for that gap gives
β<2^(1−c_min). These tests use rational interval endpoints
and can be applied across any number of switches.

In a q=3 neutral ray after the last charge, every ordinary
vertex is 1 modulo 3, forcing odd gaps. If a ray is 3
modulo 5 and ordinary 5 is already supplied elsewhere, it
must stay 3 modulo 5 and every gap must be 3 modulo 4.
Consequently its deficit is at most 1/7, or at most
(8/7)2^(-c_min) once its first legal gap is at least c_min.
This tightens the interval test when that residue is locked.
The test gives necessary conditions and does not settle
whether two such infinite rays can have rational product gain.
