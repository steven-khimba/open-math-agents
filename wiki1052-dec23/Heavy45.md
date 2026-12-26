# Large powers of two give payments of large total weight

Here and in [Trees45](Trees45.md) use natural logs. Write V=log log X,
w=√V, J=⌊exp(w/20)⌋, G=2^J, M=exp(exp(V/10)), C=⌊√M⌋.
Take q prime in [B,2B) with exp(V/4)≤log B≤exp(V).
Let F be **any** set of at most M³ odd primes. For a dyadic
d≤G consider q≡1 mod 2d. Apart from

    o(V^(−4) B/(d log B))

such primes, for every power of two k≥G, one can select a set
of at most 2C distinct primes z outside F such that

    z>q^(1−1/V),   ord_z(q)=2k,
    Σ ν_z(q^k+1) log z ≥ (1−3/V) min(k,C) log q.                 (1)

The exceptional set can depend on F. This concerns full
prime-power contributions, with no squarefreeness assumption.

## Small primes

Set η=1/V. First count the contribution of z≤(2B)^(1−η).
These odd primes are 1 mod 2k. For fixed k they number
O(B^(1−η)/k). Remove q with z-power above B^(1−η/2)
by counting at most k roots modulo the first power above
this threshold. This costs O(B^(1−η/2)) integers per k, and
only O(log B) values of k arise here.

For smaller powers apply Brun–Titchmarsh at modulus 2d z^i
with at most k classes. It is ≤B^(1−η/3). As in
[Destinations44](Destinations44.md), the total log contribution
over q for each k, divided by B/(d log B), is

    ≪ V k Σ_{z≤(2B)^(1−η), z=1 mod 2k} (log z)/z
    ≪ V (log B + log²(2k)).

Above (2k)² use Brun–Titchmarsh on dyadic intervals, below
it sum over integers 1+2ku. Hence the relative cost of losing
more than k log B/V summed over dyadic k≥G is
O(V²(1+log²(2G)/log B)/G). Both errors meet the stated bound.

## Previously used primes

For G≤k≤M^16 discard q hitting any z in F above (2B)^(1−η)
at that order. The k roots cost O(M^19 (1+B^η)) integers
summed over these k and z.

Next let M^16<k≤(2B)^C. For each k,z in this range with
z in F, at most one q has

    ν_z(q^k+1) log z ≥ M^(−4) k log B.

Indeed take two such primes q,p and the smaller payment
modulus z^f. For 0≤i,j≤⌊√(2k)⌋ the distinct integers q^i p^j
are smaller than z^f since 2√(2k)log(2B)<M^(−4) k log B.
All are roots of x^(2k)=1 modulo that odd prime power,
impossible by cyclicity. This is the product argument of
[PowerPaths](PowerPaths.md). Remove O(M³ C log B) primes
in total. The loss to F now costs at most k log B/M.

In both ranges the odd part has log size at least k log q−log 2.
Take available primes until reaching the threshold in (1).
Each contributes at least (1−η)log q, so 2C slots suffice.

Finally k>(2B)^C needs only one z outside F, as z≥2k+1.
For completeness, if all odd factors lie in F, put
u=(q^k+1)/2. Some z in F dividing u has
ν₂(z−1)≤ν₂(u−1)=log₂ k+ν₂(q²−1)−2, and all satisfy
ν₂(z−1)≥1+log₂ k. Thus there are O(M³ log B) possible k.
For each k some y in F receives a power at least B^(k/(2M³)).
Let P be the first power of y reaching this value and D the
least power of two ≥4M³. Then q^(k/D)<P and is a root of
x^D=−1 mod P. There are at most D possibilities per k,y.
This costs O(M^9 log B) in total. All absolute removal counts
above are negligible even relative to B/(G log B V^4).
