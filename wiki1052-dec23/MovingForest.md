# A fixed number of payments cannot carry a whole layer

Let n be unitary perfect. Fix a finite set S of odd primes,
including an origin p. Use the first-stop trees of
[CollectiveReturns](CollectiveReturns.md), with 2 and all split
odd primes as stops. The result also allows extra odd stops.
Use binary logs. Fix an odd prime ℓ. For g tending to infinity
put P=p^(ℓg), E=log P and

    L=(P+1)/(p^g+1).

Consider any forest of unsplit odd rows with root product Q
dividing L. Each tree includes all unsplit descendants down to
the stops. Depth and branching are arbitrary. A payment means a
single prime part of one successor, counting all copies.

**Result.** For any fixed k, after removing any k payments to
S, the remaining outgoing log weight of the forest plus
log(L/Q) is at least δE for some δ>0 depending only on
S,k,ℓ, for all sufficiently large g. Outgoing weight includes
payments to 2 and to stops outside S.

The case of payments just to p was handled by
[TwoReturns](TwoReturns.md). Here the other destinations
can include any fixed odd primes. The new input is
[Grieve and Wang, Theorem 1.2](https://arxiv.org/pdf/1902.09109#page=2),
the moving-target gcd theorem for S-units. No abc or Vojta
assumption is needed.

## Expansion on a sequence

Suppose the conclusion fails along a sequence with unmarked
outgoing weight and log(L/Q) both o(E). Each row pays at least one binary copy,
so the number m of rows is o(E). The total outgoing log weight
is log Q+O(1) by cancellation and the abundance bound.
Pass to a subsequence on which the number of marks and their
destinations are fixed and every marked weight divided by E
converges. Move marks with zero limit into the unmarked part.
At least one mark remains, and their limiting weights sum
to 1−1/ℓ.

If all remaining marks go to p, apply TwoReturns (2) to the
individual trees containing marks, at scale N=E. All inputs
are whole, each root input divides P+1 and log V=o(E).
Thus C=o(E) there and the marked weight is o(E) on each
of at most k trees, contradicting log Q=(1−1/ℓ)E+o(E).

Otherwise write the exact successor equations as

    X_v = a_v ∏_{j marked at v} q_j^h_j ∏_{w child} X_w − 1,

where log ∏a_v=o(E). Expand the product over roots, treating each
marked payment as its own variable. Each term corresponds
to stopping the expansion at an antichain, with sign given
by its size. Each marked variable occurs at most once.
The sum of absolute coefficients is at most 2^m ∏a_v,
of log size o(E). There are at most 2^k monomials after
collection. The coefficient of the product of **all**
variables for destinations other than p is nonzero after
evaluating the remaining p variables. Indeed one must
expand every vertex on a path to any of those marks,
choosing the product term there. Off these paths the
remaining factors evaluate to positive full powers.

## Removing dependencies among the powers

For each fixed base q separately, take the rational vector
space spanned by the limiting ratios of the marked exponents
at q to E. At p include g/E and start the basis with it.
Choose each basis from these listed ratios. Let D be a
common denominator of the coordinates of the ratios in
these bases. For each basis element, with original exponent
sequence b_j at q, use a variable valued at
u_j=q^floor(b_j/D). Each original power now equals a fixed
integral Laurent monomial times a rational coefficient of
log height o(E). In particular L becomes

    F=∑_{t=0}^{ℓ−1} (−c u₁^D)^t,     c=p^(g−D floor(g/D)),

where u₁ comes from g. Pass to a subsequence with c fixed.
Call the Laurent polynomial for Q by the name G. It has
bounded support and coefficients of log height o(E). Clear
negative exponents by multiplying by a fixed monomial,
obtaining an ordinary polynomial G₀ of the same height
bound. Pass to a subsequence with degree fixed.

For each fixed nonzero integer vector z the height of
∏u_j^z_j is bounded below by a positive constant times E
eventually. Indeed the exponent at some prime has nonzero
limit after division by E by rational independence within
that prime. Distinct primes cannot cancel in rational height.

## A missing factor

Assign each variable weight lim(log u_j)/E and measure
monomial weights additively. The width of a nonzero Laurent
polynomial is the maximum weight minus the minimum.
Widths add on multiplication since the extreme-weight
parts multiply in an integral domain. F has width 1−1/ℓ.

Project the monomials of G onto the variables for bases
other than p. The projection from taking every non-p mark
has strictly larger weight on those variables than that of
any proper subset, since all retained marks have positive
limiting weight. Its coefficient, a Laurent polynomial on
the p variables, evaluates to a positive number by the
expansion above. Its width is at most the sum of the
limiting p weights, strictly below 1−1/ℓ because at least
one positive non-p mark occurs. Thus F cannot divide this
coefficient, and cannot divide G or G₀.

The polynomial F is squarefree since the nontrivial ℓ-th
roots of unity are simple and the substitution −c u₁^D
is unramified above them. Hence some nonconstant irreducible
factor R of F over the rationals does not divide G₀. Pass
to a subsequence with this factor fixed. By Gauss's lemma
take R integral with integral complementary factor. Its
constant term is nonzero and log |R(u₁)| grows as
(deg R)E/(ℓD)+O(1).

## Applying the moving-target theorem

The integer R(u₁) divides L and Q=L/(L/Q). Thus
gcd(R(u₁),Q)≥|R(u₁)|/(L/Q). The evaluated G₀ equals Q times
a positive rational monomial in the u_j. Clearing its
coefficients by a common denominator of log size o(E)
gives an integer polynomial G₁ with G₁(u) a multiple of Q
away from the fixed primes of S. The loss from these primes
in R(u₁) is o(E). For each fixed q≠p dividing the numerator
of L, let f=ord_q(p)/2. Then ℓg/f is an odd integer and
the valuation in the numerator is at most
ν_q(p^f+1)+log_q(ℓg) by lifting. At p it vanishes.
Thus the loss is O_S(log g)=o(E).

Consequently log gcd(R(u₁),G₁(u)) is bounded below by a
positive multiple of E. The polynomials have fixed positive
degrees after passage to a subsequence, are coprime, have
coefficient heights o(E), and R has nonzero constant term.
G₁ has positive degree since a constant of log size o(E)
could not give the large gcd just obtained. All coordinates are units for the fixed set
of primes S, and their maximum height is comparable to E.
This excludes alternative (i) of Grieve and Wang for a
sufficiently small fixed error. Alternative (ii) would
put infinitely many points in a fixed proper algebraic
subgroup after translation by coordinates of height o(E).
A fixed nonzero character trivial on that subgroup would
then have height o(E) there, contradicting the basis
construction. This proves the result.

## Application to the layers of an exponent

Let ν_p(n)=bℓ^J, with ℓ and the odd stops in S fixed.
Let H be the outside input to S as in CollectiveReturns.
For each i=1,…,J use g=bℓ^(i−1) and the layers of
[MultiplicityLayers](MultiplicityLayers.md). Discard layers
where p pays another member of S directly, at most |S|−1.
In the rest, L/Q is the correction δ_i times the direct
payments outside S. Here δ_i≤ℓ. The other payments outside
S and to 2, together with the direct ones outside S, have
total log cost less than H+1 over all layers.

If log(2+H)=o(J), then for every fixed k all but o(J) layers
must pay at least δE/2 to members of S even after deleting
their k largest such payments. Indeed E=bℓ^i log p grows
geometrically, so only O(log(2+H)) initial indices have
E≤2(H+1+log ℓ)/δ. This forces the number of significant
payments to grow in the sense that no bounded list can
capture all but o(E) of the outgoing weight. It allows
many small payments, and leaves #1052 open. More generally
if H≤ℓ^(αJ) for fixed 0<α<1, the same requirement holds
in at least (1−α)J−O_{S,k,ℓ}(1) layers.
