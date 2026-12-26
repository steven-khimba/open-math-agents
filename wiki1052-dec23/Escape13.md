# A binary digit obstruction to termination at Mersenne primes

Let n be unitary perfect and e_v=ν_v(n). An odd terminal is a
prime divisor with no odd recipient in v^e_v+1. These are precisely
the simple Mersenne primes of n. Indeed an even exponent has binary
valuation one in the successor, and an odd exponent greater than
one gives a nontrivial odd quotient on division by v+1.

Use the dense progression of [Escape12](Escape12.md), with
h=log log X, D=o(h), H=h/(4D), V=floor(exp(√H)), and write
j=ν₂(e_q), k=2^j. The following strengthens alternative 2 of
that result.

* Outside relative reciprocal weight O(1/√H) in the progression,
  a prime q satisfying the conclusions there has an odd r dividing
  q^k+1 with an odd **nonterminal** recipient s. This conclusion
  permits s=q. In fact if all such r pay only terminals then a
  normalised binary expansion has alternate digits zero.
* For D=o(√h), we can choose the progression in the alternative
  so that for almost every such q **each** odd r dividing q^k+1
  also pays some odd prime other than q. Here the word "also"
  allows the recipient in the first assertion to do both jobs.
  Thus either a nonterminal s distinct from q exists or some r
  pays both q and a terminal. In the latter case one gets the
  additional size restrictions below.

The first assertion uses [UnitExponent](UnitExponent.md) and
the progression estimates in [Order5](Order5.md). The second
also uses the Schinzel–Tijdeman finiteness input stated in
[BranchEscape3](BranchEscape3.md#excluding-all-proper-prime-powers-at-once).
No abc or Vojta input is needed.

## A necessary binary pattern

Put c=ν₂(q²−1)−1≥2. For every j≥1,

    ν₂(q^k−1)=j+c.

Suppose that every odd prime r dividing q^k+1 pays only terminals.
The order of q modulo r is 2k, so r≡1 mod 2k. Since each terminal
is simple, its incoming valuation is one and it has a unique
supplier. Thus UnitExponent applied to r≡1 mod 4 forces e_r=1.
In particular the odd part of q^k+1 is squarefree. Write

    (q^k+1)/2 = ∏ r,       (r+1)/2 = ∏_(i in I_r) (2^i−1).

All indices across all these sets are distinct. For j≥3 the
second product is 1 modulo 4, so it has an even number of factors.
Expanding it as ∏(1−2^i) shows that its difference from one has
valuation min I_r. Therefore min I_r=ν₂(r−1)−1≥j. In particular
all indices are odd primes. Since the minima are distinct, the
valuation of ∏r−1 equals the smallest valuation of r−1. Hence

    m = min ⋃ I_r = j+c−2.

Reducing the two products modulo 2^(2m+1) now gives

    (q^k+1)/2 ≡ 1−Σ_i 2^(i+1)  mod 2^(2m+1),
    −(q^k−1)/2^(j+c) ≡ Σ_i 2^(i−m)  mod 2^m.                    (1)

Here i runs through the union. All exponents on the right are
distinct and even. Every odd-position digit among the lowest m
bits of the left side must vanish, with positions starting at zero.

## Uniformity even though j is chosen after seeing q

Take B=floor(√H). If j≥B then the residue of the left side in
(1) modulo 2^B is independent of j. Indeed passing from j to
j+1 multiplies that expression by (q^(2^j)+1)/2, which is 1
modulo 2^B. We can therefore test j=B for the entire progression.

For a fixed c≥2 and sign σ=±1 consider primes q with
q≡σ+2^c modulo 2^(c+1), exactly the branch ν₂(q−σ)=c.
The odd residues of −(q^(2^B)−1)/2^(B+c) modulo 2^B occur
bijectively as q ranges over the 2^(B−1) classes of this branch
modulo 2^(B+c). Indeed for two distinct representatives q,w
on this branch, ν₂(q+w)=1, and repeated squaring gives

    ν₂(q^(2^B)−w^(2^B))=B+ν₂(q−w).

At most a fraction 2^(−floor(B/2)) of the odd residues have
the digit restriction. The dense progression q≡1 mod 2^(u+1)
is a union of whole branches, including both signs when u=0.
Discard c>u+B+2 at relative weight O(2^(−B)) by the progression
estimate. For the other branches the refined moduli have log
size O(u+B)=exp(o(h)), while log q≥exp(h/2). The same uniform
prime number theorem in power-of-two progressions as in
[Order5](Order5.md#prime-distribution-needed-for-the-targets)
applies to every reduced residue, since the character error bound
there is independent of residue. Summing its relative estimates
over classes costs no factor in the relative error. Thus the
terminal-only configuration for j≥B costs at most

    O(2^(−floor(B/2)))

of the full progression weight. This proves the first assertion
since the surviving j in Escape12 exceed B.

## Forcing a larger gap when the depth is moderate

Let D=o(√h). In the proof of Escape12 keep the same parameters
but stop if the surviving weight with j≤2u+V is less than
exp(−√H)|I|/2^u. Use ordinary pigeonholing over all these labels
in the continuation step. Every label reached is at most 2^D V,
so the loss in log density from pigeonholing is O(D+√H).
Consequently in each interval of length H after the first the
missing proportion is O((D+√H)/H) by the same upper sieve.
Use length H without the additional downward-change allowance.
The first interval still has the original length and loss.
All modulus logarithms are at most exp(o(h)) and the space
check is unchanged. This gives either the paths of Escape12
or a progression with

    j>2u+V,       c≤u+B+2,       j>2c+4                            (2)

outside relative weight O((D+√H)/H)=o(1), together with the
same reachability and supply conclusions. Its parameter u now
has upper bound 2^D V instead of DV.

## A return to q cannot be the only odd output

Let r be any odd prime dividing q^k+1 under (2). If its sole
odd recipient is q, then with f=e_r we have

    r^f+1=2q^a,      a≥1.

Since r≡1 mod 2k, q^a≡1 mod k, whence ν₂(a)≥j−c by repeated
squaring (odd a would have ν₂(q^a−1)≤c). If f is even this
gives (r^(f/2))²=2(q^(a/4))⁴−1. The squarefree polynomial
2X⁴−1 has only finitely many integral square values by the
cited finiteness input. This is impossible for q large.

If f is odd it must equal one. Otherwise the odd quotient
(r^f+1)/(r+1) is a power of q with valuation ν_q(f) by lifting,
yet the quotient exceeds f. Now r=2q^a−1 and the order of q
modulo r is 2k. Raising 2q^a≡1 modulo r to 2^(c+1) gives

    r ≤ 2^(2^(c+1))−1,       r=2q^a−1 ≥ 2q^(2^(j−c))−1,

contradicting (2). This proves the second assertion.

## If the only nonterminal reached is q itself

In this remaining configuration at least one r pays both q
and simple Mersenne primes, and every odd recipient of this r
apart from q is such a prime. Outside further relative weight o(1)
in the progression this forces

    k ≥ q^(1−o(1)),       r ≥ 2^(q^(1−o(1))).

Moreover either e_q ≥ 2^(q^(1−o(1))) or the return multiplicity
a=ν_q(r^f+1) is divisible by 2^(j−c) ≥ q^(1−o(1)).

To see this, each mixed r determines q uniquely as its sole
nonterminal recipient. Every Mersenne index among its terminal
recipients is private to r. In a doubling band [W,2W) put
J=floor(W exp(−√(log W))). At most J exceptional q use any
such index ≤J. Their total reciprocal weight over the bands
above exp(√(log X)) is at most

    Σ_W exp(−√(log W)) ≪ (1+exp(h/4)) exp(−exp(h/4)),

by integral comparison, negligible compared with |I|/2^u since
u≤2^D V=exp(o(h)). For remaining mixed r the exponent f must
be odd, since −1 is a nonsquare modulo every Mersenne prime.
Thus r+1 divides r^f+1. Its odd part exceeds one and cannot
be a pure power of q, by the f=1 order argument above applied
to r+1 alone. Consequently r+1 contains a Mersenne factor of
index >J and r≥2^J. Comparing with r≤q^k+1 gives the asserted
lower bounds, since J=q^(1−o(1)) uniformly.

If j≥J the first exponent alternative holds. Otherwise write
r^f+1=2q^a ∏(2^i−1), with all i>J. Reduction modulo 2^j
after division by two gives q^a≡±1. Since j>2c+4, a must be
even and the sign positive, by the definition of c. Repeated
squaring then gives ν₂(a)≥j−c. Finally c≤u+B+2=exp(o(h))
is o(log q), so k/2^c≥q^(1−o(1)).

The sieve leaves both mixed returns and paths that go on to
other nonterminal recipients possible. The latter can merge or
cycle at the next step. This argument does not establish paths
of unrestricted length or resolve finiteness.

## Finite arithmetic controls

An exact integer check tested the residue bijection and its stability
at j=B,B+1,B+5 on all 22,506 representatives σ+i·2^c with both
signs, 2≤c≤12, 1≤B≤10 and odd 1≤i<2^B. It also checked the
minimum valuation and the second congruence in (1), substituting
2∏r−1 for q^k, on 910 labelled synthetic products. These use
subsets of size 4, 6 or 8 from indices 3,5,7,13,17,19,31,61,
partitioned into two ordered groups with respective first group
sizes 2, 2 or 4. The constructed r need not be primes. These
controls concern the digit identities only.
