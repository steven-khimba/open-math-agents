# Adjacent-cut overlap and the repeated-capacity obstruction

Status: rigorous elementary lemmas and an exact stress family.  The proposed
overlap argument gives a useful one-step dichotomy, but it does not yet give
`a <= M^c` for any `c<1`.

## The overlap divisibility is valid

Use the adjacent-cut notation

```text
O = R D,             O = 2^s F + d,
R = 2^t W d - B f,   G B = F W,
```

with `d,f <= M`.  Put `g=gcd(W,F)`.  Reduction of the two expressions for
`O` modulo `g` gives

\[
             g\mid d+B D f.                           \tag{1}
\]

The physical supports of `g` and `BD` are disjoint: `g` uses receiver bases
still outside the enlarged prefix, `B` uses the newly added base, and `D`
uses bases already in the prefix.  Thus `gcd(g,BD)=1`.  This coprimality does
not improve the size estimate without a bound for `D`; equation (1) gives
only

\[
             g\le M(1+BD).                            \tag{2}
\]

## A rigorous near-doubling lemma

Suppose `s <= log_2 M`, and suppose the transition is away from the
cancellation regime in the precise sense

\[
             2^t Wd\ge2Bf.                            \tag{3}
\]

Then `R >= 2^(t-1) Wd`, so

\[
 D=\frac{2^sF+d}{R}
   \le \frac{M(F+1)}{Wd}.                              \tag{4}
\]

If also `W >= cF`, then `D <= 2M/(cd)` and

\[
             g\le M+\frac{2B M^2}{c}.                 \tag{5}
\]

Consequently, when `B` and `1/c` are polynomial in `M`, a step with `W`
comparable to `F` has only polynomial old/new overlap.  If `log W` is much
larger than `log M`, most of the packet `W` is new receiver *valuation
capacity*.  This establishes the proposed local dichotomy rigorously.

Condition (3) is automatic, for example, when `W >= Bf/d`, since `t>=1`.
If it fails then `W < Bf/d <= BM`, so `W` itself is controlled by `B` and
`M` and cannot drive a near doubling unless `B` is already large.

## The exact global ledger

Write `H=F/B`, so `G=HW` and `g=gcd(H,W)=gcd(F,W)`.  At a fixed future
receiver `q`, suppose the packets arriving from successively added sources
have exponents `v_1,v_2,...`.  Immediately before packet `v_i`, let `c_i`
be the cumulative earlier exponent.  The exponent of `q` in `W/g` is

\[
             \max(v_i-c_i,0).
\]

Therefore

\[
 \sum_i\max(v_i-c_i,0)\le\sum_i v_i=e_q.              \tag{6}
\]

After multiplying over receivers, every new-valuation packet can be charged
without duplication to the physical future row product.  This is a valid
shared-capacity ledger.  It does **not** force distinct receiver bases.  One
repeated row `q^e` can absorb all of the charge, with unbounded `e`.  If `e`
is even, its dyadic cost is only `v_2(q^e+1)=1`.  Hence (6) alone gives no
positive lower bound on future dyadic cost and cannot yield `a <= M^c`.

This is the same obstruction seen by the high-closure mass argument: physical
exponent capacity is conserved, but repeated receiver capacity is unbounded.

## An exact bounded-defect D-escape family

The role of `D` in (2) is genuine.  Let `q>=5` be prime and choose
`k=1 mod 3`.  Set

\[
\begin{aligned}
s=t&=1,&d&=3,&f&=1,&B&=1,&W&=q,\\
D&=4kq-3,&F&=q(12kq-2k-9),&R&=6q-1,\\
X&=8kq^2-6q-1,&G&=FW,&O&=RD,&P&=RX.
\end{aligned}
\]

Direct expansion gives all adjacent-cut identities

\[
 X+1=2WD,quad O=2F+3,quad P=4G+1,quad R=6q-1.       \tag{7}
\]

Both cuts are reduced, because `k=1 mod 3` gives `gcd(F,3)=1`, and
`gcd(G,4G+1)=1`.  Also `gcd(W,D)=1`, while
`gcd(W,F)>=q`.  Thus the two defects remain fixed at 3 and 1 while the
overlap grows with `q`; the payment `D` grows to make (1) possible.

The current row can genuinely be simple prime.  Write `k=3l+1`.  Then

\[
 X=24q^2l+(8q^2-6q-1).
\]

The two coefficients are coprime: the constant is odd, is `-1 mod q`, and
is `1 mod 3`.  Dirichlet's theorem therefore supplies infinitely many `l`
for which `X` is prime.  This is a local adjacent-cut family, not a family of
complete unitary perfect numbers.  It proves that the local identities,
reducedness, disjoint current-row support and the prime-power row condition
do not uniformly bound overlap.  A global argument must charge the growing
`D` or control the eventual repeated receiver exponent.

For `q=5,k=4`, the first finite control is

```text
F/O = 1115/2233,  d=3
X = 769,          X+1 = 2*5*77
G/P = 5575/22301, f=1
gcd(W,F) = 5,     D=77
```

## Reproduction

Run

```sh
PYTHONDONTWRITEBYTECODE=1 python3 ten/peak-new/overlap_audit.py
```

The audit checks every displayed identity for the first prime row found for
each of the 23 primes `5<=q<100`.  The Dirichlet argument, the valuation
ledger (6), and the asymptotic interpretation are paper proofs rather than
finite computations.

## What would complete this route

An additional theorem must convert the physical capacity in (6) into dyadic
cost.  Sufficient inputs would include either a sublinear bound for the
exponent of every repeated receiver carrying these packets, or a theorem
forcing a positive proportion of the novelty into distinct simple rows.
Neither follows from the adjacent-cut equations, the collision estimate, or
the exact-once seed mass currently available.
