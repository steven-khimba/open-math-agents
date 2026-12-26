# Fixed rows require simple primes or payments to large open targets

Consider any collection of odd prime powers X=p^e, with distinct prime
bases. Declare some odd targets open. For every other odd q dividing
any X+1, require a unique supplier X, with q^ν_q(X+1) itself a row of
the collection. Call this a closed child. This covers both a unitary
perfect number (declare its split odd targets open, counting 2 as a
possible supplier) and the [fixed limit](OpenBoundary.md). A closed
child is at most (X+1)/2, so every prefix X≤T contains all its closed
children.

Write N,U,V for the counts up to T of all rows, exponent-one rows and
rows of odd exponent at least three, respectively. Fix any finite set
S of k odd primes. Mark a row if it pays an open target outside S.
Let M count marked nonsimple rows in the prefix. Then

    N ≤ 3(U+V) + 2M + 2(2^k−1) + k.                             (1)

Using the fixed-error [rational abc inequality](Height.md#input-and-scope)
also gives

    N ≤ 4U + 3M + O_S(1).                                       (2)

The constant is uniform in the collection and T. In particular with
only finitely many open targets at least one third of the rows have
odd exponent asymptotically in every growing prefix. With the abc
input at least one quarter are simple. A tight limiting product of
two is necessarily infinite by the binary valuation. If it has only
finitely many fixed simple rows, at least a third of its rows in
each sufficiently large prefix, up to a vanishing proportional error,
pay open targets outside **any** prescribed finite set.

## The exceptional Pell label

For an even exponent write x=p^(e/2) and X+1=D y² with D squarefree.
Then D is twice an odd number. The [negative Pell descent](PellSupply.md#parity-labels-and-negative-pell-descent)
shows that a given D>2 occurs at most once. Write A for the count
of these rows and C for the count with D=2.

For D=2 the odd parts of the successors are pairwise coprime and
none has any prime factor that is the base of another D=2 row.
Here are details. Put

    (1+√2)^m = A_m+B_m√2.

By [Pell descent](PellSupply.md#the-exceptional-label-2-has-bounded-reciprocal-mass),
x=A_m and y=B_m for an odd m>1. In fact m is prime. For any prime
j dividing m let t=m/j. The binomial expansion gives

    A_m = Σ_(r odd) binom(t,r) A_j^r (2B_j²)^((t−r)/2).

Thus A_j>1 divides A_m and A_j=p^b for some b≥1. Since p does not
divide 2B_j the first term has valuation b+ν_p(t). Every r≥3 term
has valuation at least rb+ν_p(t)−ν_p(r)>b+ν_p(t). It follows that
A_m/A_j=p^ν_p(t)≤t, impossible for t>1 by the first term alone.

The numbers B_m are odd and greater than one for these indices. For
any odd prime r take u²=2 in the field of r² elements and put α=1+u.
Then 1−u=−α^(−1). If r divides B_m we have α^(2m)=−1. Since
α²+1=2uα is nonzero and m is an odd prime, α has order 4m. This
determines m and excludes r dividing any A_j of odd index, which
would give α^(2j)=1. This proves both disjointness assertions.

## Counting the children

Marking can be weakened as follows, with M still counting the
resulting marked rows.

* For A rows mark exactly if an open prime outside S occurs to odd
  valuation. Each unmarked row without an odd-exponent closed child
  has label 2 times a nonempty squarefree product from S. Thus at
  most 2^k−1 such rows occur. Every other unmarked A row selects a
  closed child counted by U or V.
* For C rows mark exactly if there is no closed child and there is
  an open target outside S. At most k unmarked C rows have no
  closed child by disjointness. Each other unmarked C row selects
  an A child, since all its odd valuations are even and no C child
  is possible.
* For V rows mark exactly if an open prime outside S occurs to
  valuation exactly one. Under the abc input every sufficiently
  large unmarked V row selects a simple closed child. Otherwise
  with R=2∏_(q in S) q we have

      rad(X(X+1)) ≤ p R √(X+1) ≤ R (X+1)^(5/6).

  This bounds X in terms of S by using error 1/12 in abc.

All selected targets are distinct by the closed-child rule. With
M_A,M_C,M_V the corresponding mark counts this gives

    A ≤ U+V+M_A+2^k−1,        C ≤ A+M_C+k.

Adding proves (1). For (2) we also have

    V ≤ U+M_V+O_S(1),        A+V ≤ U+V+M_A+M_V+O_S(1),

by counting A and V selections together. Substitution gives the
sharper error 3M_V+2M_A+M_C+O_S(1) in (2).

## Large products on individual rows

Write N for the size of the prefix and allow S to vary with
log R=o(log N), using natural logs. Fix ε in (0,1). Modify the
mark conditions above as follows.

* An A row is marked exactly if it has no odd-exponent closed child
  and the product of the open primes outside S occurring to odd
  valuation is at least N^(1−ε).
* A C row is marked exactly if it has no closed child and the odd
  part of its successor supported outside S is at least N^(2−2ε).
* A V row is marked exactly if it has no simple closed child and the
  product of the open primes outside S occurring to valuation one
  is at least N^(1−ε).

Then under the abc input

    4U + 3M_V + 2M_A + M_C ≥ N−o(N).                              (3)

Indeed an A failure of selection without a mark has D≤R N^(1−ε),
giving o(N) rows by label uniqueness. At most k exceptional C rows
pay a prime in S. For the rest with no closed child and no mark
we have B_m<N^(1−ε), giving o(N) possibilities by distinctness.
For V put W equal to the indicated product and suppose there
is no simple closed child. Then

    rad(X(X+1)) ≤ p √(RW(X+1)).

Every prime occurring only once in the successor divides RW, and
all other prime factors have multiplicity at least two, proving
this inequality. Hence for any fixed η in (0,1/6) the abc input
gives

    RW ≫_η (X+1)^(1−2η)/p² ≥ p^(1−6η).

Choosing η=ε/12, an unmarked such p is at most
N^((1−ε+o(1))/(1−ε/2)). This again gives o(N) exceptions by
distinct bases. The same selection count now proves (3). Without
abc the A and C conclusions still give

    3(U+V) + 2M_A + M_C ≥ N−o(N).

Taking S to be the odd primes up to c log N with small fixed
c=c(ε)>0 also works. Indeed the product of primes in (h,2h] is at
most binom(2h,h)≤4^h. Summing over dyadic h gives log R≤4c log N
eventually, and c<ε/16 leaves both exceptional counts sublinear.

## Actual split payments

In a unitary perfect number with m odd primes use the whole collection.
For fixed ε and c as above, at least (m−4U)/3−o(m) nonsimple rows
pay a product ≥m^(1−ε) to split odd targets above c log m. For the
stronger marks in (3), different A rows have different full labels,
and marked C rows have pairwise disjoint sets of odd recipients.
For any S with log R=o(log m), summing log payments and then letting
ε tend to zero gives

    Σ_(q split outside S) e_q log q ≥ ((m−4U)/3−o(m)) log m.

This bound needs no height cap. It allows payments from many V rows
to the same large primes. It also permits a positive proportion of
simple rows. Neither (3) nor the infinite version proves unrestricted
finiteness. These are written arguments. The Lean check in PellSupply
covers the earlier descent for D>2.

## A global bound with the number of simple and split primes

Let k count all split odd primes and U all simple odd primes of n.
With the same rational abc input, the preceding argument gives

    log* n ≤ 2k + log*(U+2) + O(1),                                  (4)

where log* counts iterations of natural log until the value is at
most one. In particular bounded counts of both types give finiteness,
without a restriction on the size of any split prime or its exponent.

To see this, list **all** full powers in increasing order as X_i,
now including the binary power, and put H_i=log X_i. For a strict
prefix the difference of its abundance from two is at least
exp(−Σ_(h≤i) H_h) by the integer denominator. On the other hand
this difference is at most twice the sum of reciprocals in the tail.
For Y=X_(i+1) the contribution of the simple rows and binary power
to that sum is at most (U+1)/Y. Among the repeated odd powers,
bases below √Y cost at most 1/√Y together and larger bases cost
O(1/√Y) by summing inverse squares. Thus

    H_(i+1) ≤ 2 Σ_(h≤i) H_h + O(log(U+2)),

including the empty prefix. It follows that
Σ_(h≤i) H_h ≪ 3^i log(U+2).

Write q_1<…<q_k for the split primes and put R_j=2∏_(l≤j) q_l.
For any j≤k the odd rows below q_j pay no split prime except among
q_1,…,q_(j−1), since every odd target is smaller than its supplier.
Apply the proof of (2) to this prefix with these exceptions. The
number of V exceptions without a simple child is O(R_(j−1)^12),
as follows directly from the error 1/12 calculation. Both 2^(j−1)
and j are absorbed by the same bound. Including a possible binary
row the number of powers below q_j is at most

    4U + O(R_(j−1)^12).

There is a power at least q_j since q_j divides n. The prefix
estimate therefore bounds q_j by a double exponential in
O(U+R_(j−1)^12). For the whole collection (2) gives the same
bound on the number of powers using R_k instead. Hence for
B_j=U+2+R_j and a fixed increasing polynomial P we have

    B_j ≤ exp(exp(P(B_(j−1)))),        n ≤ exp(exp(P(B_k))).

For clarity about the coefficient in (4), choose a polynomial
F(x)=C x^d with F(x)≥2P(x)+x on x≥2. Increasing C if needed
ensures F(exp(exp(P(x))))≤exp(exp(F(x))) throughout that range
by taking two logs. Iteration costs just two exponential levels per
prime, and log* F(B_0)≤log*(U+2)+O(1). This proves (4).

The rate in (4) is very slow. It leaves both unbounded simple counts
and unbounded split counts possible, even when one count stays fixed.

## Finite checks

Direct integer recurrence through m=501 verified the Pell norm,
the mixed gcd for all 250 odd indices from 3, and the 4,371 pairs
of distinct odd prime indices for the B-coordinate assertion.
For each odd composite m in that range and its least prime factor j,
A_m/A_j was integral, greater than m/j and had gcd with A_j
dividing m/j. Direct integer factorisation also checked (1) with
empty S at every full-power cutoff for 6, 60, 90, 87360 and
146361946186458562560000. These finite checks are separate from
the general proofs.
