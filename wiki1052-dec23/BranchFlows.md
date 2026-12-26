# What a finite branching prefix forces

Let n be unitary perfect, a=ν₂(n) and X_p=p^ν_p(n) for every prime
dividing n. The payment p→q is the q-part of X_p+1. Payments into
odd q multiply to X_q. Write t_p=ν₂(X_p+1) for odd p. All logs
are binary.

The results here do not assume a size bound on n, a path count bound
or a geometric conjecture. The first is a partial substitute for the
conditional [finite absorption argument](FiniteAbsorption.md), with
an assumption on the total binary input outside the prefix.

## 1. No stray binary prime

Take a sequence with a→∞. Select a bounded number of odd rows of log
height O(a), and assume the following after fixing all limiting
payment rates (log payments divided by a) within the list and from 2,
and all selected heights and binary costs divided by a.

* All but o(a) bits of 2^a+1 are paid to the selected rows.
* At every selected row with t_p=o(a), only o(a) bits of odd payment
  leave the selection. Call these rows internal. The other rows
  are stops and have no restriction on their outgoing payments.

Retain only rows reached by positive-rate edges from 2, continuing
only from internal rows. Every retained row has positive limiting
height. The two assumptions persist since only boundedly many
removed edges from 2 and retained internal rows enter discarded rows,
all at zero rate.

**Conclusion.** Eventually every prime dividing 2^a+1 belongs to
the retained list. In particular every odd prime-power factor of a
introducing a new order of 2 must be accounted for within this list.
The point is that even the tiny residual factors of 2^a+1 cannot be
on other primes. Arbitrarily split payments are allowed, as are
cycles.

### Proof

Use the sequence fields and residue construction of
[FixedPaths §§2–3](FixedPaths.md#2-a-residue-field-and-a-count-of-monomials).
For each retained prime p_j partition the incoming copies into
payments from 2, those from each retained internal row, and **one
aggregate** of all other payments. This last part need not be small.
Each part is a power of p_j. Let H_j be the limiting log height of
X_j divided by a and Q_ij the limiting fraction of H_j supplied by
internal row i, taking a zero row at each stop.

The column sums of Q are at most one. Every column can reach a
deficient column by following the payments backwards to 2, so the
column sums of a fixed high power of Q are strictly below one.
Hence there is a positive vector w with Qw<w. Use the integral
lattice basis in FixedPaths §3 on each column, approximating the
positive rates by an integer functional closely enough to preserve
this inequality for the resulting fractions h_ij/d_j. Denote the
main monomial in column j by x_j and all kernel parameters by T.
The following equations hold in the residue field κ for the
scaled 2-adic valuation, suppressing bars:

    E_i x_i^d_i = c_i ∏_j x_j^h_ij − 1         (internal),
    E_i x_i^d_i = −1                          (stop),
    D B ∏_j x_j^g_j = 1                       (binary).

Here g_j is the functional on the binary share. D is the actual
part of 2^a+1 on primes outside the retained list, of log size
o(a). The other coefficients are Laurent monomials in T times
elements of the small-height field k. More precisely, the scalar
parts of E_i and B are signed-exponent products of retained primes.
The scalar in c_i is of this same form times a positive integer,
since the odd leakage and 2^t_i are in its numerator. These facts
follow by writing each payment as a Laurent monomial in the basis
times a power of its own column prime with log height o(a).

The free parameters T have algebraically independent residues over k.
Indeed the narrow-box lower bound in FixedPaths §2 applies to the
incoming lists, including their aggregate parts. The strict weight
inequality with weights w_i/d_i makes every x_i algebraic over
k(T) by reducing powers using the first two equations. The incoming
monomials therefore generate a field algebraic over k(T), and the
lower bound on their transcendence degree is the number of T's.
This is exactly the proof of §3 there. No subsequent differentiation
or digit accumulation is used.

On the monomials with exponents below d_i, multiply by B ∏ x_j^g_j
and reduce in a fixed order using the internal and stop equations.
The weights decrease strictly, so this gives a finite matrix M
with entries Laurent polynomials in T over k. Its coefficients
have denominators supported on retained primes, since only E_i
must be inverted and its scalar part has this property. The vector
of reduced-range monomial values includes one, and is annihilated
by I−D M. Hence det(I−D M)=0 as a Laurent polynomial, by the
algebraic independence just established. Its constant coefficient
has the form 1+D c, where c has denominator supported on retained
primes. This is an equality in k. At actual indices in the
ultrafilter, D is a positive integer coprime to all these primes,
so D=1. Applying the same argument to any infinite subsequence
of failures proves the eventual assertion.

## 2. Bounded exponents and acyclic prefixes

Additionally suppose all retained prime exponents are bounded and
the directed graph of positive-rate payments from internal rows
has no cycle. Then eventually the following hold.

* Every internal row has t_i=1 and **all** its odd output goes to
  the retained list. For some fixed η>0 every such X_i is 1
  modulo 2^floor(ηa).
* The odd part of a stays bounded. At least one binary prime is
  2 modulo 3 and occurs to an even exponent in n but an odd
  exponent in 2^a+1. This prime must have another supplier.
* A positive-rate edge connects two internal odd rows. In
  particular a single internal generation cannot suffice.

To prove this fix exponents e_i and edge multiplicities by
extraction. Every retained prime now has log size ≫a. Thus every
nontrivial payment to one of them has positive rate. The residue
equations simplify to

    z_i^e_i = b_i ∏ z_j^h_ij − 1   or   z_i^e_i = −1,
    ∏ z_j^g_j = 1,

where z_j is the residue of the actual prime, b_i is 2^t_i times
the odd leakage, and g_j is its actual binary multiplicity. There
are no free variables. Embed the finite algebraic extension of k generated by these z_i
into the field of complex sequences modulo the same ultrafilter,
fixing k. This field is algebraically closed by taking roots
coordinatewise, and has an absolute value in the ordered field of
real sequences. In particular b_i≥2 holds in this embedding.

Starting at the stops and working backwards, every |z_i|≥1 by
the reverse triangle inequality. The binary equation forces equality
at its recipients. Equality at an internal vertex forces b_i=2,
all its children of modulus one and z_i^e_i=1, by the equality
case in |w−1|≥|w|−1 with |w|≥2. Reachability proves the first
claim, since the finite list of equalities z_i^e_i=1 means
ν₂(X_i−1)≥ηa for some η>0.

Write a=bm, b a power of two and m odd. Each prime of 2^b+1
is retained, so b≫a and m is bounded. In particular a is even.
Since 2^a+1≡2 modulo 3 some seed prime p≡2 modulo 3 has odd binary
multiplicity. Its row is internal since every binary prime has
t_p≤2 (a prime 7 modulo 8 has odd order for 2). Its exponent in n
is even, since otherwise the row pays 3, excluded from the retained
list by the lower bound on prime sizes. Hence another supplier is
required. Finally all odd divisors of X_p+1 have prime factors
1 modulo 4 since X_p is a square. Such prime factors cannot be
stops, as their binary cost is one. The odd output is large since
t_p=1. This proves the last assertion.

## 3. Whole payments with unbounded branching and depth

Here no limit is required. Choose any forest of whole payments
rooted at 2, retaining an arbitrary subset of the full odd powers
dividing 2^a+1, and continuing similarly from each retained row.
Whole powers have unique suppliers and strictly decrease on
odd-to-odd links. Designate any subset of the leaves as stops,
each of binary cost at least T, where 3≤T≤a. All other retained
rows are internal, including the undesignated leaves. Write

    2^a+1 = D₀ ∏_roots X_i,
    X_i+1 = 2^t_i D_i ∏_children X_j       (internal),
    D = D₀ ∏_internal D_i,      S = ∑_internal t_i.

All D_i are odd integers. For k designated stops one has

    T−1 ≤ log D + S + k,                  (1)
    T−1 ≤ log D + (log 3) S.              (2)

Thus at any threshold proportional to a, omitting all outputs at
the first large binary costs cannot leave both sublinear total cost
before the stops and sublinear odd leakage. In contrast with §1
the forest may have unboundedly many retained vertices and arbitrary
multiplicities, but each retained input has to be whole.

Substitute y_i=−1 at the stops and y_i=2^t_i D_i ∏ y_j−1 elsewhere.
The odd integer Y=D₀∏_roots y_i is 1 modulo 2^T. In fact Y≠1.
Otherwise, since all |y_i|≥1, we have D₀=1, and equality propagates
downwards, giving t_i=D_i=1 at every internal vertex. If a is odd,
3 is a root base. If a is even some root value is 2 modulo 3.
Such a vertex cannot be a stop at the root, since binary primes
have cost at most two. It must pay the entire power of 3 to a
child. In either case the row on 3 is reached, also of cost at
most two. Its child product (X_3+1)/2 is 2 modulo 3, so a child
is 2 modulo 3 and must pay 3 again. This is impossible even if
the child itself is a stop, since 3 was already paid in full.

Consequently |Y|≥2^T−1. By induction |y_i| is bounded by the
product of (2^t_j D_j+1) over internal vertices in its subtree.
This gives (2) since 2^t+1≤3^t. For (1), a subtree containing
no stops has y_i=X_i positive and y_i≤∏ 2^t_j D_j over that
subtree. For one containing k_i>0 stops, use instead

    |y_i|+1 ≤ 2^k_i ∏_internal in subtree 2^t_j D_j.

This holds at stops. At an internal node the extra 2 in
|y_i|+1≤2^t_i D_i ∏ |y_j|+2 is covered by replacing just one
child leading to a stop by |y_j|+1, since 2^t_i D_i≥2.
Multiplying at the roots proves (1).

In particular, for a whole-payment prefix as in §1 (every
positive-rate binary or internal edge pays its entire recipient)
the assumptions are impossible. Choose T proportional to a below
all positive limiting stop costs. The number of internal rows
is bounded, and both S and log D would be o(a). This contradiction
also works if there are no stops, taking T=a.

These restrictions leave finite cyclic or multiply supplied
prefixes possible and do not establish finiteness of n.

[Finite controls](check_branch_flows.py) enumerate 627 choices of
threshold and whole forest on the known examples, including 15 with
designated stops. [Output](branch_flows.log). These checks concern
§3 and do not verify the sequence-field argument in §§1–2.
