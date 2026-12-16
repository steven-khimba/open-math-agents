# Separation of cube classes for moving intruders

**Claim under the homogeneous abc radical estimate.** For each fixed h>0
divisible by 3, at all sufficiently large i there are no intruders at i and
i+h with ratio a rational cube. The threshold may depend on h, but is
uniform over the intruders. Neither factor is assumed to follow a formula.

We use the 23 family of [covers.md](covers.md). Put K=ℚ(√23), η=24+5√23,
c=5+√23, and U=(cη^i)^23/4096. Write primes for conjugation. Then
UU′=1/2 and x_i=U+U′. In particular U has a fixed denominator, and so
does 1/U=2U′. The index i+h replaces U by ΛU where Λ=η^(23h).

## Recovering an algebraic integer up to a fixed denominator

Powerful integers have a unique expression A²B³ with A cube-free. In fact
for each prime exponent n choose a in {0,1,2} with 2a ≡ n mod 3 and
write n=2a+3b; b≥0 because n≠1. Two such integers have ratio a rational
cube exactly when A agrees. Suppose the intruders are A²B³ and A²C³. We allow A,B,C to vary arbitrarily with i.

For large i the square root of the first intruder lies strictly between
U−2 and U since x_i²−2=U²−1+1/(4U²). The mean value theorem gives, with
T=(U/A)^(2/3),

    B=T+O(T/U),   C=L T+O_h(T/U),    L=Λ^(2/3)=η^(46h/3).

Since L is a quadratic unit with L′=1/L, the number

    γ=(C−L′ B)/(L−L′)

has conjugate γ′=(L B−C)/(L−L′), and B=γ+γ′. In particular γ=T+O_h(T/U),
γ′=O_h(T/U). Its denominator is bounded by a fixed integer depending on h,
as the denominator in the displayed formula is fixed and nonzero.

Put E=(A²γ³−U²)/U. It has a fixed denominator and E=O_h(1) because
A²T³=U². Also A²γ′³=O_h(1/U), hence E′=O_h(1). The two real embeddings
of any fixed fractional ideal form a lattice, so E belongs to a finite set.
If E=0, γ=T and γ′>0 since A²γ′³=U′². Then B>T, impossible. On any
infinite sequence we can therefore fix a nonzero E and also the parity of i.

## Contradiction via a binary form of degree at most four

Taking norms gives

    A⁴ N(γ)³ = (1/2) N(U+E).

Thus Z=N(U+E) is 3-full outside fixed primes: where the denominators are
units, its valuation is 4v(A)+3v(N(γ)). Also |Z| is asymptotic to |E′|U.

Write i=2l+r and V=a+b√23=η^(23l), so VV′=1, gcd(a,b)=1 and
U=U_r V² with U_r=(cη^r)^23/4096. Put H=max(|a|,|b|), so U is comparable
to H². The fixed rational binary quadratic

    J(a,b)=U_r E′ V² + (1/2+N(E)) VV′ + U_r′ E V′²

evaluates to Z. It is coprime to a²−23b² since both extreme coefficients
are nonzero in the V,V′ coordinates. Let J₀ be its squarefree part over ℚ
cleared of denominators, of degree j=1 or 2. Outside fixed primes, the
radical of J₀(a,b) has exactly the primes of Z. Thus

    rad(J₀(a,b)) ≪ |Z|^(1/3) ≪ H^(2/3).

But J₀(a,b)(a²−23b²) is a separable form of degree j+2 with the same
value as J₀ on the orbit. By the [homogeneous consequence of abc](https://www.math.tau.ac.il/~rudnick/courses/open%20problems%202018/abc.pdf#page=5)
its radical is ≫ H^(j−ε). Taking ε=1/6 contradicts the preceding bound.
This includes the repeated-root case j=1.

## Consequence for simultaneous coverage

Given any fixed window length M, after a threshold depending only on M,
each cube class can occur at at most three indices in any such window,
at most one per residue modulo 3. This follows by taking the finite maximum
of the thresholds for 3,6,... below M. In particular any window in which
every index is obstructed must use at least ceil(M/3) distinct cube classes.
This is uniform in the choice of classes and implies upper Banach density
zero for obstruction by any bounded number of classes, even if the classes
are selected separately for each window. It does not bound the number of
classes available in a window, so it leaves unrestricted coverage open.

## Shorter separations and size restrictions

There is also a size restriction without abc when the indices are in
different classes modulo 3. In a fixed window let i be the earliest index
carrying a particular A and choose r=2 or 3 occurrences of A at distinct
residues modulo 3 including i. Write h₀=0,h₁,... for their offsets and B_j
for the respective cube factors. For every ε>0, at sufficiently large i,

    r=2 implies A ≤ U^(1/4+ε),    r=3 implies A ≤ U^ε.

Indeed put θ=η^(46/3). The numbers θ^h_j are linearly independent over
ℚ because X³−η^46 is irreducible over K. A root in K would be a unit of
norm 1, positive in the chosen embedding, contradicting 3∤46 and the
fundamental unit calculation in covers.md. Reduce the exponents modulo 3
and use the basis 1,θ,θ² over K.

The previous estimates give B_j=θ^h_j T+O(T/U). The product of the r
independent real algebraic linear forms B₀ and B_j−θ^h_j B₀ for j>0 is
bounded in absolute value by a constant times

    T^r/U^(r−1) = U^(1−r/3) A^(−2r/3).

If either stated upper bound fails, this is at most a fixed negative power
of U for sufficiently large i. The height of the positive integer vector is
O(U^(2/3)). The [Subspace Theorem](https://www.numdam.org/item/AST_2008__317__1_0.pdf)
puts those vectors in finitely many proper rational subspaces. No one of
them can recur infinitely, since dividing by T and passing to the limit
would contradict the linear independence. A bounded vector recurring
infinitely would give the same contradiction. There are finitely many
offset patterns for a fixed window, yielding the asserted uniformity.

Thus under abc, in each fixed window sufficiently far out, classes with
A>U^(1/4+ε) can appear at most once and those with A>U^ε at most twice,
with U measured at first occurrence. The unrestricted number of classes
is still the main obstruction.

## Unconditional exclusion of higher-power ratios

For every fixed integer m≥4 and fixed h>0 with m dividing 46h, two intruders
at i and i+h cannot have ratio an m-th power in ℚ for sufficiently large i.
This step requires neither abc nor powerfulness. Here an intruder must still
be an integer in the open interval other than the middle square.

Indeed write the two integers as D B^m and D C^m with common positive
m-th-power-free D by reducing all prime exponents modulo m. Now put
T=(U²/D)^(1/m), L=η^(46h/m). The same estimates give B=T+O(T/U),
C=LT+O_h(T/U), γ=T+O_h(T/U), γ′=O_h(T/U). For E=(Dγ^m−U²)/U
the denominator and first embedding remain bounded, while

    E′ = O_h(U^(3−m)) + O(1/U) → 0.

The fixed lattice forces E=0 eventually, so γ=T and |γ′|/γ=(2U²)^(−2/m).
Positive γ′ contradicts B<T. Thus γ′ is negative, m is even, and

    D B^m = U²(1−(2U²)^(−2/m))^m.

For m>4 the discrepancy from U² grows like m·2^(−2/m) U^(2−4/m),
faster than the interval permits. For m=4 the square root is exactly
U+1/(2U)−√2 = x_i−√2. Its square is irrational, a contradiction.

In particular, for m=46 this works at every fixed lag. Across any fixed
window sufficiently far out, every intruder must belong to a different
rational 46th-power class from every intruder at any other index.

For m≥5 even the restriction m | 46h can be dropped. For any positive fixed
lag h, L=η^(46h/m) is algebraic irrational (if rational its m-th power
would be rational, impossible). The rational C/B satisfies
|C/B−L|≪1/U and B≪U^(2/m), hence error ≪ B^(−m/2). Reduced denominators
must tend to infinity and cannot exceed B, contradicting Roth's theorem
since m/2>2. At m=4 this instead excludes D≥U^δ for any fixed δ>0
by the same calculation with B≪U^((2−δ)/4) and 0<δ<2.
