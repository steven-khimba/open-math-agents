# Where the weight of a returning pair can go

Let r and p=2r−1 both be odd primes, with p dividing r^e+1,
e positive. In a unitary perfect number this includes every
[returning pair](OneWayPairs.md) with p simple and e=e_r.
Use natural logs. For X≤r<2X put h=log X and U=exp(h^0.01).

**Claim.** Apart from O(X/h^2.01) possible r in this band, uniformly
in every admissible e, all but O(U^(−1) e log r) of the logarithmic
weight of r^e+1 goes to odd prime powers s^f, f=ν_s(r^e+1), satisfying

    s > X/h²,        and either s > X U or f > U.                 (1)

If 2s−1 is also prime we can require s > X/h instead of X/h².
For s≤XU in (1) one can further require

    r^(s−1) ≡ 1 mod s^floor(U),     gcd(r−1,s−1) ≥ √X U^4.       (2)

The exception set depends only on X. Its reciprocal tail on dyadic
bands above T is O((log T)^(−1.01)), smaller than the O(1/log T)
prime-pair sieve scale. There is no lower bound assumed for the
number of pairs. These are asymptotic statements with no numerical
cutoff claimed at twenty billion.

Thus for typical sources, transfers within a comparable size range
need very high prime-power divisibility, even when e is chosen
adversarially. Below X/h² even this mechanism carries negligible
weight. The proof does not rule out cycles using comparable bases,
or small sets carrying disproportionately large exponents.

## The order forced by the partner

Write D=ord_p(2)/2. Since 2r≡1 mod p, D is integral, D divides
r−1 and e/D is odd. We show that outside the stated exceptions

    D > √X U^8.                                                  (3)

If D<√X/U^8, count distinct p dividing the product of 2^j+1 for
j≤√X/U^8. Taking logs gives O(X/(h U^16)) possibilities.
The middle range requires a divisor of r−1 near √X. The following
elementary version of the multiplication table argument is adapted
to two prime conditions. For related work on one shifted prime see
[Koukoulopoulos, Divisors of shifted primes](https://arxiv.org/abs/0905.0163).

Put L=log h and let ω count distinct prime factors. For 1≤d≤X^0.6
the number of v≤2X/d with dv+1 and 2dv+1 both prime in the required
bands is

    ≪ X L²/(d h²).                                               (4)

Indeed the [quadratic upper sieve](../uniform1052/Ancestry.md#a-uniform-sieve-for-the-chain)
on v with length 2X/d has two excluded classes at each odd prime
not dividing d. The missing factors cost at most
O((d/φ(d))²)=O(L²), by Mertens up to h and the bound
ω(d)≤log d/log 2 above h. The square-root remainder is absorbed.

The sum of 2^ω(r−1) over pairs is O(X L²/h), by bounding it by the
divisor count and counting divisors up to √(2X) twice using (4).
Thus ω(r−1)>1.5 L costs O(X L²/h^(1+1.5 log 2)).
Also discard r−1 divisible by any square b² with b>h^5,
costing O(X/h^5) by counting multiples.

If r−1=uv with √X/U^8≤u≤√X U^8 then both factors are between
√X/(2U^8) and 2√X U^8. Since gcd(u,v)≤h^5, it has o(L) distinct
prime divisors by the factorial bound. Hence at least one factor
has ω≤0.77 L. For z=0.77 and Y in this range,

    Σ_{n≤Y} z^ω(n) ≪ Y (log Y)^(z−1).

Indeed the sum weighted by 1/n is O((log Y)^z) by the Euler
product. For the sum weighted by log n, expand log n over prime
powers q^j dividing n, use z^ω(q^j m)≤z^ω(m), and sum log q
over q^j≤Y/m using Chebyshev. Divide by half log Y above √Y and
bound the smaller integers trivially. Consequently the sum of
1/u over the low-ω possibilities for that factor is

    ≪ h^0.01 h^(−1+z−z log z)

by dyadic summation. Apply (4) with d that factor. Since
1−z+z log z>0.028 and 1.5 log 2>1.039, all exceptions fit
within O(X/h^2.01). This proves (3).

## Retaining divisors of the forced order

Discard r for which Σ_{g|r−1, g>U²} 1/g > 1/U.
Summing first over g and counting multiples bounds their number
by O(X/U). For each odd prime s dividing r^e+1 put

    d=ord_s(r)/2,        g=D/gcd(D,d).

Then d|e with odd quotient, g|r−1 and g divides e/d. For fixed g,
r^d+1 divides r^(e/g)+1 because (e/g)/d is odd. The full powers
s^ν_s(r^d+1) for this g therefore cost at most 2(e/g) log r in
total. Extra copies from lifting have combined weight at most
log e since their product divides e. For the whole argument
discard every s with g>U², including lifted copies. The factor at
two costs at most log(r+1). All these losses are O(e log r/U)
using (3).

For the remaining primes, D/g divides both r−1 and s−1, giving
gcd(r−1,s−1)>√X U^6. At fixed g≤U², at most X U g/D possible
s≤XU occur by spacing. Summing over g gives O(X U^5/D).
Even all payments with f≤2U in this range together cost at most

    O(X U^6 h/D) = O(e log r/U^10).

Discard these. For remaining s≤XU discard also the primes where
ν_s(r^d+1)<floor(U). At least half the copies at each such prime
are lifted, so this costs at most 2 log e. As 2d divides s−1,
the asserted high congruence now holds.

## Few sources can meet the high congruence at the same prime

At a fixed remaining s≤XU, put K=floor(U) and J=floor(K/4).
We have s>√X and (2X)^J<s^K for large X. If m distinct source
primes r in the band satisfy (2), all products of at most J
such primes with repetition are distinct integers below s^K.
They are roots of x^(s−1)=1 modulo s^K, so there are at most
s−1 of them. In particular

    binom(m+J,m) ≤ s−1.

This gives m≤4 h^0.99 for large X by testing m=ceil(4 h^0.99)
and using (J/m)^m. Thus all primes s≤X/h² together can affect
only O(X/h^2.01) sources by Chebyshev. The same holds for
s≤X/h with 2s−1 prime by the two-prime sieve. Discard these
sources. This proves (1) and (2).

The finite [checks](check_pair_flow.py) test the order projection,
lifting, grouping, and small versions of the root count. They do
not establish the asymptotic estimates.

## Collective obstruction even with long cycles

In a unitary perfect n choose any nonempty collection G of the
nonexceptional returning bases above T (using dyadic bands).
Write H_r=e_r log r, t_r=log r, and w_rs=ν_s(r^e_r+1) log s.
Let I_r be the log weight into r from outside G, including 2.
Let B_r be the log weight from r to members s of G with s≤XU
which satisfy (1),(2) and f>U. Then uniformly as T grows,

    Σ_{r∈G} I_r/t_r ≥ (1/3) Σ_{r∈G} (H_r−B_r)/t_r^1.99
                         − o(Σ_{r∈G} H_r/t_r^1.99).              (5)

The internal edges may contain arbitrary cycles. In particular
if external inputs have negligible weight at the scale on the
right, the weighted fraction carried by the high congruences must
tend to one.

To prove this, use the incoming valuation equation to write the
left side as the sum over r of H_r/t_r−Σ_{s∈G} w_rs/t_s.
All outgoing weight, including the binary payment, sums to
H_r+log(1+r^(−e_r)). On subtracting the latter error divided by
t_r, each transfer outside G contributes its weight times 1/t_r.
Internal transfers contribute their weight times 1/t_r−1/t_s.
For s>XU the latter difference is at least 1/(3t_r^1.99) for
large T, since t_s≥h+h^0.01 and t_r≤h+log 2. For the B_r terms
the possible negative part is O(log(t_r)/t_r²)=o(t_r^(−1.99))
by s>X/h. The discarded transfers have total weight O(H_r/U)
and 1/t_s is bounded. The sum of these errors, including the
abundance correction, gives the uniform little-oh in (5).

For a narrow collection with log(max G/min G)≤(log T)^0.01/2,
the simpler unweighted inequality

    Σ I_r ≥ Σ (H_r−B_r) − O(exp(−(log T)^0.01/2) Σ H_r)

follows directly because no internal edge can have s>XU.
Both bounds count outside suppliers of any kind, including other
returning bases that were exceptional or omitted.
