# The outstanding case of Erdős 939

The [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/939.lean) asks for existence for every integer r ≥ 4. Cambie's r = 5 example and the Price construction for r ≥ 6 leave r = 4. In that case the problem is exactly whether positive coprime 4-full a,b with 4-full c = a+b exist. Equal summands force a=b=1 and c=2, which fails.

## An explicit interval

Write R for the product of the distinct primes dividing abc. Since every prime occurs to exponent at least four, R⁴ divides abc. Thus

    R⁴ ≤ abc ≤ c³/4.

[OpenAI, Effective abc, log_radical_bound](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Main.lean) at η = 1/4 requires log R > (3/4) log c whenever log c ≥ H. Consequently every solution has log c < H. The [definitions](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Statement.lean) give

    s = 2^256000,  k = 2^(s^50),  H = 2^(k³).

This is a deduction on paper from the cited theorem. The local formalisation uses the qualitative abc theorem. The implication from qualitative abc is recorded in [CrowdMath, Theorem 2.1](https://arxiv.org/abs/2005.07321).

## Search coverage

Generate every integer ≤ N by choosing its prime factors in strictly increasing order and each positive exponent at least four. Include 1 with empty support. One and only one of a,b,c is even by primitivity. It is a multiple of 16. The two odd numbers are distinct. Their sum is the even number when c is even, and their positive difference is the even number otherwise. Hence only opposite residues or equal residues modulo 16 need to be paired.

For odd x = 16u+r and y = 16v+s, store u and v modulo M = 2²⁶−1. For a sum with r+s=16, look up u+v+1 modulo M. For a positive difference with r=s, look up u−v modulo M. The bit table contains every even 4-full z indexed by z/16 modulo M. A miss excludes z. Every hit proceeds to an exact magnitude check and binary search, followed by Euclid's algorithm. A residue collision can only create extra checks. The code accepts N = 10^j up to j=24. Prime factors are at most 10^6 and all products, including the first over-limit multiplication, are below 2^128.

The independent count writes each integer uniquely as t⁴ times a product of distinct primes with each exponent in {5,6,7}. A prime may divide both t and this product. For an exponent e ≥ 4 subtract zero when 4 divides e and otherwise subtract 4 + (e mod 4). This leaves a nonnegative multiple of four. For each such product K, there are floor((N/K)^(1/4)) choices of t. Odd t have t⁴ ≡ 1 modulo 16, so the pair counts follow without using the first generator. Up to 10^12 the independent check tests all odd pairs directly.

## Limit of congruence arguments

For every modulus m ≥ 2, the positive, pairwise coprime 4-full numbers m⁴, 1, (m+1)⁴ satisfy the addition congruence modulo m. Thus any argument testing only the addition congruence and these conditions at finitely many fixed moduli admits a simultaneous witness, by taking m to be a common multiple. An exclusion proof needs additional information.

## Computation

The primary search at N = 10²¹ generated 1,477,441 integers, comprising 369,613 odd and 1,107,828 even values. Of 18,733,432,262 parity-compatible pairs, 346,450,011 passed the bit filter and 905,149 gave exact equalities. None passed the gcd check. In particular any primitive solution must satisfy max(a,b) > 5 × 10²⁰.

The second search generates the same range by the t⁴ K formula. It groups odd numbers modulo 1296 = 16 × 81. A candidate even term divisible by 3 must be divisible by 81. It also checks divisibility by 625 and 2401 whenever 5 and 7 respectively occur. Pairs with a common prime ≤ 97 can be discarded. For the lookup, multiplication by a fixed odd constant modulo 2⁶⁴ commutes with addition and subtraction. We check the high 25 bits of that product, testing both signs for differences. All matches are verified at full precision. The two searches share neither a number generator nor a residue filter.

The [forum discussion](https://www.erdosproblems.com/forum/thread/939) reports a search through max(a,b) ≤ 10¹⁴. A [further computational report](https://erdosproblemaday.com/report/939) reaches 10¹⁶ in the same convention. These are comparison points, without a claim of priority.

## A global exclusion using congruent numbers

Let the two odd terms be fourth powers. They are 1 modulo 16, so their sum cannot be the even term. Write the larger as x⁴, the smaller as y⁴ and the difference as d z² with d squarefree. The identity

    (x⁴ − y⁴)² + (2x²y²)² = (x⁴ + y⁴)²

gives an integer right triangle of area d(xyz)². Dividing all sides by xyz gives a rational right triangle of area d. Thus d must be a congruent number. In particular d cannot be 1, 2 or 3. This excludes every height when the odd terms are fourth powers and all odd primes in the even term occur to even exponent. It also excludes all cases with every odd prime throughout the triple occurring to an exponent divisible by four. In the latter case the only possible odd valuation would be that of 2. This does not address odd terms with general exponents ≥4.

The same triangle with legs u²−v² and 2uv when the odd terms are squares u² and v² shows that the squarefree part of uv(u²−v²) must be congruent. The difference case is forced for odd squares since their sum is 2 modulo 8.

## Second search result

The independent run through 10²¹ generated the same 369,613 odd and 1,107,828 even values. It retained 7,659,846,914 pairs after the small prime sieve and made 261,271,701 exact lookups. The final primitive count was zero. Both programs finished successfully. Neither computation is a proof over the unbounded range.

For the classical fact that 1, 2 and 3 are noncongruent see [Harvard College Mathematics Review 2.2, p. 60](https://people.math.harvard.edu/hcmr/issues/2a.pdf#page=62).

More generally label the odd terms U and V, and the even term E. Necessarily U ≡ ±V modulo 16. Hence UV is a fourth power or the negative of a fourth power modulo 16 whenever one of U,V is a fourth power modulo 16 (an odd fourth power is 1). When exactly one odd prime p in UV has an exponent e not divisible by four, its residue satisfies pᵉ ≡ ±1 modulo 16. For odd e the odd units have exponent four and raising to e is invertible, giving p ≡ ±1 modulo 16. For e ≡ 2 modulo 4 the square cannot be −1, giving p ≡ ±1 modulo 8. This condition concerns UV only, regardless of the factorisation of E.

When U and V are squares, the triangle argument requires that the product of the following *distinct* primes be a congruent number.

* Primes of UV of valuation 2 modulo 4.
* Primes of E of odd valuation, including 2 if applicable.

This follows by taking the squarefree part of √(UV)E, using coprimality. It is an obstruction at every height. It is not sufficient for an identity to exist.

Further reductions appear in [descent.md](descent.md). In particular the least-height descent works only when 32 divides the even term.
