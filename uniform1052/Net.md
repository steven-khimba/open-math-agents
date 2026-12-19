# Removing returns to the original prime

For a unitary perfect n let q be an odd repeated prime, e its exponent, k the largest power of two dividing e and m=e/k. Consider either of the following factors N of q^e+1 with leading degree w.

* N=q^t+1, w=t, for t dividing e with e/t odd.
* N=Φ_{2b}(q^k), w=kφ(b), for any b dividing m.

Starting with N, take all the simple odd prime factors and recursively follow their successors until the next repeated primes, as in the [terminal argument](Terminal.md). Let A be the product of 1+1/x over the simple primes visited, excluding q. The outgoing product counts all powers of two, all copies of q returned, and all other repeated output V. Thus

    N A = 2^c q^j V,       d = w−j.

The factors of V can be shared across different layers. The raw cyclotomic layers partition the successor, including multiplicities. A simple prime has only one supplier, hence all their simple forests are disjoint. The same holds between different q, but virtual powers at a single q may overlap.

**Paper result.** For all but O(Q/(log Q)^4) repeated bases q in [Q,2Q), uniformly in n, every factor above satisfies

    d ≥ 1,         V d² ≥ Q/(log Q)^9.                         (1)

Moreover for N=q^t+1 with t≥2 we have d≥2 outside the same type of exceptional set. No restriction on the phase of e is used. Unlike the [earlier bound](Terminal.md), (1) excludes q itself from V. For example, on the first layer k≤Q^(1/2−δ) this forces V≥Q^(2δ)/(log Q)^9. A first layer with V=1 requires k≥√Q/(log Q)^(9/2). This still permits high phases.

## Spacing

Write L=log Q. Discard bases where the total log abundance of the entire simple forest of q exceeds L^4/Q. The sum of those log abundances is at most log 2, by the unitary product and disjointness. This costs O(Q/L^4) bases.

For every factor considered, |log N−w log q| ≤ 1/(q−1). For the raw factors use Möbius inversion of ∏_{b|m} Φ_{2b}(X)=X^m+1 for odd m, then bound the absolute error by ∑_{i≥1} q^(−ki). Consequently, for ε=2L^4/Q,

    |c log 2 + log V − d log q| ≤ ε.                            (2)

For Q large the ratio 2^c V/q^d is less than 2. If c>0 this forces d>0. Otherwise no simple row was visited and j=0 because N is coprime to q, so d=w>0.

Fix d,V. At most O(d) integers c can occur as q varies through the band by (2). For each c the possible bases lie in an interval of length at most 4Qε/d, by integrating 1/x between two bases. Thus there are O(d+L^4) integer candidates per pair d,V. With Z=Q/L^9 the number violating (1) is at most

    O(∑_{1≤d≤√Z} (Z/d²)(d+L^4)) = O(Z(log Q+L^4)).

This counts descriptions, with no sum over t, b or e. It covers both signs of the logarithmic error. In particular it applies when the leading power exceeds N.

## Excluding a net exponent of one for virtual powers

Suppose t≥2 and d=1, so at least one return occurs. Represent each simple row x by a polynomial P_x(X) obtained by replacing q in its successor payments by X, starting at the leaves. Write

    P_x(X) = B_x X^h ∏ P_child(X) − 1,

where h is the number of copies returned at x and B_x is even, containing the dyadic factor and other repeated payments there. The top polynomial F(X)=W ∏ P_root(X)−1 has W even because N=q^t+1. Then F(q)=q^t. This is the [self-transfer polynomial](../research/erdos1052/erdos1052-self-transfer-polynomial.md). In particular F(0) is odd and divisible by q, hence |F(0)|≥q.

For a simple subtree with s vertices and U the product of its B values, |P_x(0)|≤U−1. Indeed a charged root gives absolute value 1, a leaf gives at most B_x−1, and for an uncharged internal root even one child deficit saves B_x≥2 before subtracting 1. For a subtree containing a return the relative loss is at least 2^(−s). A vertex returning q itself has value −1 at zero and satisfies this bound directly. Otherwise choose a child containing a return, of size r≤s−1. Multiplying its relative bound by the other trivial bounds and adding 1 yields

    |P_x(0)|/U ≤ 1−2^(−r)+1/U ≤ 1−2^(−s)

since U≥2^s. The stronger estimate need not hold for a subtree without a return. The top vertex with coefficient W has a returning descendant because j=t−1≥1, so the stronger estimate applies there. There are at most c vertices including this top, so

    q ≤ |F(0)| ≤ 2^c V (1−2^(−c)) = 2^c V−V.

But (2) with d=1 implies 2^c V−q ≤ q(exp ε−1) = O(L^4). Thus V=O(L^4), contradicting (1) for large Q. The top even coefficient is essential here. This last assertion is only for virtual powers.

## What this implies for large suppliers

Use the [supplier bands](Suppliers.md) with X=2^h and Y=exp(h/(log h)^10). Discard p hitting any exceptional repeated q>Y before pruning. This loses reciprocal mass O((log Y)^(−3)) per band by summing 2/q over the exceptional sets, a summable loss. The remaining large targets satisfy (1) simultaneously. In particular multiplying the lower bounds max(1,Z/(kφ(b))²) over all b|m gives a bound for the full repeated output to other bases, with Z evaluated at q's dyadic band. It counts multiplicities and does not imply distinct recipients.

This leaves two difficulties. Large net exponents make (1) trivial and the same repeated prime can receive transfers from many sources. The argument does not rule out an infinite limiting family with fixed abundance contributions.

## Verification

[Spacing.lean](Spacing.lean) and [Layer.lean](Layer.lean) isolate inequalities. The number-theoretic proof and counting assembly remain on paper. [Exact tests](layer_check.py) cover the five known examples and synthetic ledgers with large factors cut at repeated targets ([log](layer_check.log)). Synthetic ledgers need not be unitary perfect. The return through 5^4 has c=7, j=1, d=3, V=1. It is not excluded by an asymptotic estimate.

[Constant-term tests](constant_check.py) verify the stronger relative inequality only on subtrees containing a return. The [run](constant_check.log) includes 345 synthetic sublayers, of which 57 have a return. The known base 3 in 90 has d=1 and illustrates the need to allow exceptions.

## An aggregate bound using exterior supply

Let r=τ(m) be the number of raw layers and H=e−∑ j_b the total number of copies of q supplied from outside its own group (including the binary group). Then ∑ d_b = H since ∑_{b|m} kφ(b)=e. Write V_all=∏ V_b. For a nonexceptional base, multiplication of (1) and the arithmetic-geometric mean inequality give

    V_all ≥ (Z r²/H²)^r,        #{b : V_b=1} ≤ H/√Z.

In particular, if every layer returns only to q or to 2, the group must take at least r√Z exterior copies of q. This is a joint restriction across all phases and does not depend on the size of the self-return. When H itself is very large, it still leaves the possibility of no output to other repeated bases.
