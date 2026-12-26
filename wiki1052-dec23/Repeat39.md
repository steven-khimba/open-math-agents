# A bounded matching permits only boundedly many paid heads with repeated ends

**Conditional claim.** In a unitary perfect number use the maximal
odd chains of [lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
For a chain write x for its head, h for the number of steps and

    y=p^e=1+2^h(x−1),       s=x+1,       t=ν₂(s).

The head is paid if s/2 is composite. Connect each paid head to
every odd prime dividing s. If the maximum cardinality of a
matching is at most M, the number of paid heads with e≥2 is
bounded in terms of M alone.

More generally, apart from a bounded number of exceptional heads
with unrestricted outputs, it suffices that all paid heads under
consideration send their odd payments to a bounded number of
primes, which may vary with the solution. Indeed the endpoints of
a maximal matching cover every edge. Delete its at most M heads
and the other heads use at most M odd primes.

The inputs are [rational abc](ArtinForest.md#inputs-and-provenance)
and the truncated Vojta and finite-cover inputs of
[PrefixTorus](PrefixTorus.md), including the Laurent and model
arguments there. This is a written conditional proof. It makes
no assumption on the number of targets of an exceptional head.
It does not bound the number of paid heads ending at simple primes
or the lengths of free paths. All logs are binary.

## Normalising by one moving target

The heads with s a power of two and e≥2 already have bounded ends
by the [local argument of FixedSupport36](FixedSupport36.md#a-local-application-of-abc)
with empty odd support. For the other nonexceptional heads let Q
be the largest odd prime dividing s. Uniformly for e≥2,

    log y ≪_M log Q.                                                  (1)

Here are details to allow Q to vary. If (1) fails take a sequence
with log Q=o(log y). Then log rad(s)≤1+M log Q=o(log y).
By lifting, 2^h≤e(p+1). Apply abc to

    p^e+(2^{h+1}−1)=2^h s.

If e tends to infinity, log p and h are o(log y), so both the
log radical of the equation and the log of its common divisor
are o(log y), impossible. Otherwise pass to fixed e. Now p>Q
eventually, so there is no common divisor. Hence
e log p≤log p+h+o(log p), forcing e=2 and h/log p→1.
Since 2^{h+1} divides p²−1, write p=2^h d+σ with σ=±1,
log d=o(h). Then

    s=2^h d²+2(σd+1).                                                (2)

The last term cannot vanish since that would give p=x, repeating
a base in two full blocks. The log gcd and log radical in (2)
are o(h), contradicting abc again, moving a negative term across
the equality if necessary. This proves (1).

Suppose now that unboundedly many nonexceptional paid heads end
at repeated powers. Discard the at most M rows whose end base
is one of the allowed odd targets. In each example group the
remaining rows by their largest target Q. Choose the largest
group by count, as there are at most M choices.
Pass to a sequence with this count tending to infinity. By (1)
and distinctness of the end primes, Q tends to infinity. Put
A=log Q. All these ends have log between A and O_M(A), since
s≥2Q. Use one nonprincipal ultrafilter and the fields L,k,U,K
of [SpineFields](SpineFields.md) at scale A. Thus L consists of
rational sequences of height O(A), k those of height o(A), U the
nonzero elements with log radical o(A), counting denominators,
and K=k(U). Write ρ for the limiting log absolute value divided
by A.

Index the at most M odd target primes ≤Q in increasing order and
fix their number along the ultrafilter. Each of positive rate has
bounded multiplicity in s by (1). Thus a subfamily still of
unbounded size has a common product V of the positive-rate
payments, including Q. This uses finitely many multiplicity
vectors, with their bounds fixed along this ultrafilter.
All remaining odd factors together have log radical o(A), though
their total log size may have positive rate. We retain this rate
throughout.

Order the rows of this subfamily by decreasing exponent, breaking
ties by base. Use each fixed index i as a sequence along the
ultrafilter. Every finite list is realised simultaneously with
distinct end primes. Write

    p_i^{e_i}=B_i V−C_i,      B_i=2^{h_i+t_i}u_i∈U,
    C_i=2^{h_i+1}−1∈K,        s_i=2^{t_i}u_i V,                       (3)

where u_i is odd and consists only of the zero-rate targets.

At most one of these rows can have exponent tending to infinity.
Indeed two such rows would have y_i,y_j∈U. Subtraction gives

    B_j y_i − B_i y_j = B_i C_j − B_j C_i.

This is impossible by [PrefixTorus §3](PrefixTorus.md#3-separating-rates).
In a common Laurent representation the monomial B_j y_i has
a class modulo k* distinct from every other displayed term
after expanding the C's. Its full p_i-valuation contributes
log weight at least A, whereas every other term has zero
p_i-valuation by the discarded rows and distinct bases. The
log height of their quotient is therefore at least A, even if
p_i itself has rate zero. Distinct monomial classes are linearly
independent over k by that lemma. Since the rows were sorted,
the second exponent is bounded along the ultrafilter. After
omitting the first row and passing to an infinite subset of
indices we may take e_i=e fixed throughout. In particular

    b_i=ρ(p_i) ≥ 1/e,      κ_i=lim h_i/A ≤ b_i,      α_i=ρ(B_i)≥κ_i,
    e b_i=α_i+ρ(V),         ρ(V)≥1.                                 (4)

The upper bound on κ_i uses lifting. For the last equality use
y_i=2^{h_i}s_i−C_i and s_i≥2Q. The b_i are uniformly bounded.

## The transcendental case

Suppose V is transcendental over K. Fix one index j and any
finite set I of other indices. Then p_j is transcendental over K,
and all p_i in I are algebraic over K(p_j). Differentiate over K
using D=∂/∂log p_j. By (3),

    D p_i = (B_i/B_j) p_j^e / p_i^{e−1}.                            (5)

Its order at the moving prime p_i is 1−e. We claim that

    Σ_{i∈I} (e−1)b_i ≤ b_j.                                         (6)

Use the [model argument of SpineFields](SpineFields.md#detection-at-a-large-prime).
For this fixed finite list take all U entries needed in the
coefficients of (3), a transcendence basis w of their field
over k chosen among those entries, and all small coefficients
needed to witness the dependences. Let z be a transcendence
basis of that finite coefficient field over the rationals.
Work on a smooth projective model of the resulting finite
extension of the rational function field in z,w,p_j, resolving
all p_i as maps to projective lines. Use the reduced inverse
boundary of the coordinate zeros and poles of z,w,p_j alone,
resolved to normal crossings. Denote it by Δ.

The wedge ω of dlog of z,w,p_j is a nonzero log canonical
section. Its zero divisor E as such a section is effective.
The truncated Vojta inequality at generic rational points
on this fixed model gives

    h(E)=h(K_model+Δ)+O(1) ≤ N¹(Δ)+o(A) ≤ log p_j+o(A).

Here all ample heights are O(A) by rational expressions, and
the coordinate supports except for p_j cost o(A). The count
of that last coordinate is just log p_j, by primality.
All normalised estimates are taken after fixing the finite list.

At p_i the reduction misses Δ, since the total log support
of z,w is negligible and p_i differs from p_j. It is a good
place for the fixed model eventually. Replace dlog p_j in ω
by dp_i. The resulting top form is regular at the reduction:
the other coordinates are units and p_i reduces to zero as
a resolved map. The ratio to ω is D p_i, since the restricted
derivation fixes z,w and extends uniquely through the algebraic
extension. By (5), the order of the old form at the evaluated
point is at least e−1 in a regular local frame. Thus the local
height of E is at least (e−1)log p_i. Summing over the distinct
primes and using the lower bounds at all other places proves
(6). This contradicts arbitrarily large I by (4).

## Laurent comparison

Now V is algebraic over K. By [PrefixTorus §§2–4](PrefixTorus.md),
each of the positive integers V,p_i, being algebraic over K,
admits a finite Laurent representation by members of U.
As in [Spine33](Spine33.md#the-top-of-each-infinite-path-is-transcendental-over-k)
replace each collected term c by c T^{ρ(c)} and combine equal
rates. For integral values the local estimate of §4 bounds
each collected term's log denominator by o(A), so the powers
are nonnegative. Rate separation gives the correct degree,
positive leading coefficient and compatibility with all fixed
finite systems of identities. Use letters V(T),P_i(T) for
these finite sums over the ordered sequence field. In particular

    P_i^e = B_i T^{α_i} V(T) − C_i(T),
    C_i(T) = 2^{h_i+1} T^{κ_i} − 1,      deg P_i=b_i.               (7)

This uses real rates even on the potentially large u_i. In
particular no assumption that u_i∈k is made.

At most one P_i has zero constant coefficient. Indeed for
κ_i>0 the right side has constant 1. For κ_i=0 and α_i>0
its constant is −C_i, nonzero. If two vanish with α_i=0 then
C_i/B_i=V(0) for both, since κ_i=0 as well. At T=1 this makes
p_i^e/B_i identical for both, impossible at p_i. Discard that
possible index.

Consider two indices with b_j≥b_i and put δ=b_j−b_i.
In the real closure of the coefficient field take c>0 with
c^e=B_j/B_i. By (4) and (7),

    P_j^e − (c T^δ P_i)^e = c^e T^{eδ} C_i(T) − C_j(T).             (8)

Neither side vanishes identically since at T=1 equality of
the powers would again give p_j^e/B_j=p_i^e/B_i.
The two leading coefficients on the left before subtraction
are equal, by (7). Factor the difference of powers. The sum
of the e products of degree (e−1)b_j has positive leading
coefficient. Consequently

    deg(P_j−c T^δ P_i)
      ≤ max(κ_j−(e−1)b_j, κ_i−(e−1)b_i+δ).                          (9)

The left side is nonnegative. If e≥3, choose two b's within
distance less than 1/e by boundedness and infinitude.
Both terms on the right are then negative by (4), impossible.
It remains to consider squares.

## Squares below the lifting bound

Suppose infinitely many indices have κ_i<b_i. Equal b's among
them contradict (9) with δ=0. Only finitely many can have
κ_i≤1/4, since b_i≥1/2 and two of those with δ<1/4 would
also contradict (9). Thus take three indices with strictly
increasing b's in an interval of length less than 1/4, all with

    1/4 < κ_i < b_i.

Apply (9) to any ordered pair i,j from these three with b_i<b_j.
It gives deg(P_j−c T^δ P_i)<δ. On the other hand P_j has
nonzero constant and no positive powers below κ_j: by (7)
its square has none there, and the least such power would
survive squaring. Since δ<κ_j the difference is exactly a
nonzero constant. Thus the left side of (8) has degree b_j.
As κ_j<b_j, the only way its right side can have that degree is

    κ_i+2δ=b_j,            or equivalently    b_j=2b_i−κ_i.

The smallest index in the ordering by b cannot have two
different larger b's. This excludes the triple.

## Squares at the lifting bound

Finally assume infinitely many indices have κ_i=b_i. For each
of them (2) holds with d_i>0 of log o(A) and sign σ_i fixed
along the ultrafilter. Also σ_i d_i+1≠0 and t_i=o(A), since
the second summand of (2) is nonzero of log absolute value
o(A) whereas the first is divisible by 2^{h_i}. Write
W_i=2^{t_i}u_i∈U, so s_i=W_i V. For two indices cross multiply
(2) using W_j s_i=W_i s_j. This is an identity of four terms
in U. The terms involving 2^{h_i} and 2^{h_j} have the same
rate ρ(W_i)+ρ(W_j)+ρ(V), and the other terms have rates
ρ(W_j) and ρ(W_i), strictly smaller. Hence the two highest
terms cancel exactly by [PrefixTorus §3](PrefixTorus.md#3-separating-rates).
The other two cancel as well. Dividing gives the same rational
number for all the simultaneous indices,

    2^{h_i} d_i² / (σ_i d_i+1).

There are at most four possible d_i for a fixed value of this
ratio. Indeed d_i and |σ_i d_i+1| are coprime. The odd part
of the reduced numerator in absolute value determines the odd
part of d_i and that of the denominator determines the odd
part of |σ_i d_i+1|. For d_i odd this fixes d_i. For d_i even
the whole absolute denominator is odd, so it fixes d_i up to
the choices given by d_i+1 and d_i−1. For a fixed sign and
d_i the ratio fixes h_i. Thus even a list of nine indices is
impossible: on a simultaneous specialisation there are at most
eight choices of (d_i,σ_i,h_i), and these determine the distinct
primes p_i. This finishes the proof.

## Scope of the matching consequence

After reinstating the at most M exceptional heads, all paid
heads with repeated ends are bounded in number. In the reversed
free-edge orientation of [Spine33](Spine33.md), every nontrivial
path starts at a repeated end with a paid head or at head 3.
Thus the number of such paths is bounded. An unbounded length
on one of them is still possible under the present argument.
In particular the conclusion of [Dynamic38](Dynamic38.md) for
bounded target sets does not follow here from the path count
alone.
