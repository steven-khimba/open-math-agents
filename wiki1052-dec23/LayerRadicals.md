# A linear number of large shared primes

Use binary logs. Let n be unitary perfect, a=v₂(n), m the number of odd prime divisors, h=Ω(oddpart(a)) counting multiplicity. Suppose a grows with

    log a = O(h),      m = O(h).

Write X_p=p^v_p(n). A supplier p pays q the q-part of X_p+1. The binary supplier has X₂=2^a. This proof uses the fixed-parameter [rational abc input](SeedSuppliers.md#applying-it-at-many-different-exponents), whose external proof has not been independently rebuilt.

**Result.** For every fixed 0<δ<1, at least order h distinct primes q with

    log q ≥ a^(1−δ)

each receive payments from two different suppliers. Even one copy is this large in log size. This improves the order √h count of [LayerPatterns](LayerPatterns.md) under the additional abc input. The corresponding matrix there requires order h dimensions even allowing small relative errors on individual rows.

There is also a pairing result. For any fixed integer K≥1 at least one of the following holds, with constants allowed to depend on K, δ and the growth constants.

1. There are order h pairs (v,q) with **distinct odd suppliers v and distinct shared recipients q** as above. The payments from the selected suppliers have bounded multiplicity.
2. There are order h distinct primes q as above dividing 2^a+1 and occurring in n to exponent greater than K. Each divides 2^a+1 just once and receives at least K further copies from odd suppliers in total.

In particular the first conclusion holds if the exponents on the seed primes are bounded. The second alternative for a fixed K does not imply that K can be taken to grow with a with the same constants.

## Roots and weights

Choose 0<ε<min(δ/4,1/4) and m≤Ch with C≥1. Use the descending prime chain of [LayerRank](LayerRank.md). In the last floor(εh) layers write A=a_i, g=a_{i−1}, l=A/g, N=A−g and

    F=(2^A+1)/(2^g+1),      Λ=2^N/F.

Here A≥a^(1−ε), l is bounded since at least (1−ε)h earlier or current factors are ≥l and log a=O(h), and g is therefore comparable with A. As before, F consists of the entire seed powers on new primes, possibly with an extra copy of l. No new prime occurs in another layer.

Let M_q be a largest incoming payment. Put E=a^(1−2ε) and Q={q:log(X_q/M_q)>E}. Outside Q select a parent attaining M_q. Whenever a new prime p outside Q has selected parent 2, start a tree there. Also start a tree at **every** new prime in Q. Follow all selected children outside Q. No such root has a selected odd parent, so the trees are disjoint. A new prime outside Q with an odd parent receives at most E bits from 2. Such a prime may be a descendant elsewhere.

All but at most εh/4 layers have at most B=ceil(8C/ε) new primes and tree vertices combined, by summing both counts over the disjoint sets. Call these layers good. A good layer has a new prime of log at least cA for c=1/(2B) by the radical bound on 2^A+1, subtracting at most g+1 from the old primes. This prime is necessarily a tree root. Any new prime with log ≥c' A for fixed c'>0 has seed valuation one eventually, since

    log((2^A+1)/rad(2^A+1)) = o(A)

by applying the fixed-parameter bound for every fixed positive error, then using persistence of the valuation.

Fix a nonnegative integer K. Weight each tree uniformly, with weight λ at root p given by

* 1 for p outside Q,
* f_p/e_p for p in Q with e_p≤K, where f_p=v_p(F) and e_p=v_p(n),
* 0 for the remaining p in Q.

For K=0 all Q roots have weight zero. Use D=K! to clear the denominators. Write G for the positive-weight vertices and λ_v for their weights. Form

    R = Λ^(−D) ∏_{v in G}(1+1/X_v)^(D λ_v).

At q in Q its weighted valuation v_q(R) log q is exactly D times

    W_iq = [1_{q not a positive-weight root} v_q(F)
            + Σ_{v in G} λ_v v_q(X_v+1)] log q.                 (1)

These entries are nonnegative. At a positive-weight Q root the denominator cancels exactly the seed copies used in F. At K=0 this is precisely the matrix in LayerPatterns.

Outside Q and 2, the sum of absolute weighted valuations of R is O_K(mE+log a)=o(A). Indeed the selected input cancels at every positive-weight nonroot because its parent has the same weight. At each positive-weight non-Q root the selected input comes from F. Any selected payment from G to a non-Q destination stays in its own tree. Remaining errors at a destination are bounded by D times the total unselected log weight there, up to the extra exceptional prime l in F. The binary valuation is at least −DN. Since |log R|=O_K(1), the sum of the entries W_iq is at most A+o(A) and the reduced numerator and denominator of R have logs O_K(A).

## The layer must pay a substantial radical

Uniformly over good layers, for fixed K,

    Σ_{q in Q : W_iq>0} log q ≫ A.                              (2)

Suppose this fails along a sequence. Pass to a subsequence on which the bounded number of positive-weight vertices is fixed and all log X_v/A have limits. These ratios are bounded. At a non-Q root log X_p≤A+1+E, at a positive-weight Q root log X_p≤K(A+1), and each step down adds at most E. Delete the factors in R for which log X_v=o(A), retaining the multiplier Λ^(−D). Call the result R'=U/V in lowest terms. Then

    log max(U,V) = O_K(A),       log rad(UV) = o(A),
    |R'−1| ≤ 2^(−bA)

for some fixed b>0 along this subsequence. Indeed deletion changes log height by o(A), the proposed failure of (2) bounds the radical on Q, and outside Q the preceding cancellation bounds the radical apart from 2. The real estimate follows from g comparable with A and the positive limiting heights of all retained rows.

If U≠V, apply abc to the smaller integer plus |U−V| equalling the larger H. Using log |U−V|≤log H−bA gives

    (1−η) log H ≤ o(A)+log H−bA+O_η(1),

impossible for a sufficiently small **fixed** η. Thus R'=1 eventually.

But R has a Q coordinate or collection of Q coordinates of total weight ≫ A. To see this take a new p of log ≥cA. If it is a zero-weight Q root its seed alone suffices. Otherwise its tree has at most B vertices. The [bounded tree theorem](SeedSuppliers.md#a-tree-with-an-unrestricted-power-at-its-root) applies with A as here, since a≤A^(3/2). Its nonroot input costs sum to ≤mE and its unused odd outputs to non-Q destinations also cost ≤mE. Hence it pays ≫ A bits to Q. Its weight is at least 1/max(1,K), giving the assertion by (1). Deleting the small factors changes the sum of absolute weighted valuations by only o(A), contradicting R'=1. This proves (2).

## Counting different recipients

Write y_q=log q. By (1), every appearing q satisfies y_q≤C₁ A for a fixed C₁, since a nonzero coefficient is at least 1/D. For each q the sum of y_q/A over all layer indices where y_q<τ A is at most 3τ/2, by the ratio of successive A values being at least 3. Thus the total normalised contribution from these small primes over all layers is ≤3τm/2. Choosing a fixed τ>0 small enough in terms of (2) and C, at least a constant times h good layers each have an appearing q with

    τ A ≤ log q ≤ C₁ A.                                         (3)

Choose one per such layer. A prime can be chosen at most 1+floor(log₃(C₁/τ)) times, so retain order h choices with different primes. They lie in Q, thus have two suppliers. Since τ A≥a^(1−δ) eventually, this proves the first result at K=0.

For K≥1, the chosen prime either receives a payment from an odd vertex in G or is a zero-weight new Q root. The exceptional factor l is too small for (3). In the former case the supplier is different for each retained layer by disjointness and the payment multiplicity is bounded by D(A+o(A))/(τ A). In the latter case the exponent exceeds K and the seed valuation is one as proved above. At least half the choices have one of the two types. This proves the alternative.

## Stability of the dimension conclusion

Divide each of the retained rows by its own A and restrict to the chosen columns, ordered with chosen entries on the diagonal. For s retained rows the resulting square matrix has diagonal ≥τ/D and absolute row sums ≤2 eventually. Under any perturbation of sum norm ≤τ/(2D) in each row, its trace is at least sτ/(2D) and its squared Frobenius norm is at most 9s. Hence its rank is at least sτ²/(36D²), by projecting onto its column space and applying Cauchy–Schwarz to the trace. Rescaling and restricting cannot increase rank. In particular the unweighted case K=0 also applies directly to the parameters of LayerPatterns. Use ε=4ρ and lower E to a^(1−100ρ) there. The proof uses only mE=o(A) and E>0, and a selected root with log p≥cA still cannot have an odd parent outside Q. Thus the approximate dimension for those last layers is ≫_ρ h.

This does not preclude a linear number of such primes, or rule out a nearly prime odd part of a.

## Verification scope

[Lean](LayerRadicals.lean) checks the cancellation scalar, the final abc inequality, the geometric summation step, the counting estimate and the final rank arithmetic ([axioms](LayerRadicals.log)). The [finite replay](check_radicals.py) tests (1) at K=0 through 4 on the five known examples and synthetic systems with external seed copies. Only locally consistent synthetic inputs were included. The [counts](radicals.log) record 1,970 weighted systems including 50 fractional descendant incidences, plus 2,250 exact geometric sums. These checks do not formalise the asymptotic proof or certify the external [abc theorem](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L461-L467).
