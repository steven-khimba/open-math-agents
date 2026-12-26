# A cubic secondary term in counting all unitary perfect numbers

Let U(X) count positive integers n≤X with σ*(n)=2n, and put

    N=log X,   L=log N,   h=log L,   K=N/L,   c*=1/(2 log 2 log 3).

All logarithms are natural. For every fixed 0<c<c* and all sufficiently
large X,

    log U(X) ≤ (log 2) N / (L+c h³).                                  (1)

There is no bound on the excess Δ or on the exponents. This strengthens
[GlobalCount](GlobalCount.md) without changing the leading constant.
It does not prove finiteness.

The main point is that when describing a solution, the current prime p
is known before its exponent is read. We can test all small candidate
exponents, then do the same at a large prime divisor of p+1, and
continue down a chain. These tests are available even if the actual
exponent of p is even. When it is odd the next prime is necessarily
present and consumes at least one of its available copies. This gives
a quantitative bound on how rapidly a failed test can propagate back
along the chain.

## 1. Parameters and reconstruction

Choose constants c<c₁<c₂<c*. Choose λ>3 and 0<η<1 such that

    d=(1−η)²/(2 log 2 log λ)>c₂.

Write

    Y=N/L³,   Z=N exp(c₂ h³),   T=K h⁴/L.

Primes in (Y,Z] are called medium. Note that Z+1<Y² for large X.
Send a fixed-length header giving the exponents, including zeros, at
every prime ≤Y. Each fits in O(L) bits, so the header costs O(K/L)
bits even using only the trivial bound for the number of primes.

Use the [reconstruction procedure](GlobalCount.md#describing-a-solution).
Start with all present primes ≤Y and put the prime factors above Y of
their successors in a queue. When p is taken from the queue read its
positive exponent f as f−1 ones followed by a zero, then queue the
primes above Y dividing p^f+1. Use a fixed order and never queue a
prime twice. Every solution is even, since σ*(n) would be divisible
by four for odd n with at least two prime factors and no odd prime
power or 1 satisfies the equation. At termination the full powers
reached form a unitary divisor m containing 2. All prime factors of
σ*(m) divide m, and σ*(m) divides 2n, so σ*(m) divides 2m. As σ*(m)>m,
this gives σ*(m)=2m. The product of abundance factors then forces m=n.
The decoder is deterministic and successful strings for a fixed header
are prefix-free. We impose no running-time requirement.

Let S be the total number of bits after the header and Sₘ the number
spent at medium primes. Then

    S ≤ N/(L−3h),
    N ≥ (L−3h)Sₘ + (L+c₂ h³)(S−Sₘ).

Counting all strings with S≤N/(L+c₁ h³), including the header, already
gives (1) with a margin of order K h³/L in the logarithm. Henceforth
call a successful description long if S>N/(L+c₁ h³). The second
inequality gives Sₘ≥γK for some constant γ>0 for every long description.

Give each prime copy q in every successor the weight log q if q≤Y
and log(q/Y) otherwise. All weights are nonnegative. By the product
identity their sum for a long description is

    log(2n)−S log Y ≤ log 2+N−(L−3h)S = O(K h³).

A medium query at p with actual exponent f is a failure if p^f+1 has
fewer than f prime copies above Y, counting multiplicity. Its row then
has weight at least log(p^f+1)−(f−1)log Y ≥ log Y. There are at most

    O(K h³/L)=o(T)                                                   (2)

actual failures in any long description.

## 2. Predictable tests and the cost of a failed descendant

For a medium prime p define its child to be the prime q>Y dividing
p+1 if there is one. It is unique, since p+1<Y², and is itself medium,
since q≤(p+1)/2<p. For integers 2≤F≤2h define sets of medium primes

    B(0,F) = {p : for some 1≤f≤F, p^f+1 has fewer than f copies above Y},
    B(i+1,F) = B(0,F) ∪ {p : its child exists and lies in B(i,F)}.

Absence of a child already puts p in B(0,F). These sets are defined
independently of n. A prime outside B(i,F) has a chain of i children,
and every prime along it, including both endpoints, passes all tests
through F.

For any fixed header read independent fair bits, allowing at most
M=ceil(N/(L−3h)) queries, and stop if the decoder terminates. Invalid
headers can be ignored. Each exponent read has law Pr(f=j)=2^(−j),
j≥1, independently of the past. For each predetermined set of primes,
membership of the next query is decided before its bits are read.
Thus the exponents on the queries in this set can be sampled from
an independent stack of such geometric variables, with a different
stack for the complement. This assertion is used separately for
each set. We always bound probabilities for prefixes of the stack,
without conditioning on how many entries are used or on success.

Fix ξ>0 sufficiently small that (2+ξ)/(2/3−ξ)<λ. Outside an event
of probability exp(−Ω(T)), the following estimates hold simultaneously
for the medium queries and for all B(i,F) with 0≤i≤2h and 2≤F≤2h.
If there are m queries in the set then

    sum of their exponents ≤ (2+ξ)m+O(T),
    number of odd exponents ≥ (2/3−ξ)m−O(T).                       (3)

Indeed the mean is 2 and the odd probability is 2/3. For each prefix
of length m≥ceil T apply the exponential moment bound for the first
sum and the binomial lower tail for the second, each exp(−Ω(m)).
For shorter prefixes bound the sum by that for ceil T entries.
Summing the tails and taking the union over O(h²) sets preserves
the asserted bound.

There is one more estimate at depth zero. For p in B(0,F) the least
failing f≤F is known in advance. The conditional probability of
hitting this f is at least 2^(−F). For a direct coupling, use fresh
independent uniform variables on [0,1] on the stack for this set,
assigning the initial interval of length 2^(−f) to that particular f
at the time of each draw. Each variable below 2^(−F) guarantees an
actual failure. If at least ceil(2^F T) such queries are made, the
first ceil(2^F T) entries have at least T/2 guaranteed hits except
with probability exp(−Ω(T)), by the binomial lower tail. Take a union
over F. In view of (2), outside this further event every long successful
description has

    m(0,F) ≤ 2^F T+1,

where m(i,F) counts queries in B(i,F).

Now on a successful description each odd-exponent query in B(i+1,F)
outside B(0,F) pays at least one copy to a child in B(i,F), because
p+1 divides p^f+1 for odd f. All such children are queried, regardless
of the order in which the queue processed them. Even if several
parents have the same child, the total number of these payments is
at most the sum of the exponents at the children by σ*(n)=2n.
Consequently (3) gives

    (2/3−ξ)m(i+1,F) ≤ (2+ξ)m(i,F)+m(0,F)+O(T).

Iterating, uniformly for the indicated indices,

    m(i,F) ≪ λ^i 2^F T.                                              (4)

## 3. A decreasing list of tests

Set

    F_i=floor(((1−η)h−i log λ)/log 2)

and let r be the last i with F_i≥2. All indices and F_i used above
are at most 2h for sufficiently large X. Summing (4) gives

    Σ_{i=0}^r m(i,F_i) ≪ h L^(1−η) T = o(K).

On the other hand (3) for the medium queries and Sₘ≥γK require
at least a constant times K medium queries. Thus, outside the
exceptional events, every long solution would have ≫K distinct
medium primes p₀ with a chain p₀,…,p_r of medium primes satisfying

    p_i+1=c_{i+1}p_{i+1},   c_{i+1} even and ≥2,     0≤i<r,
    p_i^f+1 has at least f copies above Y,             1≤f≤F_i.      (5)

Indeed p₀ avoids each B(i,F_i), and its unique chain is the same
in all tests. The p_i for i>0 need not divide the solution.

## 4. Sieving all positions together

We prove there are only o(K) possible p₀ in (5), even over all
solutions. Write C=∏_{j=1}^r c_j. Since p_i+1≤2p_i,

    C≤2^r Z/Y=:D,     p_r≤2^r Z/C,    log D=O(h³).

Fix the tuple of c_j and express every p_i as an integer linear
polynomial P_i(t) in t=p_r by (5), starting with P_r(t)=t.
The coefficients have magnitude at most 2D by the recursion.
For each i take all the polynomials

    Φ_{2d'}(P_i(t)),             2≤d'≤F_i,

where Φ is the cyclotomic polynomial. Their number is

    J₀=Σ_{i=0}^r(F_i−1)=(d+o(1))h².

They are pairwise coprime over the complex numbers. At one position
the roots have distinct exact orders. At two different positions,
a root at the later position gives a nonreal value of modulus one
there. Under z↦cz−1 with c≥2 this has modulus strictly greater
than one, since equality could only occur for c=2 and z=1.
Once the modulus exceeds one it continues to do so. Hence no
earlier position can be a root. Omitting d'=1 avoids needing
any linear tests.

Take

    W=exp((c₂ h³+3h)·2h+2h),    V=N^(1/h^5).

For any tested f, removing f copies above Y from p_i^f+1 leaves
a cofactor at most 2(Z/Y)^f<W. Since V<Y, no prime in (W,V]
divides p_i^f+1. In particular every displayed polynomial avoids
these primes by taking f=d'.

Discard from the sieve any primes dividing the leading coefficients
or the nonzero pairwise resultants. The log of the absolute product
of those integers is bounded by a fixed polynomial in h uniformly
in the tuples. Indeed the degrees are O(h), the cyclotomic coefficients
are bounded by 2^O(h) by the unit modulus of the roots, and linear
substitution gives coefficients of log size O(h⁴). Expand the
Sylvester determinants of size O(h) and use J₀=O(h²). Therefore
the discarded primes above W have total reciprocal weight
O(poly(h)/W). For every remaining prime s the number of forbidden
residue classes is exactly

    ρ(s)=Σ_i Σ_{2≤d'≤F_i, 2d'|s−1} φ(2d') = O(h³).

Indeed the linear substitutions are invertible modulo s and the
resultants prevent overlaps. The roots of Φ_{2d'} have exact order
2d' since s>2d'.

As in [GlobalCount](GlobalCount.md#a-rare-output-pattern), the
[Siegel–Walfisz theorem](https://mathworld.wolfram.com/Siegel-WalfiszTheorem.html)
and partial summation give, uniformly for m≤4h,

    φ(m) Σ_{W<s≤V prime, s≡1 mod m} 1/s
       = log log V−log log W+o(1)=h+O(log h).

Here m≤log W and the error after multiplication by φ(m) tends
uniformly to zero already at the lower endpoint. Hence on the
retained primes μ=Σρ(s)/s=(d+o(1))h³.

For clarity, truncate inclusion-exclusion at an even integer J
between 20μ and 20μ+2. The upper Bonferroni bound for t≤2^r Z/C
has main term at most

    (2^r Z/C)(∏_s(1−ρ(s)/s)+Σ_{j>J} μ^j/j!) ≤ (2^r Z/C)·2 exp(−μ).

The factorial bound j!≥(j/e)^j gives the last inequality. By CRT
the total rounding error is at most (J+1)(O(h³)V)^J=N^o(1),
as J=O(h³). All bounds are uniform over tuples. There are at
most D^r=N^o(1) tuples and

    Σ_{tuples} 1/C ≤ (1+log D)^r=exp(O(h log h)).

Summing the sieve bounds therefore gives at most

    N exp((c₂−d+o(1))h³)+N^o(1)=o(K)

possible starting primes, contradicting (5).

## 5. Counting the exceptional descriptions

For every fixed header, long successful descriptions have probability
at most exp(−Ω(T)) under the fair-bit decoder. The cap of M queries
cannot truncate a successful description of at most M bits. Padding
each successful string to M bits gives disjoint sets of extensions
by prefix-freeness. The number of long descriptions over all headers
is therefore at most

    2^{M+O(K/L)} exp(−Ω(T)).

Since T=K h⁴/L dominates K h³/L, this bound and the short-string
estimate in Section 1 together prove (1). The argument is asymptotic
and gives no explicit starting point.
