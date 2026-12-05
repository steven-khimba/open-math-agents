# Fixed-support binary input and a bounded-complexity retained block

## Statement

Let `a` tend to infinity through binary exponents of candidate unitary perfect numbers. In a block `K` of odd rows, each full row value is `x_p=p^e` for an odd prime `p>3` and has `v_2(x_p+1)=1`. Choose at most one retained payment from each row, to a prime in `K`, and write

```
x_p+1 = 2D_p q^u
```

for that retained payment, or `x_p+1=2D_p` if there is none. Here `D_p` is odd. Incoming genuine receipts and all odd payments omitted from the retained graph account for the remainder of each row's exact valuation. Assume fixed upper bounds on the number of receipt vertices (genuine or omitted) and the number of rows with `D_p>1`, and assume `B=log(∏D_p)` is bounded by a fixed power of `log a`. Assume `|K|≤a`.

Suppose a fixed number of designated binary payments into actual bases of `K` account for the seed up to controlled factors. Formally, let `P_i^{v_i}` be the exact binary payments at those bases and suppose

```
2^a+1 = (∏_ν S_ν^{c_ν})(∏_i P_i^{v_i}),
```

where the `S_ν` are positive odd integers, `1+log S_ν` is polylogarithmic, the number of `S_ν` is bounded, and `c_ν` are nonnegative integers bounded by a fixed power of `a`. Every other genuine receipt in `K` has prime base of polylogarithmic logarithmic height. This includes the case where the exact seed cofactor after the designated powers has polylogarithmic bit height. No such block can occur for arbitrarily large `a`. There is no assumption on the cyclotomic layers of the designated inputs, no assumption that the designated primes actually have large bit heights, and no restriction on the valuation exponents of ordinary other receipts beyond their being actual receipts.

The theorem applies to any choice of one retained payment per row satisfying the stated bounds. It allows odd omitted payments to stay inside the block.

## Retained spines and height conventions

A receipt vertex has a genuine input or an omitted input. Mark every receipt vertex, every retained merge, and every retained sink. Every vertex of retained indegree zero is marked, since it must receive a genuine or omitted payment. The sum of indegrees in the retained functional graph gives

```
#(indegree zero) = #(sinks) + Σ_(indegree≥2) (indegree−1),
```

so the number of marks is bounded. An unmarked vertex has exactly one retained predecessor and one retained successor, and receives its entire full power from that predecessor. Every retained cycle has a mark: otherwise the product of its row equations gives `∏(1+1/x)=2^z∏D>1`, with all full powers cancelling, although each individual factor is below 2. Thus every retained edge belongs to a spine between consecutive marks, following the retained orientation and allowing a loop at a mark. Each spine has positive length. Its exact equation is

```
p^e = 2^L D q^u − W,   0<W<2^L D.
```

Indeed, if its `L` edges have factors `K_j=2D_j≥2`, their affine equations are `x_j=K_j x_(j+1)−1`, with the endpoint value interpreted as the payment `q^u`. Write `M=∏K_j=2^L D`. Iteration gives `W=1+K_0+⋯+K_0⋯K_(L−2)<M`. The inverse logarithmic form is strictly positive and bounded by `2q^(−u)`.

Let `J_*` be the product of genuine and omitted receipts into the block, including those omitted payments whose originating rows are inside it. Multiplying the row equations cancels the retained payments and gives `J_*∏(1+1/x)=2^|K|∏D_p`, making `log J_*` at most `O(a+B)`. For any transient vertex, the retained ancestor subtree gives a cut bounding its retained outgoing power by its total genuine and omitted receipts, because each row contributes a factor `(1+1/x)/2<1` and each omitted factor appears in the denominator of its cut. The incoming retained subtrees at a vertex are disjoint, so its full power is at most `J_*`. For a retained cycle with `z` rows, external input `J` and omitted product `D_C`, its cycle form is

```
2^z D_C = J ∏_(p on C)(1+1/x_p) > J.
```

Here `J` includes attached transient outputs and is at most `J_*` by the preceding cut. The integer gap on the left is at least 1, giving `min x_p ≤ z 2^z D_C` by `1−exp(−t)≤t` and `log(1+1/x)≤1/x`. Along the cycle each successive full power is greater than its predecessor divided by `2D_p`, so the maximum has logarithm `O(a+B)`. Consequently all exponents, lengths and coefficients formed by a fixed number of additions and multiplications are bounded by a fixed power of `a`.

Pass to a subsequence and label the finitely many marked primes ordinary when their logarithmic heights are bounded by a fixed power of `log a`. Label the others giant when their logarithmic heights grow faster than every power of `log a`. This can be done one mark at a time by taking an infinite subsequence with a fixed polylogarithmic upper bound whenever one exists. Order marks by base after fixing the finite number of marks. Call an error negligible if its absolute value is `O(exp(−(log a)^j))` for every fixed `j`. A bounded sum of negligible errors, even after multiplication by coefficients polynomial in `a`, is negligible. By the real rational case of [Matveev's linear-form theorem](https://www.mathnet.ru/eng/im314), any nonvanishing linear form with boundedly many integer logarithms of ordinary height and with coefficients polynomial in `a` has absolute value at least `exp(−(log a)^C)` for some fixed `C`. Coefficients and bases may vary with `a` subject to these bounds.

A useful backward step is to write a remaining spine of `n` edges using the frontier `Y=x_n−1≥2`. With trailing completely pure length `h` and remaining omitted product `D'`, exact iteration gives

```
x_0−1 = 2^n D' Y + Σ_(j<n) (K_j−2)∏_(l<j)K_l,
0 < log(x_0/(2^n D'Y)) < 3/(2^h Y).
```

For the inequality, divide each contribution by `2^n D'`. The last `h` terms vanish, and the term indexed by `j<n−h` is smaller than `2^−(n−1−j)`. Their geometric sum is below `2^(1−h)` and the extra constant 1 in `x_0` contributes at most `2^−n`. If `h` and `log Y` are polylogarithmic, cross the tail and one branch `K` by updating `Y` to `K 2^h Y+K−2`. Since `log K≤B+log 2`, the new frontier is polylogarithmic. If no branch remains, the full head has polylogarithmic logarithm.

## Ordinary marked vertices are forward-closed

Suppose an ordinary marked prime `b` has a spine to a giant mark. The first affine equation gives a relation

```
V log p = E log b − A log 2 − log H + η,
V,E>0,  A≥0,  η>0 negligible.
```

Initially `V=u`, `E=e`, `A=L`, `H=D`, and `η=−log(1−W/(Mq^u))`. The number `H` is odd, and its logarithm is presented as a linear combination with positive integer coefficients of a bounded number of ordinary omitted-factor logarithms. Transport this equation along subsequent giant-to-giant spines by multiplying it by that spine's head exponent `f` and adding `V` times its inverse affine equation. The resulting `E,V,A` and multiplicities in `H` stay polynomially bounded, and the new error is a sum of strictly positive negligible errors.

Every resulting representation satisfies `log H/E=o(log b)`. Initially `e log b≥log p−O(1)` and `log D≤B`, giving the estimate because `p` is giant. At a later stage put `α=E/V`. The increment to `log H/E` on the next spine is `log D/(fα)`. The existing relation gives `α log b≥log p−η/V`. The increment is therefore `o(log b)` at a giant head, and there are boundedly many increments.

If the giant orbit next reaches an ordinary mark `q`, use its inverse form `L log 2+log D+u log q−f log p>0`. Multiply by `V` and replace `V log p` by `E log b−A log 2−log H`. This increases the form by `fη`, proving nonvanishing. The nonzero Matveev lower bound, together with the negligible replacement error and affine upper bound, makes `u log q` polylogarithmic. Now peel that spine backwards from `Y=q^u−1`. At each step the centred form is `f log p−n log 2−log D'−log Y`. If its replaced form vanished, test the exact integer equality at the ordinary prime `b`. Its valuation gives

```
fE log b ≤ f log H + V log(D'Y).
```

Since `log H/E=o(log b)`, this would imply `f log p=O(log(D'Y))+o(1)`. It contradicts the giant logarithmic height of `p` while the frontier stays polylogarithmic. Thus each replaced form is nonzero. Its original error is bounded by `3/(2^hY)` and the replacement error is negligible. Matveev bounds the trailing pure length. After a bounded number of branch crossings the whole giant head would have polylogarithmic logarithm, contradiction.

The other possibility for the orbit is a cycle of giant marks, since a sink has `x_p=2D_p−1` and is ordinary. To exclude this case no separate cycle-error estimate is needed. Sum the positive inverse affine forms around the compressed cycle. For a marked cycle prime `q` let `d_q=e_q−u_q≥0` be its excess over its cyclic predecessor's payment. The sum is

```
z log 2 + log D_C − Σ d_q log q > 0.
```

It is negligible because each inverse affine term ends at a giant base. One has a transported surrogate at every marked prime on this cycle, using its first occurrence if the orbit closes onto it a second time. Replacing those logarithms and clearing denominators increases the form, since each weight `d_q` is nonnegative. The replaced form is still negligible and nonzero. Matveev contradicts it. This proves ordinary forward closure, without controlling off-orbit donors or their exponents.

## Telescope the entire giant part and peel the ordinary endpoints

If there are no giant designated inputs, the exact seed form on controlled bases is positive and negligible, which alone contradicts Matveev. Otherwise sum the inverse affine equation of every spine whose head is giant. Every such spine exists since a giant head cannot be a sink. By ordinary forward closure a retained payment into a giant mark has a giant head. No omitted payment can reach a giant mark: it would make its prime divide `∏D_p`, contradicting the bound on `B`. The hypothesis on other genuine receipts now shows that the exact exponent at a giant mark, minus the sum of all internal giant-headed retained exponents at that mark, is precisely its designated binary exponent (zero if there is none). This uses the complete valuation identity at the mark and does not assume the giant part is a forest. Thus all giant logarithms cancel after adding the exact seed equation. The resulting controlled form is

```
(Σ L_i−a) log 2 + Σ log D_i + Σ_ν c_ν log S_ν
+ Σ_(ordinary designated i) v_i log P_i
+ Σ_(giant→ordinary spines i) u_i log q_i.
```

It is strictly positive. Its size is a sum of the negligible seed and giant-to-giant errors plus `O(q_i^(−u_i))` for the displayed ordinary endpoints. If there are no ordinary endpoints, it is negligible and Matveev gives a contradiction. Otherwise Matveev implies at least one such endpoint power has polylogarithmic logarithm. The ordinary endpoint primes need not be distinct and their own external valuation units are irrelevant.

For an ordinary endpoint with its controlled power, centre that spine at frontier `Y=q_i^u_i−1` and use the exact centred relation from the backward step. Keep all other giant-headed spines in the sum, using centred relations where available and inverse affine relations elsewhere. No giant coefficients change: the head exponent stays the full `e_p`, and a centred spine has no giant endpoint. The new form consists of one integer multiple of `log 2` plus the logarithms of the positive integer cofactor terms with nonnegative exponents, the ordinary designated prime contributions, the uncentred ordinary endpoint powers, and every centred frontier `Y`. Its absolute error is bounded by the negligible terms, `O(q_i^(−u_i))` for uncentred ordinary endpoints, and `O(1/(2^hY))` for centred spines. The signs in this error bound need not agree because centring reverses the sign of that spine's inverse correction.

The main form cannot vanish if an uncentred ordinary endpoint remains, or if an ordinary designated contribution is present, because the positive integer product on the other side of the power of 2 would have an odd prime divisor. Otherwise vanishing requires that every spine factor `D` still in the form be 1 and every centred frontier be a power of 2. At least one centred spine remains. Its positive-length remainder is entirely pure, so the exact centre gives `p^e−1=2^nY`, a power of 2. For an odd prime `p>3`, this forces `e=1` and `p` Fermat. An odd `e>1` gives a nontrivial odd geometric factor, and an even `e` forces the adjacent even factors `p^(e/2)−1` and `p^(e/2)+1` to equal 2 and 4, yielding `p=3`. If `p>3` and `p−1=2^k`, primality forces `k` to be a power of 2, hence `k` is even and `3|(p+1)/2`. The first remaining pure retained edge pays the entire odd factor `(p+1)/2` into a prime power whose prime lies in the block and is greater than 3. This is impossible. The main form is therefore nonzero in all cases.

Each Matveev application now either makes a further ordinary endpoint power polylogarithmic or bounds the trailing pure length of a centred spine. In the first case centre that endpoint. In the second, cross one branch and retain a polylogarithmic frontier, or, if there is no branch left, contradict the giant head with the polylogarithmic height of the entire remaining pure spine. If crossing the branch exhausts the spine it already gives that contradiction. The number of endpoint centres and branch crossings is bounded, so the process terminates in a contradiction. This proves the theorem.

## Scope for Erdős 1052

This gives a necessary escape condition for a bounded-complexity dominant high block. A hypothetical sequence cannot put all the binary seed's uncontrolled support inside this block while every nonbinary receipt at a giant base is excluded. It neither assumes nor proves that the onset of a non-squarefree odd part, the hypothesis of `R1.H2`, satisfies those conditions. In particular unrestricted branching, many receipts, or a giant receipt from another block remain outside this argument.
