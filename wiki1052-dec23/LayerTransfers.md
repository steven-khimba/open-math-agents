# How many layers must pay other split primes?

Let n be unitary perfect. Use the stopping rule of
[CollectiveReturns](CollectiveReturns.md), with 2 and the odd
split primes as stops. Let S be any nonempty finite set of odd
stops, H the binary log of the product entering S from stops
outside it. For each p in S choose ν_p(n)=bc with c odd, allowing
the choice to vary with p. Use the first-order layers d|c of
[LayerResidues](LayerResidues.md). Put

    G_pd=(bd/rad(d)) log p,
    C_pd=log(product paid from this layer to S excluding p).

Count all copies, including direct payments from p. For
λ=276/167 we have

    ∑_{p,d} [log G_pd − log(1+C_pd)]₊
      ≤ (log λ)(H+1) + R log(128(1+W/R)),                       (1)

where R=∑_p τ(c), W=H+1+2∑_p log c and [x]₊=max(0,x).
There is no bound on the number or size of the stops.

## Consequences for one large exponent

Fix a member p with ν_p(n)=bℓ^J, ℓ odd prime, and set
c=ℓ^J. Use only its layers on the left of (1), with
R=J+1 and W=H+1+2J log ℓ. For any Y≥0 suppose at most k
layers have C_pd>Y. Then, setting t=J+1−k, we have

    ∑_{i=0}^{t−1} [log(b log p) + max(0,i−1) log ℓ
                    − log(1+Y)]₊
      ≤ (log λ)(H+1) + (J+1) log(128(1+W/(J+1))).             (2)

This follows by taking the t smallest scales, with no assumption
about which layers actually make the transfers.

In particular, for J→∞, if H=o(J² log ℓ), then for every
fixed 0<α<1 at least (1−α−o(1))J layers must each pay
more than ℓ^(αJ) bits to other members of S. Indeed with
Y=ℓ^(αJ), the right side is o(J² log ℓ). If
t≥(α+ε)J for any fixed ε>0, the last εJ/2 summands on
the left are each at least (εJ/2−2) log ℓ. This contradicts
the upper bound. The conclusion is uniform in p, b and ℓ.

For S of bounded cardinality, at least one other member q
must therefore have log X_q≥ℓ^((1−o(1))J) in this regime.
For a fixed α, one can require a single q to receive more than
ℓ^(αJ)/(|S|−1) bits from each of at least
(1−α−o(1))J/(|S|−1) different layers. These are different
physical suppliers since each row below p belongs to a single
layer, and p itself pays a particular q in only one layer.

Conversely, if every other member has log X_q≤ℓ^(αJ) and
|S|=ℓ^o(J), then

    H ≥ ((1−α)²/(2 log λ)−o(1)) J² log ℓ                     (3)

for fixed 0≤α<1. Use (2) with k=0 and Y=|S|ℓ^(αJ).
The sum of the positive parts is at least
((1−α)²/2−o(1))J² log ℓ by summing the arithmetic progression.
The error term is negligible whenever H≤J² log ℓ, and
otherwise (3) already holds.

## Proof

In a layer write m for the number of unsplit rows, M for
the product of payments out of S, including the binary
payments, and γ/δ for the correction to the cyclotomic factor.
The layer's outgoing product other than returns to p is now
M·2^C, where C=C_pd. Thus the local inequality of LayerResidues
applies with V=log M+log(γδ)+C. In particular

    G_pd ≤ 128 λ^m (1+log M+log(γδ)+C).

Divide by 1+C, using (1+x+C)/(1+C)≤1+x for x≥0.
Taking logs and positive parts gives

    [log G_pd−log(1+C)]₊
      ≤ m log λ + log(128(1+log M+log(γδ))).

Across all layers ∑m≤∑log M<H+1 by the even payments and
the cancellation in CollectiveReturns. Also
∑log(γδ)≤2∑log c. Concavity of log proves (1).
The same calculation permits restriction to any subset of
layers with R the size of that subset and W any upper bound
for the sum of log M+log(γδ) over it.

This measures transfers even when the primes themselves grow.
It allows large transfers between several primes of comparable
height. In particular it leaves the unrestricted finiteness
problem open.
