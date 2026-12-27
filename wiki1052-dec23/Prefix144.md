# The cost of a high prime multiplicity in the binary exponent

**Proposed elementary bound.** Let n be unitary perfect, a=ν₂(n),
p any odd prime, D=ν_p(a) and L=log D. All logs below are binary.
Write Y=2^a+1, X_q=q^ν_q(n), h(X)=oddpart(X+1), and put

    V=(∏_{q|Y} X_q)/Y,     H=∏_{q odd in n, q∤Y} h(X_q).
    b=a/p^D,      P=p if p divides 2^b+1, and P=1 otherwise,
    W=max(0,L−log(1+log P)).

Uniformly as D tends to infinity, the draft gives

    log(VH) ≥ (1/2−o(1)) D L²,                           (1)
    log(VH) ≥ D (W³/576 − O(L² log L)).                 (2)

In particular for fixed p, or whenever P=1, the latter gives
(1/576−o(1)) D L³. It also gives order D L³ if log P≤D^(1−δ)
for fixed δ>0. These statements have no entropy-equality, seed-count
or size hypothesis. They constrain multiplicity, not the size of p
when D is small. They permit both V and H to grow.
If log(VH)≤D L⁴, both bounds hold with log H alone on the left.

The proof handles the small-terminal alternative of [Local143](Local143.md)
by measuring every prefix. The cubic estimate uses a second count:
over a long initial interval everything in the group is a leaf, so
the one-level scale lemma applies instead of a forest estimate.

## Groups and costs

Use [ManySeed2](ManySeed2.md) at a=b p^D, with indices p^j for
D/L≤j≤D. These are D−o(D) disjoint groups. For large D there are
no gains here, since the only prime of c=p^D has index prime to p.
The only possible loss is P as above. Indeed a loss at p^j has to
be p with first index one, and each higher level loses one copy.
The roots have order 2p^j for base 2^b and hence exceed 2p^j.
Put R₀=(D/L) log p, so all root logs exceed R₀. Write
g=b p^(j−1), so g is much larger than R₀² uniformly in p.

Recall that a leaf is a simple odd nonseed prime dividing a root
successor. At a given index U is the product of odd root successor
parts divided by the product of the leaves, times the product of
the leaf h values. J is the group's root augmentation beyond Y.
Charging both J and all unused payments to V can
count the same factor twice. We discard augmented groups before
charging the remaining groups to V.

If log(VH)>D L⁴ there is nothing to prove in (1) or (2).
Otherwise a group with J>1 costs at least R₀ bits of log V, so
there are O(L⁵)=o(D) such groups. On the remaining groups J=1.
Their U product costs at most log V+3 log H: unused payments
into seeds divide V, those into repeated nonseeds q cost at most
log X_q≤3 log h(X_q) by ManySeed2, and the leaves are disjoint
from the repeated bases. This gives the required accounting.


Retain only groups with log U≤M=ceil(L⁶). The preceding
accounting discards O(D/L²) further groups. We will charge only
the leaf h values of the retained groups, whose product divides H.
For abundance A of the group we have, with integral t,

    R=A f=2^t P U,       f=1+O(2^(−g)),

where f is the normalised cyclotomic factor. After deleting all
vertices of z=log(X+1)<B≤R₀/2, only leaves have been removed.
For their set I the updated identity is

    R_B=A_remaining f=2^t' P U_B,    U_B=U ∏_{q in I} q/h(q).    (3)

U_B is odd and contains the product of the deleted primes. No
deleted leaf has to be paired with another deletion. The tail
bound in Moments142, with at most B+M smaller leaves by distinct
indices when h=1, gives

    |R_B−1| ≪ (1+M+B) 2^(−B).                                   (4)

## Simultaneous lower bounds for the deleted mass

All but O(M³ log² M) cheap groups have a leaf with z<L^30.
For P>1 apply Local143. Its cutoff is O(M⁴ log² M)<L^30,
and the smallest vertex must be a leaf if below this cutoff.
For P=1, R≠1 by the initial comparison in ManySeed2 for J=1,
so |R−1|≥2^(−M−1) by oddness and R≥1/2. With no vertex below
L^30 this contradicts (4).

Take a grid starting at B=L^30, multiplying by 1+1/L until
D/L^5. There are O(L²) points. At each point, if

    Σ_{z<B} z < (1−2/L) B,

then log U_B≤M+Σ z < (1−1/L) B. Two such groups have equal
U_B: by (3) the ratio of their R_B is a power of two times
the ratio of their U_B values. Orient with nonnegative exponent.
Unequal values of R_B would have ratio differing from one by
at least 2^(−(1−1/L)B), impossible by (4). Equality fixes U_B
by oddness. Every such group contributes a different deleted
prime to this common integer, so there are at most B such
groups. The union over grid points costs O(D/L³)=o(D).

Monotonicity now gives for all remaining cheap groups and every
real L^30≤B≤D/L^5,

    Σ_{z<B} z ≥ (1−4/L) B.                                       (5)

Put m(B)=#{z<B}. In increasing order each z_i≥L^30 is bounded
by the preceding sum divided by 1−4/L, by taking B=z_i.
Start with reserve L^30 to cover smaller z_i as well. Each
step grows reserve plus sum by at most 1+1/(1−4/L). By (5)

    m(B) ≥ log B − O(log L)                                    (6)

uniformly, since log B≤L.

## Convert to odd successor bits

For every integer k≤K=floor(log(D/L^5)), k≥1, discard groups
with a leaf z<2^k and h<D/(2^k L⁴). There are ≤D/L⁴ such
groups per k: the pair (ν₂(q+1),h) determines q and has at
most 2^k possible first coordinates. Thus only O(D/L³) more
groups are discarded. For any remaining group a leaf counts
in at most log h of the m(2^k) with 1≤k≤K. Indeed at the
first k where it counts, log h≥L−k−4 log L≥K−k+1.

Consequently the sum of log h over these leaves alone is at
least Σ_{k=1}^K m(2^k) ≥ L²/2−O(L log L) by (6). Summing over
D−O(D/L) remaining groups proves (1) with log H on the left
under the temporary bound log(VH)≤D L⁴.

## A quadratic count before the first root

For the same cheap groups use the list of all leaves with
successors h(q) 2^t_q. Its total log h cost is at most M. Start
the [ScaleDensity](ScaleDensity.md) lemma at the ratio 1/R,
whose numerator can be taken to be ≤4PU because 1/2<R<4.
For L^30≤B≤D/L^5 the initial ratio times prefix abundance
equals 1/R_B. It is strictly below one. Indeed U_B contains
a deleted prime, so R_B≠1, and its denominator is at most
2 P U_B by (3) and R_B≥1/2. Also log U_B≤M+B(B+M).
An undershoot of R_B below one would be O(2^(−g)) by (3),
impossible since g≫(log P+M+B²+BM) with ratio tending to
infinity. By (4) the deficit of 1/R_B is ≤D² 2^(−B).

Take E=M, tail constant D², and scale parameter J₀ as in
ScaleDensity, enlarged to at least ceil(L^30) by multiplying
both numerator and denominator of the initial fraction by a
power of two. Thus J₀=O(L^30+log P). For each k≤K apply
its summed bound (5) with d=floor(k−log J₀) when d≥32.
Using only leaves strictly below 2^k gives

    m(2^k) ≥ ((k−log J₀)_+)² / 192 − O(1+L).

The sum over k is ≥W³/576−O(L² log L), since K=L−O(log L)
and log J₀≤log(1+log P)+O(log L). The same odd-part charge
proves (2). The removed indices number O(D/L), so even a
loss of L³ per omitted index fits the error term.

## Scope of verification

Run `python3 check_prefix144.py` with Python and SymPy. The
[log](prefix144.log) tests the two possible loss cases, deletion
arithmetic, the extremal doubling recurrence and the layer sums.
The asymptotic argument is informal, including its reliance on
Local143 and ScaleDensity. No uniform bound on a follows here.
