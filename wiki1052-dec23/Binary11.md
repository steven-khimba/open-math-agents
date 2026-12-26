# Many half splits force a path to a high payment, unless branching intervenes

Keep the notation and gap hypothesis (1) of [Binary10](Binary10.md).
Assume K=2. Thus each odd target is either paid in full by one
supplier or paid in equal halves by two. A branching row pays at
least two distinct odd targets. A closed vertex is low and has no
path to a high vertex. All logs are binary.

**Result.** If the closed graph has no branching rows, its full
powers are bounded by an absolute constant. Neither split counts
nor component sizes are restricted. More generally the same bound,
depending on B and F, holds if

* every strongly connected component of closed rows containing
  a branching row has size at most B, and
* each simple path of closed rows contains at most F branching rows.

Under either hypothesis, if T grows then some **bounded** low full
power has a simple path to a high row through at least log T−O(1)
low splits. The conclusion even counts only those split targets
where the incoming packet is larger than the square root of the
preceding full power. No constraints are imposed on branches or
cycles outside the closed graph.

## A bounded endpoint bounds all preceding unary splits

Consider a directed path through low rows with exactly one odd
target per row before the endpoint. At successive split vertices
write the full powers as x_i². The arc from one split to the next
satisfies

    x_i² = 2^h_i x_(i+1) − B_i,      1 ≤ B_i < 2^h_i,               (1)

with h_i and B_i as in [Binary10](Binary10.md#unary-cycles-with-arbitrary-whole-stretches).
We also allow a final arc ending in a bounded odd packet y≥3
in place of x_(i+1), or ending with a low row paying only to 2,
in which case put y=1 and include that row's payment in h_i.
All intermediate targets must be whole. Assume distinct bases
along the path, allowing a return at the endpoint in a cycle.

We claim an absolute uniform bound for all the x_i around an
arbitrary unary cycle, and a bound depending only on the endpoint
bound on a path as above. In particular no restriction is imposed
on the number of splits. A cycle must have a split by strict
decrease at whole targets.

Suppose otherwise and put H=max log x_i tending to infinity.
Start at a maximiser, following arcs forwards, repeating the
cycle if needed. The estimate
[Binary10 (6)](Binary10.md#the-initial-string-of-ones) is local to
one arc and has an absolute constant. It gives

    h_i ≤ ν₂(x_i²−1) + O(log(2+H)) ≤ log x_i + O(log(2+H)).         (2)

Indeed the initial ones argument uses only the full powers before
the endpoint, each ≤x_i² and with distinct bases, so it also
works at a final packet or y=1. The initial ones give the same
divisibility for x_i²−1 by (1). From x_i² < 2^h_i y one obtains

    log y ≥ log x_i − O(log(2+H)).

Thus in the next L=⌈2 log H⌉ arcs we cannot reach a bounded
endpoint. At every split indexed 0 through L we have

    log x_i = H + O((log H)²).

For 0≤i<L, (1) now gives h_i=H+O((log H)²), and (2) gives

    x_i = c_i 2^s_i + ε_i,     ε_i=±1,
    s_i = H+O((log H)²),        c_i positive odd, log c_i=O((log H)²).

Here s_i is the larger of the valuations of x_i±1. For 0≤i<L−1
the two leading terms c_i² 2^(2s_i) and c_(i+1) 2^(h_i+s_(i+1))
in (1) differ by at most 2^(H+O((log H)²)). Their difference
is divisible by 2 to at least 2H−O((log H)²) places. Hence

    c_(i+1)=c_i²,          2s_i=h_i+s_(i+1).

Since 2^(L−1) exceeds H for large H, even log c_(L−1)≤H forces
c_0=1. In particular c_1=1. The first arc has

    ε_0 2^(s_0+1)+1 = ε_1 2^h_0 − B_0,

so the signs agree. A negative sign gives h_0=s_0 and x_1=x_0,
possible only for a cycle with a single split. In that case
x_0=2^s_0−1 is prime, by factoring the successor of an odd
power and reducing an even power modulo eight. The
[quadratic return calculation](LowPowerReturns.md#the-quadratic-calculation)
then leaves only 3 and 7.

A positive sign gives h_0>s_0+1 and s_1<s_0. But 2^s+1
can be a prime power for s>3 only when s is a power of two.
Indeed if s=2^k m with odd m>1, put z=2^(2^k). Then z+1
divides z^m+1, so if the latter is a prime power, lifting at
its odd base gives (z^m+1)/(z+1)≤m. This fails for m≥5
since (2/3)2^(m−1)>m, and for m=3 unless z=2.
Two distinct powers of two cannot have ratio tending to one.
This contradicts s_0,s_1=H+O((log H)²) and proves the claim.

On a path with bounded endpoint the whole rows before its first
split are bounded too, by the finite reverse word argument of
[Binary10](Binary10.md#long-whole-chains-from-fixed-bottoms).
The same applies to a path with no splits. On cycles all
intervening powers are bounded by the preceding square.

## Allowing branching in the closed graph

Use induction on the maximum number of components containing
branching rows along a path in the component graph. This is
at most F under the stated assumptions. To justify this even
when a branching row is off the chosen path, in each nonsingleton
component follow a simple internal route from entry to the
chosen exit and take the external edge. Its source already
branches, since it also has an internal outgoing edge. In a
final component one may route to a branching row directly.

At depth zero paths terminate at a sink or enter a unary cycle,
so the preceding claim suffices. For a component with branching,
all external targets are bounded by induction. Its outgoing
product O divides the product of those bounded target powers,
uniformly bounded since the bases are distinct. Its incoming
product I satisfies I<2^(4B) O by cancellation as in
[Binary10](Binary10.md#bounding-the-closed-set-without-bounding-path-length).
An entering vertex exists since all odd outputs together are
strictly smaller in product than the full powers of the component.
Its full power is ≤I², and at most B−1 edges reach any other
member, with at most squaring at each step. This bounds the
component. Any unary path preceding such a component now has
a bounded endpoint packet, so the claim completes the induction.

## A path with many increases

Bounded closed powers imply a bounded number of closed rows.
Their abundance product stays uniformly below two by the
integer gap in [Binary9](Binary9.md#two-elementary-consequences).
By the uniform tail [Binary10 (2)](Binary10.md#a-uniform-abundance-tail-at-arbitrary-depth)
and a≥T, some nonclosed odd full power is bounded as T grows.
It is low for large T. Follow a shortest path from it to a
high row. A whole target strictly decreases the full power,
and a split can increase its logarithm by at most a factor two.
An increase occurs precisely when its packet exceeds the
square root of the previous power. The last target is whole
since a high exponent is odd. Reaching log X≥log(2^T−1)
therefore takes at least log T−O(1) such increases at low
split vertices.

This does not exclude long increasing paths to high rows or
unrestricted closed branching. It is a written argument relying
on the earlier indicated lemmas.

## Finite controls

For x=2^s±1, 3≤s≤255, an integer replay iterated removal of
all factors of two after adding one to x² and then to each
successor, stopping at one or before any payment above four.
It checked (1) at every step and the sign and h restrictions
in 32,131 cases with h<2s−1 and |y−2^(2s−h)|=1. These controls
do not assume prime-power intermediate entries. Separately,
SymPy perfect_power and isprime found only s=1,2,3,4,8,16
with 2^s+1 a prime power through s=512.
