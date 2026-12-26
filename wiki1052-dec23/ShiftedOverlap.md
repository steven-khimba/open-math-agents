# Reuse beyond the first successor

This continues the possible small-matching case of [VirtualPairs](VirtualPairs.md). The overlap estimate itself is elementary. Its application inherits the growth assumptions and the external rational abc input there. Logs are binary.

Take distinct odd primes p_i, powers of two d_i and scales A_i increasing by factors of at least three, with

    c A_i ≤ log p_i ≤ 2A_i,    P_i=p_i^d_i,    H_i=log P_i,    d₀=min_i d_i.

Here c>0 is fixed and d₀ tends to infinity. The first-step estimate in VirtualPairs concerns q dividing P_i+1. At a later step the residue need no longer be −1. For example, if r=(P_i+1)/2 is a simple prime, every q dividing r+1 sees P_i≡−3 mod q. We show that even a list of products of a bounded number of generators cannot account for most of the outgoing prime weight in the exceptional case.

## Uniform overlap estimate

Fix nonnegative integers D and b. For an odd prime q let U be a multiplicative subgroup modulo q of size ≤d₀^D, and let g₁,…,g_b be nonzero residues. Consider the set

    C = {u ∏ g_j^e_j : u in U, |e_j|≤d₀^D}.

The generators, subgroup and even the entire set may be chosen separately for every q and every member of the sequence. With y=log q, among indices with y≤2H_i and P_i mod q in C,

    Σ y/H_i ≪_{c,D,b} 1,
    Σ_{y<τH_i} y/H_i ≪_{c,D,b} τ log(2/τ)         (0<τ≤1/2).      (1)

A single arbitrary nonzero residue is covered by b=1,D=0. Only nonzero residues are counted.

**Proof.** Bin the indices by 2^j y≤H_i<2^(j+1)y, j≥−1. Set t=2(D+1)(b+1)+2. Suppose t indices in a bin have d_i≥d, where d is their minimum. Put L=floor(√d) and x_i=p_i^(d_i/d), an integer because the d_i are powers of two. Consider all products of these t numbers with exponents from 0 to L. The products are distinct as integers. Their d-th powers modulo q take at most

    d^D (2tL d^D+1)^b

values by multiplying the descriptions in C. Each value has at most d possible d-th roots modulo q. The total number of residues is thus ≤(2t+1)^b d^((D+1)(b+1)), less than (L+1)^t once d>(2t+1)^b. Two products must coincide modulo q. Their nonzero integer difference then gives

    y ≤ (L/d) Σ H_i < t 2^(j+1)y / √d.

Hence in a bin at most t−1 indices have d_i>max((2t+1)^b,4t² 4^j). For the others the possible A_i lie between 2^j y divided by twice this maximum and 2^(j+1)y/c. There are O_{c,D,b}(j+2) of them by geometric separation. Sum (j+2)2^(−j) to get both bounds. This proof works also if the set is translated multiplicatively by including one extra generator.

## A second-step consequence and the first necessary split

Use the selected indices and disjoint trimmed trees from VirtualPairs. Recall that there are order h of them, each with at most B vertices for fixed B. The odd supplier endpoints S of a maximum matching and its target endpoints T have size o(h), and the selected trees avoid S. Thus any shared prime of log ≥a^(1−δ) paid from these trees is in T. Also H_i≥c a^(1−ε) with ε<δ/4 and the number of odd bases is O(h).

For any fixed j≥1 set

    Z_ij = (P_i+2^j−1)/2^j.

For large d₀ this is an odd integer since P_i≡1 mod 4d_i, by repeated squaring. Say the index reaches j if all earlier Z_ik for 1≤k<j are simple primes of n. Then Z_ij divides the actual successor at the last step. Indeed Z_i1 divides p_i^e_i+1 for the actual exponent e_i, and Z_i(k+1)=(Z_ik+1)/2. The earlier simple primes are selected children in the trimmed tree.

For every fixed j, among indices reaching j, all but o(h) have simple primes dividing Z_ij of total log ≥(1−η)H_i, for each fixed η>0. To prove this, use abc on

    P_i+(2^j−1) = 2^j Z_ij.

The terms on the left are coprime eventually since p_i grows. The extra radical on the left costs only H_i/d_i+O_j(1), so log rad(Z_ij)≥(1−o(1))H_i uniformly. Shared prime divisors above the threshold lie in T and have aggregate normalised log sum O_j(|T|)=o(h) by (1) with residue −(2^j−1). Smaller primes cost at most m a^(1−δ)=o(H_i) per index. A repeated prime supplied by just this row costs at most the radical defect if it occurs at least twice in Z_ij. For j=1 any excess coming only from the actual exponent costs ≤log(e_i/d_i)=O(log a) by lifting, as in VirtualPairs. This proves the assertion. The tail in (1) also shows that if order h indices reach j then order h have a simple factor of log comparable with H_i, all distinct.

Consequently, for all but o(h) indices the initial run of simple primes ends at a **composite** Z_ij for some j≤B. It cannot run through B simple primes since the tree includes the root too. The displayed simple-factor estimate for j=1,…,B rules out a single nonsimple prime at the stopping step. In fact the composite has at least two distinct prime factors there, since it has a simple prime factor. This is the first point at which the chain must branch or send an extra payment outside the tree. The result does not assert that both factors are large.

## All depths and arbitrary short lists of residues

At each selected tree use the terminal payments to the set Q of [VirtualPairs](VirtualPairs.md), counting each prime once per tree. In that proof the distinct Q primes paid by a tree have total log ≫H_i. Those below the graph threshold have log sum o(H_i). The rest are in T and have log at most 2H_i. For each q in T choose a list of L_q sets C of the form in (1), with fixed b,D. Then

    Σ_i Σ_{q paid by tree i, q in T, P_i mod q covered} (log q)/H_i
       ≪_{c,D,b} Σ_{q in T} L_q.                                   (2)

This is immediate from (1). In particular even the best such lists with total length o(h) miss order h normalised weight. One can choose a list of length tending to infinity at **every** q in T while retaining this conclusion, since |T|=o(h).

Here is the concrete interpretation in terms of actual branches. Along a path from the virtual root value X₀=P_i to the row X_k paying q, put b_j=(X_{j−1}+1)/X_j for 1≤j≤k. These positive rationals allow partial inputs. Set B₀=1 and B_j=b₁⋯b_j. Back substitution gives

    P_i = B_k (X_k+1) − (1+B₁+⋯+B_k).

No denominator involves q. Every X_j for j≥1 belongs to a vertex outside Q. Thus the residue tested in (2) is the negative of that sum. When the paying row is the virtual root use k=0. A zero residue can occur only for q=p_i, in which case q is a member of T and the normalised weight is 1/d_i. The total of these exceptions is o(h).

For example let each target q be assigned its own palette of at most J positive rational ratios b_j. All paths of length <B using only that palette give at most 1+J+⋯+J^(B−1) possible residues at q. If |T|(1+J+⋯+J^(B−1))=o(h), then all but o(h) trees must have at least one payment to T for which **no** path using the target's palette works. Indeed a tree with all its T payments covered would contribute at least a fixed positive weight to (2), up to the negligible zero residues. This includes any fixed palette, even one chosen after seeing all the paths. The offset-sum restriction also applies when the individual ratios are unrestricted.

These exclusions leave possible trees with genuinely different side factors. In particular (1) cannot be applied with a new unrestricted residue for every supplier at zero cost. The small-matching case and finiteness remain unresolved.

## The variation must involve odd factors

Write each b_j in lowest terms as 2^t_j a_j/c_j with a_j and c_j positive odd integers. For an integer M≥1 assume

    2^(B+1) M^(B(B+1)/2) < 4d₀,      |T| M^(2B) = o(h).           (3)

One can take M tending to infinity since d₀ tends to infinity and |T|=o(h). Then in all but o(h) selected trees **some path to a shared target has an earlier edge with max(a_j,c_j)>M**. Thus a large power of two in a ratio by itself does not give the needed variation. The numerator a_j is the other odd output of the parent after paying the selected child, and c_j is the part of the child power still needed. This uses the trimmed payment at the virtual root and ordinary full payments thereafter.

Indeed let D_j=∏_{l≤j} c_l, C_j=Σ_{l=0}^j B_l and N_j=(1+C_j)D_j, with N₀=2. The odd denominator D_j clears every term. On a path continuing beyond j,

    B_{j+1} X_{j+1} = P_i + C_j.

If N_j<4d₀, the relation P_i≡1 modulo 4d_i fixes v₂(B_{j+1})=v₂(N_j), since X_{j+1} is odd. Thus

    N_{j+1} = c_{j+1}N_j + 2^v₂(N_j) ∏_{l≤j+1} a_l
            ≤ 2 M^(j+1) N_j

whenever all the odd parts encountered are ≤M. By (3) the induction continues throughout. Hence the odd pairs alone determine each offset C_j, regardless of the initial prime. There are at most Σ_{j=0}^{B−1} M^(2j) possible offsets, so (2) proves the assertion. This argument bounds the number of possibilities without assuming a bound on the binary valuations in advance.

## Verification scope

[Lean](ShiftedOverlap.lean) checks the real separation inequality, rational path step, cleared residue and tail identity ([axioms](ShiftedOverlap.log)). The [finite replay](check_shifted_overlap.py) tests actual paths in the five examples, affine steps and explicit integer-product collisions ([counts](shifted_overlap.log)). The applicability of the external abc input and the asymptotic arguments are not formalised.
