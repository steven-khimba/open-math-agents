# Allowing arbitrary supply at 5

Let n be unitary perfect. Write X_p=p^v_p(n), a=v₂(n), e=v₃(n), f=v₅(n).
A split prime divides two or more different rows X_p+1 of the product 2n.

Suppose a≡9 mod 18 and e≡6 mod 12. Either one of the 1246 primes in
`required` in the [checker](check_nineteen.py) splits, or **1210 distinct
primes above 73 divide e**. In particular, if only 3 and 5 are allowed to
split, then

    min(e,a+f) > 2^(2^350).

This leaves open whether the branch can occur. The sum a+f cannot be
replaced by a on the strength of the argument below.

## Finite proof

The binary row supplies 19 since 2^9≡−1 mod 19. Put u=e/2, odd and
divisible by 3. If d|u and v_r(3^(2d)+1)=1 for an unsplit odd prime r,
lifting gives X_r=r^(1+v_r(u/d)). In particular X_73=73^k with
k=1+v_73(u), taking d=3.

For each k from 1 through 31 the checker follows paths from 73^k.
Every intermediate payment has valuation one and so forces the indicated
simple row. The last payment needs only positive valuation. Two different
parents pay the same unsplit prime, a contradiction. For odd k the path
through 37 ends at 19, already supplied by 2. At k=26 the usual path
through 13 fails because 13 occurs twice. Instead 41 and 307 both pay 7,
the latter reached through 2874427152725308160868853057, 218227 and 613.
Thus 3·73^31 divides u.

The [eight initial paths](nineteen_paths.txt) give d,h and one or two
paths starting at r=4dh+1. Here d divides 3·73^31. The same collision
test rules out X_r=r, so r divides u. Each [subsequent line](nineteen_forcing.txt)
gives t,j,h and distinct zero-based indices into the list built so far.
Set d=t·73^j times the product of those indexed primes. Again d|u.
Now r=4dh+1 is −1 modulo 19, so X_r=r would immediately pay 19 again.
Append r to the list. The checker verifies the valuation condition modulo
r and r², distinctness and primality. For each prime factor q of r−1 a
witness has order divisible by the full q-part of r−1 modulo every prime
divisor of r, proving primality. The factors themselves are certified
recursively or by earlier steps. Run `python3 check_nineteen.py` with
SymPy and assertions enabled. [Recorded output](nineteen_checks.log).

## Counting with three possible destinations

Assume only 3 and 5 may split. Take c the product of the first k=1200
list entries and b=e/c. The last ten give b>2^640. Suppose for a
contradiction that M=min(e,a+f)≤2^(2^350). Write L=log₂(M+2),
S=2^45 L≤2^396, so b≥2S.

Use the [squarefree grouping argument](ThreeCascade.md) for
F_d=Φ_(2d)(3^b), d|c. Each odd prime first occurs at half the order
of 3^b modulo that prime. Lifting puts at most one extra copy in a later
group since c is squarefree. Move each extra copy back, affecting at
most 2k groups. Discard these groups and d=1. The latter receives all
binary factors and all copies of 5 since b≡2 mod 4 and 5 does not divide c.

Follow each remaining group's payments until reaching 2, 3 or 5.
Unsplit children have smaller full powers than their odd parents and
cannot merge across groups. Each group is nonempty since F_d>1 and
has no factors 2, 3 or 5. For N=bφ(d) the Möbius product gives
|F_d/3^N−1|≤2·3^(−b), as in the linked argument. Let A be the product
of 1+1/X over its m vertices. Then 1<A<2 by the full product identity.
Cancelling internal factors gives

    A F_d=2^T 3^J 5^K,    R=2^T 3^(J−N) 5^K,    |R−A|≤4·3^(−b).

Here 1≤m≤T≤a+1 and K≤f. Also T+2K≤2e+2 since
A F_d<2(3^e+1). As 1/2<R<4, |J−N|≤T+2K+2.
All three absolute exponents are bounded by B=8(M+2), and T>0 gives R≠1.

Apply [Matveev's real product bound, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
to bases 2,3,5 with degree one and height parameters 2, omitting
zero exponents if needed. Since 1+ln B≤4L,

    −ln|R−1| < 1.4 · 30^6 · 3^4.5 · 8 · 4L < 2^44 L.

Thus |R−1|>2^(−S), giving A−1>2^(−S−1). For the smallest full
power X in the group, A−1≤2m/X by summing reciprocal successors
to bound 1−1/A. Hence X<4B·2^S and log₂(X+1)≤2S.
No child can be smaller within this group, so X+1=2^t 3^j 5^l with
t≥1. Each exponent has at most floor(2S) choices as j,l≤2S−1.
Distinct groups have distinct X. Consequently

    2^1200 ≤ 1+2400+(2S)^3 ≤ 2401+2^1191,

a contradiction. The computation checks the finite forcing steps.
The counting argument is a written proof.
