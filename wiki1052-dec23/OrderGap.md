# A strict gap for every fixed set of primes when the radical is of polynomial mean size

Let n be unitary perfect, e(q)=v_q(n), m=ω(n), L=log rad(n).
Fix a finite set S containing 2. Write A=log n_S, where n_S is
the part of n supported on S. All logs are natural. Put

    E(q)=∏ ℓ^v_ℓ(e(q)) over odd ℓ in S dividing q^e(q)+1,
    T=∑_{q|n prime} log E(q).

As m tends to infinity with L=O(m log m), we obtain

    L ≥ A + m log m − T/2 − o(m log m)
      ≥ A + (1/2−o(1))m log m.                                  (1)

Here the second line uses T≤(1+o(1))m log m. In particular if
L≤C m log m for fixed C, then n_S≤rad(n)^(1−1/(2C)+o(1)).
This rules out the near equality case of [RadicalPacking](RadicalPacking.md)
in this regime. It includes S={2,3} regardless of a=v₂(n).
For S={2} the first line has T=0.

## Two estimates for the same difference

Let P consist of the primes dividing at least one p^e(p)+1 with
p in S dividing n. All belong to n by the product identity and
evenness. Write x=|P| and M=m log m. We show

    L−A ≥ (m−x) log m − o(M),                                    (2)
    L−A ≥ (m+x) log m − T − o(M).                                (3)

Averaging proves (1). In particular no positive density assumption
on P is required.

For (2) use [the external rational abc inequality](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L461-L467).
Applied to q^e(q)+1 for each q dividing n this gives
e(q) log q ≤ 2L+O(1), so T≤m log(O(M)). Applied with arbitrarily
small fixed error at p in S, it gives

    log rad(p^e(p)+1) ≥ e(p) log p − o(M)

since log p is bounded. The intersection costs o(M) per pair by
the [Corvaja–Zannier and Hernández–Luca S-unit gcd bound](https://www.math.columbia.edu/~goldfeld/JNT-ALevin.pdf#page=31).
Indeed p^(2e(p)) and r^(2e(r)) for distinct p,r in S are
multiplicatively independent positive S-units of log height O(M),
and subtracting one yields multiples of the two respective outputs.
The finitely many exceptions for any fixed error cost O(1). Since S
is fixed, the prime logs in P sum to at least A−o(M). Outside P the
sum is at least log((m−x)!) ≥ (m−x)log m−O(m). This proves (2).

## Why an extra log m is available on P

Set B_q=(q^e(q)+1)_S/E(q). As in [SplitRadical](SplitRadical.md),
for fixed ε>0 we have B_q≪_{S,ε} q^(1+ε), and for each B there
are O_S(1) possible residues of q modulo B. The first estimate
uses [Schlickewei's theorem](https://arxiv.org/pdf/0907.2098#page=4).
For S={2,3} both facts follow simply from B_q dividing q+1.
For general S the initial odd valuations come from q^d+1 with
d dividing (ℓ−1)/2 for each contributing ℓ. Thus log B_q≪_S log q.

For each odd q in P choose one corresponding p in S and put
r=ord_q(p). Then r divides 2e(p) and q≡1 modulo r. Crucially,

    gcd(B_q,r) ≤ 2.

Indeed an odd prime dividing both would have q≡1 and q^e(q)≡−1
modulo it. If 4 divides r then q^e(q)+1≡2 modulo 4. Thus two
distinct q sharing the same B, residue modulo B, p and r are at
least Br/2 apart.

Discard q=2 and those with log q>(log m)^2, at most o(m) primes
by the bound on L. Fix 0<δ<1. Discard also the q in P with
r<m^(1−δ). There are m^o(1) possible r since each divides one
of finitely many integers 2e(p)=O(m log m), by the divisor bound.
For each p,r the primes divide p^r−1 and hence number O_S(r).
This discards o(m) more primes.

Group the remaining primes by B and residue modulo B, separating
those in P by p,r as well. There are m^o(1) groups since the
exponents in B are O_S((log m)^2). For each prime of increasing
rank i≥2 in its group we have

    q/B_q ≥ (i−1)/2 times m^(1−δ) inside P,
    q/B_q ≥ i−1 outside P.

Discard ranks below m^(1−δ), again o(m) entries. All discarded
entries combined have ∑ log(q/B_q) ≥ −o(M), since the individual
lower bound is −ε log q−O_{S,ε}(1) for every fixed ε and L=O(M).
Hence by letting δ tend to zero after the limit,

    ∑ log(q/B_q) ≥ (m+x) log m − o(M).

The left side equals L−A−log 2+T since ∏ B_q E(q)=2 n_S.
This proves (3).

## Limitations and checks

If A/L tends to one then necessarily L/(m log m) tends to infinity,
by applying (1) on any bounded subsequence. This leaves both large
radicals and the possibility that A stays well below L. There is no
absolute upper bound on a here.

The deductions are written mathematics. The external abc proof was
not rebuilt. [Lean](OrderGap.lean) checks a gcd calculation for B|q+1,
the general spacing inequality and averaging ([axioms](OrderGap.log)).
[Integer checks](check_order_gap.py) test local congruences for
S={2,3,5,7} and shared classes ([log](order_gap.log)).

# A square-root logarithmic gap from sparse prime layers

This independent result uses **binary** logs. It does not require
the external abc input from the preceding section.

Let n be unitary perfect, a=ν₂(n) and F=2^a+1. Fix an integer h≥1 and δ>0.
Write X_p=p^ν_p(n) and P=p^ν_p(F). Select distinct prime divisors
p of F whose P can be written as A/B for positive integers A,B,
each a sum of at most h terms

    c·2^j,         0≤j≤ha,         1≤c≤2^(h√(a log a)),

where j,c are integers. If we select at most a^(1/5) such primes
and their Σ log P is at least δa, then

    log n ≥ 3a + Ω_{δ,h}(√(a log a)).                               (A)

A concrete
sufficient condition with no separate count assumption is that
the prime powers p^ν_p(2^g+1) for g dividing a with a/g odd and

    popcount((2^g+1)/p^ν_p(2^g+1)) ≤ h

carry at least δa bits, using each p only once. This includes
the case of one large prime power with sparse complement
in [SparseSeedGap](SparseSeedGap.md), strengthening the rate.

There is no bound on g, branching, the other seed factors or
the exponents in n. For instance this applies whenever a=rg,
r≥3 odd and (2^(rg)+1)/(2^g+1) is prime, using the full index
a and a complementary factor of weight two. For g=1 or 4,
[FermatCofactors](FermatCofactors.md) already gives a stronger
bound in this example. The point here is to allow a growing
complementary factor, including cases where its successor lacks
the required square odd part.

The following sparse-divisor argument adapts the determinant of
[MersenneDeterminant](MersenneDeterminant.md) to an arbitrary fixed
number of moving exponents and divisors B·2^u−1.

## Counting long shifts at fixed B

Write L=ceil(log a) and R=√(aL). Let N be a positive sum of at most k terms cⱼ 2^Aⱼ with
k fixed, 0≤Aⱼ≤a and 1≤cⱼ≤2^(kR) integers. Uniformly for odd 1≤B≤a^(1/4), the number of
integers u≥√(a/L) for which

    q=B·2^u−1 divides N                                               (B)

is a^o(1). We do not even require q prime.

First reduce the bit positions Aⱼ modulo u. A circular gap of
length at least u/k allows a common shift 0≤z<u putting all
residues in [0,u−u/k]. Multiply N by 2^z B^w with
w=floor((A+z)/u), A=max Aⱼ. Each term becomes modulo q

    cⱼ 2^((Aⱼ+z) mod u) B^(w−floor((Aⱼ+z)/u)).

Their positive sum is at most k·2^(kR+u−u/k) B^w and at least q.
Using q≥2^(u−1) B and w≤A/u+1 gives

    u ≪_k R+√(A log B).                                               (C)

This cyclic shift argument from [SparseComplement](SparseComplement.md)
works for arbitrary B. In the stated range of B and u, (C) gives
u≤a^(2/3) for all sufficiently large a.

Restrict to a band U≤u<2U with U≥√(a/L). There are O(L) bands.
All logarithmic powers used below may depend on k.

### Replacing exponents with independent directions

We first choose positive integers T₁,…,T_r≤a with 0≤r≤k,
a parameter C=L^c for a positive integer c bounded in terms of k,
and representations

    Aⱼ = Σ_i b_{ji} T_i + eⱼ,      |b_{ji}|≤C,       |eⱼ|≤C U,

with integral coefficients. Put E=C³, D=C^10. Require also

    |Σ_i λ_i T_i| > 4 D U                                            (D)

for every nonzero integral vector with |λ_i|≤E.

Start with the exponents themselves (omitting zeroes), c=2.
If (D) fails, pick such a vector, let |λ_l|=max_i |λ_i|=m and
change sign so λ_l=m. Replace the directions by
T'_i=floor(T_i/m) for i≠l, omitting zeroes. Indeed for
R₁=Σ_i λ_i T_i we have

    Σ_i b_{ji} T_i = b_{jl} R₁/m
                       + Σ_{i≠l} (m b_{ji}−b_{jl} λ_i) T_i/m.

New coefficients have absolute value at most 2CE, and replacing
T_i/m by its integer part costs at most 2kCE. The new integral
errors therefore have size at most CU+4CDU+2kCE. Replace c by
14c and repeat. This takes at most k eliminations and may
end with no directions. In that case (D) is vacuous.
All choices are fixed within a band.

### Rank deficiency on short boxes

Write

    k_i=floor(T_i/u),     j_i=T_i−u k_i,
    X=B·2^u,              Y_i=2^j_i B^(−k_i).

Then X≡1 and Y_i≡2^T_i modulo q. The denominators and all
Y_i are units modulo q. In particular the following polynomial
vanishes on this point modulo q, with e_min=min_j eⱼ.

    H(Y) = Σ_j cⱼ 2^(eⱼ−e_min) ∏_i Y_i^(b_{ji}+C).

It is formally nonzero by positivity, and independent of u.
Use all raw monomials X^t Y^v with 0≤t≤D and multi-index v in
[0,E]^r. Form the following columns by evaluation on the rows u:

    (X^t−1) Y^v,       1≤t≤D,   v in [0,E]^r,
    Y^v H(Y),                   v in [0,E−2C]^r.

These are linearly independent as formal polynomials. First compare
positive powers of X, then cancel H. Their number is

    n₀=D(E+1)^r + (E−2C+1)^r.

Thus only l=(E+1)^r−(E−2C+1)^r=o((E+1)^r) more raw monomials
than columns are available.

Each raw monomial has the form 2^α B^β with

    α=t u+Σ_i v_i j_i,           β=t−Σ_i v_i k_i.

Uniformly 0≤α≤3DU and |β| log B=o(DU), since aL/U≤UL².
Split the rows into L^O_k(1) boxes so that on each, the variation
of α and of β log B is at most U/100 for every raw monomial.
It suffices to split u at width U/(200D), and each j_i and
k_i log B at width U/(200rE), using the same size bounds.
For B=1 use no split for k_i log B. For r=0 only u is split.

In one box take any n₀ distinct rows. Multiply the entire matrix
by B^K with K=rE ceil(a/U), clearing all denominators.
Every row is divisible by its q. The determinant is therefore
divisible by the product of those q, regardless of common factors.

For each raw monomial M take the minima α_M,β_M of its exponents
on these rows. Set

    Z=Σ_M (α_M+(K+β_M)log B).

After multilinear expansion in columns, each nonzero determinant
term uses n₀ **different** raw monomials, hence omits only l.
Every surviving term is divisible by

    2^max(0,Σ α_M−ceil(3l DU)) B^max(0,Σ(K+β_M)−l(K+D)),

since each included column has the indicated factors and β_M≤D.
These powers are coprime to all q. If the determinant is nonzero,
its log absolute value is consequently at least

    Z − (3+o(1))l D U + n₀(U−1).

Conversely each scaled raw column has entries of log size at most
its contribution to Z plus U/50. Each of the (E−2C+1)^r columns
involving H costs at most 3CU extra from its coefficients since kR≤CU. The
number of terms, including permutations, is at most
n₀! (k+2)^n₀. Since n₀ is a fixed power of L up to constants,
the upper bound is

    Z + n₀ U/50 + 3CU(E+1)^r + o(n₀ U).

This contradicts the lower bound as lD=o(n₀) and C=o(D).
Thus all maximal minors vanish. If fewer than n₀ rows exist,
the desired count already holds. Otherwise there is a nonzero
rational polynomial relation among the raw monomials throughout
the box, by formal independence of the chosen columns.

### Counting points on the relation

At each such point two distinct monomials with nonzero
coefficients must attain the lowest 2-adic valuation in the
relation. Since B is odd their equality says

    0 = c + Σ_i Δv_i T_i + (Δt−Σ_i Δv_i k_i)u,

where c is the difference of the valuations of their coefficients.
The parenthesis is nonzero. This is immediate when Δv=0. Otherwise
its vanishing would give

    |Σ_i Δv_i T_i| ≤ (D+rE)u < 4DU,

contradicting (D). Thus u divides the fixed nonzero integer
c+Σ_i Δv_i T_i. For any pair actually realised this integer has
absolute value at most Du+rEa=a^(1+o(1)) or smaller, by the
displayed equality. The elementary divisor bound gives at most
a^o(1) possible u per pair. There are only polynomially many
choices in L for the pair, box and band. This proves (B).

## Applying the count to unitary perfect numbers

First verify the concrete sufficient condition. Fix g, write
Q=p^ν_p(2^g+1) and K=(2^g+1)/Q, with binary exponents 0=i₁<…<i_s, s≤h. For j<s,
multiplying the partial sum through i_j by Q gives an integer
larger than one, congruent to one modulo 2^i_{j+1}, at most
hQ·2^i_j. Hence consecutive gaps are at most log Q + log h.
The final gap g−i_s has the same bound since K≤h·2^i_s. Thus

    g ≤ h(log Q + log h).

Only O_h(1) such primes occur per g by taking their product,
which divides 2^g+1, and treating bounded g separately. The
number of eligible g is at most the divisor count of a, so the
number of selected primes is a^o(1).
By lifting, P/Q=p^ν_p(a/g)≤a. Thus P=(2^g+1)(P/Q)/K
has the required representation (increase h to at least two),
and Σ log P≥Σ log Q.

Suppose (A) fails along a sequence with a tending to infinity.
Put R=√(aL). Use J,T,W,V,H from [InternalPayments](InternalPayments.md)
and write J₀ for those rows of J making no payments to T.
Inequality (1) there gives log n≥3a−O(√(a/L)), so on a subsequence
log n=3a+o(R). In fact

    |J| + log W + log V + log H = o(R).

Indeed log W≥log(|J₀|!)−2|J₀| absorbs the loss of 2|J₀|
using at most half of log W plus a constant. The coefficient of
|J∖J₀| is positive, and the Mersenne loss is O(√(a/L)).
Now apply n≥2^(3a−Σ_J t_p) W V H to bound H as well.

The prime powers q^e in T with e>1 have total log O(log H),
since e is odd and at least three, and h_q≥q^e/(q+1)≥q^(e/2).
Furthermore |T|=o(R). Each simple non-Mersenne row there has
h_q≥3, while the simple Mersenne primes have distinct prime
indices summing to at most a+1, giving count O(√(a/L)) as
in InternalPayments.

For each selected p (necessarily in J) the integer D_p=X_p/P divides WV by
the exact identity for J, so log D_p=o(R). Consequently

    X_p+1 divides D_p A + B,

a sum of at most 2h terms with coefficient logs bounded by
2hR. Apply (B) and (C) with the size parameter ha instead of a,
padding the bound k to 2h if necessary. The odd part of X_p+1
has log at least log P−2. In aggregate these odd parts send at
least δa−o(a) bits to simple primes q in T, since payments to J and repeated
powers in T have total log o(R). Every such simple target is
used only once by the identity for unitary perfection.

Write q=B·2^u−1, u=t_q and B=h_q. The sum of log B over these
targets is at most log H, so the sum of u is at least δa−o(a).
Those with u<√(ha/L) contribute o(a), using |T|=o(R). Those with
B>a^(1/4) have count o(√(a/L)), hence contribute o(a) by (C)
and Cauchy–Schwarz, since each q divides the corresponding sparse sum above
and Σ log B=o(R). Finally (B) gives at most a^(9/20+o(1)) remaining
targets after summing over all B and all selected p. Each has
u=O_h(R) by (C), again contributing o(a) in total. This
contradiction proves (A).

The result leaves two issues open. A general F need not be known
to have a positive fraction of its log in such prime divisors,
and (A) gives a sublinear excess over 3a. The new argument is
written mathematics. The Lean checks in the preceding section
concern that section alone.

## Consequence for large primitive orders

Suppose ω(F)≤s for a fixed s and log n=3a+o(√(a log a)).
For every fixed η>0 and every g≥ηa with a/g odd integral,
the largest full prime power in F of order 2g (order measured
at its prime) has log ≫_{η,s} a. The **second** largest has log
divided by √(a log a) tending to infinity, uniformly in g.

Indeed the factorisation and lifting calculation in
[SparseSeedGap §5](SparseSeedGap.md#5-two-large-primes-at-each-large-order)
give the first assertion. If the second fails, then on a subsequence
Φ_(2g)(2) divided by the largest primitive power P has log O(R),
including the imprimitive factors whose product divides g.
Write Φ_(2g)(2) as the quotient of the products of 2^(g/j)+1
for odd j dividing g with Möbius values +1 and −1 respectively.
The number of binomials is bounded in terms of s by that same
calculation. Moving Φ_(2g)(2)/P to the denominator now expresses
P as the required ratio of two positive sums, each with bounded
term count, exponents O_s(a) and coefficient logs O(R). This
contradicts (A), using just P. In particular ω(F)≤2 implies
(A) with an absolute constant when a is not a power of two,
since in that case 2^g+1 for g=a divided by an odd prime
factor of a supplies a prime of order strictly below 2a.
