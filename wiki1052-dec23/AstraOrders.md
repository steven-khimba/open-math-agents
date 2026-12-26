# A growing seed exponent and two different height scales

This written argument extends the draft [PolynomialSeedStrip](PolynomialSeedStrip.md).
The first bound below needs just the dimension count of
[DigitStripBound](DigitStripBound.md). The second uses the later
curve arguments as well. Neither needs a conjectural height inequality.
All logarithms are binary.

Take a sequence of odd primes p dividing F=2^a+1, with a tending
to infinity. Let f=ν_p(F), let E be a positive integer, and suppose

    E → ∞,     E log p/a → H ∈ (0,∞),     f log p/a → ρ.

There is no requirement that E≥f. Take a fixed number of distinct
primes q_i=b_i 2^t_i−1 dividing p^E+1, with b_i odd positive,
log b_i=o(a) and t_i/a→τ_i>0. Put S=Σ τ_i.

1. If ρ/H is irrational, then S≤H(1−ρ). More generally if this
   bound fails and ρ>0, then H,ρ and every τ_i are rational.
2. For every fixed positive integer h with hρ≥H,

       S ≤ H(1−H/h).                                           (1)

   In particular the first bound holds also if H/ρ is a positive
   integer. At ρ>0 one can always use h=ceil(H/ρ).

The constants are limiting values. Neither result requires an error
bound for the convergence. If H≤ρ the case h=1 already follows by
applying DigitStripBound and [ReciprocalStripCase](ReciprocalStripCase.md)
to p^E, allowing a multiplier of log o(a).

## Weighted jets and the irrationality test

Take ρ>0, since at ρ=0 the bound is just size. Then p tends to
infinity by lifting at each fixed prime, and log p=o(a). Use the
Laurent variables of DigitStripBound for the group of 1 and the τ_i,
with rational generator 1/d represented by T=2^floor(a/d).
Pass to a fixed residue of a modulo d so F=1+u T^d with u fixed.
Use the same small rational sequence field K. Write W=p^E.

In a strip of width D with W of weight H, impose zero coefficients
at (X+1,W) for monomials (X+1)^i W^j with

    iρ+jH < L,        X=2^a.

This is a monomial ideal condition on the allowed terms of the
expansion. Its normalised cost is L²/(2ρH)+O(L+1), by summing
the lengths of the rows of the triangle. It gains L in limiting
log divisibility at p. The child jets of order l at (q_i+1,W)=(1,−1)
cost S l(l+1)/2 and gain Sl. Put B=ρH+S. Taking
L=DρH/B+1, l=ceil(D/B) gives gain above D at total cost
D²/(2B)+O(D+1). If S>H(1−ρ) then B>H and this is strictly less
than strip dimension for large D. Thus W has an irreducible
relation P over the Laurent ring.

For irrationality of ρ/H, one does not need the geometry of P.
The following detail matters if the Laurent rank exceeds one.
Write P as a polynomial in W, with coefficients in the fraction
field of the Laurent ring. The one-child quotient comparison of
DigitStripBound gives D₀/H≤ν_i≤m, where m=deg_W P and D₀ is its
upper weight after normalising least Laurent weight to zero.
Thus D₀=mH, P is monic after scaling and at each child component
it specialises to (W+1)^m.

For the seed quotient comparison use the same weighted ideal with
L>D and L=D+O(1). At each root α of 1+u T^d put
s_α=min(iρ+jH) over the nonzero terms of P in T−α,W,
with all other Laurent variables treated as parameters. The jet
quotient by P has dimension at most

    s_α L/(ρH)+O(1).

Indeed multiplication by P in the truncated jet space has rank
exactly the number of monomials of weight below L−s_α, since
weighted initial forms multiply in a domain. To see the bounded
error even for irrational weights, translate the lattice triangle
by a monomial (i,j) realising s_α. The difference consists of
i columns and j rows with overlap removed. Their lengths give
iL/H+jL/ρ+O(1). The transverse rank argument and strip translation
average are unchanged from DigitStripBound. Consequently

    m = D₀/H ≤ Σ s_α/(dρH) ≤ Σ r_α/(dH) ≤ D₀/H,

where r_α is the order of the constant coefficient P₀ at α.
The last inequality uses the Laurent weight span of P₀.
Equality exhausts that span. Hence P₀ is a scalar times a polynomial
in T alone of degree dmH with roots among those of 1+u T^d.
In particular H is rational. No τ_i can be irrational, since then
T varies on a child component where P₀ must be identically one.

Now all coefficients of P are polynomials in T over K. Choose the
irreducible rational factor A of 1+u T^d whose evaluation contains
p, fixing its identity on a subsequence. The other factors have
fixed nonzero resultants with it, so ν_p(A(T))=f eventually,
up to the harmless fixed normalisation. Expand each coefficient
uniquely in powers of A with remainders R of degree below deg A.
Every nonzero such R evaluates with p-adic log valuation o(a).
Indeed A remains irreducible over K by specialisation, and clearing
denominators in a Bézout identity for A,R costs o(a) bits. A
valuation bounded below by a positive multiple of a in log units
would contradict that identity, since A(T) already has rate ρ.
Denominators also cost o(a). Thus every nonzero term
R(T) A(T)^i W^j has limiting p-adic log valuation iρ+jH.
If ρ/H were irrational the least would occur just once, impossible
in a vanishing sum. This proves the first assertion.

## A moving coefficient with an integral root index

For (1) write E=hk+r, fix 0≤r<h on a subsequence, and set
Z=p^k, z=H/h. Then Z divides VF for some log V=o(a), since
z≤ρ. Write g=gcd(h,r), l=h/g, s=r/g, so

    U=p^s Z^l=p^(E/g),       p^E+1=U^g+1.

Assign each q_i to one fixed cyclotomic factor C(U) of U^g+1.
Write c=deg C. It suffices to prove the bound lc z(1−z) for the
sum S' in this group, since the degrees lc sum to h.

The polynomial G(Z)=C(p^s Z^l) is irreducible over K. This is
immediate for l=1. Otherwise s and l are coprime. Over the fixed
cyclotomic field generated by a root ξ of C, every root of
Z^l=ξ p^(−s) has valuation −s/l above each sufficiently large p,
using unramifiedness there. Its degree over that field is at least
l by the ramification index. It generates ξ over the rationals,
so the total degree is lc. Specialising a factorisation over K
would contradict this rational irreducibility. All roots of G are
p^(−s/l) times fixed roots of unity and none is positive real.

Suppose S'>lc z(1−z). Apply the strip proof of PolynomialSeedStrip
to Z with this G, making it monic. The moving coefficients and
their inverses when nonzero have logarithmic height o(a), as do
all coefficients in the fixed-size jet computations. The initial
count, quotient equalities, monicity and triangle therefore hold
verbatim. At each child point λ the constant term of the relation
has the form

    P₀(λ)=p^(−sm/l) ξ_λ,

where m is its degree in Z and ξ_λ belongs to a fixed finite set
of roots of unity, including possible signs. Thus if P₀=c₀ f₀
with f₀ monic rational, the ratios of all its marked values are
fixed algebraic numbers after extraction. This suffices for the
rotation argument in PolynomialSeedStrip. A fixed λ forces all
λ fixed. Otherwise the rotations leave f₀ invariant, and the
values of f₀ at the positive arguments have equal absolute value
and the same sign, so are equal. The equal-values and reflection
arguments apply without changes. At each positive argument lying
in K, irreducibility of G over K gives the full specialisation
to the monic G raised to m/(lc). The discriminant, genus and real
sign argument use only this specialisation, the marked orders and
the absence of positive real roots, so exclude the moving case.

## Why fixed child fibres still give a fixed curve

Here one cannot simply invoke Siegel on the preceding relation,
because G has a moving coefficient. Instead repeat the strict
dimension count with U of weight lz and child polynomial C.
At the seed kill all terms (X+1)^i U^j with i+lj<k₀.
Their cost is k₀²/(2l)+O(k₀+1) and gain at least k₀z since
F has p-adic log rate ρ≥z. For child jets of order j₀ the cost
is c S' j₀(j₀+1)/2 with gain S' j₀. Put B=lz²+S'/c.
Taking k₀ just above Dlz/B and j₀ just above D/(cB) gives
cost D²/(2B)+O(D+1), strictly below D²/(2lz)+O(D+1)
because B>lz. All these conditions are now over the rationals.
This gives a fixed curve in T,U.

The fixed-curve argument of DigitStripBound yields T=c₁ L^m₁,
U=f₁(L) with c₁>0, f₁ a fixed rational polynomial positive
at the sampled positive L. Here U divides F^l up to a multiplier
of logarithm o(a), by lz≤lρ. Polynomial division therefore gives
f₁ dividing (1+u c₁^d L^(dm₁))^l. In particular f₁ is positive
on the entire positive axis. But a child polynomial
v_i(c₁ L^m₁)^h_i−1 divides C(f₁(L)), impossible at its positive
root. This completes the fixed case and the proof of (1).

## Applying the bounds to actual orders

For e=ν_p(n) and e log p=O(a), suppose e tends to infinity.
An indicated child has ord_q(p)=2D with D|e and e/D odd.
Since q≡7 modulo eight, D and e must be odd. Also
t≤D log p+O(1), so e/D is bounded for every positive-rate
child. After extraction any nonempty sublist therefore has a
common order multiple E=lcm(D_i) dividing e with e/E fixed odd,
and all its children divide p^E+1. Use the bounds above on each
sublist with this E. For children of the very same D one may
also take the minimum with the ordinary cyclotomic size bound

    Σ t_i ≤ φ(2D) log p + O(1).

Indeed they divide Φ_(2D)(p), and the Möbius product has uniformly
bounded log error by summing −log(1−3^(−j)) over j≥1.
No unitary perfection is needed beyond identifying the exponents.

The main unresolved case here is ρ=0, including just one copy
from F when e grows. The weighted seed gain then disappears.
The statements do not bound unbounded row heights relative to a
or lists of increasingly many children.

## An unconditional deficit even with one supplied copy

There is a quantitative substitute at ρ=0, independent of all strip
arguments. Let p≥3 be odd, E≥1, M=E log p, u=log p, and take ANY
k≥1 odd primes q_i=b_i 2^t_i−1 with their product dividing p^E+1.
Copies are allowed. There is an absolute effective constant C such that

    1+M−Σ t_i ≥ M / (k! [C u log(2ku)]^k).                            (2)

In particular bounded p gives a positive fractional deficit for every
fixed k. If every t_i≥δM for fixed δ>0, one has the stronger

    1+M−Σ t_i ≫_δ E / log(2 log p),                             (3)

with no condition on p or the source of its copies. The dependence
on E inside an extra logarithm can be avoided by using the normalised
coefficient in [Matveev's estimate as stated by Bugeaud, Theorem 2.2](https://ir.library.osaka-u.ac.jp/repo/ouka/all/68354/ojm55_02_315.pdf#page=5).
This adapts the prefix method of [PrimeExponentCost](PrimeExponentCost.md).

Order the q_i by increasing size and put A=(p^E+1)/∏ q_i. At prefix
j<k let B_j=A∏_(i≤j) q_i ∏_(i>j) b_i and T_j=Σ_(i>j) t_i.
For L_j=log B_j≥1 (A is even), we have

    0 < 1−p^E/(B_j 2^T_j) ≤ (k−j+1)/q_(j+1).

The product of the unprocessed q_i/(q_i+1) gives the estimate,
with the extra unit from p^E+1. Also T_j≤2(M+1) and L_j≤2(M+1)
by q_i+1≤q_i². The quoted theorem, taking p,2,B_j in this order
with exponents E,−T_j,−1, gives

    log q_(j+1) ≤ log(k−j+1)+C₀ u L_j log(4+M/L_j).

Consequently L_(j+1)≤L_j+log q_(j+1). For (3), k is bounded
in terms of δ, and log q₁≥δM−1. Thus M/L₀ is at most a constant
depending on δ times u log(4+M/L₀), giving M/L₀≪_δ u log(2u).
The initial height satisfies L₀≤log(p^E+1)−Σ t_i≤1+M−Σ t_i.

For (2) a direct iteration of the last recurrence with an arbitrary
k would introduce extra factors depending on k. Instead work backwards
from L_k=log(p^E+1)≥M. At distance i from the end, put R_i=M/L_(k−i).
Since L_j≥1 and R₀≤1 the previous estimate implies

    R_i ≤ C₁ u R_(i−1) [log(i+1)+log(4+R_i)].

Set D=C u log(2ku) and V_i=i! D^i. For 1≤i≤k,

    log(i+1)+log(4+V_i) ≪ i (1+log C) log(2ku).

Thus C can be fixed sufficiently large that
V_i ≥ C₁ u V_(i−1) [log(i+1)+log(4+V_i)]. Since
x/[log(i+1)+log(4+x)] is increasing on the positive axis,
induction gives R_i≤V_i. This proves (2). For p tending to infinity
these unconditional deficits can be sublinear in M.

## For a fixed base the odd part must be large

For a fixed odd prime p one gets a stronger restriction from
[Varjú, Times 2, 3 mod Q, Theorem 4, p. 376](https://publications.hse.ru/pubs/share/direct/809451625.pdf#page=376).
With M=E log p tending to infinity, every odd q>1 dividing p^E+1
has, uniformly for q+1=b 2^t with b odd,

    log b ≥ (7/512) (log q)^2 / M − o(M).                       (4)

Indeed take the places 2,p,∞ and the two differences
p^E−(−1) and b 2^t−1. Move the entire p-part of b into the
second S-unit, leaving a coefficient coprime to 2p. The two
ratios −p^E and b 2^t are multiplicatively independent by their
2-adic valuations. The height parameter in the theorem lies
between p^E and p^E+2. On any subsequence with log q/M tending
to θ>0 apply the theorem with every fixed 0<ε<θ. Its unbounded
height excludes alternative (a), and independence excludes (c).
Alternative (b) gives log b≥(7/512) ε² M. Letting ε increase to
θ proves (4), with θ=0 automatic. The threshold is ineffective
and may depend on p.

Thus in the original positive-rate problem with log b=o(a),
even a single listed child forces p to tend to infinity whenever
E log p=O(a). Equivalently a bounded p and a growing child of
negligible relative odd part force ord_q(p) log p / log q → ∞,
by taking E=ord_q(p)/2. No binary seed assumption is needed.
