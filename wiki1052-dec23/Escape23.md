# Branching on both sides of simple runs

Use the graph and notation of [Escape21](Escape21.md). A simple
prime is an odd p with e_p=1. Trace its unique supplier backwards
through consecutive simple primes to the first binary or repeated
prime b=b(p). This terminates because each simple predecessor is
strictly larger. Form the directed graph on binary and repeated
primes by drawing

    b(p) → q       whenever q | p+1 and q is binary or repeated.

Keep just one arrow per ordered pair, including loops. Write I(q)
for the number of distinct predecessors and O(b) for the number
of distinct successors. There is **no cap** on the amount of flow,
the number of paths, their lengths, or the number of simple rows
collapsed into the same arrow.

**Unconditional bound.** Fix ε>0 and put h=log p, L=log h,
Y(p)=exp(h/(L (log L)^(2+ε))). Except for simple p≥T of
reciprocal sum O_ε((log log log T)^(−ε)), every prime recipient
q of p is binary or repeated and

    I(q) O(b(p)) ≥ R_q(p) / (log p)^6 ≥ Y(p) / (log p)^6,          (1)

where R_q(p) is the largest prime divisor of p+1 different
from q. In particular for **each** surviving simple p either
its actual source has at least Y(p)^(1/3) different destinations
or **every** destination has at least Y(p)^(1/3) different
sources. This counts distinct binary or repeated vertices
even if arbitrarily many simple paths merge at the same target.

The bound continues to hold if one first selects **any** family
of simple p, building the graph using just those rows. This
rules out positive escaping abundance in families with both
degrees moderate, even with arbitrarily many heavily supplied
targets as in [Escape22](Escape22.md). For example, take any
collection of cycles, counting the simple vertices on them once.
If the graph formed from those vertices has both degrees
≤Y(T)^(1/3), their tail abundance tends to zero regardless of
overlap. Repeated odd powers add O(1/√T), and 2 adds at most 1/T.
For this application include all successor factors at the selected
simple vertices when forming the graph. The cycle need not use
all the factors, but omitting them can change the degrees.

## Counting the second factor

Here is a version allowing nonuniform branching. Choose **any**
nonnegative matrix K(q,r) on primes with row sums at most one.
It can depend on n, the selected family and the doubling band
[X,2X). With H=log X, except for O(X/H³) primes p in the band,

    K(q,r) < H^6/r       for every distinct pair q,r | p+1.       (2)

Indeed put d=(p+1)/r so q|d and X/d≤r≤3X/d. For fixed d and
q|d, at most 3X/(dH^6) possible r have K(q,r)≥H^6/r.
Each determines p=dr−1. Summing over d≤3X and its O(H) prime
factors proves the claim, even with room to spare. The integral
test sums the reciprocal losses to O(1/(log T)²).

Apply this with K(q,r) the probability of choosing a predecessor
b uniformly at q and then choosing an outgoing neighbour r
uniformly at b. Use zero rows where necessary. For any b with
both edges, K(q,r)≥1/(I(q) O(b)). Thus **every** common predecessor
of q,r satisfies I(q)O(b)>r/H^6. In fact (2) bounds the sum
of the reciprocal products over all such predecessors. It also
forces the union of their outgoing neighbourhoods to contain at
least r/H^6 different destinations, by applying (2) separately
with the uniform distribution on that union. Only two kernels
are needed. More generally one may use any prescribed probability
distributions on the two neighbourhoods, or on longer paths,
in place of uniform choices. This argument does not require the
assignment p↦b(p) to be unique. For an arbitrary relation between
rows and source labels the same estimates hold for every attached
label if both arrows are included.

## Two factors at a summable cost

Write L₀=log H, z=X^κ for a sufficiently small fixed κ>0 and

    y=exp(2H/(L₀ (log L₀)^(2+ε))).

We show that, except for O_ε(X/(H L₀ (log L₀)^(1+ε)))
primes in the band, p+1 has at least two distinct prime factors
in (y,z]. First discard p with a repeated factor above y at cost
O(X/y) by summing counts of multiples of squares. For remaining
exceptions write p=dm−1 where d=1 or d is the only factor in
(y,z]. Apply the [two-residue upper sieve](../uniform1052/Suppliers.md#obtaining-the-medium-prime-factors)
at size N=3X/d. For odd primes not dividing d forbid
m≡1/d through N^c for the small absolute sieve constant c,
and forbid m≡0 as well on (y,z]. Choose κ with z≤N^c.
Omitting the one prime d when present costs a bounded factor.
By Mertens the count for each d is

    ≪ N log y / (H log z) + √N.

The sum of 1/d is O(1+log(log z/log y))=O_ε(log L₀)
over these choices. The sum of the errors is O(√(Xz)).
This gives the claimed cost. Summing over X=T·2^i gives the
stated reciprocal tail by integrating 1/(H log H (log log H)^(1+ε)).

In particular y≥Y(p) for large X. Every prime q|p+1 is then
≤3X/y by using a different large factor. A simple q can receive
from just one p by the unitary identity. Discarding all p having
any simple recipient therefore costs O(X/y) more in the band.
Now apply (2) with r=R_q(p) and b=b(p) to prove (1).

## A consequence after deleting many vertices

For any prescribed exceptional list S of binary or repeated primes
with |S|≤Y(T)^(1/3), one may require the two large factors to lie
outside S. Indeed in each band the primes p for which a member
q>y of S divides p+1 number O(X |S|/y), summable after division
by X with negligible tail. In forming the graph one can now
discard **all destinations** in S. For each q outside S choose
the other large prime r outside S and use (2) in this reduced
graph. This gives I(q)O(b(p))≥Y(p)/(log p)^6 outside S, with
no restriction at all on branching into S. Sources in S can
still be used as sources.

The result forces many distinct neighbours on one side of these
runs. It leaves large incoming neighbourhoods and large outgoing
neighbourhoods possible and does not prove that the tail vanishes
without a branching hypothesis.
