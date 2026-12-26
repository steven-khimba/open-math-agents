# A lower bound for mixed outputs

For odd integers p>1 and e>1 with e odd, let D be the product with
multiplicity of the odd prime powers in p^e+1, omitting only Mersenne
primes occurring exactly once. If r is the least prime divisor of e,

    D ≥ e/r.

If p≡3 mod 4 and r≡1 mod 4 then D≥e. In a unitary perfect number
the same bounds hold if we omit only Mersenne primes simple in n.
The bound concerns the exponent itself, leaving a gap to p^e.

## An increasing chain

Multiply the prime factors of e into m=1 in ascending order with
repetition. At each step with prime l take the layer

    F_l(p^m),    F_l(x)=(x^l+1)/(x+1).

These layers multiply to (p^e+1)/(p+1). Call a layer clean if
coprime to D. Every prime q in a clean layer has order 2l for
p^m modulo q, since a divisor of p^m+1 would occur twice. Thus
q=M_k=2^k−1 with k odd and l dividing 2^(k−1)−1. For a general
layer any q dividing p^m+1 must equal l by evaluation at −1.
Thus every other layer contributes at least l to D.

For an odd integer x and even w, the valuation of x^w−1 is
ν₂(x−1)+ν₂(x+1)+ν₂(w)−1 by squaring. A nonempty product of
distinct M_k has valuation of its difference from its sign
(−1)^(number of factors) equal to the least k by expansion.

## Only steps with l=r can be clean

Otherwise take a smaller prime s dividing m and x=p^(m/s).
Then F_l(x) divides F_l(x^s) by the cyclotomic factorisation
F_l(X)=Φ_{2l}(X). The quotient G=Φ_{2ls}(x)>1 is also clean.
Write h_u=ν₂(u−1). For odd X,Y congruent to 1 modulo 4,

    ν₂(F_l(X)−F_l(Y))=ν₂(X−Y)+h_l−1.

Indeed subtract using F_l(X)=1+X(X^(l−1)−1)/(X+1). The difference
of powers contributes the stated valuation and the difference of
the rational prefactors contributes strictly higher valuation.

If p≡1 mod 4, put t=ν₂(p−1)−1. The least index in F_l(x)
is t+h_l by the same identity for F_l(x)−1. In G it is
t+h_l+h_s by the divided difference above with X=x^s,Y=x.
Both products are 1 modulo 4. Thus l divides 2^h_s−1, impossible
since 2^h_s≤s−1<l.

If p≡3 mod 4, put b=ν₂(p+1). Here ν₂(F_l(x)−1)=h_l.
If h_l≥2 the least index is h_l, too small for l. Thus l≡3
mod 4 and the divided difference on odd arguments is odd.
As in [OddExponent](OddExponent.md), the least index k in F_l(x)
satisfies k>b and b=ν₂(l+1) by comparison with F_l(−1)=l.
Now ν₂(G−1)=b+h_s, so this is its least index K. Since K is odd,
l divides one of 2^((K−1)/2)±1. Hence

    2(l−1)^2 ≤ 2^K ≤ (l+1)(s−1),

impossible for s≤l−2 and l≥5.

## Repetition of the smallest prime

Write j=ν_r(e). Number its layers by i=0,...,j−1, with m=r^i.
For p≡1 mod 4 all clean layers would have the same least index
t+h_r. Thus at most one is clean and the bound follows.

For p≡3 mod 4 a clean layer forces r≡3 mod 4. Two consecutive
clean layers would have distinct least indices, each exceeding b.
Their F values differ with valuation b+1 by the odd divided
difference and squaring. Hence the smaller index is b+1, giving
r dividing 2^b−1 and 2^b dividing r+1. Thus r=2^b−1 and b+1
is prime. Since b itself is prime this gives b=2 and r=3.
The factor 7 has order 6 for p (the order divides 6 in the group
modulo 7 and must yield order 6 after powering), so occurs at i=0.
Every M_k in layer 1 has order 18 for p, forcing 3|k−1 since
9 divides 2^(k−1)−1. Thus layer 1 is 1 modulo 7. But p³≡−1
modulo 7 gives F₃(p³)≡3 there. This excludes consecutive clean layers.

If any layer is clean then r cannot divide p+1, as otherwise r
divides every layer and p+1. Hence every prime of layer i has
order 2r^(i+1) for p. Pair indices (0,1),(2,3),... . Each pair
starting at i≥2 contributes at least r² through a nonclean layer.
The first pair contributes at least r. For odd j instead leave
index 0 unpaired and pair (1,2),(3,4),... . Each pair then
contributes at least r². This gives r^(j−1) in either case.
When no layer is clean the full r^j is available. Multiplication
with the later layers proves the bounds.

[Exact tests](check_mixed_exponent.py) and [output](mixed_exponent.log).
[Lean](MixedExponent.lean) checks only the size comparison, the
modulo seven identity and a numerical implication ([log](MixedExponent.log)).
