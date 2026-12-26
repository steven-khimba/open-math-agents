# Size with few simple odd primes

Write a=v₂(n), and use binary logarithms. Under the rational abc
inequality, along any sequence of unitary perfect numbers with
a tending to infinity,

    exactly four simple odd primes    ⇒ log n ≥ (6−o(1))a,
    exactly five simple odd primes    ⇒ log n ≥ (5−o(1))a.

A simple prime means a prime of exponent one. The input is the
[OpenAI rational inequality](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L461-L467)
or [the Alpöge–Claude rational result](https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/#4).
Only the fixed-error form is used. This is a written deduction
from those statements. It gives a size restriction on possible
infinite families.

## Separating the binary output

Write S for the primes of Y=2^a+1, X_p=p^e, H_p=log X_p,
and v_p=ν₂(X_p+1) for odd rows. We may assume log n=O(a),
since only a bounded ratio could violate the conclusion.
The number of odd rows is o(a) by multiplying distinct primes,
whose product is at least the factorial of their count.

Every seed p in S has v_p≤2. Indeed p≡7 mod 8 is impossible
since then 2 has odd order modulo p. An even exponent gives
v_p=1, and an odd exponent gives v_p=ν₂(p+1).
Thus the seed rows contribute o(a) dyadic units.

The rational abc input applied to Y gives

    Σ_(p in S) log p ≥ a−o(a).

For any nonsimple odd row H_p≥3v_p−3. For even exponents
this follows from v_p=1. For odd exponents at least three,
p≥2^v_p−1. Since Σ v_p=a+1, it follows that

    log n ≥ 6a − L − 2T − o(a),                               (1)

where L is the sum of log p at simple seeds, and T is the
total dyadic contribution of simple nonseeds. Indeed the
seed height is at least 2a−L−o(a). Off the seeds the
repeated rows supply at least a−T−o(a) units, and the
simple rows have height at least T−o(a).

By [the four-prime classification](GlobalObstruction.md),
exactly four simple primes make L and T bounded. By
[the five-prime classification](FiveSimple.md), the
only possibly growing simple prime in the five-prime
case is q. If q is a seed then L≤log Y and T=O(1).
This proves the two claims except for a nonseed q.

## The unique supplier of a large dyadic payment

Write t=ν₂(q+1), q+1=2^t D with D odd. If t≤a/2,
(1) suffices. Assume t>a/2. Then q is 3 modulo 4 and
its sole supplier is a repeated odd row p^e, since
q is neither a seed nor a factor of the four fixed
simple successors. We have e odd and at least three,
because −1 is a nonsquare modulo q. Put H=e log p,
v=ν₂(p+1) and write p^e+1=kq. In this branch

    log n ≥ 6a−2t + J − o(a),                                 (2)

where J=(1−2/e)H if p is a seed, and J=H−3v otherwise.
The seed correction counts the extra copies beyond two.
The nonseed correction replaces the dyadic estimate at
this particular row by its full height.

For e≥5 use

    p^e+(k+1)=k 2^t D.

After dividing by the common gcd g, abc bounds the
radical by 2p·k·D·(k+1)/g. Restoring g in the size
bound gives

    H ≤ H/e + 2 log k + log D + o(a).

Here the fixed-error abc estimate gives an o(a) loss
since all heights are O(a), by taking the error to zero
after passing to the limit. As H=t+log k+log D+O(1),
we have H≥2et/(e+1)−o(a)≥(5/3)t−o(a). For a seed this yields J≥t−o(a).
For a nonseed H≥5v−5 as well, so

    J ≥ (2/5)H−O(1) ≥ (2/3)t−o(a).

Also v≤a+1−t, so J≥(5/3)t−3(a−t)−o(a).
The first bound suffices in (2) up to t=3a/4, the
second from there onwards.

## The cubic supplier

If e=3 and q divides p+1 then H≥3t−O(1). For a seed
J≥t−O(1), while for a nonseed J≥3t−3(a−t)−O(1).
Both suffice in (2) for t>a/2.

Otherwise q divides p²−p+1. Write p²−p+1=Kq. Since
the four fixed simple rows cost seven units, t≤a−6.
If p is a seed, reducing this identity modulo p
and using 2^a≡−1 modulo p gives

    p | KD + 2^(a−t)(K+1).

The integer on the right is positive. Since K≤2p²/2^t
and KD≤2p²/2^t, it is at most 6p²·2^(a−2t).
Consequently log p≥2t−a−log 6. Here J=log p,
which gives the required bound in (2).

If p is a nonseed, v≤a+1−t≤t. Reducing
p²−p+1=Kq modulo 2^v gives K≡−3 modulo 2^v,
so log K≥v−2. Therefore

    H ≥ (3/2)(t+v)−O(1),
    J ≥ (3/2)(t−v)−O(1) ≥ 3t−(3/2)a−O(1).

Inserting this into (2) gives log n≥(9/2)a+t−o(a),
which is at least 5a−o(a). This completes the proof.

## Six simple primes

The same argument gives log n≥(4−o(1))a for exactly six
simple odd primes. By [the six-prime reduction](SixSimple.md),
either all simple primes are bounded or there are just two
possibly growing primes outside 3,5,7,13. If both are seeds,
T=O(1), so (1) gives at least 5a−o(a). If neither is a seed,
L=O(1) and T≤a+1, so (1) gives at least 4a−o(a).

Otherwise write p for the simple seed and q for the simple
nonseed, and t=ν₂(q+1). For t≤a/2+O(1), (1) gives the
bound since L≤a+O(1). If p supplies q, write p+1=kq
and q+1=2^tD. Then p divides KD+2^(a−t)(K+1) with
K=k, by the same seed congruence as above. The positive
integer on the right is at most 5p·2^(a−2t) for large
t, since kD≤2(p+1)/2^t and k+1≤2k. This forces
t≤a/2+O(1).

In the remaining case q has a repeated supplier and the
five-prime proof applies with an additional subtraction L
in (2). Its dyadic estimates are unchanged because the
other simple seed contributes at most two units. In the
cubic nonseed case v≤a+1−t still holds, so if t>a/2
then v≤t. We obtain log n≥5a−L−o(a)≥4a−o(a).

## A strict improvement when both primes are nonseeds

For exactly five simple odd primes suppose neither q nor its
supplier p belongs to S. Under rational abc one then has

    log n ≥ (21/4−o(1))a.                                    (3)

Use the notation above. If t≤3a/8, (1) suffices. Otherwise
t grows and the uniqueness and parity arguments for (2) apply
even below a/2. Write w=log p, d=log D. In this branch
we can add d to (2), since log q=t+d+O(1). If q divides
p+1 then p+1≥2^v q, so J≥3t−O(1) and (2) suffices.
Otherwise

    F_e(p)=(p^e+1)/(p+1)=Kq,      H=ew,      J=ew−3v.

### Cubic case

Put h=min(t,v), X=2^h, p=BX−1, q=DX−1. Since
K≡−3 mod X, write K=FX−3. Expanding yields

    X(B²−DF)=3B−3D−F.

The right side is nonzero. Otherwise B²=DF and
3B=3D+F give (B/D)²−3(B/D)+3=0, which has no real
root. Hence X≤3B+3D+F. Using K≤2p²/2^(t+d) gives

    max(w,t+d,2w−t−d) ≥ 2h−O(1).

If t≥2h then h=v and log K≥v−O(1). Reduce
Kq=p²−p+1 modulo 2^(2v). This gives K≡3p mod 2^(2v).
If 3p≥2^(2v), then w≥2v−O(1). Otherwise K≥3p, so
w≥t−O(1). In the first case we have
both w≥2v−O(1) and w≥(t+v)/2−O(1).
Thus J≥max(3v,3(t−v)/2)−O(1)≥t−O(1). In the second
case J≥3(t−v)−O(1)≥t−O(1). In both cases also
J≥3(t−v)/2−O(1)≥3t−3a/2−O(1).
For t≥3a/4 this last estimate gives at least 21a/4−o(a)
in (2), and for t≤3a/4 the bound J≥t suffices.

If t<2h and v≤t, we can use the congruence K≡3p mod 2^t
because t<2v. If 3p≥2^t then w≥t−O(1), while
otherwise K≥3p implies w≥t+d−O(1). Thus
J≥3(t−v)−O(1). When t+d≥2v−O(1) this gives
J+d≥2t−v−O(1)≥t−O(1). For t≥3a/4 use
v≤a+1−t to get J≥6t−3a−O(1), and for smaller
t use J+d≥t−O(1). If t+d falls below 2v by more than
the constant in the maximum estimate, then w≥t/2+v−O(1), so
J≥3t/2−O(1). This handles v≤t.

Now suppose v>t. If d≥t−O(1), then (2) with d added
gives at least 6a−t−o(a) since J≥−3 and t≤a/2+O(1).
Otherwise the maximum estimate gives w≥3t/2+d/2−O(1).
Hence log n≥3a+11t/2+5d/2−o(a), sufficient for
t≥9a/22. For smaller t use
z=min(⌊v/3⌋,⌊t/2⌋), U=2^z, p=CU³−1, q=EU²−1.
Reducing E³(p²−p+1) modulo q gives

    q | C²−3CE²U+3E³.

If this integer vanishes, then U=C/(3E²)+E/C.
Otherwise U²/2≤q≤C²+3CE²U+3E³. Both imply
U≤O(CE²), since C,E≥1. Consequently

    4z ≤ w+2(t−2z+d)+O(1).

For v≥3t/2 this says w+2d≥2t−O(1), which
combined with w≥3t/2+d/2−O(1) gives 3w+d≥5t−O(1).
Then log n≥3a+6t−o(a)≥21a/4−o(a).

For v<3t/2 the same calculation gives
w+2d≥8v/3−2t−O(1). Adding this to twice the
bound w−d/2≥3t/2−O(1) gives 3w≥t+8v/3−O(1).
Thus log n≥6a−t−v/3−o(a)≥6a−3t/2−o(a),
which suffices for t<9a/22.

### Higher odd exponents

For e≥7 we have H≥2et/(e+1)−o(a)≥7t/4−o(a)
by abc. Since v≤w+1 and 2(e−3)/(e+1)≥1 we have
J≥(1−3/e)H−3≥t−o(a). This suffices for t≤3a/4.
For t>3a/4 we have t≥3v−O(1). If e≥9 we even
have J≥6t/5−o(a). For e=7 use the following argument.
For w≥3v/2−10 we get
J≥5w−O(1)≥5t/4−o(a). Otherwise with m=min(t,3v),

    K ≡ −7+21(p+1)−35(p+1)²  mod 2^m.

The representative is negative with absolute value
below 2^(m−1), since t>3a/4 implies m≥3v−3. Hence
K≥2^(m−1) and
6w≥t+3v−O(1), so J≥7t/6−O(1).
We now have

    log n ≥ max(6a−5t/6, 3a+11t/4)−o(a) ≥ 21a/4−o(a).

The minimum of the maximum occurs at t=36a/43.

For e=5 we have H≥5t/3−o(a). We first prove J≥t−o(a).
If t≤2v this follows from w≥v−1. Otherwise put
m=min(t,3v). If w≥m/2−10 and m=t, we have
J≥5t/2−3v−O(1)≥t−O(1). If w≥m/2−10 and m=3v,
then J≥3w−O(1)≥t−o(a) by the abc bound.
Otherwise expand the quintic quotient at −1 and use
q≡−1 mod 2^m to get

    K ≡ −5+10(p+1)−10(p+1)²  mod 2^m.

The representative is negative and has absolute value
below 2^(m−1) because w<m/2−10. Hence K≥2^(m−1)
and 4w≥t+m−1. For m=t this gives J≥5t/2−3v−O(1).
For m=3v it gives J≥5t/4+3v/4−O(1). This proves the claim.

The claim suffices for t≤3a/4. For larger t we have
t≥2v and K≡10p+5 mod 2^(2v). If w≥2v−10 then
J≥7w/2−O(1)≥7t/6−o(a). Otherwise 10p+5<2^(2v−1).
Equality K=10p+5 is impossible for large t. Indeed
10p+5 divides 10⁴ F₅(p) in that case, and reduction
at 10p=−5 shows it divides the fixed nonzero integer
10⁴ F₅(−1/2). Thus K≥2^(2v) and J≥5t/4−v/2.
Using both alternatives and H≥5t/3−o(a) gives

    log n ≥ max(3a+8t/3, min(6a−5t/6, 11a/2−t/4))−o(a).

For t≥6a/7 the first term is at least 37a/7.
For t≤6a/7 both terms inside the minimum are at least
37a/7. This completes the proof of (3).

If one also assumes the geometric input and the written
[return theorem](ReturnSurface.md), (3) holds for every
nonseed q. Indeed a seed supplier with log n=O(a)
would force t=o(a), giving the stronger bound 6a−o(a)
from (1). The case of a simple seed q remains separate.

## A small binary cofactor costs extra height

The [cubic descent argument](CubicDescent.md) strengthens
the square-root bound below to a^(2/3).

This part is unconditional. Suppose the fifth simple prime q
is a seed and write 2^a+1=kq, K=log k. For some absolute
c>0 and all sufficiently large a,

    max(K, log n−5a) ≥ c √a.                                   (4)

Indeed suppose along a sequence that K=o(√a) and
log n≤5a+o(√a). There are at most K other seeds and
all have v_p≤2. The seed height is at least log(2^a+1)
by divisibility. Let R consist of the repeated nonseeds,
and put J_p=H_p−3v_p. Accounting also for the four fixed
simple primes gives

    Σ_R v_p ≥ a−O(K+1),      Σ_R J_p ≤ o(√a).

For even e_p we have J_p≥2 log 3−3>0. For odd e_p≥3
write p+1=2^v_p d_p. If d_p≥3 then J_p≥3 log d_p−3,
and in fact J_p≥log d_p since p/2^v_p≥d_p−1/2.
If d_p=1 the negative contribution is at worst
3 log(1−2^(−v_p)). These negative terms sum to a bounded
quantity because there is at most one such prime per v_p.
For d_p=1 and e_p≥5 the excess is positive and bounded
below by a positive constant. Thus the sum of positive
excesses is o(√a). In particular there are o(√a) even
rows, and Σ log d_p=o(√a) over the odd rows of R.

Let A consist of the primes of R dividing q+1. The odd
output of q satisfies

    log((q+1)/2^v_q)=a−K+O(1).

The four fixed primes can absorb only bounded height,
and the other seeds have total height
O(K+1+max(0,log n−5a))=o(√a). For the
last assertion use log n≤5a+o(√a), the lower bound on
Σ_R v_p, the bounded negative excess and log q=a−K+O(1).
It follows that Σ_A H_p≥a−o(√a).

Each p in A can take at
most e_p copies. The even rows have total height o(√a)
by the excess estimate. Odd rows have

    H_p ≤ 3v_p + max(J_p,0).

Thus Σ over odd p in A of v_p is at least a/3−o(√a).

For any such prime write a=mv_p+j with 0≤j<v_p.
Since p divides 2^a+k+1, we have

    p | 2^j+(k+1)d_p^m.

The positive integer on the right is at least p, whence

    v_p ≤ K + (a/v_p) log d_p + O(1).

Indeed 2^j≤2^(v_p−1) and p=2^v_p d_p−1.
Consequently v_p≤K+O(1)+√(a log d_p). For d_p=1
the distinct indices sum to O((K+1)²)=o(a). For d_p≥3
the number of indices and the sum of their square-root
logarithms are both o(√a), so their total is also o(a).
This contradicts the preceding lower bound. The argument
uses only divisibility and the exact binary budget.
