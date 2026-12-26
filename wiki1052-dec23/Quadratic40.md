# A quadratic number of large simple Mersenne primes

Use the [accounting of Branch40](Branch40.md#accounting), adapted
from apocsupply's desk notes, and the [scale lemma](ScaleDensity.md).
Write a=ν₂(n) and use binary logarithms. Fix 0<γ,ε<1/2 and 0<δ<1.
Suppose n is unitary perfect with log n ≤ 3a + a^(1−δ).

Let b count active heads. Count simple Mersenne blocks p=2^t−1
with t>a^γ in two classes.

* M counts p dividing X+1 at an active head X whose base divides Y=2^a+1.
* F counts p followed by a prime X=2p−1 dividing Y.

Then without abc, for sufficiently large a,

    b+1 + √((b+1) M) ≫_{γ,δ,ε} log a    or    F ≥ a^(1/2−ε).    (1)

The second case requires a≡2 modulo 4. In particular with bounded
b, either one active head pays ≫ (log a)² of these distinct primes,
or at least a^(1/2−ε) of them are immediately followed by primes
dividing Y. Both cases force ≫ (log a)² large simple Mersenne primes.

## Which rows need to be counted?

Put P, R, D, j_p as in Branch40, so |P|+log R+D ≪ a^ρ with
ρ=max(1/2,1−δ). Keep the b active heads as exceptions. Every
other odd block X either has X+1 a power of two, so is a simple
Mersenne prime by factoring for odd powers and reducing modulo
eight for even powers, or has X+1=2p^e for an odd prime p.
Indeed a non-head has its exact predecessor as half its successor,
and a nonactive head with odd output has half its successor prime.

If e≥2 these rows cost O(|P|+log R) in total log(X+1), since
p^e divides U=n/(2^a Y) and the p are distinct. For e=1 every
p belongs to P. Those with j_p≤2 cost O(|P|+D). When j_p≥3 and
p repeats in n, p does not divide Y so the cost is O(|P|+log R).
When j_p≥3 and p is simple but not Mersenne, p is an active
head itself. Put its follower X with the exceptions, at most
another b rows.

The remaining X=2^(t+1)−3 follow simple Mersenne blocks with
t≥3. They are prime. Even powers are excluded modulo eight,
and for odd powers X=r^f with f≥3, (X+1)/2 is composite.
Those X not dividing Y lie in P and cost O(|P|+D) because
X≡5 mod 8. Each X dividing Y satisfies log X ≪ √a by
[the h=1 pigeonhole estimate](Mass39.md). Also ν₂(ord_X(2))=2
by X≡5 mod 8 and the quadratic character of two, forcing a≡2
modulo 4.

A simple Mersenne p>3 cannot divide Y and has exactly one odd
supplier. If this is not its follower 2p−1 it must be an active
head by the row classification above. Those p supplied by followers
outside Y cost O(|P|+D) in total log(p+1), just as their followers
do. Those supplied by active heads with base outside Y also cost
O(|P|+D+log R). Indeed at such a head r^f, if f≥2 the whole
power divides U, so its log is at most 2(f−1)log r. If f=1
the odd output is exactly d_r. Sum over suppliers and use
log(p+1)≤2 log p.

## Absorbing the small rows

Suppose F<a^(1/2−ε). Their followers and the corresponding
Mersenne blocks cost O(a^(1−ε)) together. All simple Mersenne
blocks and their followers with t≤a^γ together cost O(a^(2γ))
by distinctness of the indices. Thus, apart from at most 2b
exceptions and the M large Mersenne blocks, all odd rows together
have summed log(X+1) at most O(a^η), η=max(ρ,2γ,1−ε)<1.

Absorb all these latter rows immediately into the ratio U₀/V₀
starting at 1/2 and multiplying by (X+1)/X. No cancellation is
needed. Then log U₀ ≪ a^η. Process the remaining odd rows in
increasing log(X+1), stopping at a/2. Every prefix is strictly
below one because the binary block is absent. Its deficit before
the next log size z, or the sentinel a/2, is ≤(a+2)2^(−z) by
the binary budget and the loss of each omitted factor.

Apply [the iteration across exceptional rows](ScaleDensity.md#iterating-across-exceptional-rows)
with E=0, K=a+2 and this initial ratio. The initial J is O(a^η).
Each exception increases log J by O(1) by the integer gap bound,
and a run of l ordinary rows increases it by O(1+√l) by the scale
lemma. The final J is at least a/2. Cauchy–Schwarz over at most
2b+1 runs gives (1). When b is bounded pigeonhole the M distinct
payments among those heads. The argument gives no upper bound
on their number, and uses the size hypothesis.
