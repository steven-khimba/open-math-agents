# Counting simple primes across the sizes of the split primes

Let n be unitary perfect. Write m for its number of odd primes,
U for the number of simple odd primes (exponent one) and k for the
number of split odd primes (at least two distinct suppliers, including
the binary row if applicable). All logs are binary except in log*,
which counts iterations of natural log to reach a value at most one.

**Conditional result.** For every fixed ε>0,

    log log n ≤ (1 + ε) U + O_ε((k+1) log(1+m/(k+1))).          (1)

For (1)–(3) use the rational abc inequality of [Height](Height.md)
and the degree-at-most-four input specified in [RepeatedFlow](RepeatedFlow.md#input-and-local-lemma).
The degree-four input is needed only for a pair of successive edges
joining three squares. This is a written deduction using those inputs.

For example, if k is bounded and m=(log n)^o(1), then
U ≥ (1−o(1)) log log n. Conversely
if k is bounded and U ≤ (1−δ) log log n for fixed δ>0,
then m ≥ (log n)^c for some c>0 depending on δ and the bound on k.
There is no height restriction on individual powers or on n.
The same reasoning improves the coefficient of k in
[Order8, equation (4)](Order8.md#a-global-bound-with-the-number-of-simple-and-split-primes)
under the additional input,

    log* n ≤ k + log*(U+2) + O(1).                                  (2)

Writing Q for the product of the distinct split odd primes, one
also has

    log log n ≤ (1 + ε) U + O_ε(1+log Q).                      (3)

With **rational abc alone**, for a tight fixed limit with finite open
support the number U(T) of simple rows up to T satisfies

    U(T) ≥ (1−o(1)) log log T.                              (4)

The rational-only argument gives a second estimate, valid even when
the split primes vary,

    log log n ≤ U + ε m + O_ε(k+1).                                 (4a)

Thus if m=O(log log n) and k=o(log log n), the simple rows alone
number at least (1−o(1))log log n, using only rational abc.

In (1) arbitrarily many repeated prime powers cost only polynomial
growth between successive split-prime sizes.

## Weights for successive repeated powers

Write X_p=p^e_p and H_p=log X_p. From an odd p draw a link to each
nonsplit odd q dividing X_p+1. Such a q is called a child. It has a
unique parent, and X_q divides X_p+1 and is at most (X_p+1)/2.
No links are drawn from 2.

There is an absolute δ₀>0 such that, for 0<δ≤δ₀, two links p→q→r
between three repeated rows cannot both satisfy

    H_child ≥ (1−δ) H_parent.

Indeed [the three-occurrence lemma](RepeatedFlow.md#input-and-local-lemma)
bounds H_p by a constant times the sum over the two links of
log((X_parent+1)/X_child). Each summand is at most twice the height
difference, since X_parent/X_child≥3/2. Thus two such links would
give H_p≤4Cδ H_p for a fixed C. Choose δ₀<1/(4C).

Fix 0<β<1 close to one and 0<δ<min(δ₀,1/4) small. Choose
0<η<1/8 sufficiently small that

    (1−2η)(1−η)(1−δ)^(β−1) ≥ 1.

Use these weights, setting d=1−2η.

* A simple odd row has W_p=(2H_p/(1−δ))^β.
* A repeated odd row with a repeated child of height at least
  (1−δ)H_p has W_p=d H_p^β.
* Every other odd row has W_p=H_p^β. Give the binary row W₂=(8H₂)^β.

For a repeated odd row p put R=1+Σ log q over split primes q≤X_p.
There is a constant C₁ depending only on the chosen parameters such
that

    H_p > C₁ R      ⇒      W_p ≤ Σ_(children q) W_q.                (5)

To prove this, set c_q=2 for simple children and 1 for repeated
children. The rational abc inequality with error η/4 at X_p+1 gives

    (1−η/4) H_p ≤ H_p/2 + R + (1/2) Σ c_q H_q + O_η(1).

Indeed each odd target is smaller than the supplier, and the radical
cost at a repeated child is at most half its height. With C₁ large,
Σ c_q H_q ≥ (1−η) H_p. A simple child with 2H_q≥(1−δ)H_p
pays for the parent alone. When every c_q H_q≤(1−δ)H_p we have

    Σ W_q ≥ d Σ (c_q H_q)^β
          ≥ d(1−δ)^(β−1)(1−η) H_p^β ≥ H_p^β.

Otherwise there is a repeated child q with H_q≥(1−δ)H_p. By
the exclusion of two consecutive links of this kind, W_q=H_q^β.
Concavity in the form Σ x_i^β≥(Σ x_i)^β yields

    Σ W_q ≥ (d(1−η)^β + (1−d)(1−δ)^β) H_p^β ≥ d H_p^β,

since (1−δ)^β≥1/2 and (1−η)^β≥1−η. This proves (5).

## Ordering the powers and the split bases separately

Process all full powers X in increasing order, including 2^a. Insert
a separate event at the value q for each split prime q, so this event
precedes the row X_q. Let R start at 1 and increase by log q at its
event. At odd row p it has exactly the value used in (5).

Keep every processed row active until its parent link is processed.
Thus processing an odd row removes its children and inserts that row.
The binary row remains active once inserted. At a proper prefix
let A be the product of active powers. Cancelling each removed
power against its parent's successor, the prefix abundance is P/A
for integer P. Apart from a possible binary successor 2^a+1,
the numerator is supported on 2 and the split primes already seen.
Writing Y for the next power gives

    1 ≤ D=2A−P ≤ 2(m+1)A/Y.

Indeed the prefix product is strictly below two, with its remaining
difference at most twice the reciprocal sum of the tail.

Apply rational abc to P+D=2A with fixed error η. Dividing by the
common gcd g bounds the radical by rad(2AP) D/g. Restoring the
factor g in the size inequality and using the upper bound on D gives

    log Y ≤ η log(2A) + log rad(2AP) + log(m+1) + O_η(1).           (6)

An active odd row contributes H_p/e_p+ηH_p to the right, and 2
and the split-prime support cost at most R. If inserted, the binary
row costs at most 3H₂ in addition, since log(2^a+1)≤2H₂.
This is the benefit of using the radical of the active product.
A square contributes only half its height before the error term.

Put C₀=(1/2+η)^β/d and use

    B=(C₃ log(2(m+1)))^β + C₀ Σ_active W_p,       L=B+R^β,

with C₃ sufficiently large. By (6), (log Y)^β≤L. In fact for a
simple row, (H_p+ηH_p)^β≤C₀ W_p, while for a repeated odd row
((1/2+η)H_p)^β≤C₀ W_p. The enlarged binary weight handles 3H₂.

At a simple insertion L grows by a factor at most

    F=1+C₀ (2/(1−δ))^β,

and at the single binary insertion by a factor at most 1+C₀ 8^β.
At a repeated insertion L does not increase by (5), except possibly
for an additive cost at most C₂ R^β when H_p≤C₁ R. At a split
event q we have q≤Y since X_q has yet to appear. The increment
of R^β is at most (log q)^β≤L, so L at most doubles.

Group the row insertions into k+1 intervals between split events,
allowing empty intervals. In an interval of length l with u simple
rows, R is fixed. The running maximum of B+R^β up to the end of
the interval is at most its previous running maximum multiplied by

    F^u (1+C₂ l)

and a factor 1+C₀ 8^β if it contains the binary insertion. At each
split event the running maximum at most doubles. Thus with H the
largest row height,

    H^β ≤ O_ε(1) (1+(log(2(m+1)))^β) 2^k F^U ∏_(intervals) (1+C₂ l).

The lengths sum to m+1. Taking logs, using the arithmetic-geometric
mean and log n≤(m+1)H proves (1), since (log F)/β can be made
smaller than 1+ε by taking β close to one and δ,η small.
The additive log(m+1) and k are absorbed by the error in (1).

## Prepaying all split primes

Alternatively use R=1+log Q from the start. In a single interval
of length m+1 the same argument gives

    H^β ≤ O_ε(1) F^U (1+(log(2(m+1)))^β + (m+1)R^β).

By the count in the final proof below, m≤4U+O(2^(12R)). Thus
log(m+1)≪log(U+2)+R. Taking logs in the height estimate and
absorbing the log(U+2) term into arbitrarily small extra slack
on U proves (3). In particular when U=o(log log n) the product of
the distinct split primes must exceed a fixed positive power of
log n for sufficiently large n.

## Using only rational abc

For (4a) discard the weights (5). Keep the same active products
and the split-prime events. For small fixed 0<η<1/8 give each
odd row the weight w_p=(1/e_p+η)H_p and give the binary row
weight 3H₂. Use

    L=Σ_active w_p + (C_η log(2(m+1)) + R)/η.

For sufficiently large C_η, (6) gives log Y≤L. A simple insertion
therefore increases L by a factor at most 2+η. The binary insertion
costs a factor at most four, and each split event at most 1+1/η.

At a repeated odd insertion put J=Σ_(children q) w_q. Rational abc
applied just to X_p+1 with error η gives

    (1−1/e_p−η) H_p ≤ J + R + O_η(1) ≤ J + η L,

where the constant in L was chosen to cover this use as well.
Since e_p≥2,

    w_p ≤ [(1/2+η)/(1/2−η)] (J+η L).

Removing the children subtracts J, so the factor per repeated
insertion is at most 1+O(η) with an absolute constant. Iterating
and using log n≤(m+1)H gives

    log log n ≤ U + O(η m) + O_η(k+1+log(m+1)),

where the coefficient of log(m+1) can also be taken absolute.
Choosing η fixed sufficiently small and absorbing log(m+1)
proves (4a).

For (4) use the [fixed limit](OpenBoundary.md), with open primes
in place of split primes and no binary row. Every closed edge has
the same full-power property. Let the number of open primes be k.
For a prefix with next power Y the remaining reciprocal sum is O_k((1+log Y)^(k+1)/Y) by
[the chain bound](FirstMissingPower.md#proof). To recall the count,
choose one child per row having any. The resulting disjoint chains
end at minima Z with Z+1 supported on 2 and the k open primes.
Up to 2Y there are O_k((1+log Y)^(k+1)) such minima. Each chain
has at most two terms in [Y,2Y), since X−1 at least doubles
on ascending a step. Summing over doubling intervals gives the
stated tail bound.

Since the limiting product is two, the active denominator argument
now gives D≤O_k(A(1+log Y)^(k+1)/Y). Thus (6) becomes

    log Y ≤ η log(2A) + log rad(2AP) + O_(η,k)(1+log log Y).

Absorb the last term into η log Y+O_(η,k)(1). Use the same linear
weights as for (4a), fixed R, and a sufficiently large constant
in place of C_η log(2(m+1)) in L. Then log Y≤L/(1−η). The simple
insertion factor is 2+O(η) and the repeated insertion factor is
still 1+O(η). For the prefix through T, its length is at most
4U(T)+O_R(1) by [Order8](Order8.md). Taking Y to be the first
power greater than T gives

    log log T ≤ (1+O(η)) U(T) + O_(η,R)(1).

Taking η arbitrarily small proves (4).

## Charging one exponential level per split prime

For (2) return to the finite number n and fix all weight parameters.
At a proper prefix the tail reciprocal sum is O((U+2)/√Y).
Indeed the simple rows and binary row contribute at most (U+1)/Y.
Repeated rows with base below √Y cost at most 1/√Y together
and the rest are bounded by summing inverse squares. We may thus
use

    log Y ≤ 2 Σ_active H_p + C₃ log(U+2).

Use B=(C₃ log(U+2))^β + 2^β Σ_active W_p/d. All the preceding
growth rules hold with changed absolute constants.

Before the next split event, let R be the current value and j the
number of split events processed. Every prefix to this point has
at most

    O(U+2^(12R))

rows. Indeed its odd rows pay only these j split primes and their
closed children, all contained in the prefix. The proof of
[Order8 (2)](Order8.md#counting-the-children) gives at most
4U+O(2^j+j+2^(12R)) odd rows, since the V exceptions there
satisfy X+1≪2^(12R) by rational abc with error 1/12. Also j≤R.
The same estimate holds in the final interval.

Let P be the running maximum of B+R^β+U+2. One interval and the
following split event increase P to at most exp(C₄ P^C₅), for
absolute positive constants. This follows by the preceding length
bound, R≤P^(1/β) and the constant factor per simple row. The same
holds for the last interval, where one may also include log n in
the new maximum by log n≤(m+1)H. Initially P=O(U+2).

Choose a fixed polynomial G(x)=A x^b with b>C₅ and A sufficiently
large. Then G(exp(C₄ x^C₅))≤exp(G(x)) for all x≥2. Each of the
k+1 intervals therefore costs at most one exponential level after
applying G. This proves (2).

The estimates leave open a large supply of simple primes and the
possibility of many split primes. In particular they do not prove
finiteness in either of those regimes.

## Finite checks

The active-denominator divisibility and the inequality
Y≤2(m+1) times that denominator bound were checked by exact
integer arithmetic on all 25 proper prefixes, including the empty
ones, of 6, 60, 90, 87360 and 146361946186458562560000.
Numerical substitutions with β=1−z, δ=z/2 and η=z²/8 at six
values of z from 0.2 down to 0.00001 checked the two numerical
weight comparisons and the approach of (log F)/β to one.
These substitutions do not evaluate the unknown arithmetic
threshold δ₀. The comparisons and the limit follow directly from
the proof, independently of these checks.
