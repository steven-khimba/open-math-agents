# A growth bound for several changing recipients

This is elementary. It uses no restriction on the size of the primes, their exponents, the cycles or the proportion sent by one supplier. The recipients may change at every cut.

Order any m odd rows by increasing full powers X_i. All unlisted rows are external. In the suffix beginning at i let I_i be the integer product entering from outside, L_i the product leaving, including the dyadic payments, and D_i=L_i−I_i. Put

    c=log₂(4m),   C=2c+1,   b_i=log₂ I_i+C,   f_i=2b_i−b_{i+1}.

For each prime q count ALL its copies in I_l together, with weight v_q(I_l) log₂ q. Let T_l(r) be the total weight outside the r heaviest primes. All logs below are binary.

**Local bound.** For any r≥1, i≥1, l=i+r<m,

    b_i ≤ T_l(r) + 2f_i + 3 Σ_{i<s<l} f_s + f_l.                 (1)

In particular suppose all T_l(r)≤T. For r=1 put λ=√3. For r≥2 take the unique positive root

    λ^(r+1) + λ^r = 3 + 4λ + 3 Σ_{2≤j<r} λ^j.                   (2)

Then λ<2 and

    log₂ X_m ≤ (2r+3) 2^r λ^(m−1) (b_1+T).                      (3)

For r=1,2,3,4 the bases are approximately 1.7321, 1.9122, 1.9630, 1.9829. For a single fixed prime the [residue estimate](ResidueGrowth.md) is stronger. For the full odd list, I₁=2^a+1 and all simple primes in I_l must be supplied by 2, because a simple prime's odd supplier has greater full power. Hence T=a+1 suffices whenever at most r repeated primes are receiving from earlier odd rows at each cut. More generally one may ignore any collection of payments of bounded aggregate log weight at each cut by adding that weight to T.

## Payment overlap

Write X_s+1=A_s U_s where U_s goes to later rows in the list. Write J_s for the part of X_s supplied from outside its suffix. Use lower-case u_s,j_s,d_s,α_s for the logs of U_s,J_s,D_s,A_s respectively. The [adjacent-cut identities](Upward.md) give

    I_{s+1}=I_s U_s/J_s,       D_s A_s U_s=I_s+D_s+J_s A_s D_{s+1}.

Since 1≤D_s≤2^c I_s/(X_s+1), we have

    f_s = b_s−u_s+j_s ≥ d_s+j_s+α_s+C−c.

In particular f_s≥0 and j_s≤f_s. Let g_s=log gcd(I_s,U_s). The gcd divides the positive integer D_s+J_s A_s D_{s+1}. Thus for s≤m−2,

    g_s ≤ 1+max(d_s,j_s+α_s+d_{s+1}) ≤ f_s+f_{s+1}−C.            (4)

Here 2(C−c)−1=C. This step uses the full multiplicity of the shared factors, regardless of how they are split across primes.

## A block of r+1 supplies

Consider the r+1 integers I_i,U_i,…,U_{l−1}. In forming I_l, prime columns removed with J_s disappear entirely. A target q occurs at only one row, and cannot be supplied by a later U once that row is gone. Thus all removed weight in any one of these integers is bounded by the sum of j_s at its subsequent removals. For I_i these are i≤s<l, for U_t these are t<s<l.

For each of the at most r heaviest surviving primes nominate one of the r+1 integers giving its largest contribution, breaking ties arbitrarily. Some integer remains unnominated. For any surviving q, with contributions x₀,…,x_r in log units, the total outside a largest contribution is at most

    Σ_{k=1}^r min(x₀+…+x_{k−1}, x_k).

Indeed the increment in the sum minus the running maximum is the minimum of the old maximum and the new term. The displayed sum counts exactly this prime's contribution to Σ g_s since q survives. Thus the unnominated integer contributes at most T_l(r)+Σ g_s in surviving weight. This is a cumulative form of the [product over lcm count](../erdos1052-research/research/erdos1052/erdos1052-supplier-overlap-displacement.md).

If I_i was unnominated then

    b_i ≤ C + T_l(r) + Σ_{i≤s<l} (g_s+f_s).

If U_t was unnominated, use b_i≤b_t+Σ_{i≤s<t} f_s, b_t≤u_t+f_t, and the bound on later removals. This gives the same inequality without C. Substitution of (4) proves (1).

## Iteration

For r=1, (1) gives b_{i+2}≤3 b_i+T_{i+1}(1). For r≥2, expanding f in (1) gives

    b_{i+r+1}+b_{i+r} ≤ Σ_{j=0}^{r−1} a_j b_{i+j}+T_{i+r}(r),

where a₀=3, a₁=4 and the remaining coefficients are 3. Dividing (2) by λ^r compares an increasing function with a strictly decreasing one, with the crossing between 1 and 2. Equivalently

    (2−λ) (2+3 Σ_{1≤j<r} λ^j + λ^r) = 1.

Use w_r=1 and w_j=(Σ_{k=0}^j a_k λ^k)/λ^(j+1) for 0≤j<r. Then w_{r−1}=1+λ and all weights are positive. With V_i=Σ_{j=0}^r w_j b_{i+j} we obtain

    V_{i+1} ≤ λ V_i + T_{i+r}(r).                             (5)

This also works for r=1 with weights λ,1 using its separate recurrence. For r≥2, λ>3/2 by the crossing test. The recursion w_{j−1}=λw_j−a_j and w_{r−1}=1+λ<3 show w_j≤3 by backward induction. Since b_{i+1}≤2b_i, V₁≤(1+3Σ_{j=0}^{r−1}2^{j−r})2^r b₁≤4·2^r b₁. The geometric sum of the errors after normalising by λ is ≤2T. This proves (3) since I_m=X_m. If m≤r+1 just use b_{i+1}≤2b_i.

## Implication without a bound on the number of recipients

Equation (5) gives an explicit distribution test even with arbitrarily many recipients. For m≥r+1,

    b_m ≤ λ^(m−r−1) [4·2^r b₁ + Σ_{l=r+1}^{m−1} λ^(r−l) T_l(r)].

Thus an unusually high peak needs appreciable weight outside the largest r receivers early enough to matter, or a large initial input. For the full list and fixed r, if log₂ X_m≥2^(θa) for θ>log₂ λ, some T_l(r) is at least 2^((θ−log₂ λ−o(1))a). This is a lower bound on log weight. There is no resulting uniform bound on a. Diffuse input across many repeated targets and slower growth remain possible.

## Refining the exponent-product estimate

Take the full odd list, fix r and put ρ=log₂ λ. In this paragraph use the same fixed-parameter abc input and scale counts as in [Height](Height.md), now with binary heights. Let

    H_i=log₂ X_i,    L=log₂ H_m,    Q=Σ log₂ v_q(n) over odd q,
    F=log₂ (b₁ + max_l T_l(r)),

with the maximum over r<l<m and empty maximum zero. By (5) applied through index j and H_j≤b_j,

    log₂ H_j ≤ ρ j + F + O_r(1).

At a scale 2^x, the count of rows with H_j≤2^x is therefore at least (x−F)/ρ−O_r(1). The elementary doubling estimate also gives at least x−O(log a) for x<L. The improvement is at least

    (1/ρ−1) max(0,x−F/(1−ρ)) − O_r(log a).

For completeness the count of bases q with log₂ q>2^x is at least L−x−o(a) uniformly at scales above the starting allowance in Height. For a fixed abc parameter η the error is O_η(log a)+m log₂(1+η), and the starting log scale is O_η(log a). These conventions absorb the constant change of log base. Subtract the two disjoint counts from m, integrate up to L, and let η decrease after taking limits. The omitted bottom interval contributes O_η(a log a). This gives the bound

    Q ≤ L(m−L) − (1/ρ−1) max(0,L−F/(1−ρ))² / 2 + o(a²).        (6)

In particular if F=o(a), completing the square gives

    Q ≤ ρ m² / (2(1+ρ)) + o(a²).

For r=1,2,3 the respective coefficients rounded up are 0.22106, 0.24164 and 0.24659. This includes any fixed bound r on the number of repeated targets simultaneously receiving from below. It allows arbitrary additional prime columns of total logarithmic weight 2^o(a) per cut.

## What near equality would require

Suppose Q/a²→1/4. The estimates in Height force m/a→1 and L/a→1/2. For every fixed 0<δ<1/2 and k=floor(δa),

    log₂ b_k = k+o(a).                                        (7)

Indeed if log₂ b_k≤k−εa along a subsequence, reduce ε so ε<δ. At scales x in [k−εa/2,k−εa/4] all earlier heights H_j are ≤H_k≤b_k. The count of low rows exceeds the elementary lower bound x−O(log a) by at least εa/4 throughout that interval. This would save a positive multiple of a² in the integral, impossible. The other direction follows from doubling and b₁=O(a).

Since b_{s+1}/(2b_s)=1−f_s/(2b_s), (7) gives Σ_{s<k} f_s/b_s=o(a) by taking logs. For every fixed r and ε>0, all but o(a) indices r<l<k must satisfy

    T_l(r) ≥ (2^(−r)−ε) b_l.                                  (8)

To see this, exclude windows containing any f_s/b_s above a small fixed threshold. Only o(a) windows are excluded. In every remaining window b_s≤2^(s−i)b_i for i=l−r≤s≤l, so the error terms in (1) sum to at most ε b_i for a sufficiently small threshold. Then b_l≤2^r b_i proves (8). This demands simultaneous spread at almost every early cut. It does not exclude such spread.
