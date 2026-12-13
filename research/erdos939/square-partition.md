# A period-five obstruction for square differences

Let a+b=c be a positive primitive identity with even term E divisible by 16. Suppose every odd prime has even valuation in abc. Let H consist of the odd primes with valuation 2 modulo 4 in abc. Assume every member of H is 1 modulo 4. There is no restriction on primes of valuation divisible by four.

Join two members of H if one is a quadratic nonresidue at the other. The graph is undirected by reciprocity. Let L be its Laplacian over the two-element field. Write Q for the vertices 5 modulo 8, J for those 1 modulo 8, D for the diagonal indicator of Q, and K for the J-by-J principal block of L.

**Main special case.** If H=Q then the valuation e of E at 2 must be even and at least six. There are at least five vertices. If every connected component is a path or a cycle then at least one component has order divisible by five. On every component involving a prime of H in an odd term, the placement follows the periodic sequence STCTS described below. Isolated vertices count as paths of order one.

## Square roots and the three classes

The odd terms are squares X²>Y². Their sum cannot be E modulo 8, so X²−Y²=E. All odd-valuation primes in X,Y belong to H. Thus X,Y are both 1 modulo 4. Set m=(X+Y)/2 and n=(X−Y)/2. These are coprime, m odd, n even, and E=4mn. Since E has even valuations at odd primes,

    m=u²,   n=2ᵏv²,   k=e−2≥2,   X=u²+2ᵏv²,   Y=u²−2ᵏv²,

where u,v are positive coprime odd integers. Write A,B,C for the odd-valuation primes in X,Y,uv respectively. These sets partition H.

A and B cannot both be empty. Otherwise X,Y are squares and E is a square or twice a square, contrary to [the congruent number argument](research.md). In detail the triangle with legs X²−Y² and 2XY has area EXY, which would be a square or twice a square. See also [Conrad's proofs by descent](https://kconrad.math.uconn.edu/ross2007/descent.pdf#page=9).

If k=2, the positive coprime factors u±2v of Y are both 3 modulo 4 because u is 1 modulo 4. Each would have a prime 3 modulo 4 to odd valuation, impossible. Here u is 1 modulo 4 since its odd-valuation primes belong to C. Thus e≥5.

## Character equations

For p in A, Y≡2u² modulo p. For p in B, X≡2u². Thus the number of neighbours on the opposite side between A and B has parity Dₚₚ. For p in C, X and Y are squares modulo p when k is even. When k is odd the latter assertion needs care, as addressed below.

First take k=2t. At p in A the ratio u/v is ±2ᵗ times a square root of −1, and at p in B the ratio is ±2ᵗ. The bit for a nonsquare square root of −1 is Dₚₚ, since it is a square exactly when 8 divides p−1. The quadratic character of u/v is the character of uv. Thus the crossing parities are

| Vertex | To A | To B | To C |
|---|---|---|---|
| A | — | Dₚₚ | (t+1)Dₚₚ |
| B | Dₚₚ | — | tDₚₚ |
| C | 0 | 0 | — |

Take (S,T)=(A,B) for odd t and (B,A) for even t. With indicator vectors s,t₀ the equations become

    Ls = D(s+t₀),    Lt₀ = Ds.

The vectors must have disjoint support and cannot both vanish. These are necessary equations even when K is singular. Internal edges of a colour class must not be counted towards a crossing parity. In particular total degree alone does not determine the placement.

Now take k odd. The relation (u/v)²≡±2ᵏ at p in A or B requires 2 square there, so A and B lie in J. For p in J define fₚ=0 if 2 is a fourth power and 1 otherwise. For p in A or B, taking the fourth-power character on squares of (u/v)²≡±2ᵏ shows that the bit of uv is fₚ. At p in C∩J both X and Y are squares because 2 and −1 are squares. Consequently the indicators of A and B restricted to J are in the kernel of

    K + diag(fₚ).

Only the rows in J enter this statement. Nonsingularity excludes odd k. In particular when J is empty this excludes odd k by the nonemptiness of A∪B.

## Eliminating the vertices in J

For even k, if K is invertible, each vector s,t₀ is determined by its restriction to Q, since its L image vanishes on J. This includes the empty J case. Both restrictions must be nonzero. If t₀ vanishes on Q it vanishes everywhere, forcing Ds=0. If s vanishes on Q then s=0 forces Dt₀=0. Either would be a contradiction. Both restrictions have even weight by summing the equations. Also C must meet Q. Otherwise the indicator of C, equal to 1+s+t₀, is zero on Q and harmonic on J, so C is empty. But each vertex of T in Q must have odd crossing degree to C. This proves |Q|≥5.

For H=Q the equations reduce to

    s = Lt₀,     (L²+L+I)t₀ = 0.

A nonsingular L²+L+I excludes the whole configuration. On a component with nonzero t₀, the same count gives at least two vertices in S, two in T and one in C. For a path or cycle the interior equation is

    t₀(i−2)+t₀(i−1)+t₀(i)+t₀(i+1)+t₀(i+2)=0.

For a cycle use indices periodically. For a path of order N≥2 extend the vector by reflection about the two end gaps so positions 0 and 1 agree, as do N and N+1. The ordinary two-neighbour sum on the extended sequence agrees with the path Laplacian at the ends too. It preserves those reflections, so the same holds for its square. An isolated vertex has zero Laplacian and must be in C.

Subtracting consecutive equations gives period five. A constant solution must vanish, so a nonzero sequence has least period five. It also has period N for a cycle and 2N for a path, proving 5 divides N. In five positions the indicator of T has even weight. Weight four is impossible by disjointness with its neighbour sum, as are two adjacent ones. Two separated ones give exactly the rotations of STCTS, with S the neighbour sum and C the unmarked positions. Only STCTS starts a path because the reflection requires the colours at positions 0 and 1 to agree.

## What descent actually gives

In a least-height primitive 4-full solution of this type, with minimality taken among **all** solutions, if e≥6 then m and n are both 4-full. Either X=m+n or Y=m−n being 4-full would give a smaller primitive solution. Thus each of X² and Y² must have some prime of valuation exactly 4 or 6. If e=5, then 2n is 4-full and Y+2n=X gives the same conclusion for at least one of the odd terms. A valuation 4 or 6 in an odd term leaves only 2 or 3 in its square root, so descent cannot be assumed to continue. These minimality conclusions are separate from the unconditional graph restrictions.

## Checks

Run python3 square_partition.py and python3 square_graph.py. The first checked 1595 parameter triples satisfying the residue assumptions, including 626 with odd k and 969 with even k. The full equations were checked even in the 825 even cases with singular K. All 144 nonsingular even cases retained the true partition. The second checked the matrix nullities for paths of orders 1 through 80 and cycles of orders 3 through 80 and enumerated the five-position words.

For example u=109,v=1,k=6 gives the path 5,13,109,101,2389 with a unique partition. Taking u=109,v=9,k=6 gives a five-cycle on 5,37,109,181,3413 with five candidate partitions. These are controls on intermediate identities and do not satisfy the 4-full requirement. The unrestricted problem is open.
