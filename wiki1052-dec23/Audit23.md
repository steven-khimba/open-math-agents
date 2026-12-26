# A square-root bound for the number of exceptional binary exponents

Under the conditional hypotheses of [Packing22](Packing22.md) there
are fixed η,c>0 for which

    Σ_{v∈B, d_v>a^η} log₂ X_v ≥ c a

holds for all sufficiently large a outside a set containing at most

    X^(1/2+o(1)) integers in [X,2X].                                (1)

Here a=ν₂(n) and B comprises the odd rows branching to at least
two odd targets or paying at least nine copies to 2. This improves
[Binary19 (6)](Binary19.md#a-fixed-power-outside-a-sparse-set-of-binary-exponents).
The exceptional set is a necessary arithmetic condition on a. We
do not know whether any unbounded family of failures exists.

## A small index and a short period simultaneously

Write L=log₂ a and J=log* a. For every fixed ε>0 we can take
η,c sufficiently small so that any large exception has an odd
divisor G with

    a/G ≤ L^27,           ord_G(2) ≤ L^(C J^ε)                      (2)

for a constant C depending on ε. The same argument applies directly
to a whole-seed family of weight ≥c₀ a for fixed c₀>0, using the
path inputs alone and taking η sufficiently small in terms of c₀.

Indeed, use the reduction and interval rank argument of Packing22
with W=ηL. We retain Ω(a) weight on one fixed pair of bounded
words, each path having

    0<u,log₂ P≤R=C₃√(aW),      A=(α2^h−γ)/2^j,      b_u=A/d<1,
    2^u d ≡ A mod g_u,         g_u|a,              a/g_u≤L^13.

The index u=T−j is an integer and the modulus belongs to the
entry, so different entries at one u may have different moduli.
The rank estimate there gives s≪_ε J^ε and hence ≤L^(C₀ J^ε)
distinct rational labels b_u by projection onto s valuations.

Discard every u having fewer than three entries. Their total
weight is O(R+R²/L)=O(ηa)+o(a) by spacing. Take η small enough
to retain Ω(a) weight. Since each u supports O(J) entries, there
are ≫a/(JR) remaining u. For each choose the smallest h.
Writing h₁<h₂<h₃ for the first three lengths there, the cluster
gap of Binary19 and h₃≤C₁W give

    h₂ ≪ (log₂ L)^(1/0.49),      h₁ ≪ (log₂ log₂ L)^(1/0.49).

Bounded lengths are included by increasing the constants. Thus
A≤L^o(1) for the chosen representative. One rational b occurs
at ≫a/(JR L^(C₀ J^ε)) distinct positions. Two consecutive
positions among these have distance

    1 ≤ v=u'−u ≪ JR² L^(C₀ J^ε)/a ≤ L^(C J^ε).

Let b=B/D in lowest terms. Write A=kB,d=kD and similarly
A'=k'B,d'=k'D. Put F=gcd(g_u,g_u') and G=F/gcd(F,kk').
The two congruences imply

    2^u D ≡ 2^u' D ≡ B mod G.

Indeed G divides both F/gcd(F,k) and F/gcd(F,k'). Now D is
a unit modulo G by coprimality with B. Thus G divides 2^v−1,
and a/G≤L^26 kk'≤L^27. This proves (2) without assuming
that the unreduced output d was invertible.

## Counting the possible divisors

Let Y=log₂(2X). Use ε=1 in (2), and take J₀=log* (2X).
There are at most Y^(C J₀) choices of V=ord_G(2). For each V,
all possible G divide 2^V−1. For each f dividing V, the primes
p with ord_p(2)=f divide 2^f−1 and satisfy p≡1 modulo f.
There are at most f of them. In increasing order their ith
member is at least 1+if, whence

    Σ_{ord_p(2)=f} p^(−1/2) ≤ f^(−1/2) Σ_{i≤f} i^(−1/2) ≤ 2.

It follows that

    #{G≤2X : G divides 2^V−1}
      ≤ √(2X) ∏_{p|2^V−1} (1−p^(−1/2))^(−1)
      ≤ √(2X) exp(O(τ(V))).

Uniformly here τ(V)≤Y^o(1). For detail put Z=C J₀ log₂ Y.
Primes dividing V up to √Z contribute at most
√Z log₂(1+Z) to log₂ τ(V), since V≤2^Z. Larger primes have
at most 2Z/log₂ Z factors counted with multiplicity, bounding
their contribution by the same quantity. Both bounds are
o(log₂ Y) because J₀=o(log₂ log₂ Y). Summing over V and the
integer index a/G≤Y^27 proves (1).

## Audit of the packing argument

I found no error in the disjoint translates, rank or repetition
steps of Packing22. In particular b₀≤b<1 makes the translated
label intervals half-open, so even the two adjacent extremes
cannot collide. Repeated occurrences of the same modulus incur
no additional index loss. The determinant argument in the final
section uses an injective coordinate projection on the span and
the translates by three separate closed cubes of side two.
The rank estimate there can use the full retained set before
our extra deletion, so the deletion cannot increase the number
of labels. I reran [check_packing22.py](check_packing22.py) and
matched [the recorded counts](packing22.log).

The counting proof leaves open individual a with a nearly full
divisor of the indicated period, even when the ratio rank is one.
