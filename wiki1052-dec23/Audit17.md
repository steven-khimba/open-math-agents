# Two supplier charges from an arbitrary restart

Under the conditional hypotheses of [Diffuse16](Diffuse16.md), write
c=c(Δ) for its subset sum and let i be the first omitted index of
that sum. Take the extra terms below as zero if no index is omitted.
Then

    R ≥ 4−3c + 2w_i + (8/9) 1_{i+1 omitted} w_(i+1),
    R ≥ (448/81)(1−c)+c.                                             (1)

Thus **tightness implies R≥448/81**, and Δ<2/9 implies R≥421/81.
The new step reduces the possible one-pair loss in [Audit16](Audit16.md).
This assumes the earlier height and field inputs and is not a
finiteness result.

## Audit of the diffuse argument

I found no contradiction in Diffuse16. In particular its return
lemma needs no tightness. If a positive-rate odd supplier u divides
a counted binary polynomial, that mark covers the u-axis on the
product of the binary and supplier lines. The target's own mark
covers an additional positive rate of u^e+1. The contradiction
uses the reduced union on the binary line, so that one need not
assume those binary marks disjoint in this argument. The
earlier-initial-mark test also works for an even C. At the two
dyadic places the two roots have different orders and hence no
odd power can be real. The first cubed trace 1−3C divides all
the subsequent cubed traces and cannot divide one.

Use the enlarged bad set in the restart section of Diffuse16.
The selected missing marks of the added types are disjoint by
[Audit14](Audit14.md) and have full radical. Their combined
starting weight T is at most c. Count just the initial mark at
each bad index. In the rest of the proof i temporarily denotes
the first **good** index. Earlier initial marks cannot contain
either supplier used below by the preceding return argument.

The proof of Audit16 through the initial two indices can now
be used at i and i+1 whenever both are good. The prime which
realises a required child exists by the enlarged bad-set rule.
For the extra shift itself the marked line gives its degree rate
whether or not any visible prime divides it. An overlap with a
supplier puts that supplier in the initial field by the return
lemma, enough for all one-variable arguments. In particular a
persistent polynomial containing that supplier necessarily
gives it the whole rate. The same applies to the order-eight
and two-step comparisons in Audit16. For h_i=4,l_i=0 the
9w_i estimate in Diffuse16 pays even the new targets since
6+5/3+4/6<9. Its disjointness with earlier marks is justified
there. Even the full tail of subsequent targets is covered by this estimate.

If i+1 is bad use just the single restart of Diffuse16, giving
6w_i plus 4w_j at each later good index. If i+1 is good aim
for 6w_i, 5w_(i+1) and 4w_j at all later good indices, besides
the initial marks of bad indices. Write l_j for the number of
odd steps preceding the first even prime, h_j for the 2-part of
its exponent, and P_j for its first even shift numerator.

## Where a loss could occur

By Audit16 the targets hold except possibly when P_i and P_(i+1)
are both disjoint split quartics. Both pairs were then kept at
both indices. There is only one possible loss, at a later split
where both Gaussian pairs are already occupied by earlier marks.
Here is the precise reduction for that case. Process later
indices in order, transporting all earlier retained pairs as in
[Matching15](Matching15.md). A pair remains occupied if and only
if raising it to the relevant power of three gives a retained
earlier pair. Cube roots in the Gaussian field are unique if they
exist. At a single hit take the unoccupied pair, and at no hit
take a noncube pair. The transported set has size at most two,
and after a double hit its size is at most one forever.

A double hit at j≥i+3 costs at most w_(i+3)=w_(i+1)/9,
within the stated allowance. It remains to recover a double hit
at j=i+2. Its two pairs necessarily come one from each earlier
split, since the non-simultaneous-cubes lemma gives at most one
surviving preimage from each. If l_j≥3, even a double hit leaves at least 4w_j on the odd
chain and the proof is complete. Otherwise l_j=2. Use an extra
odd supplier u_j of the first even prime q_j. It has rate ≥w_j.
It is outside the odd chain and the first even shift at j by
Supplier14 and Five14. We now exclude every earlier overlap.
This is the only new supplier needed, since the initial pair of
starts were disjoint in the case under review.

## Collision exclusion across any gap

Use Y for the blocked variable and Q(Y)=Y²−Y+C for q_j.
Write q_j=Q(Y)/B. Here C is even, C≤B and C≡1 modulo three.
The split gives 3|4C−1 and in fact 9|4C−1, since the Gaussian
square 1−4C+4Bi has both coefficients divisible by three.
An earlier variable is Y^s with s=3^d, d≥1.

If u_j divides a polynomial of an earlier split start it belongs
to the initial field by the return lemma. Thus on some fixed
subdivision Y=c₀T₀^N, c₀=2^b, the prime is an irreducible
polynomial f(T₀) up to scaling, of degree ≥2N and satisfying

    f(T₀) ≡ −1 modulo Q(c₀T₀^N).

Here and below f includes the small scalar giving its actual
value. Use Supplier14 and the corrected subdivision argument of
Audit16. An earlier odd-chain mark is persistent and gives a
nonconstant remainder on Q by the cubed-trace calculation above,
which is unaffected by changing the additive constant. Hence
only earlier retained Gaussian pairs need attention.

For one such pair let z be a nonreal Gaussian root. The earlier
pair's polynomial in the current variable is the norm from ℚ(i)
of Y^s−z, where i in this field notation denotes the imaginary
unit. If z reduces to zero at two, the two distinct valuation
branches of Q exclude f as in Audit16. In detail the roots of f
all have order (ν₂(z)/s−b)/N. At a lift of the unit root of Q
every linear factor has order −b/N, and at the other lift each
has strictly larger order. The two values cannot both be −1.

If z is a dyadic unit and does not have a Gaussian cube
root, Y^s−z is irreducible over ℚ(i). Its rational norm thus
has degree 2s and is irreducible since z recovers i. It cannot
take a real value at a root β of Q. Indeed β^s is nonreal
and its trace is odd by reduction at two, unlike the even
trace of z. The unit-case subdivision test of Audit16 still
works. A root ρ of Y^s−z has norm z to ℚ(i), excluding a
cube. Its field has dyadic ramification index two by simple
lifting of odd roots of units over ℚ₂(i) in unramified
extensions. Thus the same two possible subdivision shapes
in Audit16 force the original norm polynomial to be constant
modulo Q, impossible.

If z is a dyadic unit and a Gaussian cube, it has the full
s-th preimage γ in the blocked quartic. Indeed the earlier
split has at most one cubical conjugate pair and it must be
the pair with this full preimage. Thus z=γ^s. Apart from
the linear factor Y−γ, the factors of Y^s−z over ℚ(i) are

    Y^(2r) + γ^r Y^r + γ^(2r),      r=1,3,…,s/3

with r running over powers of three. Each root γξ with ξ of
order 3r recovers i by raising to s and then recovers ξ. The
degree is 4r over the rationals. Such a root is not a cube
in ℚ(i,ξ). Indeed if γ is
a noncube in ℚ(i), it cannot acquire a cube root in any
cyclotomic field. A cube root would generate a degree-three
nonnormal extension over ℚ(i), whereas cyclotomic extensions
are abelian. A cube root of γξ would likewise yield one of
γ after adjoining higher roots of unity. If γ is a cube then
ξ is not a cube in ℚ(i,ξ), which lacks the next 3-power
roots of unity. This proves the noncube assertion in all
cases. The dyadic ramification index is still two. Thus
the same two subdivision shapes again force the rational
norm factor to take a real value at β. For the linear
Gaussian factor the rational norm is quadratic so the
supplier degree bound alone forces the whole factor.

For the linear factor and r=1 the contradiction is precisely
the two coefficient checks of Audit16, using that γ really
lies on the blocked quartic. For r≥3 put A=β^r and G=γ^r.
The evaluation is the product

    (A²+GA+G²)(A²+conj(G)A+conj(G)²).

Both A and its conjugate agree with −1 modulo nine locally,
since ν₃(β+1)≥1 by 9|4C−1. Also γ and its conjugate reduce
to −1 modulo three by the split equation and 3|B, so G and
its conjugate agree with −1 modulo nine. The divided difference
of the product at A and its conjugate is −18 modulo 27:
each quadratic evaluates to 3 modulo nine, and its divided
difference is −3 modulo nine. Thus the evaluations differ,
as A is nonreal. This excludes every earlier overlap.

## Joint supplier count

In the double-hit case j=i+2 there is at most one further
charge, the extra supplier at i. If the two suppliers coincide
both split targets have even constants so the joint argument
of Audit16 gives their combined rate, with the return lemma
if necessary. For an overlap of just one charge with a later
mark, use the single-supplier surplus comparisons of Audit15
at the corresponding relative index. If both charges meet a
later child shift at t>j then 2H≥3^(t−i)+3^(t−j) in units
w_t. The right side is ten times an odd power of three and
is never a power of two, so the count 3+2H pays both charges
and 4w_t.

Neither supplier can meet a later first-even shift of 2-part
h≥4. By the unrestricted final h≥4 theorem of [Graph15](Graph15.md)
this mark persists on subdivisions, so a supplier dividing it
would be its full polynomial up to a scalar. Its reduction
modulo the earlier target's quadratic Q(Z^s), s>1 a power of
three in the later variable Z, must be constant by Supplier14,
since the earlier constant is even. This is impossible modulo
two. Use the monic integral representative of the later shift.
Apart from a constant its reduction is Z^(2h)+Z^h. The reduced
target has roots zero and every s-th root of unity. At zero the
displayed sum vanishes but at a primitive s-th root it does not.
Testing constancy modulo two is legitimate because division by
the monic target leaves integral coefficients. Smaller first
shifts, split or not, and odd-chain primes have insufficient rate
for either overlap. This completes the count at the double hit.

## Passing to the diffuse budget

The resulting bound is 4−3T plus 2w_i and, if i+1 is good,
at least (8/9)w_(i+1). For i+1 bad, the total good weight
is at most (7/6)w_i. Otherwise it is at most (3/2)w_i.
These estimates give the second inequality in (1), since

    4+(2+8/27)·2/3 = 448/81.

The bonus in the first inequality cannot increase when the bad
subset sum increases. The first omitted index can only move
later or stay fixed, and in the latter case its next digit
can only change from omitted to included if it changes at all.
Thus replace T by c. If all starts are bad the trivial bound
R≥1 suffices. For Δ<2/9 the first two indices are omitted
and c≤1/9, giving the stated threshold.

This proof does not assert that every later double hit can be
repaired. For an intermediate single hit a transported branch
can disappear, while the other pair at that intermediate split
survives. An older Gaussian cube may then have only a partial
preimage at the final blocked index. The r=1 calculation above
uses a genuine root of the blocked quartic and cannot simply
be reused for that partial preimage. This is why the possible
loss w_(i+3) is retained.
