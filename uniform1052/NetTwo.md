# Net indegree two forces a power-of-two exponent

**Paper theorem.** In any unitary perfect number, suppose the full power of an odd prime b is b^e with e≥2. If exactly e−2 copies of b are supplied by its own simple descendants, then e is a power of two. This requires no bound on the determinant, the other repeated powers or the binary exponent.

## Splitting a row

If an odd prime ℓ divides e, write e=tℓ and split

    b^e+1 = (b^t+1) N,       N=(b^e+1)/(b^t+1).

Assign the simple descendants to their factors. Any prime shared by the factors is repeated, so it causes no ambiguity. For a factor of leading degree w with j copies of b returned, processing its simple descendants of abundance A gives an integer coefficient U by

    factor · A = U b^j.

If there is a return then at least one simple row is needed, so U≥2. For N we have N<b^(e−t) and A<2, whence j<e−t. For the first factor, (1+1/b^t)A need not be below two. Instead if j≥t, retaining just the simple paths giving t returns and expanding any omitted copies into the coefficients gives an even U strictly below 2(1+1/b^t). Thus U=2. This is impossible since the first factor itself is even and a return needs another even coefficient. Therefore both factors have degree minus returns at least one. Their sum is two, so each is one.

When t≥2 the first factor now has t−1 returns. We justify using [the unit proof](UniqueComponent.md) for a virtual power. Retain the paths to those returns, including the virtual root. Let s count the retained rows and U be their even coefficient product. Each row is at least 2b−1. If U≥2b then since A<2 we have U<2b+2/b^(t−1), forcing U=2b. This is impossible because the root and at least one simple row make U divisible by four. Thus U<2b, exactly the strict inequality needed in (1) of the unit proof. Its branching and chain argument forces t=2 and b=3.

For this exception N returns e−3 copies. Its quotient by 3^(e−3) lies strictly above 27/10 and at most 73/27, since e≥6. Retain just the simple paths producing those returns and absorb omitted factors in coefficients. The coefficient product is even, strictly above 27/10 and below 2·73/27, hence four. At most two simple rows could remain, each at least 5. But (73/27)(6/5)²<4. This excludes every t≥2.

## The odd exponent case

Now t=1 and e=ℓ≥3. All e−2 returns come from N. Retain only the simple paths producing them. Put s equal to the number of retained simple rows and U equal to the product of their even coefficients times the odd omitted part of N. Each retained simple row has value at least 2b−1. With A their abundance,

    b−1 < N/b^(e−2) ≤ b−1+1/b < b,
    U = A N/b^(e−2),      b+1 ≤ U < 2b,     2^s ≤ U,
    U−b < U(1−1/A) ≤ U s/(2b) < s.

The lower bound uses evenness. For b=3,5,7,11,13, [exact arithmetic](net_two.py) excludes every such U,s using U≤(b−1+1/b)(2b/(2b−1))^s. Assume b≥17.

## The linear coefficient

At each retained simple node v write its prime as a polynomial value P_v(b), recursively using

    P_v(X)=B_v X^h ∏ P_child(X) − 1,

where h counts copies returned there and B_v is even. Each retained leaf returns at least one copy. Let U_v be the coefficient product in its subtree. The polynomial P for N is the product over forest roots times the odd omitted part of N. In particular P(b)=N. Every node has odd constant with absolute value at most U_v−1 by induction. Hence P(0) is odd, |P(0)|<U<2b and P(0)≡1 mod b. Only 1 is possible. Thus the omitted multiplier is one and every root constant has absolute value one.

For a node with constant −1 there must be a return at that node, since no child has zero constant. Its linear coefficient has absolute value at most U_v by direct differentiation. For a node with constant +1 the multiplier must be two, the return count zero and the child constants of absolute value one with product +1. We claim its derivative at zero has magnitude at most 3U_v/4. The same bound holds for the top product P.

Indeed a single child must have constant +1 so the bound propagates by induction. At a branching node the product rule costs at most the sum of child coefficient products, before applying the common multiplier. For two products u,v≥2 with at least one ≥4, u+v≤3uv/4. For three or more the same bound follows by grouping the first two (their sum is at most their product) and proceeding inductively. With exactly two products both two, the children are leaves of the form 2X^h−1. At most one can have h=1 because the two primes are distinct. Their combined derivative then costs at most two. This proves the claim, including the top product, which has no subtraction and multiplier one.

But N≡1−b modulo b². Hence P'(0)≡−1 modulo b. It is even because every nonconstant coefficient at a simple node is even. Thus |P'(0)|≥b−1. This contradicts 3U/4<b−1. For the latter, s≤5 gives U≤b+4 and b≥17. For s≥6 use 6s+2≤2^s≤U<2b and U<b+s.

[Lean](NetTwo.lean) isolates the numerical branching and final size bounds. The polynomial and graph reasoning is on paper. [Small-case output](net_two.log) covers the finite arithmetic.

## A large outgoing prime at arbitrary net indegree

More generally, suppose the b group has net indegree d, and sends a prime y>b^(d−1) to another repeated base. Then e is a power of two. This assertion includes d≥3.

Indeed take the same factorisation with an odd divisor ℓ. Both factors have positive degree minus returns, as proved above. The factor paying y therefore has degree w and returns j with w−j≤d−1. If this factor is b^t+1, the coefficient after processing descendants is even, divisible by y and strictly below 2(b^(t−j)+1). This is impossible. For N the coefficient is strictly below 2b^(w−j), also impossible if there is any simple row because that would make it even. Without a simple row there is no return and N itself is less than b^w, too small to pay y.
