# A local trade-off without bounds on size or seed count

All logs are binary. Take any unitary perfect n, a=ν₂(n), Y=2^a+1.
For each d|a with a/d odd, use the primes p of order 2d for
base two as roots with full blocks X_p=p^ν_p(n). If d=2m with
m odd use **two separate groups**, one for each sign in
[Signs47](Signs47.md). Let F be Φ_(2d)(2) or the corresponding
signed part A_±(m). Each simple odd nonseed q dividing a root
successor is a leaf. Write h(X)=oddpart(X+1), and put

    r = number of roots,    J = ∏_roots (X_p / p^ν_p(F)),
    U = (∏_roots h(X_p) / ∏_leaves q) ∏_leaves h(q).

For fixed 0<γ<1/2 let M count leaves q=2^j−1 of index j>d^γ.
With k=ω(oddpart(d)), the proposed unconditional inequality is

    (log d)² / 4^k ≪_γ (r+1)(r+1+M+log U+log J).                (1)

No bound on k, s=ω(Y), a/d or n/8^a is assumed. A large cost
elsewhere cannot pay for this group. For bounded k,r and
log(UJ)=o((log d)²), a single root here must supply ≫ (log d)²
large simple Mersenne primes. This recovers [AllLevels51](AllLevels51.md)
for d≥a^δ with bounded s and bounded n/8^a, since
τ(oddpart(a))≤s+O(1) by [Levels46](Levels46.md) and the lift
cost below is O(log a).

## Keeping a wide interval of scales

Put ε=(1−2γ)/4 and L=ε log d / 2^k. It suffices to treat L
larger than a sufficiently large absolute constant. List the
distinct odd primes of d in increasing order p₁,…,p_k. Starting
at i=0, let R_i be the product of the first i primes. Stop if

    Σ_{j>i} 1/p_j ≤ 2^(−L)/R_i.

Otherwise there is j>i with p_j ≤ 2 j² R_i 2^L since
Σ_{j≥1} 1/(2j²)<1. Add the entire batch up to j, and repeat.
For b=j−i this gives

    log R_j ≤ (b+1) log R_i + b(L+1+2 log j).

Divide by 2^j. Since b+1≤2^b and b/2^j≤2^(−i)−2^(−j),
summing along these steps gives log R_i ≤ 2^i(L+O(1))
using Σ j(1+2 log j)/2^j<∞. Hence at the stopping point
R=R_i≤d^(2ε). This includes k=0.

Retain the terms e|R of the Möbius expansion of F with
exponents μ(e), as in AllLevels51. Write v for the product
of the full powers in d of primes after i, and d₀=d/v.
The retained product before normalisation is exactly

    F Z = ∏_{t|v} F(d₀t),

where F(l) denotes the same cyclotomic or consistently labelled
signed part at l, and Z is the product over t<v. Indeed each
factor at l|d with d/l odd has exponent Σ_{e|gcd(R,d/l)} μ(e),
one precisely when d₀|l and zero otherwise. Thus **Z is an integer**
supported only on lower orders, so coprime to J. Also

    log Z ≪ d Σ_{j>i} 1/p_j ≤ (d/R) 2^(−L).

For the first inequality cover the lower factors by the full
products at d/p_j, each dividing 2^(d/p_j)+1.

Put F Z=2^N f by extracting leading powers of two from the
retained terms. Write g=d/R in the unsigned case, or
g=(m/R−1)/2 in the signed case. Then g≫d^(1−2ε). With
x=2^(−g), uniformly in k,

    f=(1+x)^μ(R) (1+O(x³))              unsigned,
    f=(1±x+x²/2)^μ(R) (1+O(x³))        signed.

The other terms have distinct arguments at odd multiples ≥3
of the smallest argument, with geometrically summable errors.
Thus for f<1 we have 1/f≤1+x+x²/2+O(x³).

## Integer obstruction and scale count

We may assume r, log U and log J are each ≤(log d)², else
(1) is immediate. The product of root powers is F J/P, where P
is the nonprimitive part of F with log P=O(log d) by lifting.
The group is nonempty for large d since log F≫d/log log d.
Write A for its abundance, the product of (X+1)/X over roots
and leaves. Then

    A f = 2^t P U Z / J,    t=Σ ν₂(X+1)−N.

For the remaining vertices after deletions in increasing X
this persists with the sum restricted to those remaining and
U replaced by the product of deleted root powers, the remaining
root h values divided by their remaining leaves, and remaining
leaf h values. Every leaf is smaller than its supplier.
Thus equality to one after any deletion is impossible, by the
full removed root power or a removed leaf as in [Local51](Local51.md).

Initially equality forces P U Z=J, hence P=Z=1 by coprimality.
If J>1 the least prime dividing J is a root p>3 of log ≤(log d)².
All vertices have log ≥g−O(1) since A=1+O(x). At even exponent
any leaf of p is 1 mod 4, forcing h(q)=(q+1)/2 too large for U,
and without leaves h(X_p) is itself too large. At odd exponent
the odd part of p+1 is nontrivial since p>3 has even order for
two. Its prime factors are smaller than p and too small to be
leaves, so occur in U=J, impossible. Finally J=1 gives U=1.
Every root has a leaf since ν₂(X_p+1)≤2, and all leaves are
Mersenne primes. An index ≤g makes A≥1/(1−x)>1/f. At larger
indices the sum of 2^(−j) over odd primes is ≤(2/3−1/32)x
by omitting a multiple of three among the first three odd
candidates. Pair each root with a distinct leaf q, so X_p≥2q−1.
Then ln A≤(3/2+o(1))(2/3−1/32)x contradicts ln A=x+O(x²).

Use the stopping argument of Local51 on 1/(A f), stopping
at the first crossing above one or at the sentinel g/2. There
are O(d) vertices since the roots have total log O(d) and
the product of the leaves divides the product of root successors.
Thus K=O(d) suffices for the deficit. The initial rational has
log height O((log d)²+g 2^(−L)) by the identity and 1≤A≤2.
Absorb vertices of log(X+1)≤d^γ+1. Their total log is
O(d^(2γ)+d^γ(log d)²) by distinct Mersenne indices and the
bounds on r and log U. Including log(2K) and the budget log U
for the odd parts of all leaves, the starting height parameter
in [ScaleDensity](ScaleDensity.md) is therefore O(g 2^(−L)),
since 1−3ε>2γ. No crossing is possible this early by integer
spacing. At termination the numerator needs ≥g/2−O(log d)
bits. Treat **only roots** as exceptions. The other processed
rows number ≤M+log U, including non-Mersenne leaves. The
scale iteration yields

    L ≪ 1+r+√((r+1)(M+log U)),

which proves (1).

## Adding disjoint groups

Set V=(∏_{p|Y} X_p)/Y, H=∏_nonseed h(X_q) over odd nonseeds.
The sums satisfy

    Σ r=s,   Σ log U≤3 log(VH),   Σ log J≤log V+log oddpart(a).

The middle estimate is [ManySeed2 (5)](ManySeed2.md). For
the last, each seed p has exactly ν_p(a/d) extra copies in Y
beyond its first level d by lifting, and occurs in just one
group. Thus their product divides oddpart(a). The M counts
are disjoint because each simple leaf has a unique supplier.
For E=max(0,log(n/8^a)), log(VH)≤E+2s. Consequently

    Σ_groups (log d)² / (4^k (r+1)) ≪_γ 1+s+E+Σ M+log oddpart(a).

The local inequality is often stronger. The argument does not
exclude families paying the cost through many roots, large
odd outputs or many Mersenne primes. It remains a written
proof for review, not a finiteness proof.

### Removing the global lift term

In fact the preceding sum is ≪_γ 1+s+E+Σ M. To see this,
repeat the proof once on the whole group with F=Y, g=N=a,
f=1+2^(−a), Z=P=1, J=V and r=s. This needs no splitting and
no initial equality argument since f>1. If any of s, log U or
log V exceeds (log a)² the whole-group bound follows directly
from log U≤3 log(VH) and log(VH)≤E+2s. Each leaf at index
above a^γ counts in the sum of M, and log U≤3 log(VH).
The same scale iteration (take L=ε log a) gives

    (log a)² ≪_γ (1+s)(1+s+E+Σ M).

Taking square roots absorbs log oddpart(a). Moreover summing
(log d)/2^k by Cauchy–Schwarz gives

    (log a)² ∏_{p^e ∥ oddpart(a)} (1+e/2)²
        ≪_γ (1+s)(1+s+E+Σ M).

Indeed the number of groups is O(1+s). Even counting just
one sign, weights 2^(−k) have total ∏(1+e/2) and the weighted
mean of log d is at least (log a)/3. For each odd prime the
mean exponent is e(e+1)/(2(e+2))≥e/3. The binary part is
present in full. This gains over the single whole-group estimate
when the odd part has many divisors, though the separate
[ManySeed2](ManySeed2.md) cost may already be larger.

[Exact checks](check52.py) cover all splits for d≤500 and
prime lifting at a≤120. They do not verify the asymptotic argument.
