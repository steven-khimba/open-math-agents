# A sharp supplier entropy inequality

Use binary logs for heights and Shannon entropy. For a unitary perfect n with a=v₂(n)>0 let X_i be the full odd prime powers in increasing order and H_i=log₂ X_i. Write m for their count, A=H_m, c=log₂(2m), B=log₂(2^a+1)+c. Let x_ij be the bit length log₂ of the power of the j-th base dividing X_i+1, using i=0 for the binary row. Use x_ij=0 for absent payments. Define

    E = Σ_j H_j Entropy₂((x_ij/H_j)_i).

For A>B we have the elementary bound

    E ≥ 2(A−B) − 0.6 c − c log₂(A/B).                               (1)

Thus a sequence with A/a tending to infinity requires at least (2−o(1))A bits of weighted supplier entropy. The constant 2 is optimal for the underlying flow inequalities. A single supplier, even of many copies, contributes zero entropy at that recipient. No assumption on cycles, prime count or abc is used.

There is an additional nonnegative term on the right. Put J_i=Σ_{p<i} x_pi including p=0, u_i=Σ_{q>i} x_iq. With h(x,H)=x log₂(H/x), h(0,H)=0, one can add

    0.4 Σ_{B<H_i<A} [h(u_i,H_i)+h(H_i−J_i,H_i)]
      + ∫_B^A (floor(F(t)/t)−1) dt,                                 (2)

where F is the entering weight plus c below. In particular huge flows into a few repeated primes are constrained even if the supplier graph is strongly connected. This does not yet rule them out.

## Cut accounting

Incoming payments at j sum to H_j by the valuation identity. Each odd row pays strictly less than H_i in odd factors since (X_i+1)/2<X_i. For t≤A take the suffix H_j≥t. Let F(t) be c plus all incoming weight from outside it, including the binary row. If I is the integer entering product and L the leaving product including binary factors, then

    1 ≤ L−I ≤ L Σ_{H_j≥t} 1/(X_j+1) ≤ 2I m 2^(−t).

Here L/I is the suffix abundance, strictly between one and two. Thus F(t)≥t. Passing H_i gives the jump u_i−J_i.

For the proof use natural logarithms and write l(x,H)=x ln(H/x). Set P_i=l(u_i,H_i)+l(H_i−J_i,H_i). Then

    (ln 2) E + c ln(A/B) ≥ ∫_B^A F(t)/t dt + Σ_{B<H_i<A} P_i.          (3)

Indeed an upward payment x from i>0 to j contributes x ln(H_j/H_i) to cover the thresholds it crosses, possibly with unused length below B. The remaining x ln(H_i/x) sums at i to at least l(u_i,H_i) by grouping. For payments from 0 use x≤B to cover the part above B. All downward payments into i have total H_i−J_i and contribute at least l(H_i−J_i,H_i). This counts each edge only once.

## A periodic correction for merging payments

Let C=2 ln 2. On [1,2] set

    g(y)=C(y−1)−y ln y.

Both endpoints are zero. Concavity gives g≥0, and g'=C−1−ln y has absolute value below 0.4. Extend periodically with period one, and put V(t,F)=t g(F/t). For fixed F≥t and x=F/t=y+k with 1≤y<2 and k≥0 integral,

    x − C − ∂V/∂t = k(1+g'(y)) ≥ k ln 2

away from breakpoints. This integrates over each constant interval by continuity.

At a jump t=H_i, write d=(u_i−J_i)/t. The change in V has absolute value at most 0.4 t dist(d,ℤ). Also

    P_i/t ≥ (ln 2) dist(d,ℤ).

Indeed the two fractions u_i/t and 1−J_i/t lie in [0,1] and sum to 1+d. Concavity of −x ln x minimises their combined cost at an endpoint, leaving the cost of the fractional part of d (zero for integer d). For z≤1/2 use −ln z≥ln 2 and for z≥1/2 use the chord to 1. Hence at most 0.6 P_i pays for the jump. Integrating gives (1) and (2) with starting error V(B,F(B+))/ln 2 and a favourable terminal term.

For the starting error retain the unused entropy in (3) from payments crossing B from rows with H_i≤B or from 0. It is at least Σ x ln(B/x) over those payments. Their total is F(B+)−c and each is at most B. By successively concentrating pairs at fixed sum until one is zero or B, this cost is at least B times the cost of the fractional part of (F(B+)−c)/B. The chord estimate above therefore covers V(B,F(B+)−c), using the periodic extension even for arguments below one. By the Lipschitz bound only 0.4 c remains to pay, less than 0.6 c in bits.

## Sharpness and the missing arithmetic

Take heights 1,2,4,...,A=2^k and external supply 1 going only to the peak. Connect every lower vertex to the peak in both directions with its own height as weight. Allow outgoing weight equal to height and take c=0. At each suffix starting at height 2^j the entering weight is exactly 2^j. All nonpeak columns have one supplier and at the peak the geometric distribution gives E=2(A−1). This attains (1) with zero additional terms. These are abstract flows. They violate the strict odd loss and do not provide prime powers. Even with strict loss, multiply both directions by 1−δ and add external supply δH_i at every lower vertex and δ(A−1) at the peak. The suffix supply only increases and the ratio E/A tends to 2 as δ tends to zero and k grows.

This example identifies a useful distinction. A large entropy sum need not be spread over many recipients. The [single recipient estimate](ResidueGrowth.md) already excludes the exact doubling pattern for one upward target in long arithmetic lists. A quantitative gap for arbitrary numbers of targets remains open.

The [numerical replay](check_entropy.py) checks (3), the potential and the strengthened bound using floating point on actual examples and artificial networks. The proof is written, not formally verified.
