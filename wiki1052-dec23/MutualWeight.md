# A uniform loss on every pair of reciprocating odd prime powers

Let p,q be distinct odd primes, X,Y positive powers of p,q respectively.
Choose nontrivial powers D of p and F of q with

    D | X,    D | Y+1,    F | Y,    F | X+1.

Then with absolute implied constant

    log(DF) ≤ (11/19) log(XY) + O(1).                              (1)

There is no requirement that either power be supplied in full.
In a unitary perfect number, even a collection of vertex-disjoint
mutual pairs with unbounded cardinality therefore spends at least
(8/19−o(1)) of its total log height on inputs other than the two
chosen payments in each pair, as that height grows. The O(1) errors
sum to lower order since the product of k distinct primes exceeds k!.
When one edge is whole, [QuarterReturn](QuarterReturn.md) gives
a separate pointwise restriction on the other edge.

## Integer relations

Orient so X≥Y. Put

    U=X/D,    V=Y/F,    B=(Y+1)/D,    C=(X+1)/F,
    T=(X+Y+1)/(DF).

The positive ratio T is integral since D and F are coprime.
In particular

    TF=U+B,     TD=V+C,     UV+BV+T=TBD.                           (2)

Thus gcd(D,U) divides BV+T. B and C are even.

For readability take any sequence DF→∞, passing to limits of
logarithms divided by log(DF). Use lower-case a,b,c,d,t for the
limits of D,F,U,V,T and β for B. To show (1) first suppose

    c+d ≤ 5/7+δ,       0≤δ<1/77.

These limits exist on a subsequence under a bounded log(XY)/log(DF).
We prove impossibility, then explain the bounded error at the endpoint.

We have a+b=1, c=b+t, d≥a−b, β=b+d−a and C has limit a+t.
Consequently

    d≤a−2/7+δ−t,        a,b≥2/7−δ+t,
    min(a,c) ≤ max(b+2d−a,t) ≤ 3/7+2δ−2t.                          (3)

Indeed min(a,c)>t, so the divisibility in (2) forces
min(a,c)≤b+2d−a≤3/7+2δ−2t. We have two cases.

## Case A. a≤3/7+2δ−2t

Modulo C we have TD≡V and X≡−1. Write X/D³ as a ratio
of powers of p in lowest terms. On multiplying through we get

    C | (X/g)V³ + (D³/g)T³,         g=gcd(X,D³).

Thus, writing z₊=max(0,z),

    a+t ≤ max(3d+(1+t−3a)₊, 3t+(3a−1−t)₊).

The second term is too small since 2t<a and 2a+t<1 by (3)
and the case bound. If 1+t≥3a the first term is at most
1/7+3δ−2t<a+t. Hence 3d≥a+t and

    a≥3/7−3δ/2+2t,         d≥1/7−δ/2+t.

Now U>D. Let W=U/D, R=(T+BV)/D, positive integers by (2).
Their limits w,r satisfy

    1/7−4δ+5t ≤ w=1−2a+t ≤ 1/7+3δ−3t,
    r=b+2d−2a ≤ b−4/7+2δ−2t ≤ 7δ/2−4t.

Here b+2d−a≥a>t by (2). In particular D is divisible by W,
and F by V, as a>w and b>d. From (2) we have

    TB=WV+R,      TRD=WV²+RV+T²,
    T² R F = (WV+R)² + T² W.

The last identity gives a positive integer H=(R²+T² W)/V.
Its limit h=max(2r,2t+w)−d is at most 7δ/2−2t
(using 2r≤7δ−8t≤2t+w). But W divides RV+T². Multiplying
by H shows W divides R³+HT², so

    w ≤ max(3r,h+2t).

This is impossible. Indeed w≥1/7−4δ>7δ/2 and

    w−3r ≥ a−2/7−6δ+7t ≥ 1/7−15δ/2+9t > 0.

## Case B. c≤3/7+2δ−2t, so b≤3/7+2δ−3t

Modulo F we have U≡−B and X≡−1. Thus

    F | (X/g)B³ − U³/g,         g=gcd(X,U³).

This integer is nonzero by parity. It gives

    b ≤ max(3β+(1−3b−2t)₊, (3b+2t−1)₊).

The second term is too small since 2b+2t<1. If 1≥3b+2t the
first term is at most 1/7+3δ−5t<b. Thus β≥b/3, giving

    b≥3/7−3δ/2+3t/2.

Here D>U. Let W=D/U and R=(T+BV)/U, again positive integers.
We have

    1/7−4δ+5t ≤ w=a−b−t ≤ 1/7+3δ−4t,
    r=2d−a−t ≤ a−4/7+2δ−3t ≤ 7δ/2−9t/2.

Thus c>2w, so W² divides U. From (2),

    V+R=TBW,      RU=T+TB²W−RB.

Consequently H=(RB−T)/W is integral, positive for large DF
since β≥b/3>t. Its limit is

    h=r+β−w=3d−3a+2b ≤ 2b−6/7+3δ−3t ≤ 7δ−9t.

Using RB=WH+T in the second identity yields

    R³ U/W = T(WH+T)²−HR².

In particular W divides T³−HR². If this difference is nonzero
on a subsequence then

    1/7−4δ ≤ w ≤ max(3t,h+2r) ≤ 7δ,

where h+2r≤7δ−9t uses the bounds in terms of a,b before
substituting their individual endpoints. Here 3t≤7δ follows
by combining the two bounds on b. This is impossible.

If T³=HR², cancel W again. Then gcd(W,U/W²) divides 2HT².
But min(w,c−2w)≥1/7−15δ/2, while h+2t≤7δ. To handle
δ near 1/77 use the sharper correlated bounds

    c−2w=5b−2+3t,       h+2t ≤ 2b−6/7+3δ−t.

Their difference is at least 1/7−15δ/2+4t>0 by the lower
bound on b. Also w>7δ. This final contradiction proves the claim.

## Uniformity

The proof gives more than a limiting coefficient. In unnormalised
logs every displayed linear comparison holds with bounded absolute
error, by max(log x,log y)≤log(x+y)≤max(log x,log y)+log 2 and
X≤TDF≤3X. In particular write L=log(DF), take
δL=max(0,log(UV)−5L/7) and replace every constant term in
the normalised comparisons by that constant times L. Under
δ≤1/77 all strict branch choices above have a fixed positive
margin times L except comparisons of w with 7δ. In Case A the possible tie
in bounding h costs only O(1). In Case B either final contradiction
gives L/7≤11δL+O(1). Thus in either case

    log(UV) ≥ (5/7+1/77)L−O(1)=(8/11)L−O(1),

which is (1). Bounded DF is harmless.

[Arithmetic checks](check_mutual_weight.py) and [output](mutual_weight.log)
verify ten symbolic identities and finite divisibility tests. They
do not establish the asymptotic comparisons.

## A stronger bound for the part matched in both directions

With the same notation,

    2 min(log D,log F) ≤ (6/11) log(XY) + O(1).                   (4)

There is a shorter proof of this estimate. Use unnormalised logs
a,b,c,d,t for D,F,U,V,T and write L=a+b, x=b−L/2, m=min(a,c).
As before c=b+t+O(1). We need

    c+d ≥ 5L/6−(11/3)|x|−O(1).

We may assume d≤b since otherwise c+d≥2b−O(1) suffices.
Put P=gcd(D,U), W=DU/P², R=(T+BV)/P. These are integers by (2),
and log P=m because D,U are powers of the same prime. Reducing
modulo V gives

    R²+T² W ≡ 0 mod V.

Indeed V divides F, so clearing P² (coprime to V) gives
(T+BV)²+T²DU≡T²(1+X)≡0 mod V.

If m≤t then a≤t+O(1) or b=O(1), so c+d≥L−O(1) or the
target is trivial. Otherwise we may assume m>t+log 2, using
the same argument within log 2 of equality. Thus BV≥P/2 by
P|T+BV. Consequently

    log R=2x+2d−m+O(1),     log W=|2x+t|+O(1),
    d≥m/2−x−O(1),
    d≤max(4x+4d−2m, 2t+|2x+t|)+O(1).

In the first branch d≥(2m−4x)/3−O(1). Since m≥L/2−|x|−O(1)
and c≥L/2+x−O(1), this suffices. In the second branch
3t≥d−2|x|−O(1), so

    c+d ≥ L/2+x+4d/3−2|x|/3−O(1)
        ≥ 5L/6−x/3−4|x|/3−O(1),

also sufficient. This proves (4).

For a unitary perfect n choose any set G of odd prime divisors at
the [square-root threshold](HighCutElementary.md) there, allowing
the same finite exceptions. Put E=Σ_{p in G} e_p log p and let
M_pq=ν_q(p^e_p+1) log q. Then even with overlaps,

    Σ_{p,q in G} min(M_pq,M_qp) ≤ (6/11+o(1)) E.

Indeed delete all but one largest internal supplier per target.
The deleted total is o(E) by the elementary single-supplier result,
so the ordered sum loses at most twice that. Surviving mutual
pairs are vertex-disjoint. Apply (4) and sum as above. The
remaining flow can still pass through cycles of length ≥3 or
outside G.
