# Returns at arbitrary depth when the exponent of 3 is a power of 3

Let n be unitary perfect, with e=ν₃(n)=3^J. Write X_v for the
full power of a prime v in n. Start at 3, follow odd payments
through unsplit primes and stop at 3 or any other split prime.
An unsplit prime has just one supplier, so its full power divides
that supplier's successor. These descendants form a forest since
full powers decrease along each edge. Select any of the payments
back to 3, including partial payments. Write h_v for the selected
number of copies at vertex v, zero when unselected.

For each i=1,…,J put g=3^(i−1). Group the trees by the order
2·3^i of 3 modulo the root prime. Let m_i count the vertices
with h_v>0 in this layer and N_i be their total selected valuation.
Then

    h_v < g,              N_i ≤ 2g(1−2^(−m_i)).                (1)

In particular, one return site per layer accounts for at most
(e−1)/2 copies in total, at any depth and with arbitrary branching.
With two sites per layer the limit is 3(e−1)/4. There is no
restriction on the number of other split primes.

## Layer arithmetic

Set z=3^g and F=z²−z+1. As in [ThreeStepReturns](ThreeStepReturns.md),
the root powers Q in this layer multiply to a divisor of F.
Indeed the quotient defining F is (3^(3g)+1)/(3^g+1), and
the valuation at each root prime stays fixed on further cubing
by lifting. Order two contributes no odd root since 3+1=4.
We have F≡1 modulo z and F≡3 modulo four.

Retain the selected sites and all their ancestors within the layer.
For each retained vertex write

    X_v+1 = a_v 3^h_v ∏ X_w

over retained children w. Every a_v is a positive even integer.
Write R=F/∏Q over retained roots, m=m_i, N=N_i and B=2g−N.
Cancellation gives

    K=R∏a_v = F 3^(−N) ∏(1+1/X_v) < 2·3^B,

using the unitary perfect identity and omitting the binary row.
If m>0 then K≥2, so B≥1. For m=0 the bound on N is immediate.

## A single site

Fix a site with h=h_v>0. Along its path to the root, hold
all side branches fixed. The resulting affine expression is

    Q=U X_v−c,     U≥1,     0≤c<U.

Start with (U,c)=(1,0). A parent with multiplier A≥2,
including all siblings, sends (U,c) to (AU,Ac+1).
Suppose h≥g. Then X_v≥2z−1 and X_v≡−1 modulo z.
With D=F/Q, we obtain

    Q≥(2z−2)U+1,          z divides D(U+c)+1.

Since Q≤F, we have 2U≤z. The oddness of z makes this strict.
Consequently

    (z−1)Q−F(U+c)
      ≥ (z−1)((2z−2)U+1)−F(2U−1)
      = z(z−2U) > 0.

This puts the positive multiple D(U+c)+1 strictly below z,
a contradiction. This argument also applies to a single path
whenever its root power divides F and every next full power
divides its predecessor's successor.

## Several sites

For a threshold l equal to a positive h_v, replace 3^h_v by
zero wherever h_v≥l. Recompute the values Y_v from the leaves
upwards, using the same successors. Put T=R∏Y_root. By (1)'s
single-site bound, l<g, so T≡F≡1 modulo 3^l.

All Y_v are odd and nonzero. If T=1 then R=1 and every root has
absolute value one. No root is selected because Q≡1 modulo 3.
Thus Y_root+1 is a nonzero even multiplier times odd factors.
It must be 2, forcing a_root=2. The original Q is then 1 modulo
four for every root, contradicting F≡3 modulo four.

Let P be the sum of h_v below l. We claim |T|≤K·3^P.
At each vertex, |Y_v|+1 is at most the product of all a_w in
its subtree times 3 to the sum of the retained exponents there.
For a replaced vertex this follows from Y_v=−1 and a_v≥2.
At a leaf with no replacement it is equality. For any remaining
internal vertex use, with A=a_v 3^h_v≥2,

    |A∏Y_w−1|+1 ≤ A∏|Y_w|+2 ≤ A∏(|Y_w|+1).

Multiplying the root bounds gives the claim. Hence

    3^l ≤ |T−1| ≤ K·3^P+1 < 3^(B+P+1).

Sort the positive h_v as h₁≤…≤h_m. Taking l=h_j gives
h_j≤B+∑_{r<j} h_r, also for ties. Thus B plus the running
sum at most doubles at each site. At the end 2g=B+N≤2^m B,
as required.

## Cost of near-complete return

Put b=e−∑N_i. The exact inequalities give

    b≥1+∑ 2·3^(i−1) 2^(−m_i),       m_i≥log₂(2g/B_i),

where B_i=2g−N_i. In particular every late layer must contain
many distinct return sites if b is small. If the total count
M=∑m_i is bounded, the final layer alone gives
b≥1+(2e/3)2^(−M) for J≥1.

There is also a quadratic lower bound with an explicit leading
coefficient. From K≥2^m_i we have B_i log₂3>m_i−1. Since
B_i≤b, summing over i gives

    (b−1) log₂3 > J(J−1) log₂3 / 2 − J log₂ b.

For b≤J² this yields b≥J²/2−O(J log J), and larger b already
satisfies the same lower bound. This refines the order of growth
in [ReturnLayers](ReturnLayers.md) for this exponent. Taking all
returns measures supply from outside these trees. The argument
leaves open how large that supply can be.

## Extension to other odd primes

For e=ν_p(n)=p^J with p an odd prime, the individual-site
argument gives h_v<(p−2)g in layer i≥1, now with g=p^(i−1).
Put z=p^g, w=z^(p−2) and F=(z^p+1)/(z+1).
If h_v≥(p−2)g, then Q≥(2w−2)U+1 and z divides D(U+c)+1
as before. For p≥5 we have

    (z−1)w ≤ F < zw,       U ≤ (F−1)/(2w−2) < z,
    F−(z−1)(w−1) < w/z+z ≤ 2w/z.

The last line uses the alternating sum for F. It follows that

    (z−1)Q−F(U+c)
      ≥ F+z−1−2U(F−(z−1)(w−1))
      > (z−1)w−4w ≥ 0,

giving the same contradiction.

If p≡3 modulo four, F≡3 modulo four and the truncation
argument also applies. Set B_i=(p−1)g−N_i. For each sorted
site it gives min(h_j,g)≤B_i+∑_{r<j} h_r, since the
congruence for F holds modulo p^g. At the first h_j≥g
we therefore have g≤2^(j−1) B_i. If there is no such
site then (p−1)g≤2^m_i B_i. In both cases

    B_i ≥ g·2^(−m_i).

For fixed p≡3 modulo four this gives the same leading
coefficient 1/2 for the quadratic bound. Indeed each
B_i log₂ p>m_i−1, and B_i≤b=e−∑_{i≥1}N_i when only
these layers are counted. The omitted order-two layer
contributes at most O_p(1) copies because its root product
divides p+1 and its abundance is below 2. Thus including
these returns changes the bound by at most O_p(1).

## Verification

[Lean](BranchedReturns.lean) checks the single-site inequality
at three, the threshold arithmetic and the doubling induction
([axioms](BranchedReturns.log)). The forest argument and the
extension to other primes are written proofs.
