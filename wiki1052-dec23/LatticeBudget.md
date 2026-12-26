# A three-return estimate using finite Fourier sums

Let n be unitary perfect, so the product of X_q+1 over its full prime
powers X_q is 2n. Put a=v₂(n). Use any spanning tree directed from 2
as in [TwoReturns](TwoReturns.md). At each child of 2 take its whole
subtree as a branch. Mark the three largest values of v₂(X_q+1) in
each branch, or all if fewer. Let F₃ be the sum of unmarked values and
J the sum over odd q of log(X_q / value of its incoming tree edge).
All logs are binary. Put D=F₃+2J.

Using the [GIMPS verification milestone](https://www.mersenne.org/report_milestones/)
and [list](https://www.mersenne.org/primes/), throughout

    1,000,000 ≤ a ≤ 211,006,779,975

we obtain

    D ≥ a^(1/4)/6       for every a,
    D ≥ a^(1/4)/4       if a is not 2 modulo 4.

This is a necessary condition on a tree. It permits large D and does
not exclude any exponent on its own.

## The link to the other problem

The [MO 440273 desk](https://lefttosolve.com/api/desk/board?problem=mo-440273),
note 2480710 by yuka30240, uses a Fourier sum without wraparound,
Parseval and rational approximation to study monochromatic cuts.
The [wiki lemma 2536152](https://wiki.lefttosolve.com/api/decl/2536152)
gives the unnormalised finite Parseval identity. Here the points
are roots of a binomial. The main change is to sum over **all**
roots first, including those at which the polynomial vanishes,
then bound a product over just the surviving roots. The missing
roots cost nothing in the resulting upper bound. The choice of
approximation region also depends on the shape of the tree.
[Search script](search_lattice.py), [wiki hits](lattice_search.json),
[desk notes](lattice_desks.json).

## Statement independent of the prime table

Write M(x) for the number of i≤x for which M_i=2^i−1 is prime.
For a≥10^6 put x=(237/100)a^(2/3). Then

    a ≤ (10/3) a^(3/4) D + R,                                    (1)
    R = x M(x).

If a is not 2 modulo 4 we can instead use

    R = x + ∑_{i≤x, M_i prime} (i+3).                             (2)

In particular D < (3/20)a^(1/4) forces M(x) > √x/8 since
2(237/100)^(3/2)<8. A refinement valid for all residue classes is

    R = 105√a + (M(x)−12)x,                                      (3)

using the first twelve Mersenne indices through 127.

## A local approximation

Use [GIMPSBudget](GIMPSBudget.md) notation. The initial edge value
P is an odd prime power dividing Y=2^a+1. In a branch let W be the
product of the extra incoming factors I_v. Let V be the product of
the factors O_v of X_v+1 left after paying children and marked powers
of two. Put b=log(WV), with the original three marks. We claim

    log P ≤ (10/3)b a^(3/4)     if b≥1,
    log P ≤ x                   if b=0.                          (4)

In the closed case b=0 we may drop some marks for the proof, moving
their powers of two into the new V. The symbols b and W stay fixed.

For k marked exponents h_i take the lattice of vectors

    (Δ,r₁,…,r_k),   r_i=Δh_i−a n_i,   Δ,n_i integers.

It has determinant a^k. For a norm E on the error vector use
the symmetric convex body C|Δ|+E≤B. For E=∑|r_i| its volume is
2^(k+1)B^(k+1)/((k+1)! C). For chains with two marks in the
order s,i we take E=max(|r_s|,|r_i|,|r_s+r_i|). Its unit ball
has area 3 by removing two triangles from the square. Integration
gives volume 2B³/C. By [Minkowski's theorem, Corollary 8](https://cseweb.ucsd.edu/classes/fa25/cse206A-a/Lec2-Minkowski.pdf#page=7)
it suffices respectively that

    B^(k+1) > (k+1)! C a^k,       B³ > 4 C a².

We always take B<a, so a nonzero lattice vector has Δ nonzero.
Orient it with Δ>0, whence n_i≥0. Write m=∑n_i, T=∑h_i,
d=a/Δ. Then |ΔT−am|≤E and

    d−E/Δ ≥ C+(a−B)/Δ ≥ aC/B.                                   (5)

## Bounding the product

With n_v=h_v=0 for unmarked vertices use the integral polynomial G
from [TwoReturns](TwoReturns.md), given by

    F_v(z)=O_v 2^h_v z^n_v ∏_{children u}(F_u(z)/I_u)−1,
    G=(W/I_root) F_root,     G(1)=PW,     H(z)=1+2^a z^Δ.

In the expansion each term has a signed coefficient, a power of
two from the selected marks and the corresponding power of z.
Let [u,w] be the range of sums of r_i used in these terms,
including 0. Then w−u≤E by the subset bound or, for the chain,
because its only errors are 0, r_s and r_s+r_i.

Let K be the primitive gcd of G,H with K(0)=1 and L=H/K.
Put l=deg L. By the [resultant argument](VariableBranching.md),

    Z = 2^(−u) ∏_{L(ρ)=0} G(ρ)

is a nonzero integer divisible by the odd part of gcd(L(1),G(1)).
Indeed ρ=2^(−d)ζ for ζ^Δ=−1, so multiplying each factor by
2^(−u/Δ) makes it an algebraic integer. Since l≤Δ the remaining
power of two also has nonnegative exponent. The product is rational
by symmetry. The leading coefficient of L divides 2^a, so replacing
the product by the resultant changes no odd valuation.

If the absolute coefficients before marked powers sum to at most
2^C then log|Z|≤CΔ+E by the triangle inequality. Here is a second
sufficient condition. Scale G(2^(−d)ζ) by 2^(−w/Δ) and group
its terms by degree in ζ. Each term has shrunk in absolute value
relative to its coefficient before marked powers. Suppose m<Δ
and the grouped coefficients have sum of squares ≤S, with
3≤S≤2^(2C). Parseval on the Δ roots of −1 gives a sum of squared
moduli ≤ΔS, since these points form a rotation of the Δth roots
of unity. Thus for l>0 the product of the l surviving scaled
values has modulus at most

    (ΔS/l)^(l/2) ≤ S^(Δ/2).

Indeed y ln(S/y) is increasing on 0<y≤1 for S≥3. The empty
product satisfies the same bound. Restoring the scale and clearing
denominators adds wl/Δ−u≤E bits. Again log|Z|≤CΔ+E.

In all applications aC/B>2+log W+log a, C≥1 and Δ≤a.
We obtain

    log P ≤ B+log Δ.                                             (6)

For m=0, T≤E and log P≤T+log V by abundance, with log V≤C
in the applications. Otherwise G has degree m and a positive
root as in TwoReturns, so deg K≤m−1. If (6) fails, write P=q^f.
The derivative H'(1)=2^a Δ gives
min(v_q(K(1)),v_q(L(1)))≤v_q(Δ). The bound on Z excludes
v_q(K(1))≤v_q(Δ), since then q^(f−v_q(Δ)) divides Z.
Consequently |G(1)/K(1)|≤WΔ. But K(0)=1 and its roots have
modulus 2^(−d), so log|K(1)|≤d(m−1)+1 using Δ2^(−d)<1/4.
Also log G(1)≥T−1 by abundance. Therefore

    log |G(1)/K(1)| ≥ d−E/Δ−2 > log W+log Δ,

a contradiction.

## Constants and collisions

* For b≥a^(1/4)·5/16 the trivial bound log P≤a+1 suffices.
  Otherwise for b≥1 keep the three marks, padding with zeros.
  There are v≤3+log V vertices and at most 2^v terms, each with
  coefficient at most WV before marked powers. Take C=5b≥v+b
  and B=3.31 b^(1/4)a^(3/4). Then 3.31^4>120 and B<a/5.
  Also aC/B≥(5/3.31)a^(1/4)>2+log W+log a, using log W≤b
  and log a≤a^(1/4). Equation (6) proves the first part of (4).
* In a closed branch the root payment to 2 has t≤2 by the
  residue restriction in [BlockReturns](BlockReturns.md). The
  singleton is 3. A pair has P=2^t 2^i−(2^t+1). A fork with
  t=2 and two odd indices has P divisible by 3, hence P≤3a by
  lifting the exponent in 2^a+1. With one index 2 it has
  P=12·2^j−13. For either one-variable expression take k=1,
  C=5, B=4√a. The coefficient sum is at most 25.
* For other forks and for chains omit the root mark. Use
  B=(473/200)a^(2/3). Here m<Δ follows already from the
  table-independent local estimate (3) of [GIMPSBudget](GIMPSBudget.md).
  Indeed T≤log P+1≤5.25a^(2/3)+1<0.053a, E≤B<0.024a,
  and am≤ΔT+E. In these closed cases aC/B≥a^(1/3)/2.365
  exceeds 2+log a from a=10^6 onwards. It suffices to check
  this at the lower endpoint since (2+log a)/a^(1/3) decreases.
* A fork with t=1 has
  G=2(2^i z^n_i−1)(2^j z^n_j−1)−1. Before marked powers
  the coefficients are 2,−2,−2,1. For m>0 the squared norm
  after grouping is at most 21. Distinct degrees give at most 13.
  If n_i=n_j>0 the two negative terms combine, giving at most
  4+16+1. If exactly one is zero both groups combine terms of
  opposite sign and have modulus at most 2 each. Use C=11/5,
  since 21^5<2^22.
* A chain has G=2^(t+s+i)z^(n_s+n_i)−2^(t+s)z^n_s−(2^t+1).
  Before marked powers the magnitudes are ≤4,4,5. Distinct
  degrees give at most 57. If n_i=0<m the leading terms have
  opposite sign. If n_s=0<m the negative terms combine, giving
  at most 16+81=97. Use C=33/10 since 97^5<2^33.
  With the hexagonal norm the volume condition asks for exactly
  the same threshold as for the fork, (473/200)^3>66/5.

In both two-variable cases log a≤0.002a^(2/3) for a≥10^6,
giving (4). The m=0 case above uses log V=t for these branches.

## Counting and the small indices

Let U=Y/∏P. The bookkeeping in TwoReturns gives log U+∑b=D
and log Y=log U+∑log P. A closed branch has at least one leaf,
each a distinct Mersenne prime M_i. Its index is ≤x by abundance
and (4), since a nonsingleton has at least one other return.
This proves (1). Outside a≡2 modulo 4, set aside the at most
one closed branch containing 3 at cost x. In every remaining
chain s=1 by BlockReturns. Thus the log cost is at most the sum
of i+3 over the leaves, proving (2).

To prove (3), a leaf of index i≤127 gets allowance f_i√a, where
f_i=1+floor(√(2(i+3))). Others get x. A pair or fork with only
small leaves costs at most the sum of their i+3 by abundance.
A branch with a larger leaf is covered by (4). For a chain with
small leaf write

    P = (2^t M_i)2^s − (2^t+1).

Apply (6) with only s marked, C=i+3, B=(f_i−1/40)√a.
The sum of absolute coefficients is ≤2^C and log V≤C.
For the twelve indices we have 4≤f_i≤17, (f_i−1/40)^2>2C,
aC/B>2+log a and log a≤√a/40. Thus log P≤f_i√a.
Summing f_i gives 105.

## Verification and scope

The [published milestone](https://www.mersenne.org/report_milestones/)
of 16 November 2026 records verification below 84 million. The
[51 indices](gimps_below_84m.txt) come from the published GIMPS
list. No local repetition of the GIMPS computations is claimed.
The first integer a including index i in x is

    1 + floor(√floor(((100i)^3−1)/237^3)).

Between successive jumps, the ratios of (2) and (3) to a decrease.
The [integer check](check_lattice_budget.py) verifies (2)≤a/6 and
(3)≤4a/9 at all 26 left endpoints, rounding √a upwards for (3).
The upper endpoint is the last integer with x<84 million.
[Output](lattice_budget.log). [Lean](LatticeBudget.lean) checks
the chain width, the two same-sign collision bounds, the volume
constants and both final rearrangements ([log](LatticeBudget.log)).
The overall argument is a written proof.
