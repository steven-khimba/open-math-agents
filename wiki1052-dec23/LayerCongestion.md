# How many high prime powers can have many odd factors in their exponents?

Use the [truncated Vojta input](VojtaTwoSteps.md) and its
independence argument for powers of distinct primes. The
external proof and geometric application have not been
independently verified. All logs are binary.

Let G be any set of odd rows of a unitary perfect n. Write

    e_p=ν_p(n),    b_p=e_p log p,    E=max_{p∈G} b_p,
    L=log E,       h_p=Ω(oddpart(e_p)).

Here Ω counts with multiplicity. Suppose E grows and
|G|≤C L. Let H be the log product of payments from outside
G into G, including those from 2.

**Result.** For fixed η,δ>0 with δ<1, the number of p in G
with

    h_p≥ηL,      b_p≥E^(1−δ/2),      H≤E^(1−δ)                (1)

is bounded in terms of C,η,δ alone. In particular with
H=O(L), the height condition on individual p can be
omitted. A row with h_p≥ηL already has b_p≥3^(ηL).

The conclusion applies to targets of large jumps as well
as sources. An exponent can be huge while having few odd
factors, so this does not exclude large jumps generally.

## Large layer factors

For each p satisfying (1) start with a₀ the binary part
of e_p and form a_i by multiplying the odd prime factors
of e_p in nonincreasing order. Set A_i=a_i log p. Retain
the last floor(δh_p/8) steps. In the case H=O(L) without
the height condition retain the last floor(h_p/8) steps.
Every retained A_i is at least b_p^(1−δ/8) in the first
case and b_p^(7/8) in the second, by the ordering. Thus
the minimum A_i grows faster than H+L. Also a_i tends
uniformly to infinity since i≥h_p/2.

Let R_pi consist of primes q in G dividing p^a_i+1 but
not p^a_(i−1)+1. Every such q is a recipient of p
since e_p/a_i is odd. The sum of log q over R_pi is at
least A_i/2 eventually. Indeed the radical of p^a_i+1
has log A_i−o(A_i) by rational abc, or by the projective
line case of the input. The older factors cost at most
A_i/3+1. The odd primes outside G cost at most H+1 by
the cut identity, and 2 costs a single bit.

If p and r are different origins, and A_i and A'_l lie
in the same dyadic interval [Z,2Z), the log sum over
R_pi∩R_rl is o(Z), uniformly. This uses just the
two-power case of [VojtaTwoSteps](VojtaTwoSteps.md).
In detail the two powers are independent over the
small field by the logarithmic differential argument
there. On their product of projective lines use the
three sections 0,−1,∞ on each line. The log canonical
height is A_i+A'_l+O(1). The two powers themselves
have total log radical o(Z), so the truncated count
is at most A_i+A'_l minus the log of the common
radical of the shifts, plus o(Z). The inequality
forces the claimed small overlap. No restriction
to dyadic exponents is needed for this step.

## A bound on simultaneous layers

For j=0,…,floor L let n_j count retained layers with
2^j≤A_i<2^(j+1). A given origin contributes at most
one layer there since consecutive heights grow by
factors of at least three. For every fixed integer
K≥1,

    ∑_j min(K,n_j) ≤ 16 |G|                                   (2)

eventually. In each band take min(K,n_j) layers. Their
union of prime support has log sum at least
2^j min(K,n_j)/4 by subtracting the pairwise overlaps.
All these primes satisfy log q≤2^(j+1)+1. After
division by 2^j any one prime contributes at most 4
over the bands, by summing a geometric series starting
at the first band in which it appears. This proves (2).
The bound also applies to an arbitrary choice of retained
layers satisfying the two uniform conditions
min a_i→∞ and min A_i/(H+L)→∞.

Now let s count the origins under consideration. Since
n_j≤s, we have min(K,n_j)≥n_j min(1,K/s) if s>0.
Each origin has at least cL retained layers, with
c=δη/16 in (1) or c=η/16 for H=O(L). Thus

    c min(K,s) ≤ 16 C.

Choose a fixed K>16 C/c to conclude s≤16 C/c.

In particular when H=O(L) we obtain

    ∑_{p∈G} Ω(oddpart(e_p)) = o(L²).

Indeed h_p≤L/log₂3. The boundedly many terms above ηL
therefore cost O_η(L) in total. The others cost at most
CηL², and η is arbitrary. With H≤E^(1−δ) the same
conclusion holds for the sum over b_p≥E^(1−δ/2).
The argument bounds odd factor counts, even when the
exponents themselves grow exponentially in L.

## Individual payments on the retained layers

There is a separate lower bound for each of the
origins in (1). For order L different layers of
that origin one can choose distinct q∈R_pi with

    log q ≥ τ A_i,       ν_q(X_p+1)=1

for a fixed τ>0 depending on C,η,δ. Indeed for any
one q the total log q/A_i over its appearances with
log q<τ A_i is at most 3τ/2, by geometric growth.
Summing over G and choosing τ small gives at least
cL/2 layers with a larger prime. The sets R_pi are
disjoint for a fixed origin. The radical defect of
p^a_i+1 is o(A_i), so such a prime occurs just
once there. Lifting cannot increase that valuation
in X_p+1 since log q≫L≥log e_p.

Thus a high jump target with many odd factors in
its exponent has to send single copies to linearly
many large primes. The proof does not require the
target to be the peak or its suppliers to be distinct
across different cycles.
