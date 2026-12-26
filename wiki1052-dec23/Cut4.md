# Summing over all cuts of a diffuse block

Here is a transport inequality for the setting of
[Compression3](Compression3.md). It imposes **no digit hypothesis**
and allows cycles and mergers inside the block. The price is a
second term measuring arithmetic complexity. The estimate does
not prove the quarter bound.

Use binary logs. Let a=ν₂(n) tend to infinity. Take any set B of
odd rows of a unitary perfect n. At each row v put
t_v=ν₂(X_v+1), X_v=v^ν_v(n). Assume

    S=Σ_{v∈B} t_v ≥ σa,       max_{v∈B} t_v=o(a)

for some fixed σ>0. Write P_e for each odd payment internal to B,
counted once with all its copies. Also include each odd output
from B to the outside as an edge ending at an extra sink. Let N be the product of **all**
odd inputs to B from outside, including inputs from 2. Assume
log N=O(a). For a block in Compression3 receiving its root input
from the seed and negligible other inputs this is automatic.

For every subset A of B let I_A be its total odd input from
outside A, O_A its total odd output to rows outside A, and put

    S_A=Σ_{v∈A} t_v,      D_A=2^S_A O_A−I_A,
    C_A=Σ_{e crossing A in either direction} log P_e,

where only the displayed internal and sink edges are counted.
Cancellation gives 1≤2^S_A O_A/I_A≤2 and D_A≥0, strictly
positive for nonempty A. For any fixed m let R_m(D) be the
least possible maximum rational reconstruction cost over partitions
of the binary digits of D into at most m contiguous pieces. As in
[DiffuseCuts2](DiffuseCuts2.md), for a piece of length L and
integer value b, its cost is

    min log max(1,|u|,v)  over odd v>0 with u+vb≡0 mod 2^L.

Set R_m(0)=0. This cost can be small for dense periodic strings.

## A uniform inequality

For **every ordering** v₁,…,v_r of B let A_j be its first j rows
and s_j=S_(A_j), s₀=0. Give the sink position r+1. For an edge e
between positions i and j set d_e=|s_(i−1)−s_(j−1)|. Thus a sink
edge starting at i has distance S−s_(i−1). Then

    Σ_e (log P_e) d_e + Σ_j t_(v_j) R_m(D_(A_j)) ≫ a².          (1)

The implicit constant can depend on σ, m and the bound on log N/a.
There is no bound on the number, total log height or degrees of
the internal rows. In particular, if the weighted distances in the
first sum are o(a²), prefixes with R_m=o(a) carry only o(a) binary
weight. Conversely, if
the second sum is o(a²), the first sum is ≫a². For a graph with
Σ_e log P_e=O(a) in that latter case, edges of distance ≫a carry
total weight ≫a.

### Proof

Write I_A=U_A i_A with U_A the outside input from N at the
rows of A. Thus U_A divides N and log(i_A O_A)=C_A. Cancellation
gives

    |S_A−log U_A|≤C_A+1.

If C_A+R_m(D_A)=o(a), then U_A is a ratio of two signed sums
with at most 2m+1 terms per side, shift sizes O(a) and coefficient
logs o(a). Indeed each reconstructed substring b is a ratio
(E 2^L−u)/v with |E|≤2 max(|u|,v), and D_A has O(a) bits since
D_A≤2^S_A O_A. Clear the m denominators and use

    U_A = (2^S_A O_A−D_A)/i_A.

Apply the all-divisor threshold result in DiffuseCuts2 to N.
For any sequence η_a→0, all t in [0,S] for which **some** A has

    |t−S_A| + C_A + R_m(D_A) ≤ η_a a

form a set of length o(a). Indeed after dividing by a they lie
within 2η_a+1/a of a simple divisor rate. This uses all subsets
at once and requires neither independence nor a chosen ordering.

Consequently, for every ε>0 there is a fixed δ>0 such that for
all large a the same set with δ replacing η_a has length at most
εa. Otherwise take a sequence of counterexamples with δ tending
to zero. This argument also gives uniformity over the families
with a fixed log N/a bound. Taking ε=σ/2 shows that

    ∫_[0,S] min_{A⊆B} (|t−S_A|+C_A+R_m(D_A)) dt ≫ a².           (2)

The graph hypotheses on individual t_v are unnecessary in (2).
For t in (s_(j−1),s_j] use the prefix A_j as competitor. The
integrated rounding loss is Σ t_v²/2=o(a²). Every edge between
positions i<j crosses exactly the prefixes A_i through A_(j−1),
hence contributes precisely its weight times d_e. This proves (1).
The stronger assertion about prefixes of low cost follows from
the same threshold estimate, discarding prefixes with C_A>η_a a
for η_a tending to zero sufficiently slowly when the first sum
is o(a²).

## A consequence for disjoint branches

Suppose B splits into disjoint parts with individual binary costs
o(a) uniformly, total weight of edges between parts and to the
sink o(a), and total weight of the edges inside parts O(a).
Order the parts arbitrarily, keeping each part contiguous. Then
the first sum in (1) is o(a²). More directly, even **without** the
O(a) bound on internal weights, at cuts made after complete parts
C_A=o(a) and the rounding error in the integral proof is o(a²).
Thus the sum over complete-part prefixes of their reconstruction
cost times the binary weight of the last part is ≫a². For every
fixed m this also forces m disjoint substrings of linear cost
on all but an arbitrarily small proportion of the binary weight,
with the positive constant depending on that proportion. Indeed
apply the stronger threshold statement with 2m−1 in place of m
and split greedily as in DiffuseCuts2.

This proves a restriction for arbitrary unbounded branch counts
including internal mergers. It also exposes a limitation of
averaging: even if every cut into complete branches has negligible
boundary cost, generic such cuts must have large arithmetic
complexity. The argument does not imply that the single total
cut has small reconstruction cost or that S≤z(1−z)a+o(a).

**Check.** The edge-distance identity was checked by exact integer
arithmetic in 17,739 orderings, taking all permutations on three
synthetic directed graphs at each size 1 through 7, with sink edges
and positive integer vertex and edge weights. This checks the
summation, not the asymptotic divisor argument.
