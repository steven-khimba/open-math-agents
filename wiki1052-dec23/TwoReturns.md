# Keeping the two largest returns in every branch at 2

All logs are binary. Let n be unitary perfect and a=v₂(n). Use the
directed graph on primes of n with full powers X_q=q^v_q(n) and
edge q→r of value r^v_r(X_q+1) whenever r divides X_q+1.
Take **any** spanning tree directed from 2. Such trees exist by
[PathSpacing](PathSpacing.md). For each child of 2 its branch is
the entire subtree including that child. Mark the two largest
t_q=v₂(X_q+1) in each branch, or the only one if a singleton.
Put

    F₂ = sum of all unmarked t_q on odd vertices,
    J  = ∑_{q odd} log(X_q / incoming tree edge value).

Then for large a,

    F₂ + 2J ≫ a^(1/3).                                           (1)

The two marked vertices may lie on one path or have a shared prefix
of arbitrary length. Repeated powers are allowed. Since every edge
supplies at least one copy, J is at most the log of the odd part
of n/rad(n). If that log is o(a^(1/3)), every spanning tree must
have order at least a^(1/3) bits outside the two largest payments
per branch. [PathSpacing](PathSpacing.md) has a larger lower bound
when only one payment per branch is retained.

## A local estimate with k marked vertices

Start instead from any prime p with full power p^e. Set N=e log p.
Use a tree of odd vertices other than p rooted at an odd recipient
of p. The incoming edge from p has value P. At each vertex v let
I_v be its full power divided by the incoming edge, and O_v be
its successor X_v+1 divided by the product of child edge values
and p^h_v. Here h_v counts selected copies paid to p, possibly
zero. Put

    W=∏ I_v,  V=∏ O_v,  T=∑ h_v log p,
    C=1+number of vertices+log(WV).

If at most k≥1 vertices have positive h_v, then

    T ≪ k N^(k/(k+1)) C^(1/(k+1)) + C.                            (2)

The constant is absolute. Here is the polynomial argument of
[TreeObstruction](TreeObstruction.md) adapted to approximate only
the selected payments. The product identity gives

    1 ≤ 2^T V/(PW) = ∏ (1+1/X_v) < 2,

so T≤N+2+log W. If C≥N this suffices. Otherwise put
L=floor((N/C)^(1/(k+1))). For L≤16k the same trivial bound suffices.
For L>16k, by pigeonholing the fractional parts of multiples of
h_v/e in k dimensions, choose 1≤Δ≤L^k and nonnegative integers
n_v with |Δ h_v−e n_v| log p ≤ N/L, taking n_v=0 for unmarked
vertices. Write E=kN/L, D=N/Δ≥CL. Then |ΔT−N∑n_v|≤E.

Form the polynomials

    F_v(x)=O_v p^h_v x^n_v ∏_{children u}(F_u(x)/I_u)−1,
    G(x)=(W/I_root)F_root(x),       H(x)=1+p^e x^Δ.

G is integral with G(1)=PW. Its expansion has at most 2^(C−1)
terms, each with a coefficient of absolute value at most WV before
the p-powers. In fact the number of terms times WV is at most
2^(C−1) since each term corresponds to an antichain. Each term
uses a subset of the marked powers and their matching x exponents.
At roots of H the log size contributed by these powers is between
−E/Δ and E/Δ. If all n_v are zero then T≤E and we are done.

Otherwise G has degree m=∑n_v and a positive root. A vertex with
positive n_v gives value −1 at zero and positive value at 1.
A zero in (0,1) of a child gives value −1 at its parent, propagating
existence of a zero to the root. Factor H=K B with K the primitive
gcd with G normalised at zero. Then deg K≤m−1. By the
[nonzero product argument](VariableBranching.md), the product of
G over roots of B multiplied by p^ceil(E/log p) is a nonzero
integer. More precisely use the maximum negative exponent error
over the actual monomials in units of log p, or zero if none,
an integer ≤E/log p. This scaling clears the denominator since
each root is p^(−e/Δ) times a root of unity and deg B≤Δ.
The resulting integer has log magnitude at most CΔ+2E and is
divisible by gcd(B(1),G(1)) away from p by the resultant identity.

Write P=q^f and j=v_q(Δ). The derivative H'(1) gives
min(v_q(K(1)),v_q(B(1)))≤j. If v_q(K(1))≤j, the product bound
implies log P≤CΔ+2E+log Δ. Therefore T≤CΔ+2E+log Δ+log W+1
which is O(kN/L) since CΔ≤N/L. Otherwise v_q(B(1))≤j and
|G(1)/K(1)|≤WΔ. But K has constant term 1, all its roots have
modulus 2^(−D), and Δ≤L^k with D≥CL. To bound Δ2^(−D)
uniformly when k varies, use the actual number of marked vertices
in place of k from the start, so k≤C and k log L≤D/2.
Hence log |K(1)|≤D(m−1)+1. This gives

    log |G(1)/K(1)| ≥ D−E/Δ−2 > log W+log Δ,

a contradiction. Reducing k at the start is valid because the bound
increases with k for C<N. This proves (2).

## Applying the estimate at 2

Use the full branches and the indicated marks. Write W_i,V_i for
the products in branch i and P_i for its first edge. Put
U=(2^a+1)/∏ P_i. Cancelling edge values gives

    U ∏ V_i = 2^F₂ ∏ W_i,      ∑ log(W_i V_i) ≤ F₂+2J.

A branch with W_i V_i>1 has at most 2+log V_i vertices since each
unmarked vertex leaves a factor 2. Thus C_i≤5 log(W_i V_i).
Equation (2) with k=2, summed using log(W_i V_i)≥1, bounds their
total marked weight by O(a^(2/3)(F₂+2J)).

A branch with W_i V_i=1 has at most two vertices. A singleton
has X=2^s−1 dividing 2^a+1, hence X=3 by the order argument in
PathSpacing. For a pair its child has full power 2^s−1. This
must be prime. An even exponent of an odd prime power is impossible
modulo 4, and an odd exponent greater than 1 gives a nontrivial
odd factor of 2^s via the alternating quotient. Thus s is prime
and these s are distinct over pairs. The root has full power

    P=2^t(2^s−1)−1,      P | 2^a+1,      t≤2.

Indeed an odd prime dividing 2^a+1 cannot be 7 modulo 8, since 2
would have odd order there, and neither can any power of that prime.
Put H=s+t and b=2^t+1. With j nearest to a/H, reduction modulo P
gives P dividing 2^(a−jH)b^j+1 when a≥jH and b^j+2^(jH−a)
otherwise. Since P≥2^(H−1), this gives H≤H/2+2+(a/H+1)log 5,
so H=O(√a). The elementary prime counting bound π(x)≪x/log x
now limits the total contribution of all such pairs to O(a/log a).
This is o(a). Since the marked weight totals a+1−F₂, (1) follows.

## Odd starting primes and more than two returns

For odd p, select disjoint trees as above, with different first
edges, and keep up to k return vertices in each. Let R=N−∑ T_i
and J=∑ log W_i. Every vertex leaves a factor 2 in O_v, so
C_i≤3 log(W_i V_i). As in PathSpacing, multiplying the abundance
identities gives ∑ log(W_i V_i)≤R+2J+2. Thus

    R+2J+2 ≫ N^(1/(k+1))/k.                                      (3)

Indeed the sum of (2) is O(k N^(k/(k+1))(R+2J+2)), and if R>N/2
the conclusion is automatic. In the first-return forest of
[ReturnLayers](ReturnLayers.md), J=0. If each first branch returns
at most k times this bounds the actual outside supply. For example
with outside supply at most (log N)^B for fixed B>0, some first
branch has at least (1/(B+1)−o(1)) log N/log log N distinct return
vertices, by taking logs in (3). This does not bound the number of
returns in a branch from above.

## Verification and limitations

[Lean](TwoReturns.lean) checks three local inequalities
([axioms](TwoReturns.log)). [Integer checks](check_two_returns.py)
enumerate directed spanning trees on five examples and verify the
exact balance and the classifications at W_i V_i=1
([counts](two_returns.log)). The polynomial and asymptotic arguments
are written proofs. Neither (1) nor (3) rules out unrestricted
branching or large contributions from other suppliers.
