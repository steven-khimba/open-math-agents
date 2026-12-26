# Disjoint recipients for exponents with a large common divisor

Let n be unitary perfect, with m distinct odd prime factors. Write e_p=v_p(n), including p=2, and use binary logs. Let D divide the exponents e_p for any chosen set of prime bases p. Write

    e_p = D b_p u_p,     b_p a power of two,    u_p odd,
    F(u) = Σ_{t|u} φ(t)/t = ∏_{l^k ∥ u} (1+k(1−1/l)).

For any fixed ε>0, as m grows, if D≥m^(2+ε), there are **pairwise disjoint sets** of odd primes R_p such that

    r | p^e_p+1 and log r ≥ D log p/(m log(2m))   for every r in R_p,
    |R_p| ≥ (1−o(1)) F(u_p)                for every chosen p.      (1)

The error is uniform across the entire family, including for large u_p. Thus

    Σ_p F(u_p) ≤ (1+o(1)) m.

In particular each chosen row needs at least one recipient, and at least two if u_p>1. Each assigned prime exceeds its supplier eventually. No sparsity, height or seed count condition on n is used. D need not be a power of two. This deduction uses the [external rational abc bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L461-L467), checked at statement level only. The multiplicative-order argument and the divisor accounting are elementary. In fact only closure of all the odd successor primes in a set of size m is needed.

## Why an odd prime has only one unit of weight

Fix a row p and put b=b_p, u=u_p. For every odd prime r dividing p^e_p+1 let s=ord_r(p)/2. Then e_p/s is an odd integer. Set t₀=s/gcd(s,Db), an odd divisor of u. Thus

    r | p^(Dbt)+1    iff    t₀ | t                  (t|u).

Give the row at t weight w(t)=φ(u/t)/(u/t). If y=log r, its total contribution across all those rows is

    Σ_{t₀|t|u} w(t) y/(Dbt log p) = y/(Dbt₀ log p) ≤ 1+O(2^(−D)).    (2)

Indeed Σ_{j|u/t₀} φ(j)=u/t₀, and r≤p^(Dbt₀) since it divides the odd part of the successor for odd p. For p=2 the bound can instead be 1+O(2^(−D)) since r may equal the entire successor. This negligible factor is understood in (2) and (1).

## Filtering losses of order at composite D

For a fixed virtual exponent E=Dbt write H=E log p. By abc applied to p^E+1, the sum of the logs of its distinct odd prime factors is at least (1−o(1))H uniformly. The cost of the base prime is only H/E. For each fixed abc parameter the additive constant is uniform, and one lets that parameter tend to zero only after taking a limit.

For each such factor r put w_r=D/gcd(D,s). Since w_r divides E/s, the aggregate log weight for any specified w_r=w is at most H/w+1 by divisibility into p^(E/w)+1. Delete the factors with w_r>D^α for α=ε/(8(2+ε)). This costs at most 2H τ(D)/D^α=o(H), using the elementary divisor bound τ(D)=D^o(1). For example for any fixed β>0 bound k+1 by l^(βk) for primes l≥2^(1/β), with a fixed extra multiplier for each smaller prime.

Of the remaining factors take those with

    y/H > λ = max(4D^(−1/2+α), 1/(m log(2m))).

The loss for this step is at most mλ H=o(H). No target can pass this test for two different bases p and p'. In fact for the corresponding s,s' their gcd g is at least D/(w_r w'_r)≥D^(1−2α). Modulo r the two integers p^(s/g) and p'^(s'/g) are roots of X^(2g)=1. With L=floor(√(2g)), the (L+1)² products with both exponents between zero and L take at most 2g residues. Distinct integer products coincide modulo r. Writing H' for the other height gives

    y ≤ L(H+H')/g ≤ √(2/g)(H+H') < y,

where the last inequality uses both tests. This is impossible.

Take R_p to be the union of the surviving sets over t. Their total weighted contribution is at least (1−o(1))Σ w(t)=(1−o(1))F(u), whereas (2) bounds it by (1+O(2^(−D)))|R_p|. This proves (1). Disjointness and the unitary perfect identity ∏(p^e_p+1)=2n give the sum bound.

If D is a power of two, then D divides s automatically. We can take α=0 and need only D/m²→∞. In this case u_p is the whole odd part of e_p.

## Restricting the odd parts in the small-matching case

Use exactly the sequence and selected roots of [VirtualPairs](VirtualPairs.md) in the case of maximum matching o(h). Here a=v₂(n), h counts odd factors of a with multiplicity, log a,m=O(h), and a tends to infinity. Write e_i=d_i u_i with d_i a power of two and u_i odd. Fix 0<β<1/2. If B bounds the number of vertices per original good tree, then **all but o(h) selected roots** satisfy

    #{t | u_i : log t ≤ d_i^β} ≤ B−1.                         (3)

Here the set counts positive divisors. In particular for any fixed η>0 the full divisor count of u_i is ≤B−1 for all but o(h) of the selected roots with d_i≥h^(2+η). Choose β with (2+η)β>1 and use log e_i=O(log a)=O(h).

Recall that min d_i→∞, c A_i≤log p_i≤2 A_i, successive scales A_i increase at least threefold, and A_i≥a^(1−ε) for ε<δ/4. All shared recipients of these roots with log r≥a^(1−δ) lie in one set T of size o(h). Every simple odd child of p_i is in its original tree because its supplier is unique. Hence there are at most B−1 such children.

For each i take the first B qualifying divisors t in increasing order, or all if fewer. Write H_it=d_i t log p_i. The sum of log r over odd primes of exact order ord_r(p_i)=2d_i t is

    (φ(t)/t + o(1)) H_it.

Indeed for each v|t the odd radical of p_i^(d_i v)+1 has log (1+o(1))H_iv by abc. Its primes are precisely those of orders 2d_i s for s|v. Möbius inversion gives the formula uniformly since t has at most B divisors. The main coefficient is at least 2^(−B).

A prime with just one supplier but exponent ≥2 in n either already occurs repeatedly at t, costing o(H_it) in total by the radical defect, or divides u_i/t by lifting, costing at most log e_i. Small shared primes cost at most m a^(1−δ)=o(H_it). It remains to bound contributions from T.

Fix r in T and write y=log r. For each i at most one t qualifies by exact order. Bin these incidences by 2^j y≤H_it<2^(j+1)y, j≥0. There is at most one per bin with d_i>2^(2j+10). Otherwise the two half-orders have gcd at least the smaller dyadic part and the product collision above gives y<y. For all other incidences,

    2^j y / (2·2^(2j+10)·2^(2^(β(2j+10)))) ≤ A_i ≤ 2^(j+1)y/c.

Geometric spacing bounds their number by O_{c,β}(j+1+2^(2βj)). Multiplying by 2^(−j) and summing gives a finite bound on Σ y/H_it for each r. Thus T accounts for o(h) normalised weight in total. All but o(h) pairs have a simple child, distinct for different t by order. A root with B qualifying divisors would require B children unless one of its pairs is exceptional. This proves (3).

This leaves open the case of powers of two as seed exponents, among others. Neither restriction proves finiteness.

## Verification scope

[Lean](DivisorPacking.lean) checks the totient normalisation after reindexing and the incompatibility inequality after squaring the collision bound ([axioms](DivisorPacking.log)). The [integer checks](check_packing.py) cover 4,322 divisor charges, including 979 losses of order, 288 exact primitive radical inversions and 351 shared-prime collisions ([output](packing.log)). The asymptotic deductions and tree application are written proofs. No independent rebuild of the external abc proof was performed.
