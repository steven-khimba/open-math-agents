# A spacing penalty from simultaneous Mersenne divisibility

For an infinite increasing sequence of primes t₁,t₂,… suppose

    ∏ (1−2^(−t_i)) = B/A

with positive integers A,B. Write S_j=t₁+...+t_j. The following restriction is independent of any partition into seed rows. The numbers 2^t_i−1 need not themselves be prime.

    t_(j+1) ≤ S_(j−1) − max_{i<j} dist(t_j,t_i ℤ) + O_A(1),    (1)
    S_j = O_A(ρ^j),    ρ = φ (1−φ^(−5)/2)^(1/3) < 1.594,
    φ = (1+√5)/2.

This applies to the infinite set in [MovingPrefix](MovingPrefix.md). The coefficient there improves on (1) in some ranges, but deteriorates with the number of contributing rows. Here the penalty depends on the actual residues. The numerical improvement over the Fibonacci rate comes from the impossibility of keeping successive ratios close to φ without paying for the distance to the nearest integer.

## Finite lemma

Let t be an odd prime, and P a set of smaller odd primes with product greater than 2t. Suppose d,B>0 and L≥0 are integers, and

    2^p−1 divides d+B 2^L    for every p in P ∪ {t}.

Then, with all logs binary,

    max_{p in P} dist(t,p ℤ) ≤ log d − t + 3 log B + 10.       (2)

To prove this put r=L mod t, C=(d+B 2^r)/(2^t−1), a positive integer. Write w_X=floor(log X)+3 and w=w_B+w_C. Modulo 2^p−1 we have

    C 2^t + B 2^L ≡ C + B 2^r.                                  (3)

Suppose some p gives distance greater than max(w,2 log B). Then p>2w. Rotate all four exponents by a common shift modulo p. For a term with coefficient X forbid the w_X highest positions. The four forbidden sets together have size at most 2w, so there is an allowed shift. Each rotated term is strictly smaller than 2^(p−2). Hence the two positive sums, congruent by (3), agree as integers.

Let D be the absolute difference of the two rotated C positions and E that of the B positions. We have D>w and E>0. Subtract the C terms from one another and likewise for B, take absolute values and strip powers of two. With subscript o denoting odd part,

    C_o (2^D−1) = B_o (2^E−1).

If D does not divide E, then g=gcd(D,E)≤D/2. Since gcd(2^D−1,2^E−1)=2^g−1, this forces B_o≥(2^D−1)/(2^g−1)>2^(D/2). This contradicts D>2 log B. If E≥2D then C_o≥2^D+1>C. Thus E=D and C=B 2^b with |b|≤max(log B,log C)<w. For *every* p in P, (3) becomes

    2^(t+b) + 2^L ≡ 2^b + 2^r   mod 2^p−1.

Negative powers are interpreted by reduction of the exponent modulo p. Two sums of two powers with exponents in [0,p−1] and congruent modulo 2^p−1 are equal, since both lie in [2,2^p]. Their unordered exponent pairs agree by binary expansion, including the case of two equal powers. Since p does not divide t, it follows that p divides t+b−r. But |t+b−r|<2t since w<p/2, so the product condition gives t+b=r. This would give d=C(2^t−1)−B 2^r=−C, impossible.

Finally t≤popcount(d)+popcount(B) by [cyclic carrying](SparseComplement.md). Thus d≥2^(t−2)/B. Also C≤2d/2^t+B, so max(B,C)≤6 B² d/2^t. Consequently w≤log d−t+3 log B+9. Also 2 log B≤log d−t+3 log B+2. This proves (2).

## Application and rate

For t=t_j, k=t_(j+1), Q=∏_{i≤j}(2^t_i−1), put d=A Q−B 2^S_j. The omitted factors give 0<d≤2A 2^(S_j−k). The tail estimate on the previous prefix already gives t≤S_(j−1)+log(2A), since its error is a positive integer. In particular t≤(j−1)t_(j−1)+log(2A), while the product of the preceding odd primes is at least t_(j−1) 3^(j−3) for j≥3. Hence (2) applies eventually, uniformly in the sequence for fixed A. The prime 2, if present, only adds a distance at most one. This proves (1).

In particular for a fixed c≥0, enlarging it for the first few terms if necessary,

    S_(j+1) ≤ S_j+S_(j−1) − dist(t_j,t_(j−1) ℤ) + c.

The initial terms are bounded in terms of A by the same positive integer error bound starting from the empty prefix. Set M=max_{i=j−2,...,j} S_i/φ^i and let x,y,z be the nonnegative deficits M φ^i−S_i at i=j,j−1,j−2 respectively. The recurrence implies y+z≤x+c. At the envelope the two increments are M φ^(j−2), M φ^(j−3) and their nearest multiple distance is M φ^(j−5). Put g=M φ^(j−5) and δ=dist(t_j,t_(j−1) ℤ). We claim

    x+y+δ ≥ φ g/2 − 2c.

The two signed distances are

    t_j−t_(j−1) = φ g − x + 2y − z ≥ φ g − 2x − c,
    2t_(j−1)−t_j = g + x − 3y + 2z ≥ g − x − y − 2c.

If t_j≥2t_(j−1) the second bound alone suffices since φ/2<1. Otherwise δ is the smaller of the two forms. In the first case 2(x+y)+δ≥φ g−c, and in the second x+y+δ≥g−2c. Hence

    S_(j+1)/φ^(j+1) ≤ θ M + 3c φ^(−j−1),    θ=1−φ^(−5)/2.

Since ρ=φ θ^(1/3)>1, dividing instead by ρ^(j+1) shows S_(j+1)/ρ^(j+1) is at most the maximum of the previous three rescaled terms plus 3c ρ^(−j−1). The errors sum to a finite constant. This proves the claimed rate. In fact ρ³=φ³−φ^(−2)/2=(5+5√5)/4, so ρ<1.594 by cubing.

This is a necessary condition. It does not exclude dense prime-index sequences or prove that the infinite product is irrational.

## Finite application to #1052

Select any nonempty collection of f children of seed rows as in the [finite prefix argument](MovingPrefix.md), with least index k≥2, and use its J,H,V,Z,L,h,S. No uniqueness or valuation separation is required. Put D₀=JH |Z|. Each *unselected* Mersenne child on a hit row divides D₀. If their indices contain P and t as in (2), put R=max_{p in P} dist(t,p ℤ). Then

    k + t + R ≤ S + log(JH) + log(f+h+1) + 3 log V + 10.

Indeed d=D₀−V 2^L is a positive integer at most D₀(f+h+1)2^(−k) by the exact real product, so (2) applies with B=V. In particular for a selection entirely of Mersenne children we can replace f+h+1 by 5. Their distinct indices give total loss at most 2^(1−k), the hit rows cost at most another 2^(1−k) by choosing one different selected child on each, and 2^a/Y loses at most 2^(−k). This last bound has no explicit dependence on the number of hit rows. The terms J,H,V and the availability of the unselected children still matter.
