# Binary precision across scales with incomplete intermediate payments

Here is an elementary alternative to [Binary6](Binary6.md).
It permits arbitrary omitted copies at 2, arbitrary incomplete
payments at every intermediate row, arbitrary mergers and cycles.
First consider acyclic selections. The section on cycles below
extends the argument to all reachable graphs, at a possible cost
of one packet from 2. The price for splitting is a product of
**reduced denominators**, which can be large.

There are two gains in the comparison. A terminal copy has binary
precision equal to its own valuation plus the least total binary
payment on a path to its supplier. Also, only the fraction of a
row funded by the selected graph enters the size bound. Both facts
come from one polynomial over the integers.

## The selected graph

Use binary logs, a=ν₂(n) and F=2^a+1 for a unitary perfect n.
Choose a finite set V of internal odd primes v, with X_v=v^e_v
their full powers in n. Choose nonnegative integers f_v and m_vw
with

    F = R ∏_v v^f_v,
    X_v+1 = A_v ∏_w w^m_vw ∏_{i at v} q_i.                       (1)

Here R is a positive integer, A_v is a positive even integer,
and each stop i is one copy of an odd prime q_i. Copies at one
or several rows may coincide. Even a base already in V may be a
stop. The internal arrows v→w have m_vw>0. Require acyclicity
and reachability of each v from a vertex with f>0. No condition
is imposed on the rest of the graph. The product identity gives

    f_v + Σ_u m_uv ≤ e_v.

In particular any actual odd payments can be selected subject
to acyclicity and reachability. Missing input need not be small.
The cases V empty and no stops are allowed.

Define the split cost and the weights by

    g_v = gcd(e_v, f_v, all m_uv),      r_v=e_v/g_v,     D=∏ r_v,
    W_v = (D f_v + Σ_u W_u m_uv)/e_v.                              (2)

The weights are positive integers at most D. The upper bound
follows by induction. Expanding along paths, each denominator
divides the product of r on a path, hence divides D. In particular
for any fixed number of splits with bounded reduced denominators
the weights are bounded independently of the size of the graph.
Many incomplete payments of identical fractional size at one
row create only one factor there.

At v put t_v=ν₂(A_v). Let d_v be the minimum of Σ t_w on a
directed path starting at a vertex with f>0 and ending at v,
including both ends. At a stop i at v put

    h_i=ν₂(q_i+1),      l_i=h_i+d_v,      W(i)=W_v.

A stop on a base of odd exponent has h_i=ν₂(X_(q_i)+1).
No lower bound beyond h_i≥1 is needed for the comparison.

## A finite bound at every scale

Put

    B = D(1+log R) + Σ_v W_v log(A_v+1).

There is one possible correction, defined below. For every integer
1≤T≤a,

    T ≤ B + Σ_{i : l_i<T} W(i) log q_i + E_T.                     (3)

Usually E_T=0. It can be nonzero **only** if R=1, every A_v=2,
no stop has l_i<T, and the following finite system modulo 1 has
a solution. Write k_v for the number of stops at v.

    r_v z_v = 0,
    Σ_w (m_vw/g_w) z_w = k_v/2             for every v,
    Σ_v (f_v/g_v) z_v = 0.

For example, a bottom vertex with an odd number of stops rules
out the correction. In the exceptional case take

    E_T = min over selected inputs u→v of W_u g_v log v,            (4)

including inputs from 2 with W_2=D. The minimum exists as R=1
and F>1. A fixed graph needs this extra cost only before the
first stop becomes visible. A slightly sharper statement is that
when T>B and no stop has l_i<T, all the displayed exceptional
conditions must hold and **every** selected input must cost at
least T−B in (4).

## The integer polynomial

Introduce one formal multiplier Z_v per vertex and use variables
y_v with equations

    y_v^r_v = Z_v ∏_w y_w^(m_vw/g_w) − 1.                         (5)

Starting at the bottom, each equation is monic in a new variable.
The resulting algebra over the integer polynomial ring in Z is
free of rank D with basis the monomials having each exponent
below its r_v. Let P(Z) be the determinant of multiplication by

    R ∏_v y_v^(f_v/g_v) − 1.

It is a polynomial with integer coefficients. At any complex
specialisation it equals the product of this expression over
all D successive root choices in (5), with multiplicity. Indeed
for one monic equation this is the multiplication determinant
in the basis of powers, by triangularising the companion matrix.
Applying this successively gives the formula, also at repeated
roots by continuity.

At the true multipliers Z_v=A_v ∏_{i at v} q_i, substitution
y_v=v^g_v is an integer solution of (5). Evaluating a basis
element at that solution gives a left eigenvector of the integer
multiplication matrix, with entry 1 on the constant basis element.
Its eigenvalue is F−1=2^a. Dividing the monic integer characteristic
polynomial by its linear factor shows that 2^a divides P(Z).

**Support property.** In any monomial with nonzero coefficient
in P, every vertex in its support is reachable from a vertex
with f>0 by a path entirely in that support.

To see this, set all multipliers outside the support to zero.
Their equations become y_v^r_v=−1 independently of their children.
Consequently the root product depends only on the active vertices
reachable from the binary inputs, and on the fixed root choices
at the first inactive vertices. Each unused equation contributes
just its number of root choices to the multiplicity, even when
different branches share children. Thus the specialised polynomial
is independent of each unreachable multiplier. This precludes the
claimed monomial if its support contains any such multiplier.

Now replace q_i by −1 exactly at stops with l_i≥T, calling the
new multipliers Z'. In a monomial changed at vertex v the difference
has valuation at least h_i plus Σ t_w over its support, for some
changed stop i at v. This follows by changing one copy at a time
and factoring the difference of powers. The support property
makes that sum at least d_v. Hence

    P(Z') ≡ P(Z) ≡ 0 modulo 2^T.                                  (6)

This is the reason no binary precision is lost at splits.
Extracting roots separately in the binary field is unnecessary.

## Size and nonvanishing

All |Z'_v|≥2, so every complex choice in (5) has |y_v|≥1,
by induction from the bottom. On such a choice,

    r_v log|y_v| ≤ log(|Z'_v|+1) + Σ_w (m_vw/g_w) log|y_w|.

Multiply by W_v/D and sum. The internal contributions cancel by
(2), leaving

    log |R ∏ y_v^(f_v/g_v)| ≤ log R + Σ_v (W_v/D) log(|Z'_v|+1).

The absolute value on the left before taking logs is at least
one. Subtracting one costs at most one bit in the upper bound.
Multiplying over all D choices and using
|Z'_v|+1 ≤ (A_v+1) ∏_{i at v : l_i<T} q_i proves (3) from (6)
when P(Z')≠0.

If a factor vanishes, R=1 and |y_v|=1 at every binary input.
Equality in the reverse triangle inequality propagates through
all reachable vertices. It requires |Z'_v|=2, all children of
modulus one, and y_v^r_v=1. Thus every A_v=2 and no positive
stop copy remains. Writing y_v=exp(2πi z_v) gives exactly the
displayed system. Conversely any such solution makes a factor
zero in this case.

To handle this exception, remove g_v copies from any one selected
input u→v, transferring v^g_v to A_u, or to R for u=2. This
is possible by the gcd definition. Drop newly unreachable vertices
and all their outgoing edges. No edge from a retained vertex to
a dropped one remains. The other retained coefficients in (1)
are unchanged. For retained vertices the new gcds are multiples
of the old ones, so the new degree divides D. The new weights
do not increase, by (2). All remaining path distances can only
increase, since the transfer is odd. The altered supplier stays
reachable by acyclicity, or is 2. Hence the new norm cannot vanish,
and the increase of B is at most W_u g_v log v. This proves (4).

## An extra gain at shared recipients

In (3) the shortest path d_v may be replaced by the following
integer d*_v, with a different exceptional cost specified below.
Consider integral vectors satisfying

    0≤j≤D,   0≤α_v≤c_v,    e_v c_v = j f_v + Σ_u m_uv α_u.       (7)

Put

    d*_v = min ( Σ_w t_w α_w + ν₂(α_v) )  over (7) with α_v>0.

The choice j=D, α=c=W is feasible. Also c_v≤W_v by induction.
The support of a positive α must connect to 2, by (7) and
acyclicity, so d*_v≥d_v. For example, suppose v has no binary
input and receives its exponent k as one copy from each of k
internal suppliers. Then α_v>0 forces the sum of α on those
suppliers to be at least k. Thus

    d*_v ≥ t_v + k min_{u→v} t_u.

This bound takes into account all the supplying rows even if v
is only one step below the seeds.

To prove (7) for a surviving determinant monomial, expand the
multiplication matrix in the monomial basis. In a term of its
determinant, j entries use the root product and the other D−j
use the scalar −1. Reduce powers using (5) in topological order.
Across the chosen entries let c_v count all reductions at v,
and α_v those choosing the multiplier term in (5). The other
reductions choose −1. Total initial and final basis exponents
agree because the entries form a permutation. Balancing the
exponent of y_v gives

    r_v c_v = j f_v/g_v + Σ_u (m_uv/g_v) α_u,

as claimed. In particular α is exactly the exponent vector on Z.
Changing one stop copy in this monomial changes a power q_i^α_v
to (−1)^α_v. Lifting contributes at least h_i+ν₂(α_v) binary
places, including when h_i=1. The unchanged even multipliers add
Σ_w t_w α_w. This proves (6) at the improved precision.

Use l*_i=h_i+d*_v throughout (3) for this version. The exceptional
conditions are unchanged with l* replacing l. In the exceptional
case use the cost min_i W(i) log q_i in place of (4). Indeed,
keep this single stop unchanged so that the norm cannot vanish.
The other changes still have the required precision. There is
at least one stop when every A_v=2 and R=1, since a bottom
row otherwise has X_v+1=2. This argument avoids assuming that
the constraints (7) survive deletion of an input.

## Cycles without deleting internal edges

Now drop the acyclicity condition. Keep reachability from the
binary inputs. Use (2) as simultaneous linear equations for
W, which may now be rational. Retain the shortest path d_v
and the improved d*_v from (7), with the minimum of an empty
set taken as infinity.

* For R>1, (3) holds with **no correction** for either precision.
* For R=1, (3) holds at the shortest path precision with the
  fixed correction

      E = min_{v:f_v>0} D g_v log v.

  One may instead remove the minimising packet at the start
  and use the improved precision on the resulting graph.
  This removes no edge between retained internal vertices.

Thus a selected graph with a small genuine omission at 2 can
include arbitrary cycles. If F has a small prime divisor, leaving
one copy of it outside is another way to achieve R>1, with the
degree computed after the omission.

### Contraction and an integral basis

Write M_vw=m_vw/e_w. This nonnegative matrix has column sums
at most one, strictly smaller at vertices with f>0. Starting at
any vertex and following the columns backwards, some positive
weight reaches such a deficit in at most |V|−1 steps. Hence
every column sum of M^|V| is strictly below one, giving
convergence of Σ_{j≥0} M^j. The weights satisfy

    W/D = (I−Mᵀ)^(−1) (f_v/e_v)_v.

They are positive and at most one after division by D, by
comparison with the constant vector one. Every W_v≥1 by
keeping just one simple path in the series and using the product
of reduced denominators along that path.

Set λ=(I−M)^(−1)1. Give y_v weight λ_v/r_v and the Z variables
weight zero. Replacing y_v^r_v in (5) strictly reduces weight,
since the right-hand monomial has weight (Mλ)_v=λ_v−1.
Therefore reduction terminates, even on a cycle. The final linear
combination of basis monomials is unique. Indeed when two distinct
powers can be reduced at once, they divide disjoint variable
factors. Replacing both original factors gives a common expansion
in either order. Induction on weight now shows that either first
choice has the same fully reduced result. The weights are rational
and can be scaled to integers. By linearity this reduction kills
every monomial multiple of a defining relation and fixes each
basis monomial. This proves freeness of rank D over the integer
polynomial ring.

The multiplication determinant and the true integer eigenvalue
still give 2^a dividing the true P. Exponent balance (7) survives
unchanged. Its solutions have c≤W since

    α ≤ c ≤ D (f_v/e_v)_v + Mᵀ α.

Multiply the inequality for α by the nonnegative inverse of
I−Mᵀ, then use it again for c. Moreover the positive support
of α is reachable within itself. On the subset U unreachable
within that support, α_U≤(M_UU)ᵀ α_U. The inverse series for
this submatrix converges by domination, so α_U=0. This proves
both precision statements including (6).

### Nonvanishing and size

Over the complex numbers the multiplication matrices for the
variables commute, hence are simultaneously upper triangular
in a suitable basis. This follows by taking a common eigenvector
and inducting on the quotient. Each joint diagonal tuple y
satisfies (5). At integral specialised multipliers all entries
of each tuple are algebraic integers by the characteristic
polynomials of these integer matrices. If R>1 then

    R ∏ y_v^(f_v/g_v) ≠ 1,

since otherwise 1/R would be a rational algebraic integer.
Unlike the acyclic case some absolute values may be below one.
Use L_v=log max(1,|y_v|) and the inequalities

    r_v L_v ≤ log(|Z'_v|+1) + Σ_w (m_vw/g_w) L_w.

Weighting by W_v/D gives the same determinant bound as before
since the absolute value of a diagonal factor is at most
2R times the product of max(1,|y_v|)^(f_v/g_v).
This proves (3) for R>1.

When R=1 remove g_v copies of a binary input, transferring v^g_v
to R and dropping newly unreachable vertices. As before the degree
can only decrease. The weights cannot increase by the inverse
series, and shortest paths cannot shorten. This proves the claimed
fixed correction for cycles. No claim is made that the exceptional
phase test from the acyclic case suffices on a cycle.

## An automatic cut in every unitary perfect number

For any 3≤T≤a retain all odd vertices reachable from 2 through
rows with t_v<T, including that condition on the vertex itself.
Use all the actual payments between these vertices. Every seed is
retained since a prime with t_v≥3 is 7 modulo 8, where 2 has odd
order. Thus R=1. Use every payment to a row with t_q≥T as a stop,
one per prime copy. All other targets of retained vertices are
retained by reachability. Therefore A_v=2^t_v. This construction
makes no assumptions about cycles, exponents, merging or omitted
inputs from high rows.

Write D_T, W_v and g_v as in (2) for this selection, H_T equal
to the minimum total of binary payments t along a path from 2
through the first row with t≥T, capped at a, and H_T=a when
there is no such path. The path total excludes 2 and includes
the terminal. Every stop has h_i=t_q by odd-exponent lifting.
Thus no stop has l_i<H_T. Apply the cyclic version at H_T to get

    T ≤ H_T ≤ D_T (1 + min_{p|F prime} g_p log p
                     + Σ_{v retained} (W_v/D_T) log(2^t_v+1)).     (8)

In particular, put C_T=Σ_{v odd : t_v<T} t_v and
b=min_{p|F prime} f_p log p. Then

    Σ_{v retained} log r_v ≥ log(T/(1+b+2 C_T)).

For odd a one can take b≤(1+ν₃(a)) log 3 by lifting. The
products D_T are nondecreasing in T, since enlarging the retained
set can only add incoming copies to the gcd list. If b+C_T=o(T)
along a sequence, the product of reduced denominators below T
must diverge. When each is at most a fixed K>1, at least
log(T/(1+b+2 C_T))/log K distinct retained vertices must have
a nontrivial denominator. These are restrictions even if every
individual binary return is o(a). They permit substantial
cumulative payments below each threshold.

## Several binary scales

For a fixed selection, list the distinct stop precisions strictly
below a as L₁<…<L_s, now grouping equal values. Write

    b_j = Σ_{i : l_i=L_j} W(i) log q_i / L_j.

Let B₀=B plus the cost in (4) if needed at the first scale.
Applying (3) at each L_j and then at a yields

    a ≤ B₀ ∏_{j=1}^s (1+b_j).                                     (9)

Indeed each new group adds b_j L_j to the running allowance,
and L_j is at most that allowance before the addition. With b_j
uniformly bounded and a/B₀ growing, at least order log(a/B₀)
different precisions are required. The groups are determined by
the binary valuations **and** the internal path costs.

The graph may also vary freely with the scale. For a finite set
of distinct powers of two T≤a choose (1) separately at each T.
Label actual odd copies by their supplier, target and copy index.
For each copy i used as a stop with l_i<T at least once, let
m_i be the minimum l_i and M_i the maximum W(i) over these uses.
Then

    Σ_T (1−(B_T+E_T)/T)_+ ≤ 2 Σ_i M_i log q_i / m_i.              (10)

Divide (3) by T, sum and use Σ_{T>m_i} 1/T ≤ 2/m_i over dyadic T.
In particular, at scales where B_T+E_T≤T/2, M_i≤K and the visible
stops all have h_i≥η log q_i, at least η/(4K) times the number of
these scales in distinct actual terminal copies are required.
Apply (10) only to those scales. If terminal exponents are bounded
by b, dividing this count by b bounds the number of distinct bases
from below. Both (9) and (10) also hold with the improved
precision whenever its hypotheses hold, using the corresponding
exceptional cost. An individual copy cannot be charged afresh
at unit cost on arbitrarily many scales.

These necessary conditions leave the finiteness problem open.
The degree can grow rapidly with many split vertices. A large
unselected binary factor, a costly packet at 2 or large odd
cofactors of the stops can also absorb the inequalities.


## Finite checks

In-memory Python tests with random seed 1052 computed determinants
by monomial reduction and exact integer matrices. Sampling 160
selections on the five known examples gave 2,818 scale tests,
including 1,440 with merged inputs, counting 2 as a supplier.
The original determinant was divisible by 2^a, and the changed
determinants satisfied (6) and the upper bound. These examples
had no zero changed determinant.

A separate synthetic run with the same seed retained 199 acyclic
graphs of degree at most ten, giving 1,990 scale tests. It checked
the determinant congruence, the bound on its absolute value and
the phase condition in the 124 zero cases. Exhaustive enumeration
of (7) improved d_v at 177 vertices. In 258 scale tests this changed
the substituted multipliers, and the stronger congruence held in
every case. Synthetic graphs test polynomial identities and need
not arise from unitary perfect numbers.


A cyclic test with random seed 1052 retained 115 synthetic graphs
of degree at most twelve, including 49 with nonintegral weights.
It compared two reduction orders on the original determinants.
All 1,150 scale tests had nonzero changed determinants at R>1
and passed both exact precision tests. The improved substitution
differed in 233 tests. The log size comparisons in this cyclic
test used floating point with tolerance 10^(−10).

Finally, all 20 eligible threshold cuts in (8) on the five known
examples passed the bound and the divisibility D_T | D_(T+1)
where applicable. Fourteen retained graphs contained cycles.
The weights used exact rational linear algebra and the log bound
used floating point with the same tolerance.

[Reproducible threshold check](check_threshold7.py) computes the
reachable sets, shortest path costs, reduced degrees and rational
weights in (8) and compares the bounds after clearing denominators
and exponentiating. [All 20 eligible cuts passed](threshold7.log),
including 14 cyclic ones. Only two of the five examples have a≥3.
This checks the resulting inequalities, not the general determinant
argument.
