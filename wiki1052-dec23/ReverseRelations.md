# Algebraic relations arbitrarily far along a single reverse chain

**Proposed conditional result.** Use the rational-point truncated
Vojta input of [SaturatedPaths](SaturatedPaths.md), the limiting
graph of [ReverseDepth](ReverseDepth.md) and the slack estimate of
[RamificationDepth](RamificationDepth.md). The geometric deductions
and external input have not been independently verified here.
All fields below use rational constants. Heights and local weights
are in binary logs divided by a=ν₂(n) and passed to the ultralimit.

Under log n≤Ca and concentration of a+1−o(a) binary units on
a fixed number of suppliers, take the infinite reverse chain

    q₀ ← q₁ ← q₂ ← ...

from ReverseDepth. Write b_i for the positive log-base rate of q_i,
F_i=ℚ(q₀,...,q_i), and g_i for the least positive value of the
normalised 2-adic valuation on F_i. Thus g₀ is the positive binary
share at q₀, and Σ b_i≤C. Mark a reverse step i≥1 if q_i is
algebraic over F_{i−1}. In particular a rational expression counts
as algebraic. Let m_i≥1 be the number of copies of q_{i−1}
paid by q_i. All individual exponents are fixed in the ultrafilter.

For every j<N,

    g_j + Σ_{j<i≤N unmarked} (m_i−1)b_{i−1}
         ≤ b_N + Σ_{j<i≤N marked} (b_{i−1}−b_i).                    (1)

Consequently at **infinitely many distinct steps** the new prime
is algebraic over the earlier primes on this very chain and has
strictly smaller log-base rate than the previous prime. Furthermore
every tail contains an algebraically dependent finite block, even
without using any earlier coordinates as coefficients. Thus there
are infinitely many pairwise disjoint blocks with polynomial
relations over ℚ.

This conclusion concerns the reverse chain itself. The ramified
steps in RamificationDepth were in a forward enumeration that
could include many auxiliary vertices. We do not infer that the
algebraic reverse steps themselves must be ramified.

## Keeping the cost of the old terminal

Build the model of F_j starting at the q_j-line as in
RamificationDepth. Expose all the prime coordinates and the shift
q₀+1. With σ_j the normalised truncated count minus log canonical
height, that argument gives

    0 ≤ σ_j ≤ b_j − g_j.

The loss g_j comes from the positive local cost at 2 in the
reduced boundary. From here on we track the slack alone. In
particular we never have to bound the multiplicity of the old
terminal divisor on a later cover.

Now move in the **reverse** direction. At a marked step take
a generically finite model over the old one and resolve. Add
the remaining zero and pole components of the new coordinate.
The log discrepancy is effective, the count is unchanged for the
reduced inverse boundary up to bounded errors, and the extra
count is at most the height of the added divisor. Consequently
σ_i≤σ_{i−1}. The same applies if more shifts are exposed.

At an unmarked step the new coordinate z=q_i is transcendental
over the old field. Use the product with the z-line with reduced
boundary 0,∞ and z^e+1=0, where e is the fixed exponent at q_i.
This is simple normal crossings in characteristic zero and adds
e b_i to the log canonical height by the degree on the line. The
new prime support costs at most b_i. The shift costs at most
e b_i−m_i b_{i−1} in **new** count. Indeed the old boundary
already sees the prime q_{i−1}, since its coordinate is exposed.
This prime tends to infinity, so fixed bad primes do not matter.
Every copy of it can be removed from the shift before bounding
the count by the remaining log size. Thus

    σ_i ≤ σ_{i−1} + b_i − m_i b_{i−1}.

All models used in a finite calculation are fixed, and each
σ_i is nonnegative by the truncated inequality. Summing the
updates from j+1 to N gives (1). In particular a run of
transcendental reverse steps after j can never reach a log-base
rate below g_j. The inequality for a finite run only needs a
positive terminal, a visible forward connection to 2, and the
specified finite chain. It does not need binary concentration.

## Infinitely many of the algebraic steps must be splits

Group the marked steps after j into maximal consecutive runs
u+1,...,v, where u≥j. For a finite run combine its contribution
b_u−b_v with the repetition penalty at the next unmarked step.
Its net contribution is exactly

    b_u − m_{v+1} b_v.

Any other unmarked penalties only reduce the available budget.
If no step in this run is split, then m_{v+1} b_v is the full
height of q_v. Following the chain back through the single-input
vertices, that height is at least b_u. More generally, if i
is the **last split** in the run, then m_{v+1} b_v≥b_i by
the same argument. Indeed a whole odd payment is smaller than
the supplying full power, and the final payment to the last split
contains at least one copy of its prime. This includes i=v.

Consequently any run with positive net contribution contains a
marked split of base rate strictly below the rate at the start
of the run. When there are infinitely many unmarked steps, all
runs are finite. The sum of the positive net contributions must
be at least g_j by (1) with N tending to infinity. The repetition
penalties are summable since they are bounded by the summable
full heights of the suppliers. This holds for every j, so there
are infinitely many such marked splits. If instead all sufficiently
late steps are marked, the infinite-split conclusion of ReverseDepth
already gives infinitely many marked splits, and their rates tend
to zero.

In particular the number of split steps that are algebraic over
the earlier chain coordinates tends to infinity. This does not
assert dependence on the split coordinates alone.

## Removing the earlier coefficients

The signed sums on the right converge absolutely as N increases.
Since b_N tends to zero, the sum of positive drops at marked
steps strictly after j must be at least g_j>0. This works anew
for every j.

Among the first N+1 primes, the transcendence degree over ℚ
is exactly N+1 minus the number of marked steps, since q₀ is
transcendental over ℚ. Removing a fixed initial segment of j
coordinates lowers the number of coordinates by j and cannot
increase the transcendence degree. Once more than j steps have
been marked, the remaining nonempty block is dependent. Repeat
beyond its end to obtain disjoint blocks.

There is a finite consequence. For fixed C,k and any integer d
there are η,δ>0 and integers L,B such that log n≤Ca, sufficiently
large a and R_k≤ηa force a simple reverse chain of length at
most L ending at a leading supplier, with all log bases ≥δa.
At d different split steps the new prime satisfies an integer
polynomial in itself and earlier chain coordinates of complexity
at most B, with positive degree in that prime and leading coefficient
nonzero on the earlier tuple. This follows by clearing denominators
in the algebraic relations at the marked splits. The same chain
contains d disjoint consecutive blocks, each satisfying a
nonzero integer polynomial of total degree and absolute coefficients
at most B. Each polynomial can be taken to have at least three
terms and involve at least two primes. Indeed clear denominators
in the fixed relations and transfer back along the ultrafilter.
A one-variable relation cannot hold at a growing prime. A binomial
would give a fixed rational monomial relation between distinct
growing primes, impossible by unique factorisation. A diagonal
sequence of failures with η,δ decreasing to zero and L,B increasing
would contradict the limiting proof. No practical B,L are supplied.

## An independent check that also applies to dispersed returns

There is a separate bound requiring no assumption on concentration.
Let H tend to infinity and take a fixed finite list of distinct
prime powers X_v in unitary perfect numbers with log X_v=O(H).
Here each X_v is the full power, one per base. If the coordinates
are algebraically independent over ℚ in the sequence field, then

    Σ_v log X_v ≤ log rad(n)+o(H).                                  (2)

Use the product of projective lines with 0,−1,∞ on each. Its log
canonical height is the sum on the left. The entire prime support
of the coordinates and their successors is contained in n by
unitary perfection. This proves (2) along the ultrafilter. If
H=log n and the left side exceeds log rad(n) by at least εH,
then for fixed list length and ε>0 there must be a nonzero
integer polynomial relation of uniformly bounded degree and
coefficient size on the list, by the same diagonal argument.

A sharper local bound takes a list I of bounded-exponent odd
vertices with independent prime bases. Put Y_v=X_v+1, let J
be the primes in I dividing none of the Y_v for v in I, and
let L multiply the Y_v for v in I. Then

    log(L/rad(L)) ≤ Σ_{q∈J} log q + o(H).                           (3)

Use the same product on the X_v, which remain independent after
fixed powers. The count is bounded by log rad(L) plus the displayed
free bases. In particular the left side counts all binary units
from I except one, and all repeated copies of shared odd inputs.
A directed cycle of independent prime bases has J empty, so it
cannot send positive relative binary weight or have positive
relative duplicate payments. This test alone leaves independent
sets with substantial external inputs possible.

[Lean](ReverseRelations.lean) checks only arithmetic for slack,
telescoping and dimension comparisons ([output](ReverseRelations.log)).
The product-model estimates and the field arguments are written.
