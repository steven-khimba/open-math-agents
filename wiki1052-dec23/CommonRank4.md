# A shared supplier forces a relation among the binary suppliers

**Conditional draft for Erdős 1052.** Use the truncated Vojta input
and written deductions of [TerminalRadical](TerminalRadical.md),
[TwoTerminalCircuit](TwoTerminalCircuit.md), [RateReturn](RateReturn.md)
and [ParentExclusion](ParentExclusion.md). These geometric inputs have
not been independently verified. All logs are binary.

Take unitary perfect n with a=ν₂(n) tending to infinity. Suppose a
bounded list Z of distinct odd primes each receives a copy from
the same odd prime y, meaning z divides y^e_y+1 for z in Z, where
e_v=ν_v(n). Other suppliers are permitted. Suppose

    Σ_{z∈Z} t_z = a+1−o(a),           t_z=ν₂(z^e_z+1),
    log rad(n) ≤ 3a+o(a).

In any ultralimit retain the terminals z with c_z=lim t_z/a>0.
**The retained terminals are algebraically dependent over the field
K of rational sequences of height o(a).** There must be at least
three by [StrictPair](StrictPair.md). The relation involves only
terminal primes.

For each fixed k and θ>0 there exist η,δ>0 and D such that for all
large a, if at most k terminals with one common supplier pay at least
(1−η)a and log rad(n)≤(3+δ)a, some subset of at least three terminals
with t_z≥δa has a nonzero integer polynomial relation of total degree
≤D and coefficient logs ≤θa (absolute values, ignoring zeros). We do
not require all variables to occur. This follows by diagonal
contradiction, allowing D to grow and η,δ to shrink, then clearing
small denominators. The assertion does not exclude dependent tuples.

## Surplus and independent extensions

Write P=2^a, b_v=lim log v/a, s_v=b_v−c_v, R=lim log rad(n)/a.
The initial reductions of TerminalRadical apply. All individual
heights are O(a), and the terminal primes and their fixed odd
ancestors have positive b and fixed exponents. The retained terminals
and y are nonseeds, meaning they do not divide P+1. In particular
c_y=0 since all the positive shares are listed and y cannot supply
itself. Write b=b_y and e=e_y.

Every fixed finite list of distinct nonseeds has total surplus s
strictly below one, by the extra nonseed in
[StrictPair](StrictPair.md#why-the-finite-surplus-inequalities-are-strict).
That argument uses only concentration on a fixed list and R≤3,
as noted in [SupplierCore](SupplierCore.md).

Any subset of Z independent over K(y) has total c at most b. Start
with the y-line and expose its shift. Initial slack is at most b.
Each independent terminal line marked at 0,∞,−1 reduces it by at
least c_z because its prime is already covered. The same rule holds
with budget s_r over K(r,y) for an odd supplier r of y. Start with
r and its shift. Add y algebraically or as a covered independent
line and expose its shift. Neither increases slack. See the
[model rules](TwoTerminalCircuit.md#budgets-on-finite-sets).

## The smallest dependence

Assume the retained Z is independent over K. The rule forces y
algebraic over K(Z), since otherwise b≥1. Choose a minimal subset
J of Z over which y is algebraic. It is nonempty. For every j in J
the list Z minus j is independent over K(y). Indeed exchange j
for y in the independent set J, then append Z outside J, independent
over the algebraic extension of K(J). Consequently, for m=min_{j∈J} c_j,

    b ≥ 1−m,           Σ_{v≠y in any finite nonseed list} s_v < m.    (1)

If J={j}, start the model with j and adjoin y algebraically.
The remaining terminals are independent over K(j,y), giving
s_j≥1−c_j. Thus c_j>1/2 by (1) and the strict surplus budget.
Moreover s_j<c_j. The dependent fast-terminal argument of
TerminalRadical gives j dividing y+1, so b≥b_j≥1, impossible.

Now |J|≥2, y is independent of every single terminal, and b>1/2
since m<1/2 with at least three positive shares. No terminal can
pay y because the two independent lines with both shifts would
cover both bases and lose the positive binary share. Also e is
odd since −1 is a nonsquare at each terminal, and e≠1 since
the product of the terminals would divide y+1 and force b≥1.
The P,y pair is independent. Otherwise expose y and its shift on
the saturated P-line algebraically and add one covered independent
terminal, impossible. Thus 1+eb≤R≤3 by the product of marked lines,
so e=3. If a seed q pays y then P,q,y are independent by RateReturn
on the path through any terminal, giving

    R ≥ 1+e_q b_q+3b ≥ 1+4b > 3.

## One parent eliminates all but two coordinates of dependence

Take any supplier r of y. It is a nonterminal nonseed and s_r=b_r<m.
The pair r,y is independent, since otherwise the independent list
Z minus a minimiser of c on J remains independent over K(r,y),
contradicting b_r<m≤1−m. The two-line rule also forces a single
copy at y, since a second would cost b>b_r. Thus there are three
distinct suppliers r_i. Any pair is algebraically dependent, since
independent shifts sharing y would require b_{r_i}+b_{r_j}≥b,
contrary to (1).

Every j in J must be algebraic over K(r,y), since adding even one
independent covered terminal costs c_j≥m>b_r. The field has
transcendence degree two. Independence of Z now gives |J|=2.

## The remaining pair

Write J={x,z}. The three r_i generate a field F of transcendence
degree one independent of y. Each has exponent at least two as
b_{r_i}<b. Both x,z are algebraic over F(y) and independent of y
individually. These are precisely the inputs needed in the
[one-pole argument](CubicParents.md#one-pole) and in
[ParentExclusion](ParentExclusion.md#the-parameter-and-the-three-pairs).
In particular no assumption about the absence of other factors
in y³+1 enters that argument. The one-pole argument writes
r_i=R_i(T) with T of height rate λ. The residue of T at y has
minimal polynomial of degree D with Dλ≥b. The polynomial lemma
in ParentExclusion gives at least L≥2D+2 distinct geometric roots
in the product of the three R_i and their shifts R_i^e_i+1. The
P,T independence proof uses just one factor x of y³+1 algebraic
over F(y) and independent of y. Counting the three pairwise
independent products as there gives

    R ≥ 1+(L−2)λ+3b−b ≥ 1+4b > 3.

This proves the claim. The other positive shares in the two-coordinate
case are needed for the strict inequality b>1/2.
