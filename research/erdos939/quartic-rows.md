# A fourth-power residue test without a tree assumption

Consider a positive primitive 4-full solution a+b=c. Let E be its even term and suppose e=v₂(E) is odd, so e≥5. Among odd primes in abc let O consist of those with odd valuation and H of those with valuation 2 modulo 4. Primes of valuation divisible by four are unrestricted.

All matrices below are over the field of two elements. Write bₚ(q)=0 or 1 according as q is a square or nonsquare modulo the odd prime p. For q square modulo p write fₚ(q)=0 or 1 according as it is or is not a fourth power there. Use f only for p≡5 modulo 8, where it is additive on products of squares and fₚ(−1)=1.

Let P consist of those p in O congruent to 5 modulo 8 for which bₚ(q)=0 at every other q in O. Write R=O∖P. Define a matrix L with rows and columns O by

    Lₚq = bₚ(q) for q≠p,     Lₚₚ = ∑_{q≠p} bₚ(q).

The order of the Legendre symbols matters. No symmetry of L is required.

* A has columns R followed by H. In row p in P its entries are fₚ(q)+[q≡3 mod 4] on R, and bₚ(q) on H. Append a row with b_q(2) on R and zero on H.
* B is L plus the diagonal with entries bₚ(2), then restricted to columns q≡1 modulo 4. Keep every row.
* C is L restricted to rows p≡1 modulo 4 and columns q with b_q(2)=0.

**Theorem.** At least one of A, B and C fails to have full column rank. A matrix with no columns has full column rank. This test permits multiple primes 3 modulo 4, cycles, and arbitrary sizes of the exceptional primes. It does not subsume every case of [the tree test](parity-columns.md).

## First placement

Suppose all three ranks are full. Each p in P must occur in E. Otherwise the two terms not containing p have product a square modulo p, since they agree up to sign and −1 is a square. But their only nonsquare contribution is 2 to an odd exponent. This is impossible.

Let U,V denote the odd terms. Take the indicator vector of those primes of R and H in UV. Modulo 16 the terms U,V agree up to sign. Thus UV is ±1 modulo 8, giving the last row of A. Further, U/V reduces modulo p in P to the sign +1 in the difference case and −1 in the sum case. This sign is determined modulo 4 by UV, so it is negative exactly when an odd number of selected R primes are 3 modulo 4.

Each of U,V is square modulo p in P. Applying fₚ to their ratio counts each selected R prime with coefficient fₚ(q), since its exponent is odd. Each selected H prime gives bₚ(q), since its exponent is twice an odd integer. Subtracting the bit for the sign gives exactly row p of A. Thus the indicator is zero. Both odd terms are fourth powers.

## Second placement

The odd terms must differ, so write E=x⁴−y⁴ with x>y odd and coprime. Let m,n be the odd and even members of the half-sum and half-difference of x,y. Then

    E=8mnW,    W=m²+n²,    n=2ᵏh,    k=e−3 even.

Here m,h,W are odd and pairwise coprime. For any indicator vector t on O, (Lt)ₚ counts the nonsquares at p on the opposite side of the partition. Let t indicate the vertices in W, which are 1 modulo 4. Outside W, W is square modulo p. Inside W the ratio i=m/n satisfies i²=−1, so 2i=(1+i)² and 2mn is square. The factor 2 contributes the bit bₚ(2) since k is even. These are precisely the equations Bt=0 with the missing coordinates set to zero. Consequently W=w².

## Third placement

Parametrise the primitive Pythagorean triple by

    m=r²−s²,    n=2rs,    w=r²+s²

with coprime r>s of opposite parity. Every p in P divides m or h. If p divides m then w≡2s² and n≡±2s² modulo p. Hence w has the same quadratic character as h, which is square modulo p by definition of P. If p divides h then w≡±m, again square there. Thus w is square modulo every p in P.

The odd valuations of w belong to H since W=w². Their indicator, extended by zeros on R, is killed by A. The final row is automatically zero on these columns. Hence w=z².

For p dividing m we now have z²≡2s², so bₚ(2)=0. Let u mark the primes of O in m. For every p in O congruent to 1 modulo 4 the same Pythagorean identities show that the opposite factor, h or m, is square modulo p. Hence Cu=0, using zero outside the listed columns. It follows that m=v². This gives z⁴−v⁴=n²>0, contrary to [Fermat's descent, Theorem A.1](https://kconrad.math.uconn.edu/ross2007/descent.pdf#page=9).

## An infinite construction

Choose any nonnegative counts a,b,c with t=a+2b+c positive. Start with t primes 5 modulo 8 that are pairwise quadratic residues. These will be P. Add to O another a primes 3 modulo 8 and b pairs of primes 5 modulo 8. Among the added primes prescribe each pair of 5 modulo 8 primes to be mutual nonsquares within that pair and mutual squares across different pairs. Prescribe each added 3 modulo 8 prime to be a square at all the added 5 modulo 8 primes. No prescriptions between two 3 modulo 8 primes are needed.

Choose c further primes for H. At the original t primes prescribe the t columns from the added O and H primes to give the identity matrix in the first t rows of A. For each new O prime choose a nonzero square at every original prime, prescribing fourth-power status according to the required bit after the sign correction. For H prescribe the ordinary square character. This is possible successively by the Chinese remainder theorem and Dirichlet's theorem. Reciprocity is symmetric in every prescribed pair since one prime is 1 modulo 4.

When a new 5 modulo 8 prime is present its paired nonsquare keeps it outside P. The rows of B on P form an identity block and the rows on each added pair give a two-by-two swap block. No other columns of B occur. C has no columns. Thus all three ranks are full. Each added pair together with 2 forms a triangle in the graph on the 1 modulo 4 vertices and 2. The number of these triangles, the number of 3 modulo 4 primes and the size of H can all grow independently.

## Verification and limits

Run python3 quartic_rows.py and python3 quartic_controls.py with assertions enabled. The first calculates the matrices. The second checks the three rank tests using direct subset products and residue sets on 45,985 configurations, then enumerates signed placements and reduced valuations on four examples. These checks cover finite instances of the algebra. The general proof is on paper.

| O | H | Ranks of A, B, C |
|---|---|---|
| 3, 11, 157 | empty | 2, 1, 0 |
| 5, 13, 61 | empty | 2, 3, 0 |
| 3, 37, 71, 157, 173 | empty | 3, 3, 1 |
| 5, 29, 109, 349, 3851, 3931 | 541 | 3, 4, 0 |

All columns are independent in these examples. The conditions require odd e and can fail when P is small. A deficient rank never certifies existence.
