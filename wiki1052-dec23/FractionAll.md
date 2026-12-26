# Fractional transfers at arbitrary binary exponents

**Research draft.** The three quadratic notes now supply the remaining
cases of the proposed fractional tree bound. The proof depends on the
earlier strip, contact and curve arguments. The numerical checks in
the component notes do not verify those arguments. Below is the
assembly and a simultaneous consequence for arbitrarily many seeds.

## One supplier

Use binary logs. Let a tend to infinity through arbitrary integers.
Suppose Z is an odd prime power dividing V(2^a+1), log V=o(a),
and log Z/a tends to z>0. Select at most k distinct odd primes q_i
and take

    Q_i=q_i^e_i,    q_i^f_i | Z+1,    1≤f_i≤e_i,    log Q_i=O(a).

Assume each Q_i is the root of a tree of bounded size with

    I_v Q_v + 1 = 2^t_v O_v ∏_{w child of v} Q_w,

where t_v≥1, Q_v,I_v,O_v are positive odd integers and
log(I_v O_v)=o(a). Only the roots have to be prime powers.
With no restriction on the other suppliers of the root powers,

    Σ f_i log q_i ≤ a z(1−z)+o(a) ≤ a/4+o(a).                    (1)

Here and below trees are numerical representations. They need not
be vertex-disjoint. The same outgoing payment cannot be counted
twice at a supplier.

### Assembly of the proof

Pass to limits τ_i=lim log Q_i/a and β_i=lim f_i/e_i. Delete
zero payments in the limit. The strict reverse inequality survives.
The recursion bounds all descendant rates by their root rate up to
o(1), so all rates can be fixed by extraction.

1. Use [weighted jets](Fraction3.md) with shares approximated from
   below as in [the all-share argument](AstraFractionNext.md).
   [Localisation](FractionBinomial.md) uses the single irreducible
   factor F of 1+2^s T^d carrying the seed, where T=2^floor(a/d)
   and s=a mod d is fixed on the subsequence. A bounded seed prime
   is impossible by lifting, and the factor is unique by resultants.
   The [tree comparison](TreeStrip.md) forces rational rates under
   strict failure. Here d is their common least denominator.
   FractionBinomial excludes binomial F.
2. With D=deg F and γ=D/d, the monic minimal relation P of degree m
   in Z has P(T,0)=c F(T)^j with j/m=z/γ. The endpoint z=γ
   is excluded by the small complementary quotient and positivity.
   The fixed case uses [the fixed-curve argument](AstraFraction.md).
   Indeed one fixed level of F fixes c, hence all the monic tree
   polynomials, whose roots lie in c F^j=1. The fixed argument uses
   positivity on the positive axis and contact at Z=−1.
3. In the moving case use [FractionGeneral2](FractionGeneral2.md).
   The single prime power at each root excludes coprime factors
   by the small resultant argument there. The simple largest
   positive root excludes repetitions. Distinct bases give coprime
   trees. At every selected root P₁=m and c F^j=1, with P₁ the
   coefficient of Z. Thus P₁/F^(j−1)−mcF, a polynomial of degree
   D, bounds the total selected degree by D.
4. In the [reduced factor description](CompositeStrip.md) write
   F proportional to G(c₀ T^l), with b=deg G even. FractionGeneral2
   deals with a complete fibre, a single binomial tree, and b≥4,
   including the special quartic calculation. This step uses the
   divisor covers, genus estimates and arithmetic inputs cited there.
5. For b=2 a level is a value of F and a group is a value of T^l.
   [QuadraticLevels](QuadraticLevels.md) excludes two or more
   occupied levels. On one level each tree has a positive root
   and these are distinct. There are at most two such roots since
   G is quadratic. [QuadraticOne](QuadraticOne.md) treats one tree,
   including one group. [QuadraticPair](QuadraticPair.md) treats
   two trees with possibly unequal shares and also gives a second
   argument for a single tree spanning both groups.

This exhausts the strict failure cases under the cited reductions.

## Simultaneous losses without a size cap on n

Let n be unitary perfect, a=ν₂(n)→∞, F₀=2^a+1. Choose any subset S
of the primes p dividing F₀. Write

    d_p=ord_p(2)/2,    L_p=ν_p(F₀) log p,
    Z_p=p^ν_p(n),      H_p=log Z_p,     V_p=Z_p/2^L_p.

At each p choose at most k distinct odd recipients q. Use the full
root Q_q=q^ν_q(n) and count A_p=Σ_q ν_q(Z_p+1) log q over chosen
recipients. The same q can occur at many p. Suppose the roots have
trees as above of size at most k, with log Q_q≤C L_p for each
chosen incidence. Let B_p sum log(I_v O_v) over these representations
at p. Assume only

    Σ_{p∈S} (log V_p+B_p)=o(a).

Then, writing [x]₊=max(x,0),

    Σ_{p∈S} [ A_p−L_p+L_p²/d_p ]₊ = o(a).                       (2)

In particular the total log of the unselected odd payments from S
is at least

    Σ_{p∈S} L_p²/d_p − o(a)
       ≥ Σ_{d:M_d>0} (Σ_{p∈S:d_p=d} L_p)²/(d M_d) − o(a),        (3)

where M_d counts the selected seeds at order 2d. The second bound
is Cauchy's inequality. If h fixed seeds carry a−o(a) bits then
at least a/h−o(a) bits escape their chosen lists.

### Proof

Lifting gives d_p|a with a/d_p odd and

    L_p = l_p + r_p,    l_p=ν_p(2^d_p+1) log p,
    r_p=ν_p(a/d_p) log p,    Σ r_p ≤ log a.

Here one must control the square in (2) even at small d_p.
Since l_p≤d_p+1 and Σ r_p²≤(log a)², the total difference between
L_p²/d_p and l_p²/d_p is O(log² a). Thus we may replace L_p
by l_p throughout the bracket. Also Σ l_p≤a+o(1).

Discard seeds where r_p+log V_p+B_p exceeds η l_p, choosing η→0
slowly enough that their total l_p is o(a). Their contribution
is o(a) since A_p≤H_p+1 and l_p≤2d_p. Seeds with d_p bounded
by a slowly growing cutoff also cost o(a), since the sum of l_p
for d_p≤D is at most Σ_{d≤D}(d+1). On the remaining seeds,
any fixed positive excess relative to l_p would yield a sequence
with d_p→∞ and l_p/d_p→z in [0,1]. For z=0 use A_p≤H_p+1
and l_p≥log(2d_p+1). For z>0 apply (1) at scale d_p with
multiplier V_p times 2^r_p. Both cases contradict that excess.
This proves uniform o(l_p) on the remainder and hence (2).

Finally ν₂(Z_p+1)≤2. For even exponent it is one, and for odd
exponent use ν₂(p+1) and the fact that p≡7 mod 8 would make 2
a square modulo p of odd order. The number of seeds is o(a)
by distinctness and the bound on Σ L_p. Subtracting these binary
payments proves (3).

### What this leaves

The conclusion counts actual valuations, even when many suppliers
share one root. It allows unrelated large portions of n outside
the chosen trees. It does not bound the number of roots needed,
the size of a root compared with a small incoming payment, or the
total cost of omitted factors. Even the square sum in (3) can be
sublinear when many primes share the same order. No contradiction
for general unitary perfect numbers follows yet.
