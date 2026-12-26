# Counting the numbers themselves from a small residual product

Use natural logs and set a=v₂(n), b=v₃(n), E=a log 2+b log 3,
Δ=log n−2E, L=log X. Throughout X≤E<2X, 0≤Y≤L².

**Theorem.** The number of unitary perfect n with Δ≤Y is at most

    exp O((Y+L)/log L).                                          (1)

For Y=o(L log L) there are X^o(1) actual numbers.
For a fixed pair (a,b) the argument is elementary. For counting
the pairs we use [SparseExponentPairs](SparseExponentPairs.md).

## Reconstruction lemma

For a fixed pair include only the positive rows among 2 and 3,
and let S be the set of primes q>3 dividing the product of those
rows' successors. Thus S is known to the decoder. Put

    Z_p = part of p^f+1 coprime to 6,  f=v_p(n),
    T = Σ_{p>3, p|n} log Z_p.

For B≥10, the number of n with this pair and T≤B is at most

    exp O(B/log B),                                               (2)

uniformly in a,b. Neither the size of S nor that of its elements
has been bounded a priori.

For f≥2 we have log Z_p ≫ f log p outside finitely many pairs,
as in SparseExponentPairs. Every simple prime outside S and above
3 has to be provided by some Z_p. Consequently

    Σ_{p>3, (f≥2 or p∉S), p|n} f log p ≤ C B                      (3)

for an absolute C. In particular there are O(B/log B) distinct
primes in this sum by the factorial bound. Fix C once and for all.

## Which known primes need a decision?

For q in S let z(q) be the part of q+1 coprime to 6, even if q
is repeated. The number of q in S with log q≤C B is O(B).
The repeated primes satisfy (3), the simple ones with z>1 cost
at least log 5 each, and for z=1 we use the following refinement.
If q divides 2^a+1 then v₂(q+1)≤2. If q divides 3^b+1 with b
odd then v₃(q+1)=0. If b is even and positive then 4 divides
ord_q(3), so q≡1 mod 4 and v₂(q+1)=1. Thus for any fixed z
there are O(1+H) possible q in S of log q≤H, by counting the
remaining exponent of 2 or 3. These facts cover shared primes too.

Among the known q with log q≤(log B)² there are only O(B/log B)
candidates. Indeed z≤√B gives O(√B (1+(log B)²)) possibilities.
For z>√B a simple prime costs at least (log B)/2 in T, and the
repeated ones are covered by (3). Send one bit per candidate to
mark repeated primes in this range. In the remaining range up to
C B, at most C B/(log B)² primes can be repeated, by (3).
Send their indices in the sorted list of O(B) candidates, using
O(log B) bits each, and the count. All q above the cutoff are
simple. Hence the flags require O(B/log B) bits. These list sizes
are necessary for any solution, so an input pair violating them
may simply be discarded.

## Recovering all other primes

Start with the known rows at 2 and 3. Process S in increasing
order, taking exponent one unless flagged, in which case read
its exponent. Queue each newly discovered prime above 3 from
factoring the successors, excluding already scheduled or processed
primes. Process the queue in first-in first-out order, adding
new primes from each factorisation in increasing order and reading
one exponent per new row. The next prime to process is always
determined by the previous data. A valid path terminates since
every discovered prime divides n.

The product U of the resulting full powers is a unitary divisor
of n containing 2. Indeed n>1 must be even since otherwise σ*(n)
is divisible by 2 to the number of odd rows or higher, allowing
at most one odd row, which cannot suffice. At termination all
prime factors of σ*(U) divide U. Since σ*(U) divides 2n it thus
divides 2U. As σ*(U)>U it equals 2U. Multiplicativity now forces
U=n because any omitted row would strictly increase abundance.

For the exponent messages use a self-delimiting binary code of
length O(1+log f). At p≤√B there are at most √B such messages
of length O(log B) each. At p>√B the sum of f over messages is
O(B/log B) by (3). This proves (2). The bound concerns counting,
with no running time guarantee for factoring the inputs.

Finally taking parts coprime to 6 in σ*(n)=2n gives T=Δ+O(L).
Use B=C'(Y+L) in (2). The log count of pairs from SparseExponentPairs
is O(√((Y+L) log L)), absorbed by (Y+L)/log L since L≫(log L)^3.
This proves (1).

## A consequence across scales

On any family with E tending to infinity and Δ=o(log E log log E),
for every fixed s>0 the sum of (log n)^(−s) converges. Indeed
log n∼2E and each dyadic interval E∈[2^j,2^(j+1)) contains at
most 2^o(j) members by (1).
