# A simultaneous lower bound from every odd supplier

Let n be unitary perfect, a=v₂(n), Y=2^a+1, e_p=v_p(n), X_p=p^e_p. Remove the binary power, its entire output, and one copy of each other prime above 3. Write

    W = n / (2^a Y ∏_{q|n, q>3, q∤Y} q),       G = ∑_{q≡1 mod 3} v_q(W).

This agrees with [CrossWiki](CrossWiki.md) for odd a. For even a the first copy of 3, if present, is retained. Let M(z) count odd prime factors congruent to 2 modulo 3 with multiplicity. Define

    F = #{odd r≡2 mod 3 with v_r(Y) odd},
    B = ∑_{p|n odd prime} M(X_p+1),
    E = ∑_{p|n odd prime, 3|X_p+1} (v₃(X_p+1)−1).

Then for arbitrary splitting and either parity of a,

    W ≥ (5/9) 7^G 3^(F+B+E).                                      (1)

Here B includes all copies, even those from the same supplier. The factor 5/9 can be omitted if 5 does not divide W. The useful direction is to replace B by the independent exponent and residue tests below. An upper bound for W in terms of these tests is missing.

## Counting without double use

Fix an odd prime r≡2 modulo 3 dividing n. Put y=v_r(Y), k=e_r−y and w=v_r(W). The contribution to F+B is (y mod 2)+k. If y=0 then w=k−1, otherwise w=k. In both cases

    (y mod 2)+k ≤ (e_r mod 2) + w + min(w,1).

The first term on the right is exactly the indicator that r supplies 3. Summed over r these indicators give v₃(W)−E by the product identity ∏(X_p+1)=2n. For r≥11 we have r^w≥3^(w+min(w,1)). For 5 the same bound holds with factor 5/9, used at most once. Every prime counted by G is at least 7. Multiplication proves (1).

## A lower bound using exponents

For each odd p write e_p=K u with K the exact power of 2 and u odd. Set x=p^K. Define

    L_p = ∑ v_r(u)

over odd primes r≡2 modulo 3 dividing both u and X_p+1, **excluding** r|x+1 when x≡2 modulo 3. Then

    M(X_p+1) ≥ M(x+1) + [x≡2 mod 3] M(u) + 2 L_p.                  (2)

The difference is even. In particular every odd supplier of 3 costs at least M(e_p) in B and v₃(p+1)−1+v₃(e_p) in E. For x≡1 modulo 3 the term 2 L_p counts twice the entire lift multiplicity from [LiftAscent](LiftAscent.md). That note uses a different budget restricted to distinct recipients.

To prove (2), factor x^u+1 into x+1 and C_d=Φ_d(−x) for d|u, d>1. Each C_d is odd. Its M is odd precisely when x≡2 modulo 3 and d is a power of an odd prime 2 modulo 3. Indeed at x≡0,1 use Φ_d(0)=Φ_d(−1)=1. At x≡2 use Φ_d(1) as in [LayerParity](LayerParity.md), including removal of one factor 3 for d a power of 3.

Each r counted by L_p occurs once more at each index d=h r^i for 1≤i≤v_r(u), where h=ord_r(x)/2 divides u and r−1. This follows by lifting. The indices are distinct since r is their largest prime factor. Each of these layers has even M by the exclusion in the definition of L_p, hence at least two. The layers of odd M contribute at least one apiece, giving the other term.

## Combining the binary and odd rows

For odd a, (1) includes the old count R of seeds q≠3 congruent to 3 modulo 8 with odd v_q(Y), as well as new contributions. Those q≡2 modulo 3 already count in F. For q≡1 modulo 3, if e_q is even then q contributes to G. Otherwise X_q≡3 modulo 8 and (X_q+1)/4≡2 modulo 3, so that row contributes to B. In particular **all** the M(e_p) charges from suppliers of 3 and all E charges can be added to R, since those suppliers are 2 modulo 3 and their B contributions were unused. Alternatively use the full binary lower bound (2) of LayerParity in place of F, keeping the contributions from seeds 1 modulo 3.

[Local Lean checks](AllRows.lean) cover the allocation and power inequalities ([axioms](AllRows.log)). [Integer tests](check_all_rows.py) check (2) on 611 rows and the estimates on five known examples ([results](all_rows.log)). The general derivation is a written proof.
