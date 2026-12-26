# Which large primes can feed a binary polynomial?

Use [Mixed9](Mixed9.md), including the external height and relative
curve inputs. Let a=ν₂(n) tend to infinity through unitary perfect
numbers with log₂ rad(n)=O(a). Use the same ultrafilter, small field
k and K=k(U). A visible vertex is an odd prime with positive rate
b_v=lim log₂ v/a and fixed exponent e_v. Its full rate is H_v=e_v b_v.
A source is a prime power P=p^f exactly dividing n with positive
full rate and base rate zero. This includes 2^a. Put an edge from
a row to v when v divides the row's full power plus one. Only
visible vertices are used after a source.

**Proposed conclusion.** Suppose Σ_visible H_v is finite, as happens
when log n=O(a). If a visible prime q is reached from 2^a and belongs to K, then
every visible ancestor of q, including q, is reached from 2^a in
finitely many steps. Every such ancestor is a polynomial with
nonzero constant term on some binary subdivision. No other source
can feed q, even indirectly. This needs no tightness, roughness or
parity condition on a. The same holds with any one source P in
place of 2^a, using subdivisions of P.

## No return to K after an exit

A path from a source to a visible vertex in K stays inside K.
Indeed, a first visible vertex outside K on the path is in P₀ of
Mixed9, because its valuation detects the preceding shift in K.
At any subsequent level start at Y in P_j and use the family A_Y
of Mixed9. Every visible successor in F_{j+1} is represented by
a nonconstant polynomial in Y over k by (3) there, applied to
the current polynomial shift. Thus it remains transcendental
over F_j and the same argument repeats. Any other successor
is in P_{j+1}, since its valuation detects that shift in F_{j+1}.
Induction over the finite path proves the assertion. This argument
does not use Δ=0 or disjointness between different families.

## Separation of sources

By the Laurent-width argument of [Rotation9](Rotation9.md), such
a path in K from P=p^f consists entirely of polynomials in
p^floor(f/N) over k, with nonzero constant term, for suitable
fixed N per vertex. Indeed the primitive coordinate in the
direction of P differs from p^floor(f/N) by a small factor since
log p=o(a). Tightness there was used to enter K, which here is
already known on this path. Two different sources P and P'
are algebraically independent over k by the torus input, since
they have disjoint prime supports and positive full rates, so
no nontrivial monomial is small. A common visible descendant
in K would be transcendental over k and algebraic over each
single source, which would contradict this independence.

## What an extra supplier would force

Call a visible vertex reached when there is a finite visible
path to it from some source. Take an edge z→q from an unreached
vertex into the reached set, of weight ε=m_zq b_q>0, where m_uv
counts the copies paid by u to v. All ancestors of z are unreached.
Every incoming list at such a vertex v is complete and finite:
there are at most e_v suppliers, and each has full rate at least
b_v. Full powers are uniformly O(a) in logarithm by the abc input
of Mixed9. Thus a supplier of zero base rate is a source, impossible.
Extracting the at most e_v suppliers along the ultrafilter therefore
gives only visible vertices. On the ancestry A of z, including z,

    Σ_{u∈A} m_uv b_v = H_v,
    Σ_{v∈A} m_uv b_v ≤ H_u − ε [u=z].

Consequently Σ_A H_u is infinite. This proves the claimed exclusion
under summability, since a backwards path into a reached q cannot
cross this cut. Every reached ancestor then comes from the same
source by separation, and stays in K by no return.

Without summability, [Backwards5](Backwards5.md) applies directly
to the displayed inequalities with the leak ε at z in place of
a binary payment. For R the radical rate and W_L the number of
simple backward paths from z of length L, this gives

    W_L ≥ (ε L/(2R))^L,       W_L^(1/L)/L → ∞.

Indeed the only arithmetic needed after those inequalities is
the repeated-copy bound by abc. In particular bounded incoming
degree on the unreached vertices alone suffices instead of
summability. Another sufficient condition is Σ_{unreached} H_v
finite, placing no restriction on the total reached height.

## All visible factors of one missing mark have the same exponent

Assume one of the sufficient conditions above so there is no
edge from an unreached vertex into the reached set. Let M be
a polynomial in a subdivision of P, with small coefficients,
nonzero constant term and irreducible on every fixed refinement.
Suppose M divides a source shift P+1 or a shift of a reached
K-prime on the P-line as a polynomial, up to small scalars.
This includes each persistent first or later missing mark in
[Diffuse16](Diffuse16.md).

**Every visible prime dividing M has the same list of suppliers,
with the same number of copies from each, hence the same exponent.**
Each supplier is either P or a reached K-prime on the P-line.
This holds even if none of these visible factors belongs to K.

Indeed such a prime q is reached and detects K. Any reached
supplier outside K lies in a family A_Y at some level as above.
Its shift is a polynomial in Y with nonzero constant term.
By the old-support exclusion in Mixed9, applied to each reduced
factor, that shift cannot share q with M in K. Any remaining
supplier is a source or a reached K-prime. Its shift therefore
lies on a single source line. A different source is impossible:
mark the two independent source lines at their axes and the
reduced zeros of the respective polynomials. The axes cost
o(a) and the overlap at q contradicts the marked product bound.

On a common P subdivision the supplier shift S now has an exact
factorisation S=M^m G with gcd(M,G)=1 by persistence. The
resultant is small and nonzero. The squarefree marked-line
estimate gives ν_q(M)=1 for each visible factor, since total
repetition costs o(a). Thus ν_q(S)=m simultaneously for every
visible q dividing M. A fixed visible q has a finite full list
of suppliers as above, and the same comparison in the reverse
direction shows that no other visible q on the mark can have
an additional supplier. Unitary perfection proves the assertion.

## Consequence for simultaneous repeated quadratic factors

For the odd exponents a of OddChain13 take any finite collection
of distinct quadratic marks X²−X+C with C even from the odd
chains, including their first missing quadratics. Suppose each
has some visible prime factor, and let E_j denote the common
exponent just proved, w_j its quadratic rate (indices here
enumerate marks, so rates can repeat). Then

    Σ_j E_j w_j ≤ Σ_{reached binary K-primes u, e_u odd} b_u.

In fact the binary shift cannot supply a mark, since its roots
are units of absolute value one whereas the quadratic roots
have modulus √C. On a common subdivision each odd supplier u
is a polynomial. Modulo the marked quadratic its value is a
root of unity by polynomial divisibility. By the even-C argument
of [Supplier14](Supplier14.md) only ±1 are possible, forcing
−1 and odd e_u. Its multiplicity in u^e_u+1 is exactly that
in u+1 by simple factorisation at −1. All the marked quadratics
are coprime by OddChain13. Thus one can charge their complete
multiplicities against the degree of u+1, giving the inequality.
The same result holds for the supremum of finite selections.
A single visible factor, however small its positive rate, forces
the cost for the entire quadratic. Marks with only diffuse factors
and limits with an uncontrolled unreached ancestry remain open.

## Parity of suppliers for arbitrary odd a

Suppose a is odd, with none of the roughness or divisibility
conditions of OddChain13. Under the same no-entry assumption
as above, **every odd supplier of any visible seed has odd
exponent**. Here a seed is a prime dividing 2^a+1. In particular
for log n=O(a) the logarithm of the largest seed receiving even
one payment from an odd base of even exponent is o(a), using
zero if none exists. The statement concerns the supplier's
exponent, not the seed's own exponent.

In fact the preceding proof that suppliers are on the P-line
uses no persistence at all for this part. Apply it directly
to P+1 for P=2^a. For an odd supplier u write u=F(T) with
T=2^floor(a/N) and r=a mod N. At the visible common prime the
resultant forces a common algebraic root β of

    2^r T^N+1,             F(T)^e_u+1.

This can be checked after rational specialisation on the
ultrafilter, since degrees are fixed and coefficients small.
Even e_u would put a square root of −1 in ℚ(β).

Write N=2^h m with m odd. For h=0, β is a negative real
rational power of two times an m-th root of unity. Over
E=ℚ(μ_m) the real radical has odd degree (remove gcd(m,r)
and use the valuation at two, unramified in E). Hence i is
excluded since E is unramified at two. This includes r=0.
For h>0 we have r odd. Put g=gcd(m,r), d=N/g and
M=ℚ(μ_∞). Then β^(d/2) is a square root of an odd-order
root of unity times −2^(−r/g), since (2^(r/g)β^d)^g=−1.
Consequently

    E(β^(d/2)) = E(√−2).

Over M the Galois group of M(β) acts by rotations, of order
l dividing d/2. Hence β^l belongs to M. Removing a root of
unity yields 2^(−lr/N) in M. Its reduced denominator in the
exponent is at most two: otherwise Bézout gives 2^(1/D)
with D>2 in an abelian extension, impossible by Eisenstein
and the nonnormality of the real field it generates. Thus
d/2 divides l. Since [E(β):E(√−2)]≤d/2, equality of these
degrees gives E(β)∩M=E(√−2). This intersection excludes i:
over a dyadic completion of E the quadratic classes of −1
and −2 differ by odd valuation and i is ramified. This proves
the parity assertion.

More precisely the roots of unity of ℚ(β) have order dividing
2g where g=gcd(N,r) also when h=0. Indeed replace E throughout
by ℚ(μ_g), which still contains 2^(r/g)β^(N/g). For h=0
the same rotation argument gives degree d over M, since d
is odd, and intersection E. For h>0 the intersection lies
in ℚ(μ_{8g}) and excludes i. Therefore the order of u modulo
the visible seed divides 2g: select the cyclotomic factor of
u^e_u+1 hit by the seed before taking the resultant. In
particular its odd part divides a. Thus each such payment
already occurs in u^gcd(a,e_u)+1, with the same multiplicity
by lifting, since the visible prime exceeds e_u.
