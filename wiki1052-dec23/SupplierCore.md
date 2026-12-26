# A necessary set of suppliers for any fixed number of binary shares

**Proposed conditional result for Erdős 1052.** Use the truncated
Vojta input, surface arguments, [TerminalRadical](TerminalRadical.md)
and the summability deduction in [StrictPair](StrictPair.md).
These inputs are not independently verified. All logs are binary.

Fix k. There exist η,δ>0 such that for sufficiently large a=ν₂(n)
and unitary perfect n the following holds. Take at most k odd
primes Z of n with total t_z at least (1−η)a. Write X_v=v^e_v
for full powers, t_v=ν₂(X_v+1), and y→z if z divides X_y+1.
Call an actual edge linear if z divides y+1.

Then log rad(n)≥(3+δ)a unless there is a subset I of Z with
at least two members, each with t_z≥δa, satisfying all of these
conditions.

* At least one member has no linear supplier at all.
* There is at least one outside supplier y of I. Every such y is
  odd, does not divide 2^a+1 and has odd exponent at least three.
  It has a nonlinear edge to I. In particular for some z in I,
  gcd(e_y,z−1)>1.
* Write J_y for the members of I supplied by this outside y.
  For every nonempty B⊆I, the sum of log v−t_v over outside
  suppliers v with J_v⊆B, together with the same sum over members
  of B supplying no member of I outside B, is less than
  Σ_{z∈B} t_z − δa.
* For every outside supplier y, there is an integer polynomial
  relation between y and the primes in J_y, of bounded total
  degree, positive degree in y and nonzero leading coefficient
  after substitution. For any prescribed θ>0 the coefficient
  log heights can be taken ≤θa, with the degree bound and thresholds
  allowed to depend on k,θ.

Thus a single linear option for each selected terminal suffices for
the strict bound, even if they share suppliers or supply one another.
Another sufficient test is that every subset of size at least two
has an outside supplier whose edges into that subset are all linear. The latter
allows some terminals with no linear option. Neither test assumes
small odd factors of z+1 or a bound on log n.

## A minimal deficit

Pass to an ultralimit with a growing, the missed binary fraction
tending to zero and radical rate R≤3. Retain the positive shares
of the fixed list, so their rates c_z sum to one. Use b_z=lim log z/a
and s_z=b_z−c_z, and K the field of negligible height sequences.
Every fixed ancestor has positive b and fixed exponent. All direct
suppliers are odd nonseeds, and their lists are finite and fixed.
These facts follow as in TerminalRadical. The seed transfer estimate
and infinite nonsummable nonseed ancestry in StrictPair apply to
any fixed k, since [RadicalForest](RadicalForest.md#why-infinite-total-height-is-necessary)
used only concentration on a fixed list. For each fixed finite set
of nonseeds there is a further nonseed of positive surplus outside
the list and all retained terminals. Thus its surplus sum is
strictly below one.

Let N(B) consist of B and all its direct suppliers, counting each
prime once. Denote sums of s and c by s(·) and c(·). Choose an
inclusion-minimal nonempty I among the retained terminals with

    s(N(I)) < c(I).

The full list qualifies. For every nonempty B⊆I subtraction gives

    s(N(I) ∖ N(I∖B)) < c(B).                                       (1)

The left side counts exactly the two groups in the third condition.
A singleton I is impossible since either s_z≥c_z or each supplier
has s_y≥c_z by TerminalRadical. Every nonempty set of odd primes
has at least one outside supplier. Otherwise the product of the
internal shifts divided by the product of the full powers would
be an integer strictly between one and two by unitary perfection.

If every z in I had a linear supplier, assign one to each. For any
assigned row y the distinct targets divide y+1, and its binary part
costs t_y since y has odd exponent. Indeed z≡−1 modulo 4, so
−1 is a nonsquare modulo z and every actual supplier has odd
exponent. Thus s_y covers the sum of the assigned b_z. Summing
contradicts the deficit. For any outside y take B=J_y in (1).
Then s_y<c(J_y), so the same product argument excludes all its
edges being linear. A nonlinear edge has order 2d modulo z where
d>1 divides e_y and 2d divides z−1.

## Algebraicity is forced separately at every outside supplier

Suppose y transcendental over the field of J=J_y over K. Start with
a transcendence basis B⊆J, taking each prime line marked at 0,∞,−1.
Its slack (truncated count minus log canonical height on scale a)
is at most s(B) in total. Adjoin the remaining primes of J
algebraically and expose them, which cannot increase slack by
[SaturatedPaths](SaturatedPaths.md). Now add the independent
y-line marked at 0,∞ and y^e_y+1=0. All the target primes in J
are already exposed. Removing one copy each and the binary part
gives

    0 ≤ s(B)+s_y−Σ_{z∈J} b_z ≤ s_y−c(J),

contrary to (1). Thus y is algebraic over K(J), even if some of
those targets are themselves dependent. For each subset the same
test works for any row whose positive surplus is less than the
total share of its targets.

## The terminals cannot all lie on one curve

In the limit the field K(I) has transcendence degree at least two.
Otherwise all N(I) lie on a common curve by the preceding argument.
There is at least one fast z, meaning s_z<c_z. Apply the
[one-pole argument](TerminalRadical.md#two-prime-estimate)
to the joint curve, using all poles and this fast terminal.
There is a common positive parameter with positive leading
coefficients. The valuation at 2 has centre zero, so every member
of I takes value −1 there. Each terminal polynomial therefore has
a positive root in a real closure. They are irreducible by primality
as in TerminalRadical. On any incoming edge the terminal polynomial
divides the supplying shift by the evaluated Bézout identity.
At the positive root the supplier is real and must take value −1.
Thus the terminal polynomial divides the supplier plus one, and
evaluation at the moving prime gives a linear edge. This contradicts
the first condition.

## Uniformity and limits

For fixed θ, if the finite assertion fails, take failures with
η,δ tending to zero, degree allowance tending to infinity and a
tending to infinity. In the limit choose I as above. Its supplier
lists are bounded since each incoming copy costs a positive base
rate. The finitely many strict margins in (1) and the minimum
positive share on I exceed the vanishing δ on an ultrafilter set.
Clear denominators in each fixed algebraic relation over K(J_y).
This gives integer coefficients of log height o(a) and preserves
the nonzero evaluated leading coefficient. All required properties
then hold simultaneously, a contradiction. This gives no effective
degree cutoff.

The subset may still exist. The theorem supplies structural tests
for concentrations of any fixed size. It does not rule out higher
radicals or dispersed payments. [Lean](SupplierCore.lean) checks
the finite cut, the independent-row budget and the cover
contradiction ([output](SupplierCore.log)). The geometric and
limiting steps remain written arguments.
