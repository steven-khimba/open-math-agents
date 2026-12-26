# A pointwise logarithmic gap from binary prime-power layers

For unitary perfect n let a=v₂(n), b=v₃(n), E=a log 2+b log 3→∞,
Δ=log n−2E. Define D=1 for even a, and otherwise

    D = ∏_{ℓ² || a, ℓ≡5 mod 9} ℓ       (prime ℓ).

Then unconditionally

    Δ ≥ log E − log D − o(log E) ≥ (1/2−o(1)) log E.              (1)

In fact the loss log D can be removed unless a is exactly the
square of a prime ℓ≡5 mod 9. See the mixed layers below. This
estimate requires no order hypothesis, Matveev or Vojta. The same
proof forces a quadratic cost for large multiplicities in a.

## Reduction to odd b

It suffices to treat Δ≤2 log E. With Z_q the part of q^f+1
coprime to 6 for f=v_q(n), taking parts coprime to 6 gives

    T=Σ_{q>3, q|n} log Z_q=Δ+O(log E).

Repeated q>3 have total log height O(T+1) by lifting as in
[SparseNumbers](SparseNumbers.md). Simple q>3 outside the factors
of the present rows 2^a+1 and 3^b+1 also have total log height
at most T. If b is even (including absent), all remaining simple
q pay at most two binary copies each. In fact 2 has odd order at
q≡7 mod 8, and for b positive even, q|3^b+1 implies q≡1 mod 4.
There are o(E) such q by the factorial bound. Thus a=o(E).
This excludes b=0, and otherwise contradicts the elementary
[SelfProfile (2)](SelfProfile.md) for b∼E/log 3.

For odd b the same bound on binary copies from 2^a+1 gives
a log 2≤b log 3+o(E). Conversely each q>3 dividing 3^b+1
is 1 mod 3 by quadratic reciprocity, hence cannot supply 3.
Thus b log 3≤a log 2+o(E). If 3|a, all binary factors q>3
with 3 dividing ord_q(2)/2 are 1 mod 3 too, so the eligible
ones divide 2^(a/3)+1. This contradicts balance. We therefore
have 3∤a, T=Δ+O(1) and log a=log E+O(1).

## One primitive layer

Put w=v₂(a), x=2^(2^w). For each odd prime ℓ^J || a, define

    F_j=(x^(ℓ^j)+1)/(x^(ℓ^(j−1))+1),    1≤j≤J.

First suppose ℓ∤x+1. Every q|F_j has ord_q(2)=2·2^w ℓ^j
by lifting, so these layers have disjoint prime supports, all
above 3. Write d=2^w ℓ^j and q+1=2^t 3^h z with (z,6)=1.
We have t≤2 and

    2^(t−1) 3^h z ≡ 1 mod d.                                    (2)

Some q|F_j has h≤max(v₃(F_j−1),v₃(F_j+1)), since the product
with multiplicities is ±1 modulo 3 to the minimum h.
For j=1 the maximum equals

    v₃(ℓ−1)+1      if w>0,
    v₃(ℓ−1)        if w=0 and ℓ≡1 mod 3,
    v₃(ℓ−2)        if w=0 and ℓ≡2 mod 3.

Indeed use F₁−1=x(x^(ℓ−1)−1)/(x+1) and lifting in the first
two cases. In the last use F₁+1=4(2^(ℓ−2)+1)/3.
Set c=1,1,2 respectively and m=3,1,1 respectively. Then
u=m(ℓ−c)/3^h is a positive integer. By (2),

    u + mc 2^(t−1) z ≡ 0 mod ℓ.

If h≤1, (2) directly gives z≥ℓ/6. If h≥2 then u≤ℓ/3,
so again z≫ℓ. This exploits the actual residue, avoiding the
loss when ℓ−c has a large power of 3.

## Higher layers

When w>0 or ℓ≡1 mod 3 the same valuation of F_j−1 as for
j=1 holds by lifting, since 3∤ℓ. Thus some q gives z≫ℓ^(j−1)
by (2). In particular for J≥2 the first and last layers together
give log product at least J log ℓ−O(1).

For w=0, ℓ≡2 mod 3, write F_j=P(y_j) where
P(Y)=1+Y+⋯+Y^(ℓ−1), y_j=(−2)^(ℓ^(j−1)).
Here F_j≡−1 mod 3, P'(1)=ℓ(ℓ−1)/2 is a unit mod 3 and
v₃(y_{j+1}−y_j)=1 by lifting. The divided difference therefore
gives v₃(F_{j+1}−F_j)=1. At least one layer in each adjacent
pair admits h≤1. For J≥3 take the pair J−1,J and the separate
first layer. Together these again give J log ℓ−O(1).

When J=2, y₂≡1−3ℓ mod 9 and

    F₂≡ℓ−3ℓ²(ℓ−1)/2≡ℓ+3 mod 9.

Hence h≤1 is available in layer two unless ℓ≡5 mod 9.
In that exceptional case we retain just the first layer.
More generally, using the first layer and all disjoint pairs
(J−1,J),(J−3,J−2),… with smaller index ≥2 gives at least
(1+floor((J−1)²/4)) log ℓ−O(J) in every case (a weaker
quadratic estimate suffices here).

## Dyadic part and repeated recipients

For w>0 the separate layer x+1 has half-order 2^w.
Here v₃(x+2)=1+v₃(2^w−1)=O(log(w+1)), by lifting twice.
Thus some q|x+1 has log z≥w log 2−O(log(w+1)) by (2)
with d=2^w. For ℓ|x+1 previously omitted, lifting gives
f=v_ℓ(n)≥J+1. Such a prime may coincide with this last q.

For every q>3, with z the part of q+1 coprime to 6,

    Z_q ≥ q^(f−1) z/(4f).

For odd f the removed part is at most f(q+1)/z by lifting.
For even f use Z_q=(q^f+1)/2. At f=1 there is exact equality
Z_q=z in the definition. Thus a repeated ℓ|x+1 supplies both
its z and J log ℓ−O(log(J+1)) in extra log weight, since
q^(f−1)/f increases. For the other selected primes we lose
at most a constant each. Summing the linear estimates gives

    T ≥ log a−log D−O(1+log τ(a)),

where τ is the divisor count. Since log τ(a)=o(log a), this
proves (1). For the quadratic version the omitted ℓ|x+1
are only charged linearly here, so the quadratic assertion
concerns ℓ∤x+1.


## Mixed layers remove every loss except an isolated square

Suppose a is odd and p,ℓ are distinct prime divisors with
ℓ≡2 mod 3. Let P be the geometric sum of length ℓ as above.
The mixed factor is

    C=Φ_{2ℓp}(2)=P((−2)^p)/P(−2).

As both inputs are 1 mod 3 and the derivative is a unit,
C≡1 mod 3 and v₃(C−1)=1+v₃(p−1) by lifting. Thus there
is a q|C with h≤1+v₃(p−1). If it has full order 2ℓp,
(2) gives z≥ℓp/(6·3^v₃(p−1)). This is at least ℓ/6,
and at least ℓp/6 if p≡2 mod 3.

Otherwise q is the larger of ℓ,p and occurs just once in C.
Indeed by lifting it divides the singleton layer of the smaller
prime and is repeated in 2^a+1. The extra copy supplies at least
log q−O(1) beyond any singleton z already charged. Since q is
the larger prime, this suffices for log ℓ−O(1). If both ℓ,p
are exceptional squares, q²|a gives at least two extra copies
by lifting, hence at least log(ℓp)−O(1). Different mixed pairs
cannot require the same imprimitive q since ord_q(2)/2 determines
its smaller partner.

When D has one prime and a has another prime, take that pair.
When D has at least two primes, use a star centred on one of
them, with all others as leaves. Each edge pays for both ends,
so together they recover log D with O(ω(a)) error. The full-order
primes are disjoint from all previous layers by order. This proves
the strengthened assertion, leaving only a=ℓ², ℓ≡5 mod 9.

## The remaining square must pass two independent tests

Fix 0<δ<1/2. If Δ≤(1−δ)log E along an unbounded sequence,
eventually a=ℓ² as above. Write D₂=ord_{ℓ²}(3), V=v₃(F₂+1).
Then

    D₂ ≤ ℓ^(1−2δ+o(1)),       3^V ≫ ℓ^(1+2δ).                  (3)

In particular 3^(ℓ−1)≡1 mod ℓ². The first test uses Matveev,
whereas the second test is elementary.

Indeed the first layer costs log ℓ−O(1). The total log Z_q
in the second layer is thus at most (1−2δ)log ℓ+O(1).
Every such q is simple, since a repeated q costs at least
log q−O(1) and q≥2ℓ²+1. A prime with h≤V has z≥ℓ²/(2·3^V)
by (2), proving the second test.

For the first apply the [prefix inequality (5)](PrimeReturn.md)
to d=ℓ² at cutoff U=min(D₂,ℓ) in binary logs. The number m
of second-layer primes with log₂ q<U satisfies

    log U ≤ O(log log ℓ)+m(log log ℓ+O(1)).

Within this prefix, t and z determine h uniquely by (2), since
0≤h<U. Thus each z occurs at most twice. The sum of log z
is at least m log m−O(m) by factorial growth. The second-layer
budget implies m≤(1−2δ+o(1))log ℓ/log log ℓ. This proves (3),
since the bound is strictly below ℓ on the exponent scale.
The kernel of reduction modulo ℓ has order ℓ, so D₂<ℓ forces
D₂=ord_ℓ(3), giving the stated prime-square congruence.

For the elementary test put

    G(u)=((−2)^(u²)+(−2)^u−2)/3.

For u=ℓ we have v₃(G(u))=V by lifting. On u≡2 mod 3,
G(u)≡0 mod 3, and for k≥1 and i=0,1,2,

    G(u+i·3^k) ≡ G(u)−(2u+1)i·3^k ≡ G(u)+i·3^k mod 3^(k+1).

This follows by expanding (1−3)^(i·3^k) modulo 3^(k+2)
and similarly for the change in u². Hence there is exactly
one representative u_k in this class modulo 3^k with G=0
modulo 3^k. For two increasing exceptional primes ℓ<ℓ′
in (3), their difference is divisible by 3^min(V,V′), so
ℓ′−ℓ ≫ ℓ^(1+2δ). This gives at most O_δ(log log X) distinct
exceptional binary exponents up to X, apart from bounded cases.

[Exact lifting](check_square_lift.py) in the first 1024 digits
[finds](square_lift.log) only four digit positions with
3^k≥243 u_k. Each representative there fails Fermat's base-2
test. Thus for prime ℓ<3^1019 in this class, 3^V<243ℓ.
Indeed otherwise k=ceil(log₃(243ℓ))≤1024 gives u_k=ℓ.
This finite computation does not exclude larger exceptions.

[Local checks](check_binary_log_gap.py) and [output](binary_log_gap.log)
also cover the prime layers, the mixed valuation and reconstruction
of all five known examples. They do not certify the asymptotics.
