# Two positive binary shares without an external radical cutoff

**Later result.** [ParentExclusion](ParentExclusion.md) conditionally excludes the strict shortfall for two shares tending jointly to one. The discussion below records the earlier stage.

**Proposed conditional result for Erdős 1052.** Use the rational-point
truncated Vojta input and written deductions of [TerminalRadical](TerminalRadical.md),
[SaturatedPaths](SaturatedPaths.md) and [FifthPower](FifthPower.md).
The external proof and geometric deductions have not been independently
verified. Logs are binary. Use a=ν₂(n), P=2^a, X_v=v^e_v and
t_v=ν₂(X_v+1). A seed divides P+1. Write u→v when v divides X_u+1.

Fix ε>0. For sufficiently large a, take distinct odd prime factors
x,z with t_x,t_z≥εa. Then

    log rad(n) ≥ 2a+t_x+t_z−εa                                      (1)

unless **all** the following occur.

1. Both x and z have exactly one supplier, the same odd nonseed y.
   Both have exponent one in n.
2. The exponent e_y is odd and at least three. Exactly e_y distinct primes
   supply y, each paying one copy. At most one is a seed. Neither
   x nor z supplies y.
3. At least one of x,z does not divide y+1.

There is no bound on log n, the radical of the external payments,
or the number of other suppliers to 2. The loss εa can be replaced
by any fixed positive multiple of a independently of the threshold
on the two shares. The exceptional configuration also has strong
algebraic restrictions below. We have not excluded it. The estimate
is non-strict in the limit, unlike the restricted [shared-supplier
theorem](SharedTerminals.md).

## Budgets on finite sets

Pass to an ultrafilter on a sequence violating the lower bound
by a fixed positive fraction of a. Use K, b_v, c_v and s_v as in
TerminalRadical. The latter three denote the limiting log base,
binary payment and their difference, divided by a. All fields in
this note are over K, the field of rational sequences of negligible
height. For any fixed finite list I of distinct odd nonseeds,

    Σ_I s_v < c_x+c_z.                                               (2)

The fixed loss makes this strict. All odd ancestors at fixed depth
have positive b and fixed exponents. Every positive binary supplier
is a nonseed and receives nothing from seeds by ReturnSurface.

Here are the model rules used below. Starting with an independent
line v with 0,∞ and X_v+1=0 costs at most s_v in slack (truncated
count minus log canonical height on scale a). This also holds
for a terminal line using v+1 instead of X_v+1. Two independent
lines cost at most the sum. A prime already covered on the old
model saves b_v on adding its independent line. A new shift paying
an old exposed prime w saves its full payment m b_w. Two shifts
sharing an odd target save at least one copy between them.
Algebraic adjunction and exposure of fixed functions never increase
slack, by the pullback and boundary rules in SaturatedPaths.
Slack cannot be negative. These comparisons use finite models
throughout, adjoining the necessary small parameters first.

Call v fast if c_v>0 and s_v<c_v. For a fast recipient v every
supplier u has s_u≥c_v by TerminalRadical. More precisely, if
u,v are independent then

    s_u ≥ c_v+(m−1)b_v,               m=ν_v(X_u+1),                  (3)

by removing all m copies before adding the v-line. If dependent
then v divides u+1 by the real-root argument there.

## Why both terminals must be fast

If neither is fast, use (2) directly. If only z is fast, every
supplier of z must be x, since a different supplier would give
two distinct charges s_x≥c_x and s_y≥c_z. Take any r→x.
This r is odd and a nonseed because c_x>0.

If r,x are independent, their product gives s_r≥c_x. If r=z,
the two independent shifts cover both prime coordinates and the
positive binary costs make slack negative. Otherwise s_x≥c_z
and (2) fails. If r,x are dependent but z is independent of
their field, start with r and its shift. Adjoin x algebraically,
expose its shift and adjoin the covered z-line. This costs at
most s_r−c_z, hence s_r≥c_z, again impossible with s_x≥c_x.

In the remaining case r,x,z lie on one curve. The dependent
argument of TerminalRadical applies to this entire tuple, using
the reduced union of **all** poles. All values are integral, so
the same genus, one-pole and rational-point conclusions follow
from the fast terminal z. In a common positive parameter the
polynomial for z has a positive root. At that root x takes value
−1. Since x has positive leading coefficient it too has a positive
root farther to the right. Each prime polynomial is irreducible
by the same negligible-denominator argument. Consequently z divides
x+1 and x divides r+1, with e_r odd. If r=z this is impossible
for distinct odd primes. Otherwise s_r≥b_x≥c_z, since s_x≥c_z,
contradicting (2) together with s_x≥c_x.

## The common supplier and its field

With both fast, distinct suppliers would violate (2). Neither
terminal can be the common supplier because self payments are
impossible. Thus both have sole supplier y. Write

    S=s_x+s_z,       m=min(c_x,c_z),       M=max(c_x,c_z).

We have s_y≥M, so S<m. Both cannot divide y+1 if e_y is odd
because then s_y≥b_x+b_z. If e_y is even and both divide y+1,
neither could divide X_y+1. The same test excludes e_y=1.
Since x≡−1 modulo 4 for large a, −1 is a nonsquare modulo x.
Thus y^e_y≡−1 modulo x forces e_y odd, hence e_y≥3.

The primes x,z are independent. If dependent and y independent
of their field, start with x and its shift, adjoin z algebraically
and expose it, then add y. This gives s_x+s_y≥b_x+b_z, contrary
to (2). If all three are dependent of transcendence degree one,
both terminals divide y+1 by the curve test.

Neither x nor z is dependent with y. For instance if y is
algebraic over x then start with x, adjoin y, expose its shift
and add the independent covered z-line. This would give s_x≥c_z,
contrary to S<m. Finally y is algebraic over K(x,z), since
otherwise the product of all three lines gives s_y≥c_x+c_z.

Thus **each pair is independent but the triple is dependent**.
Use the independent pair y and the larger terminal. Even without
adjoining the smaller one, every copy after the first of **either**
prime is lost in truncating the y shift. Hence

    s_y ≥ M+(e_x−1)b_x+(e_z−1)b_z.

Since both bases have rate at least m, (2) forces e_x=e_z=1.

## The suppliers of y

Neither x nor z can supply y, since the independent two-cycle
would have negative slack. For every odd nonseed r→y we have
s_r+S<m. If r,y are dependent, adjoin y algebraically after
the r-line, expose its shift and adjoin the independent larger
terminal. This would give s_r≥M. Thus r,y are independent and
the two-line estimate gives

    s_r ≥ c_y+(ν_y(X_r+1)−1)b_y.

Since b_y≥M, only one copy can be paid. Furthermore r belongs
to the algebraic closure of K(x,z). Otherwise start with the
independent x,z lines, adjoin y algebraically and expose it.
The new independent r-line gives S+s_r≥b_y, impossible.
The same reasoning starting with the pair of r and x if
dependent would allow adjoining y independently after exposing
both r and x, saving both b_y and b_x. More explicitly start
with x, adjoin r algebraically and expose its shift. Add y
with its shift. Its base is covered and x is old, giving slack
at most s_x−c_y−b_x<0. Thus r is independent of each terminal.
Two different nonseed suppliers r,u of y must be algebraically
dependent with one another. Otherwise their two shifts overlap
at y and s_r+s_u≥b_y, contrary to (2) with y included.

For a seed q→y the path 2→q→y→x gives independence of P,q,y
by the [third-step reduction](RateReturn.md). On the independent
P,q product the support of q is covered, so q pays y only once.
Also ν_y is trivial on K(P), since exposing any witness of
nontriviality before adding the q-line would save b_y, making
slack negative. Two such seeds q,u cannot both occur. If jointly
independent over K(P) the two shifts would overlap at y on the
saturated product. If dependent, the log form comparison of
[RadicalLayers](RadicalLayers.md) gives u^i q^j algebraic over
K(P) with i>0. A fixed positive power of that monomial minus
one has positive y-order since q and u reduce to roots of unity.
It is nonzero by unique factorisation, contradicting triviality
of ν_y on algebraic elements. This completes the proof of (1)
with the stated exception. In particular there are at least
two distinct nonseed suppliers of y and all of them together
have transcendence degree one over K.

## A degree restriction at each terminal

Write d=[K(x,z,y):K(x,z)]. At the moving prime x the residue of
z is transcendental over K. Indeed the product of the x,z lines
with 0,∞ and their respective shifts by one has slack at most
S<b_x. If the residue of z were algebraic, the reduction would
lie in codimension at least two at x=0, on at most one boundary
component unless z reduces to −1. In that last case the unused
copy of x in z+1 already costs b_x in the count. Otherwise the
blowup calculation of [VojtaTwoSteps](VojtaTwoSteps.md) costs
at least b_x in discrepancy, also impossible. The small parameter
residues remain generic since ν_x is trivial on K. The argument
for z is symmetric.

Consequently ν_x on K(x,z) is the order at x=0 with residue
field K(z). Its extension to the triple field has residue degree
at most d (lift independent residues and reduce a linear relation
after normalising coefficients). If N is the multiplicative order
of y modulo x, it divides 2e_y and is fixed in the ultrafilter.
Its residue is a primitive N-th root of unity in characteristic
zero. K has no new algebraic constants over ℚ by relative closure
of ℚ in the rational sequence field. Thus the cyclotomic polynomial
remains irreducible over K and K(z), giving

    d ≥ φ(ord_x y),               d ≥ φ(ord_z y).

At least one order exceeds two, so d≥2. In particular a rational
function of the two terminal primes over K cannot be the shared
supplier in the exceptional case.

## Finite algebraic witnesses

For a fixed positive loss and fixed share threshold, the exceptional
case for all sufficiently large a requires a nonzero polynomial
relation on x,z,y over the integers with bounded degree and
coefficient height at most o(a) along any counterexample sequence
(after taking a subsequence). Its degree in y is at least the
larger totient above and the evaluated leading coefficient is
nonzero. Likewise any two nonseed suppliers have a polynomial
relation with small coefficients. For any fixed D there is no
representation y=A(x,z)/B(x,z) of degrees ≤D and coefficient
heights o(a) along any such infinite sequence with nonzero
evaluated denominator. These are sequence statements by clearing
denominators over K. In the first assertion the bound on degree
can be made uniform for a fixed positive coefficient-height
allowance θa by the same diagonal argument. They give no effective
degree cutoff.

[Lean](TwoTerminalCircuit.lean) checks five numerical budget
implications ([axioms](TwoTerminalCircuit.log)). [Exact tests](check_two_terminal_circuit.py)
cover the parity, orders and product count on odd shifted powers
([output](two_terminal_circuit.log)). These are local controls,
not unitary perfect examples or a verification of the geometry.
