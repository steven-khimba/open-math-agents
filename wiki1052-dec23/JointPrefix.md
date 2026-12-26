# A simultaneous real and binary bound for several seed primes

Use the [cofactor notation](SparseComplement.md), with all logs binary. Put v=v₂(a), b=|S|. For v≥2, every prime r dividing Y=2^a+1 is 1 modulo 2^(v+1), since the order of 2 modulo r divides 2a but not a. Thus each X_r is 1 modulo 2^(v+1) and t_r=1.

## Finite inequality

For any 2≤k≤v select any set of children assigned to seed rows with t_q≥k. Denote the selected set by F. Put

    U_r = (X_r+1)/(2 ∏_{q in F assigned to r} q),
    U = ∏ U_r,     H = ∏_{q in F} B_q,     V = ∏ X_r/Y,
    L = a−b−Σ_{q in F} t_q,     j = #{r : U_r>1}.

Here V is an integer dividing W. L may be −1. The following two inequalities apply together.

    U ≥ (2^k−1)^j,
    0 < UH − V 2^L ≤ UH (b+3+N) 2^(−k).                        (1)

If V=1 and U has a Mersenne prime divisor greater than 3, then

    UH ≥ 2^(2k−2)/(b+3+N).                                     (2)

The second conclusion also holds for arbitrary V if L≥k, H does not divide V and U>1.

Indeed U_r ≡ ±1 modulo 2^k since each selected prime is −1 modulo 2^k. This proves the first assertion. Also

    V 2^L/(UH) = ∏_{q in F}(1−1/(B_q 2^t_q))
                    · ∏_{r in S} X_r/(X_r+1) · 2^a/Y.

For the Mersenne terms use distinct indices and Σ_{i≥k} 2^(−i)=2^(1−k). The other terms lose at most N 2^(−k), b 2^(−k) and 2^(−k) respectively. The product loses at most the sum, proving (1).

If L<k and V=1, use UH≥2^k−1 and 2^L≤2^(k−1). The relative loss is at least 1/3, hence b+3+N ≥ 2^k/3. Now UH≥(3/4)2^k gives (2).

For general V, one may instead use reduction modulo 2^k when L≥k. Write d=UH−V2^L. Then d≡±H modulo 2^k. If H≥2^(k−1), U≥2^k−1 already suffices. Otherwise d≥2^(k−1) unless d=H. That equality forces H|V, since H is odd. When V=1 it gives U=2^L+1, impossible because 2 has odd order modulo every Mersenne prime greater than 3. Thus (1) gives (2) when L≥k.

## Application to unbounded a with few seed primes

Suppose n/8^a and b stay bounded while v tends to infinity. Then N and log W stay bounded. In fact C=b in the [nonseed estimate](SparseComplement.md), so (9/2)^N W^(1/20) ≤ 162 · 2^(E+b−1). Also Σ_T log B_q is bounded by the same accounting. Since even the smallest seed prime tends to infinity, V=1 eventually.

Pass to a subsequence fixing b and the bounded number of non-Mersenne children, with their B values fixed and each index either fixed or tending to infinity. Here only the number and coefficients are fixed for children whose indices grow. Children of nonseed rows have bounded product by ∏_T h_q ≤ W ∏_T B_q. The unassigned seed remainders u_r have bounded product. Pass diagonally to stabilise membership of each fixed Mersenne index among children of seed rows. Write I for the limiting set of these indices.

For any sufficiently large fixed k, take F to be all seed children of index ≥k. Then for all sufficiently late members

    U = c ∏_{i in I, i<k} (2^i−1),    H = h,

with c,h fixed positive odd integers independent of k after subsequence selection. The set I is infinite. Otherwise U and H would be bounded independently of k. Taking k arbitrarily large forces U=1 by (1), then h is a power of two by the vanishing relative loss and discreteness of powers of two. This gives h=1, but 2^L<1 cannot approach 1 from below.

Writing S(k)=Σ_{i in I, i<k} i, (2) now gives

    S(k) ≥ 2k − O(1).

In particular successive indices satisfy i_(m+1) ≤ (i_1+...+i_m)/2 + O(1). The [real product estimate](Depth.md) alone gives coefficient one. Moreover, after stabilising the labels of seed rows and the assignment of each fixed index, if j₀ rows receive at least one limiting index each, (1) gives S(k) ≥ j₀ k − O(1). Apply the same observation within each such row to obtain a separate prefix sum ≥ k − O(1) there.

The restriction v→∞ matters. The congruence used in this proof only reaches k≤v. Dense index sets can still satisfy all these inequalities.

## A finite bound on the contribution outside Mersenne primes

For k≤v take F to be all children assigned to seeds with index at least k. Write U=cQ where Q is the product of the assigned Mersenne children with index below k (only B_q=1 counts here). No limiting family is needed. Put

    Z(k) = log W + Σ_T log B_q + Σ_{q in T, B_q>1, t_q<k} t_q.

Then cH ≤ 2^Z(k) by disjoint assignment. The low Mersenne indices form a subset of the prime exponents t<k with 2^t−1 prime. The congruence U≡±1 forces

    c ≡ ± Q^(−1) mod 2^k.

For k=4096 the minimum positive residue over both signs and all nonempty subsets is (2^2203+1)/3. In particular if v≥4096 then

    Z(4096) + log(b+3+N) ≥ 2201.                                 (3)

For Q>1 this follows directly from c. If Q=1 and U>1, use U≥2^k−1. If U=1 and V>1, W contains a seed prime larger than 2^k. Finally for U=V=1, H−2^L is a positive half-integer or integer since L≥−1. Hence H(b+3+N)≥2^(k−1) by (1).

The [residue enumeration](check_binary_residue.py) tests prime indices by trial division and the Lucas–Lehmer test. Only necessity of the latter is needed. For an odd prime exponent p with M=2^p−1 prime, 3 is a nonsquare modulo M since M≡7 modulo 12, and 2 is a square. In the quadratic extension take x=2+√3=(1+√3)^2/2. Frobenius negates √3, so x^((M+1)/2)=−2/2^((M+1)/2)=−1. Thus x^(2^(p−2)) has square −1 and its sum with its reciprocal is zero. Starting at x+1/x=4, repeated squaring of x corresponds to s↦s²−2 on this sum. The index 2 is included separately.

The code enumerates each subset once by adjoining each new inverse to every previous product and retaining the originals. The lower bound is over this entire list. It does not assert that the minimising residue can occur in an actual solution.

The same [run](binary_residue.log) reduces the inverses of subsets of indices below each smaller k modulo 2^k. For k=16,32,64,128,256,512,1024,2048,4096 with k≤v it gives

    Z(k) + log(b+3+N) ≥ k/2−2.

For example, set D=log W + Σ_T log B_q + log(b+3+N). For every tested scale k≥4(D+2), the non-Mersenne indices below k must sum to at least k/4. Dividing by k and summing over these scales, each index t contributes less than 2 by a geometric series. Thus if there are m>0 such scales then N>m/8. This finite consequence has no extrapolation beyond the tested range.
