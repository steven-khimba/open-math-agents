# A fourth edge, a terminal, or a triangle with a Fermat divisor

Use natural logs and the terminology of [Escape17](Escape17.md).
Write e_v=ν_v(n), j_v=ν₂(e_v), k_v=2^j_v for primes dividing
a unitary perfect n. All displayed paths use odd vertices.

Suppose the odd log abundance at full powers ≥T is at least δ>0
as T grows. Fix 1≤b<exp δ and 0<η<1/10. In a single band
[X,2X) with X≥T^b one of the following holds for some fixed
c>0 depending on these parameters.

1. There are at least T^c vertex-disjoint triples p→q→r, each
   extending to p→q→r→s→t with all five vertices distinct.
   The extensions may intersect one another.
2. There are at least T^c vertex-disjoint paths p→q→r→s
   with s a terminal of Mersenne index above T^c.
3. There are at least T^c **vertex-disjoint** configurations

       p → q → r → s → q,      r → u → r.

   Here r has even exponent, K=k_r, and both s and u divide
   r^K+1. The prime s is simple with

       s+1=2 q^a r^d,       a≥1,  d≥0.

   Meanwhile u>T^c, u^f+1=2 r^m for f=e_u a power of two,
   m≥1, and u divides a Fermat number. In particular K≥c' log T
   for a fixed c'>0.
4. One r receives from at least T^c distinct q with distinct
   first suppliers p. Here r≥exp((log T)^0.09) and e_r≥T^c.
   Either r admits s,t giving four-edge paths for all but two
   of these q (choosing p appropriately), or e_r is odd and
   (r+1)/2 is a product of distinct terminal Mersenne primes.
   In the latter case the minimum index is ν₂(r−1)−1.
   For every high-label q in this family, r is not a fifth
   power modulo q.

Throughout, p is simple in the band, T^c<q≤X^η has at least
X^(1−η) simple suppliers there, r>T^c except in case 4, and r divides q^(k_q)+1.
Without the indicated concentration at one r, the triangle
alternative of Escape17 is thus reduced to simultaneous
cycles of lengths two and three at an even-exponent vertex.
The proof also specifies a fixed positive-density prime set for q.
No assumption on the number of Mersenne primes or on n's size
is used.

## The prime set

Restrict q to primes 11 modulo 12 and 1 modulo 5 at which 3
is a fifth power but 2 is not. These have reciprocal sum
λ log log y+O(1) through y with λ=1/100. To check this take

    F=ℚ(ζ₆₀),      L=F(2^(1/5),3^(1/5)).

The two Kummer classes are independent by valuations above 2
and 3, whose ramification indices in F are two. Equivalently
adjoin a fifth root of 3 first, of degree five by valuation.
This extension is unramified above 2 by the polynomial
discriminant, so adjoining a fifth root of 2 still has degree
five. Over F the two roots can therefore be multiplied
independently by fifth roots of unity. Lift the cyclotomic
automorphism 11 modulo 60 to fix the chosen root of 3 and
move the root of 2. Such a lift exists by these translations
and fixes ζ₅. Four of the 16·25 automorphisms qualify.
The specified property is a union of conjugacy
classes, since the fifth roots of unity are fixed. Apply the
fixed-field [Chebotarev theorem with its unconditional error term](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko-dyslexic.pdf#page=5)
and partial summation, absorbing any fixed exceptional zero.
Here −1 is also a fifth power.

## A square obstruction

For a prime s≥5 and an odd integer l>1,

    (s^l+1)/(s+1)

is not a square. Otherwise put x=s^((l−1)/2) and let y be
the positive square root. Then (s+1)y²−s x²=1. The positive
solutions satisfy

    y√(s+1)+x√s=(√(s+1)+√s)^v

for an odd positive integer v. Indeed multiply by
2s+1−2√(s(s+1)) to replace (y,x) with
((2s+1)y−2s x,(2s+1)x−2(s+1)y). When x>1 we have x>y,
y²=1+s(x²−1)/(s+1) and x²≡1 modulo s+1.
The first new entry is positive since (2s+1)²y²>4s²x².
The second is positive if x²>4(s+1).
To check that bound, x²−y²=(y²−1)/s and x≥y+1
give y²−1≥s(2y+1), hence y>2s. The second entry is
smaller than x since s x<(s+1)y. Descent ends at x=y=1.

Expanding the odd power gives

    x=Σ_(t=0 to (v−1)/2) binom(v,2t+1) (s+1)^((v−1)/2−t) s^t.

The initial term has s-adic valuation ν_s(v). For t≥1 the
valuation is at least ν_s(v)+t−ν_s(2t+1)>ν_s(v), since
5^t>2t+1. Thus x has valuation ν_s(v) but x>v for v>1,
contradicting x being a pure power of s.

## Local restrictions when no fourth edge exists

Fix q in the prime set. Exclude q=3 and, if 3 has at most two
odd recipients, those recipients, at bounded total reciprocal cost.
Consider r dividing q^(k_q)+1 for which no path q→r→s→t
has four distinct vertices. Each odd s≠q paid by r thus has
odd output supported on {q,r}. In particular 3 cannot in this
role pay q. If 3 pays only r and 3 divides r+1 this determines one r
globally, which we will allow in a separate exception list.

### Odd exponent at r

Suppose r≡1 mod 4, e_r odd, r outside the exception list and
no terminal divides r+1. For each odd s≠q dividing r+1,
a sole payment to r would force s=3 by the direct reciprocity
argument of Escape17. Hence s pays q and s≥5. Put f=e_s.
Because q≡3 mod 4, f must be odd.

If s also pays r, [direct reciprocity](DirectReturns.md#reciprocity)
gives s^f+1=2q^a r^d with a,d positive. Then s+1 divides
s^f+1 and s<r, so s+1=2q^A with A≥1. Here f>1 must
be prime. Indeed at any prime l dividing f, the quotient
(s^l+1)/(s+1)>l has q valuation ν_q(l) and thus contains r.
A second prime step, including a repeated l, would give a
quotient larger than the step prime with valuations at both
q and r coming only from that prime by lifting, impossible.
If f=q then reducing s^f+1=2q^(A+1)r^d modulo s gives
1≡±q, impossible since s≥2q−1. Otherwise reduction modulo
s gives 1≡(−1)^d. Hence the quotient is r^d, a square,
also impossible.

It remains that s^f+1=2^t q^a with t,a positive. If f>1,
then s+1=2^t by the same lifting argument eliminating a
single odd output when s+1 already contains q. Thus s is
Mersenne. The quotient q^a=(s^f+1)/(s+1) is 1 modulo 3
since s≡1 modulo 3. As q≡−1 modulo 3, this contradicts
the square obstruction. Consequently s is simple, s≡−1
modulo q. Multiplying in r+1 yields

    r ≡ −1,  1,  or −3    modulo q,

according as q divides r+1 or the number of other odd factors
is even or odd. In particular r is a fifth power modulo q.

### Even exponent at r

Suppose e_r is even and r sufficiently large. Write K=k_r
and take every odd s dividing r^K+1. Then s≡1 mod 4, s≠q
and s has an odd recipient. Some such s must pay q, since if
all of them paid only r, the [even-exponent exclusion in Escape17](Escape17.md#a-restriction-on-a-two-step-dead-end)
applies with K in the initial factorisation. That proof only
uses the actual exponent at the returning vertices. It uses
the Schinzel–Tijdeman finiteness input of BranchEscape3.

Suppose r is **not** a fifth power modulo q. For each s here
paying q, f=e_s is odd and s+1 has odd part supported on
q,r. If q misses s+1 then s+1=2r^A with A≥1. For any
prime l dividing f, the quotient (s^l+1)/(s+1)>l has
r valuation ν_r(l), so it contains q and ord_q(s)=2l.
Hence l≠r, because l=r would imply q≡1 mod r in
contradiction to r dividing q^(k_q)+1. Thus this quotient
is a power of q. Also s=2r^A−1 is 1 modulo 3 for r>3,
since it is prime and exceeds 3. The quotient is therefore
1 modulo 3, forcing an even power of q, impossible.

So q divides s+1. In fact f=1. Otherwise s+1 cannot contain
both q and r by the quotient bound already used. Thus
s+1=2q^A. For any prime l dividing f, the quotient has
q valuation ν_q(l) and contains r. If l=q then ord_r(s)=2q
so r≡1 mod q, excluded by the fifth-power condition.
Otherwise the quotient is a pure r-power r^d. Reducing
modulo s gives r^d≡1, so 2K divides d, impossible by
the square obstruction.

We now have s simple and s≡−1 modulo q at every such hit.
If all odd primes dividing r^K+1 paid q, we would get
r^K≡1 or −3 modulo q. The second is impossible since
(−3/q)=−1 for q≡−1 mod 3 and K is even. The first would
make r a fifth power since K is coprime to five.
Hence some other u pays only r, giving u^f+1=2r^m with
f=e_u a power of two as in Escape17. Reducing modulo u
and using r^K≡−1 shows 2^K≡(−1)^m modulo u.
Thus ord_u(2)>1 is a power of two and u is a Fermat-number
divisor, giving K≥log₂(u−1). This proves the claimed fork.

## Selection and the shared vertex

Use the [band selection of Escape17](Escape17.md#selecting-the-band-and-disjoint-first-pairs)
with κ small enough that 2κ≤η. The fixed prime set now
contributes λ(log log T+t)+O(1) through X^κ and the missing
cost is 2 log(1+t)+O(1), so the available q have reciprocal
weight ≥λ log log T−O(1). Restrict further to q>T^α for a
sufficiently small fixed α>0. One can retain weight at least
one even after any of the following bounded-weight exclusions,
by choosing α small enough, using the same fixed-field estimate.

In [W,2W), h=log W, consider j_q≤h^0.1. Except for summable
weight there is an r≥exp(h^0.2) with a path q→r→s→t on
distinct vertices. Indeed repeat the small-label argument of
Escape17 with only this path test. Three different q failing
at a common r still force r closed, since each s≠q has
recipients only in {r,q}. Hence the bound O(W/h^1.19)
there still applies.

For j_q>h^0.1 choose any odd r dividing q^(k_q)+1 which is
not a fifth power modulo q. Such an r exists because
2∏r^ν_r(q^(k_q)+1)≡1 modulo q and 2 is not a fifth power.
The order gives r≡1 modulo 2^(j_q+1). Apply the local
analysis. If there is a path on distinct vertices, choose it.
Otherwise at an even-exponent r use the fork. At an odd-exponent
r there must be a terminal dividing r+1 unless r is the single
exception determined by a nonterminal 3. That exception also
has a terminal there except possibly at two q. Indeed 3 divides r+1 and pays
only r, hence 3^e₃+1=2r^m by reciprocity. The case e₃=1
is impossible, and 9 dividing r+1 would imply
1≡2(−1)^m modulo 9. Thus ν₃(r+1)=1. With no terminal,
there must be some fixed prime s≥5 dividing r+1, since
otherwise r=5. For each q other than s, this s must pay q
and has no odd recipients outside {q,r}, determining q uniquely.
Omit these at most two q.
This proves the required choices with
r≥exp((log T)^0.09) throughout, for large T.

There are at least T^α distinct q by their retained weight.
If one r occurs for at least T^(α/3) of them, consider any
two-edge path r→s→t with t≠r. It gives the first shared
alternative after excluding q=s,t. If none exists then r
is closed. The even-exponent restriction of Escape17 excludes
even e_r. For odd e_r each s dividing r+1 must be terminal
or 3. In the nonterminal 3 case we just proved ν₃(r+1)=1.
Since r≡1 modulo 16 for a large-label choice, (r+1)/2
is 1 modulo 8, incompatible with 3 times any product of
Mersenne primes of odd index, which is ±3 modulo 8.
If all the choices were small-label they already give a path,
so this covers the closed case. Now expansion as in Escape13
gives the claimed least index. For a closed r only high-label
choices occur, and so the fifth-power assertion applies.

Otherwise at least T^(2α/3) distinct r occur. Keep one q per r.
Choose the largest of the three types. For a fork, the triangle
child s is simple and therefore has unique supplier r, and the
other child u pays only r. Thus s and u each occur at most once
in their own role among the retained forks. The same holds for
terminal children in type 2. Every role in the listed vertex sets
is injective separately, so a greedy selection retaining a fixed
positive proportion makes these sets disjoint since each vertex
can occur in at most four sets. Type 1 uses only q,r at this step.
Delete sets with r or u at most T^(α/4) or terminal index at
most T^(α/4), losing O(T^(α/4)) sets. Finally choose distinct
simple suppliers greedily as in Escape17, avoiding the displayed
vertices and each path's later vertices. There are at most X^κ
choices to make against at least X^(1−η) candidates at each
step. This also supplies distinct p for the shared alternative.
Decreasing c proves all stated counts.

These deductions use the external inputs named above and in
Escape17. They do not rule out the forks or shared vertices,
and the four-edge paths need not continue indefinitely.
