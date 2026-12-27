# The original core must supply a second large factor

In the setting of [Global136](Global136.md), any zero requires

    n > (3/16) 2^(5a−3β).                                      (1)

Thus under n≤8^a, one must have 3β≥2a−2. Here β counts binary
output exponents outside E, not rows. For full coverage (β=0)
and a≥6 one has the stronger necessary bounds

    v=1      n > 2^(5a+7),
    v≥2      n > 2^(8a−3).                                    (2)

These exclude zeros of the nested evaluation, not unitary perfect
numbers. No bound n≤8^a is assumed in the proof.

## Counting the original core

Keep the notation of [Power135](Power135.md) and [Global136](Global136.md).
Write c₂=ν₂(V(C))≥1. At a zero put

    h=gcd(g,Z^j),   W=Z^j/h,   M=W/gcd(W,H).

The upper path P receives Y from F and W from C and the sources
outside E combined. The latter external sources pay a divisor of H
into P. Thus M divides the payment from C to P. Also

    (r/g)^j / h divides M,

because Z=Y(r/g), gcd(g,Y)=1 and H is coprime to r. For fixed cuts
W and M grow by divisibility as j increases. This follows at each
prime by subtracting fixed valuations with a floor at zero.

The product of successors over C contains 2^c₂ M. The product over
P exceeds U(P)=YW, the product over F contains A₀Y, and the remaining
odd successors contain 2^β. Odd successors together have product
less than twice the odd part of n. Hence

    n > 2^(a+β+c₂−1) A₀ Y² W M.                               (3)

This test can be used at j=2^v to cover all possible degrees.
Since h≤g≤Δ<A₀Y, using M≥1 or M≥W/H gives respectively

    n > 2^(a+β) Y Z^j,
    n > 2^(a+β) Z^(2j)/(H A₀).                               (4)

## Uniform exponents

If v=1 then F is a single row, Δ=g=h=1. Use W≥Z² and M≥r²
in (3) to give n>2^(a+β) A₀ Z⁴. Here Z>K≥2^u and u=a−β.
If v=2 use the first bound of (4) and u=a−β−1, Y≥3.
For v≥3 use the same bound and u 2^v≥4(u+v−1)=4(a−β).
Indeed this holds at v=3 for u≥2 and doubling the left side adds
at least four. These prove (1).

## Full coverage

Now r=2^a−1, H≤2^a+1, A₀=2^v and K=2^u. For v=1 one has
Z≥3(2^a−1), so the preceding fourth-power bound gives the first
line of (2) since 162(63/64)^4>128.

For v=2 a single lower row has g=1. If there are two, each block
is 1 modulo four. Their distinct sizes are at least 5 and 9 in
increasing order. Hence their abundance is at most 4/3, giving
Δ≤V(F)/4=Y. In both cases g≤Y, and equality is impossible since
g is coprime to Y>1. Thus Z>r and Z≥2^a. Apply the second bound
of (4) with H A₀<2^(a+3).

For v≥3 the second bound in (4) gives n>2^(2u·2^v−v−1).
The exponent is at least 8a−3 since a=u+v−1. For v=3 this
uses u≥4, and for v≥4 it holds already at u=2, v=4 and the
margin increases in either variable. This finishes (2).

## Checks and limitations

Run `python3 check_core137.py` with SymPy. On all 624 equal-valuation
pairs the [replay](core137.log) verifies the actual core payment
divisibility using the actual F to P payment, then separately tests
(3) with the hypothetical forced inputs. It excludes all 624 by size
alone, up from 594 with the earlier coarse bound. The twelve pairs
with full coverage have v=2,4,5. The v=1 full coverage inequality
is checked arithmetically, without a corresponding sample pair.

The next missing implication is a cut where a nonzero evaluation
must also be smaller in absolute value than its guaranteed divisor.
Large n and large β also remain possible. This is an informal lemma.
