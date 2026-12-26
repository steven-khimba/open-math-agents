# Many large Mersenne primes in one successor

This adapts apocsupply's [desk notes 3191853 and 3191863](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052)
of 26 December 2026. They give a norm method and a marking argument
for n = O(8^a) with polylogarithmically many Mersenne bases of odd
exponent. Here we trade their count hypothesis for bounded active
heads and allow a larger error in size.

Let a = ν₂(n) tend to infinity through unitary perfect numbers.
Fix B ≥ 1 and 0 < δ < 1. Suppose

    log₂ n ≤ 3a + a^(1−δ),       number of active heads ≤ B.

Assume log rad(2^a+1) = a−o(a), as follows from the
[rational abc input](ArtinForest.md#inputs-and-provenance).
Then some simple prime block q dividing 2^a+1 is an active head
with log q ≫_B a, and **q+1 is divisible by ≫_{B,δ} log a / log log a
distinct Mersenne primes 2^t−1 with t > a^(1/4), each simple in n**.
No density or higher-dimensional geometric input is required.
This is a proposed paper deduction without formal verification.

## Accounting

All logs are binary. Put Y=2^a+1, U=n/(2^a Y), P the set
of prime factors of U, R=U/rad U. For an odd base p with exact
block p^e write j_p=ν₂(p^e+1), d_p=(p+1)/2^j_p, an integer by
parity and lifting. Put D=Σ_P log d_p. The sum of all j_p is a+1
and the odd parts of all odd block successors multiply to U.

Outside P, the entire block divides Y and j_p≤2, since j_p≥3
would give p≡7 mod 8 and hence odd order of two. Mark one copy
of every P prime in the product for U. At most |P| exterior rows
have marks. Unmarked exterior rows with odd part ≥256 cost at
most a quarter of its log in j_p, and the remaining unmarked
rows have bounded block size. Hence

    Σ_exterior j_p ≤ 2|P| + (log R)/4 + O(1).
    D + (3/4)log R ≤ 2|P| + a^(1−δ) + O(log(2+|P|)),

the second by expanding log U = log R + Σ_P log p and bounding
Σ_P log(1+1/p) harmonically. Each d_p=3 contributes a factor 3
to the odd successor for odd e, with at most one marked. For even
e this case means p=5. Each d_p=1 is Mersenne with distinct
index j_p, so there are O(√a) such bases. Since
(7/4)log 3 > log 5 > 2 and d_p≥5 otherwise apart from d_p=2,4 (even e and p=3,7), we get

    |P| + D + log R = O(a^ρ),        ρ=max(1/2,1−δ)<1.

## Locating a large prime

The sum of log p on P intersecting Y is O(a^ρ) by j_p≤2.
The exterior nonsimple bases have total log o(a) by the abc input.
Discard exterior simple q with q+1=2p^e for a full predecessor
block p^e, e≥2. Such p are distinct, p^e divides U and
log q≤1+2(e−1)log p, so these rows cost O(|P|+log R).
Consider the remaining exterior simple q. If q+1 is a power of two then q=3
by the order of two. If q+1=2p with p odd prime, necessarily p∈P.
For j_p≤2 these q have total log O(a^ρ). For j_p≥3 and d_p=1,
q=2^(t+1)−3 for prime t. By [the elementary pigeonhole estimate](Mass39.md#a-sparse-congruence-and-an-index-progression)
with h=1, t≪√a. Thus these q cost O(a/log a) by the prime
counting bound. For j_p≥3 and d_p>1, the block p^e is itself
an active head, since 4 divides its successor and its odd part
is divisible by d_p. There are at most B such q.

Every remaining q is an active head by the [chain definition](Core39.md).
Consequently at most 2B candidates together carry a−o(a) in log.
Take the largest q, with log q ≫_B a.

## A prime version of the norm argument

Write q+1=C ∏(d_i 2^hi−1), extracting once each distinct prime
p|q+1 with j_p≥3, taking hi=j_p and d_i=d_p. Omit from extraction
all Mersenne indices ≤a^(1/4) and all nonsimple bases. Their costs
are O(√a) and at most log R respectively, since j_p≥3 excludes p|Y.
Write b for the number extracted. C is even, and

    H=1+log C+Σ log(d_i+1) ≪ a^ρ,     a ≫ K=Σ hi ≫_B a.

Indeed extra copies cost at most log R, all primes with j_p≤2
cost at most D+2|P| for their first copies, and ν₂(q+1)≤2.
Also K≤a+1. In particular b≥1. Put J=ceil(4ba/K).
Simultaneous pigeonholing gives 1≤m≤J^b with m hi=a li+ri,
li≥0 and Σ|ri|≤K/4. We show mH ≫_B a. Suppose instead
mH=o(a) along a subsequence.

Put v=Σ max(0,−ri) and form the polynomial

    L(Z,W)=Z^v ( C ∏(d_i Z^ri W^li−1) − 1 ).

The product of L(z,w) over z^m=2 and w^m=−1 is divisible by q^m.
Indeed in the free rank m ring Z[Z]/(Z^m−2), modulo q the polynomial
W^m+1 has root Z^a, also a root of L in W. Hence the resultant
belongs to q times the ring. Taking its norm gives the assertion.
Each complex factor has log absolute value at most H+Σ|ri|/m.
A nonzero product would imply log q≤mH+K/4, impossible since
log q≥K−b−1 and b≤H.

If a factor vanishes, put t=floor(a/m), s=a−mt, ci=hi−t li,
u=Σ max(0,−ci). The integer polynomial

    F(T)=2^u ( C ∏(d_i 2^ci T^li−1) − 1 )

shares a root T=2^t w/z^a with 2^s T^m+1. Some li>0 by the
remainder bound. For li=0 the corresponding factor is a positive
constant. Thus F also has a positive real root, by continuity
from the largest positive zero of a nonconstant product factor
to infinity. It follows that F has two nonconstant integer factors,
by Gauss's lemma. Every complex root of F has modulus ≤2^(2+u),
since beyond this radius each nonconstant product factor has
modulus >1. Now ci=(ri+s li)/m gives u≤K/(4m)≤(a+1)/(4m)
while t tends to infinity. Each nonconstant integer factor evaluated
at 2^t has absolute value ≥2^(t−1), by its roots and integral leading
coefficient. But F(2^t)=2^u q, and one of the two factors must
divide 2^u since q is prime. Contradiction.

Thus (O_B(b))^b ≥ m ≫_B a/H, giving b ≫_{B,δ} log a/log log a.
In particular q is active. At most B extracted primes have d_p>1
by activity, proving the claim. This still permits one successor
with arbitrarily many large Mersenne factors. No upper bound
excluding this, or reduction to the size range, is proved.

