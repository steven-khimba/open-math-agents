# Many clusters paying the same groups of small primes

Use the hypotheses and notation of [Packing22](Packing22.md),
including the additional conditional inputs for the reduction
from a failure of its fixed-power alternative. Write L=log₂ a,
J=log* a, and L_m for the result of applying log₂ to a exactly
m times, with m fixed.

**Simultaneous suppliers.** Fix integers k,m≥1, a constant
B≥2 and 0<ε<1/2. There exist η,c>0 such that either

    Σ_{v∈B*, d_v>a^η} log₂ X_v ≥ ca,

where B* means the odd rows branching or paying at least nine
binary units, or the following holds for all sufficiently large a.
There are a prime p₀≤a^η and k pairwise coprime squarefree
integers F_i in (B,L_m], all coprime to p₀ with all their prime
factors greater than B. There are at least

    √(a/L) / L_m                                                    (1)

distinct clusters of paths. In **each** cluster there are k
distinct simple odd terminal rows v_i with

    p₀ F_i | d_{v_i},      d_{v_i} ≤ a^η,       t_{v_i} ≥ √a/L^6.

All these rows across the clusters are distinct. Thus each prime
in the fixed product of the F_i receives at least (1) different
suppliers, each also paying p₀. The common prime p₀ can be
chosen to receive ≫√(a/L)/J^ε suppliers overall.

There is further structure. Within any of these clusters the
k outputs have the form

    d_{v_i} = D_u r_i

for **fixed** odd integers r_i≤L_m and a common odd multiplier
D_u depending on the cluster. We have F_i | r_i, p₀ | D_u
and, for some absolute c₀>0,

    D_u ≥ a^(c₀/√J).

The assertion concerns many suppliers sharing fixed factors.
It does not claim that their entire odd outputs coincide.

## Retaining long clusters

In the second alternative of Packing22 put W=ηL. The proof
there gives a fixed pair of bounded words carrying ≫a bits
of seed log, with a lower constant uniform for small η,c.
Use its notation

    T=u+j,      A_h=(α2^h−γ)/2^j,      b_u=A_h/d < 1,
    j=ν₂(γ),    γ>0,     R=C₃√(aW),     T,log₂ P≤R.

We retain the cutoff T≥√a/L^5 there, so t≥√a/L^6. Distinct
integer u have separation ≫L. A cluster consists of the
entries with a common u. Its heights h are distinct, and for
every two sufficiently large such heights h<h' we have

    h'−h ≥ 2^(c₁ h^0.49)                                         (2)

by [Binary19](Binary19.md#shorter-runs-and-multiplicities-at-a-common-t).
In particular each cluster has O(J) entries.

First discard d≤a^(2c₀/√J) by Packing22 (1). For sufficiently
small absolute c₀ the loss is less than one quarter of the
retained lower bound. Now discard h<H₀ for a sufficiently
large fixed H₀ specified below. Each u loses at most H₀ such
entries. For an integer n fixed below, discard also all clusters
having fewer than n remaining entries. The combined loss is

    O((H₀+n) R (1+R/L)) = O((H₀+n) ηa)+o(a).

Choose η sufficiently small in terms of these fixed parameters.
We still have ≫a bits and hence ≫a/R entries. The order of
choices is legitimate because the lower bound before these
deletions is uniform and the cutoff 2c₀/√J is eventually below
any fixed η.

By the last section of Packing22 the valuation vectors of b_u
on this retained family have rank O_ε(J^ε), reducing η if needed.
That argument uses only the retained total, the O(J) cluster size,
and spacing for sums. The cone argument there supplies O_ε(J^ε)
primes such that each b_u has negative valuation at one of them.
Assign one to each cluster. A single prime p₀ is assigned to
clusters containing ≫a/(R J^ε) entries in all. Since the reduced
denominator of b_u divides every corresponding d, all those
entries pay p₀. They belong to at least

    ≫ √(a/L) / J^(1+ε)                                            (3)

different clusters.

## Freezing the first heights

Take n=k+2+2(m+2). Write h₀<⋯<h_{n−1} for the first n heights
of a cluster in (3). For H₀ large, two successive applications
of (2) give h_{i+2}≥2^h_i. Since h_{n−1}≤C₁ηL≤a, this gives

    h₀ < ⋯ < h_{k+1} ≤ L_{m+2}.

Pigeonhole this entire ordered tuple of k+2 heights in (3).
The number of possible tuples is at most (1+L_{m+2})^(k+2).
For fixed k,m,ε,

    J^(1+ε) (1+L_{m+2})^(k+2) = o(L_m),

since J=m+log* L_m eventually. Thus more than (1) clusters
have exactly this tuple. This use of extra entries at the
**end** of the cluster avoids counting all possible labels b_u.

Put G=gcd(A_{h₀},…,A_{h_{k+1}}), r_i=A_{h_i}/G. The reduced
numerator of b_u divides G for every selected cluster. Thus

    D_u=G/b_u

is an odd integer divisible by p₀ and gives all the claimed
factorisations. Also r_i≤2^(L_{m+2}+O(1))=O(L_{m+1})≤L_m
for sufficiently large a, proving the lower bound on D_u
from the earlier deletion of small d.

## Extracting different prime factors

For fixed α,γ,j the rational abc input already used for the
simple terminal rows gives

    log₂ rad(A_h) = (1+o(1))h.

Indeed divide α2^h=γ+2^j A_h by gcd(α2^h,γ), bounded by γ,
then the other factors in the radical besides rad(A_h) are
bounded in terms of the fixed coefficients. The abc exponent
can be taken arbitrarily close to one. The estimates are uniform
over the finitely many pairs of words.

For 1≤i≤k+1 form F_i from the distinct primes of A_{h_i},
removing primes ≤B and all primes in earlier A_{h_l}, l<i.
By (2) and the finiteness of k, their removed log is at most

    O_B(1)+Σ_{l<i} (h_l+O(1)) = o(h_i)

as H₀ grows. Hence H₀ can be chosen so that throughout

    log₂ F_i ≥ (1−ε) h_i,       F_i>B.

These groups are pairwise coprime and divide the corresponding
r_i because G divides the first coefficient A_{h₀}. Drop the
one group containing p₀ if present, or any one group otherwise,
and relabel the remaining k. This proves the assertion.

## A terminal restriction on every extracted prime

Write the prefix image of 2^t d−1 as 2^(t+f)d−C₂, as in
[Binary22](Binary22.md). A prime q in F_i satisfies

    q | α2^(h_i)−γ,      q | d_{v_i}.

If ord_q(2)≤h_i then C₂+1 is outside the powers of two modulo q,
since otherwise the run hits zero. With empty prefix this means
ord_q(2)>h_i. With arbitrary prefix one can in addition demand
ord_q(2)>√h_i/log₂ h_i for every prime in F_i. Indeed all primes
of order ≤x divide the product of 2^l−1 for 1≤l≤x, of log at
most x(x+1)/2. Removing those primes with x=√h_i/log₂ h_i
therefore loses o(h_i) more bits, absorbed by increasing H₀.
No restriction here prevents a large multiplier D_u from
remaining common to all these terminal outputs.

## Finite arithmetic check

For the seven suffixes in Binary21, empty prefix, all triples
of distinct heights from 6 through 18 in increasing order and
D in {3,15,101,105}, an integer replay checked all 8,008
factorisations d_i=D A_{h_i}/G including gcd(d₀,d₁,d₂)=D.
In 8,851 occurrences before varying D, a prime factor absent
from earlier coefficients was checked to divide A_{h_i}/G.
These synthetic triples test the shared-factor algebra alone.
