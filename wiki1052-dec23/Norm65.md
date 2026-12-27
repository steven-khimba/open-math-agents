# A quadratic norm in the exceptional split

Use [Top64](Top64.md), exceptional case (7), with w=u−1/2.
Write height for log₂ divided by H. The long leg has extra
product P of height 2w, the short leg I of height w. We show

    P = κ (U²+U V+V²),         U=T' S,   V=m I T,             (1)

for some positive rational κ of unnormalised log height o(H).
Thus the part of P on primes other than 1 modulo 3 has log o(H).
For w>0 this restricts all but a vanishing fraction of its mass.

## Derivation

Let h=IT/T', B=S/m, v=l C a m/T'=1+P Q I/T'.
The split identities give

    r=h+v B,      R=a λ h B,      P y=a λ (r²−h B).

In particular, with c=h+B,

    a λ (h²+h B+B²)/P
       = y − a λ (Q I/T') B (r+c).                           (2)

The right side is a rational with subexponential denominator,
since a,m,T,T' and both parts of λ have log o(H). The left
side is positive of height o(1), since h,B have height w and
P has height 2w. Thus the rational in (2) has both numerator
and denominator of log o(H). Clearing (m T')² from the norm
gives (1).

## Prime restrictions

Let g=gcd(U,V). Since P and I are coprime (their factors
belong to distinct internal rows), gcd(P,V) divides m T and
has log o(H). By (1), g² divides P times the denominator of κ,
so g has log o(H) as well. In detail the part of g on primes
of P is controlled by gcd(P,V) and that denominator, and the
rest divides the denominator. For coprime U/g,V/g any prime
dividing the primitive norm divides neither variable. Their
ratio has cube one modulo that prime and is not one unless
the prime is 3. Thus every prime other than 3 is 1 modulo 3.
The 3-adic valuation of the primitive norm is at most one by
writing the numerator as (U/g−V/g)²+3(U/g)(V/g).
The small multiplier and g² give the asserted restriction.

In particular, each individual extra U_i on the long leg with
weight bounded below is a prime power whose prime is eventually
1 modulo 3. Every physical supplier of that prime has full
power congruent to −1 modulo the prime.

## A second exact relation

With F=R/P and G=S/I, substitution into (1) gives

    F=K G/(G²+c_0 G+c_0²),         c_0=m T/T',

where K is a positive rational of log height o(H). In fact
K=a λ T/(m κ T'^3). Both F and G are positive sums with
nested odd denominators coming from the two leg compositions.
For w>0, G in lowest terms has denominator of height w
because gcd(S,I) divides gcd(U,V). Likewise gcd(P,R) has
log o(H), since R=a λ h B and P has negligible gcd with
both U and V by (1) and the primitive norm property.
This argument imposes no contradiction for w=0.
