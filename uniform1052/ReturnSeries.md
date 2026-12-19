# A cost bound from a single outgoing copy

This paper argument uses an integer truncation of a reciprocal series. With the hypotheses of [WeightedThree](WeightedThree.md) it reduces the unpaired chain to at most **four** repeated bases and the unpaired fork to at most **five**. It also applies locally at arbitrary determinant.

## One marked payment

Take a group based at b^e of cost c. After all simple descendants are processed let it pay t copies of b back to itself and just one other copy x. Write d=e−t. If t≥1, then

    b ≤ 2^((d+1)c−d+1).                                      (1)

Here x need only be an integer. To prove this, express the group as a tree using the unique parents of simple vertices. Each node value is its dyadic multiplier times its children and repeated payments, minus one. For the top row move the minus one to the left, giving b^e+1. Mark the unique path to x. Multiplying out along it gives

    b^e+1 = J(b) x − K(b).

More explicitly, at each node on the path take the multiplier M_i consisting of the dyadic factor times all other children and payments. Index from the root at zero through the last supplier at l. Then J is the product of the M_i and K is the sum of prefix products ending at 0 through l−1. For a direct payment K=0. Thus K/J is a sum of reciprocals of nonempty suffix products starting at 1 through l. Every multiplier is at least two even at b=1, because every off-path simple subtree evaluates to at least one there. Consequently J(1)≥2 and K(1)/J(1)<1.

Put s=1/b and j(s)=s^t J(1/s). Then j has integer coefficients all divisible by two from the top multiplier. Its constant U is positive and at most 2^c, by multiplying leading coefficients and bounding each constant subtree by the product of its dyadic factors. Both 1/j and K/J have nonnegative power series in s converging at s=1. Indeed, normalise each subtree by its degree (the number of copies of b below it). Before the subtraction the normalised reciprocal is a product of the children's normalised reciprocals divided by the dyadic factor. If this reciprocal is F and the degree is r, after subtraction it is F/(1−s^r F). Here F(1)≤1/2, justifying the geometric series even at degree zero. Suffix reciprocals also include a nonnegative monomial recording their degree.

Now

    x = s^(−d)/j(s) + s^t/j(s) + K/J.

Keep all terms through degree zero. The retained rational has denominator dividing U(U/2)^d, since the degree-i coefficient of 1/j has denominator dividing U(U/2)^i by the coefficient recurrence, and the constant of K/J has denominator dividing U. The omitted part is strictly positive by t≥1 and at most 2/b by evaluating the nonnegative series at one after removing one factor s. Since x is an integer this proves (1).

## Applying the weights

Use the notation of [WeightedThree](WeightedThree.md), in particular R<log₂ p and R>W−(n−1). In a chain, the terminal has at least one self-return and d=3, so log₂ p≤4c_n−2. For n≥5,

    W−(n−1) ≥ (n−1)c_n + (n−1)(n−4)/2,

a contradiction. The same calculation excludes a fork with n≥5 if its smaller leaf has a self-return, since then d=2 and log₂ p≤3c_n−1.

## The fork with a square smaller leaf

Write c=c_n, f=c_(n−1), and x for the last stem base. The smaller leaf pays only y and has no returns. Its path formula gives

    y = (p²+L)/U,     1≤L≤U≤2^c.

Here L=1+K and U=J are constants with K<J. For the y group, mark x, leaving t copies of y and one copy of p among the other payments. Use s=1/p and z=1/y as independent variables. As before put j=s z^t J and V=j(0,0). Normalise by both degrees, counting the two types of payments separately. The identical geometric expansion, with a monomial in place of s^r, gives

    x = s y² F(s,z) + s z^t F(s,z) + G(s,z),
    F=1/j,    G=K/J,    F(1,1)≤1/2,    G(1,1)<1.

Both series have nonnegative coefficients. The integer polynomial j has even coefficients and 0<V≤2^f.

In the first term retain only monomials s^i z^k of F with k≤2, substituting y^(2−k)=(p²+L)^(2−k)/U^(2−k) and keeping nonnegative powers of p. Retain also G(0,0). The denominator divides U² V(V/2)^3. Indeed only i+2k≤3 contributes, so the total coefficient degree i+k is at most three. The same recurrence applies in two variables. The constant of G has denominator dividing V by normalising K and J with the same monomial.

The error is positive because the second term is omitted. If p<U the bound below already holds. Otherwise z≤U/p²≤s. In the first term, the discarded parts for k≤2 are bounded by 4s times the corresponding coefficient sum, since (1+L)/U≤2. For k>2 use y^(2−k)≤1, giving at most s times the corresponding sum. Thus the first error is at most 2s, the second at most s/2 and the third at most s. Integrality yields

    p ≤ 4 U² V(V/2)^3 ≤ 2^(2c+4f−1).

But W−(n−1)≥(n−1)c+(n−2)f+(n−3)(n−2)/2−(n−1), which for n≥6 exceeds 2c+4f−1. Thus n≤5. This leaves an explicit short list of lengths and does not settle the unpaired cases.

## Details of the series calculation

For a subtree polynomial P in b (or in p,y), use the vector a of the counts of variable payments below it, including payments at its top. Its normalisation is N(s)=s^a P(1/s), using componentwise reciprocals and monomials in the two-variable case. A variable payment alone has normalisation one. At a simple node of dyadic multiplier D≥2 the recursion is

    N = D ∏ N_child − s^a.

This identity includes constant subtrees where a=0. Inductively each child reciprocal has nonnegative coefficients with finite sum at most one. For F=(∏ N_child^(-1))/D the series ∑_{r≥0} s^(ra) F^(r+1) has sum at most one on the all-ones vector by the geometric series. Nonnegativity justifies regrouping by degree, even for a=0. Multiplication by N gives the identity one. This proves both convergence and the sign claim. The top dyadic factor divides every coefficient of J. Normalising reverses the coefficient order, so U or V is even. Each constant of a normalised subtree is positive by the recursion at zero, including the case a=0, and bounded by the product of its dyadic factors. The coefficient bound also follows directly by writing j=2g, g(0)=M. For the coefficients h of 1/j,

    h_0=1/(2M),     h_a=−∑_{0<b≤a} g_b h_(a−b) / M.

Here the sum ranges over nonzero multi-indices b bounded coordinatewise by a. By induction the denominator divides 2M^(1+|a|) where |a| is total degree. This includes the univariate recurrence.

## Consequence for general groups

The marked path may end at any one external payment x, even with other external payments of product M. Treat all these other copies as fixed integer multipliers, including any additional copies of x. The identical argument gives U≤2^c M and, if there is at least one self-return,

    b ≤ U^(d+1)/2^(d−1),       2^c M x = A b^d.

Here A is the full group abundance. Consequently every outgoing external prime obeys

    x ≤ A b^(d−1/(d+1)) / 2^((d−1)/(d+1)).

There is no determinant hypothesis. The important extra assumption is a self-return. When t=0 the integrality argument can have zero remainder. For instance 5²+1=2·13 has no return. More generally one may mark a whole product of external payments made at the very same node, since they enter that node as a single multiplier. The estimate then applies to their product.

[ReturnGap.lean](ReturnGap.lean) checks the integer separation and the passage to the powered output inequality. Run `bash check.sh ReturnGap` for the [axiom report](ReturnGap.log). It assumes the strict positive tail, its upper bound and the denominator bound. It does not formalise the series or the tree construction.
