# A uniform 11/14 coefficient from the two remaining tails

Let n be unitary perfect. Write a=v₂(n), b=v₃(n), E=a log 2+b log 3
and Δ=log n−2E, with natural logs. Then as E→∞,

    Δ ≥ (11/14−o(1)) log E.                                     (1)

This improves [StrictThreeQuarters](StrictThreeQuarters.md).
It uses the classical p-adic Subspace Theorem and needs neither
Yu's estimate nor abc or Vojta. There is no effective size cutoff.

## A comparison rule

For a positive rational X/Y in lowest terms let cost(X/Y) be
the part of XY coprime to 6. Write p for a prime tending to
infinity. If X,Y are at most polynomial in p and X/Y tends to 1
without being equal to 1, then

    |X/Y−1| cost(X/Y) ≥ p^(−o(1)).                              (2)

Otherwise on a subsequence apply [Schlickewei's theorem, Bilu 2.3](https://arxiv.org/pdf/0907.2098#page=4)
with X−Y,Y at infinity and X,Y at 2 and 3. Their product of
absolute values is |X−Y|/X times cost(X/Y), bounded above by a
fixed negative power of p. Only finitely many ratios can occur,
a contradiction. We use submultiplicativity of cost throughout.

## Set-up

Suppose along a sequence Δ/log E stays below 11/14 by a fixed
positive amount. Use [SecondDeficiency](SecondDeficiency.md)
through the proof that N≥1. Its preliminary reduction applies
since our coefficient is strictly below one, and that proof
only requires B=o(p). Recall the exact notation.

    a=p²,   b∼p² log 2/log 3,   both p and b prime,
    q₀=2kp+1,  q₁=2jp+1,  q₁+1=2u·3^h with 3∤u,
    P=product of the parts coprime to 6 of q+1 for all seeds q≠q₀,
    B=kP,   K=Pq₀−A=2^x 3^y,   A>0,   Aj=B+N,
    H=A(q₁+1)−Pq₀=2pN+2A−P≥p.

Here q₁ is the smallest binary seed after omitting q₀. We have
A,j≪B, B≪exp(Δ)/p, E≍p². In particular H∼2pN.
Write q₂ for the next binary seed if present and Q for the first
ternary seed. The missing log abundance after R q₀ q₁ is

    −log(1−H/(Pq₀q₁)) ≍ N/(pBj).

Indeed H/(Pq₀q₁)≪1/p since N<Aj≪B. The two tails are bounded
by twice their respective first reciprocals by geometric spacing,
and 2^a,3^b contribute exponentially little. Thus pN≪B(u+j)
using q₂≫pj·p/u and Q≫p². Set W=B²/p and ρ=B/u. Then

    1 ≤ N ≪ W (so W≫1),   1/2 ≤ ρ,    W⁴/B = B^7/p^4 ≤ p^(−η)          (3)

for some fixed η>0, since B≪exp(Δ)/p. Here 2ρ is integral
as u divides 2P. Also Aj∼B and K=2pB(1+O(1/p)).

If q₂ exists, write q₂+1=2v·3^(h+d). Then

    v·3^d=u+tp,       d,t positive integers,       v≤4ρ.

These facts follow from the ordering and cofactor product in
SecondDeficiency. Pass to a subsequence on which the proportion
of missing log abundance from the binary tail has a limit.

## Case 1. The binary tail provides a positive fraction

In this case q₂≍pjB/N. Thus t≍Bu/(pN)=W/(ρN).
In particular ρ≪W, u≫B/W and t≪W. Put

    U=v·3^(d−h)=u(u+tp)/(jp+1) ≍ tu/j.

As in StrictThreeQuarters the following identities are exact.

    c=(u²−U)/p=jU−tu,       ju−t=c·3^h,
    j² U=tc·3^h+jc+t².                                          (4)

We have U/u²≪t/(ju)≪B/p=o(1), so c is positive.
We have c≤W/ρ².

In fact j/W→∞. Otherwise along a subsequence j≪W, so

    3^(d−h)=U/v ≫ Bt/(ρ²j),      3^h ≫ p/B=B/W.

Both dominate jc+t². For the first bound observe that

    (jc+t²)ρ²j/t ≤ j²W/t + tρ²j ≪ W³

since ρt≪W. For the second use jc+t²≪W². Hence d>h and
U,c are integers. The last identity in (4) makes jc+t² divisible
by 3^min(d−h,h), impossible.

The crucial cancellation now follows from

    j(At−ρU)=Nt−ρc=O(W/ρ).

If d≥h a nonzero left side has magnitude at least j/2. If d<h
it has magnitude at least jU/(2v)≫tu/v≫B/ρ², also too large.
Hence At=ρU and Nt=ρc.

Take C=4ρ² c(v/t)³=4ρNv³/t². The identities

    C·3^(3d)/(2pB)²=(1−U/u²)(1+u/(pt))³,
    K²/(2pB)²=1+O(1/p)

give a strictly positive difference C·3^(3d)/K²−1 of size
comparable to N/B. Indeed u/(pt)≍N/B, and the ratio of
U/u² to this term is O(t²p/(ju²))=O(W/(jN²))=o(1).
But the cost multiplied by the difference is at most a constant
times

    ρNv³t² N/B ≪ ρ²W²/B ≪ W⁴/B,

using vt≪W/N. This contradicts (2) by (3). All heights are
polynomial by the displayed formulas, including 3^d=(u+tp)/v.

## Case 2. The binary tail supplies a vanishing fraction

Now Q≍pjB/N and Q≫p², so AN≪W since Aj∼B. We first show

    ρ ≤ AN p^o(1) ≪ W p^o(1).                                  (5)

Indeed K/(2Au·3^h)=1−(H+A)/[A(q₁+1)]. The error is positive
in magnitude and ≍N/B. The cost is at most Au, so (2) gives (5).
Thus P≥u/2≫B p^(−o(1))/W, in particular P>2A.

We need a quantitative bound on the negligible binary tail.
If absent there is nothing to prove about its contribution. Otherwise
its proportion of the missing log abundance is comparable to

    Bu/(Npt)=W/(Nρt).

We claim this is at most O(WA/(ρB)). Indeed

    At/(ρU) = (1+N/B+A/(pB))/(1+u/(pt)),   U=v·3^(d−h).

The vanishing fraction hypothesis is precisely u/(pt)=o(N/B).
Thus this ratio exceeds one by (1+o(1))N/B. In particular

    0 < At−ρU ≪ Nt/j.

If d<h then the difference is at least U/(2v)≫tu/(jv),
implying u≪Nv. This contradicts B=uρ and Nvρ≪W³ p^o(1).
Here U≍tu/j follows directly from u(u+tp)/(jp+1).
Thus d≥h and the difference is at least 1/2, proving
t≫j/N and the claim.

All ternary seeds after Q contribute O(P/b) relative to 1/Q
by the geometric ratio estimate. This is O(WA/(ρB)) since
Pρ≪B² and b≍p². Put T=Pq₀q₁/H. Then

    1 < (Q+1)/T ≤ 1+O(WA/(ρB)).                               (6)

Indeed log abundance remaining after Q is
log((1−1/(Q+1))/(1−1/T)), strictly positive and at most
O(WA/(ρBT)) by the two tail estimates and the exponentially
small terms. Exponentiating gives (6).

Finally put D=ρK²/(2A²N3^h). Substituting jp+1=u·3^h gives

    T/D = (1+N/B)² (2pN/H) (1+O(1/p)).

The factor written as 1+O(1/p) is exactly

    [Pq₀/(2pB)] [2pB/K]² [q₁/(2jp)] [(jp+1)/(jp)].

Here H<2pN since P>2A. Thus T/D>1 since N/B≫1/p,
and T/D=1+O(W/B) since N≪W and P/p≤B/p=W/B.
By (6) the ratio (Q+1)/D exceeds one by at most
O((W/B)(1+A/ρ)). If z is the odd part of Q+1 then z divides
2ρ, since the factors stripped from q₁+1 and Q+1 multiply
into P. In particular cost(z/ρ)≤2ρ, so

    cost((Q+1)/D) ≪ A² N ρ ≤ W³ p^o(1).

All heights are polynomial. The product in (2) is at most a constant times

    (W/B) A²N(ρ+A) ≤ (W⁴/B)p^o(1),

again impossible by (3). This proves (1).

The argument leaves equality at the limiting exponent and all
larger excesses unresolved. It imposes no claim of finiteness.

[Symbolic checks](check_coupled_deficiency.py) and [results](coupled_deficiency.log)
cover nine algebraic identities and the exponent conversion. They do
not verify the limiting arguments or supply an effective threshold.
