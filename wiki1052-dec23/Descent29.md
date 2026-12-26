# The adjacent norm is never a square

Let ζ be a primitive sixth root of unity. For every positive integer
D≡1 modulo three and every positive square L divisible by 16,

    1+L−2DLζ is not a square in ℚ(ζ).

In particular this excludes the entire adjacent obstruction of
[Local26](Local26.md) with L=(4J)^H for every positive integer J
and every even H≥2. It does not require the prime support of J
or D, the full extension square, or a conjectural height bound.

The proof uses the descent found for the different side test in
[Binary29](Binary29.md). The opposite parities here change its
terminal point. The fact that L is a square then gives a trace
obstruction along the reverse recurrence.

## From the square to a pair of integers

A square root would be integral, hence r+sζ for integers r,s.
Choose r>0. Then

    r²−s²=1+L,      s(2r+s)=−2DL.

Thus r>|s| and s<0. Modulo eight r is odd and 4 divides s.
It follows that ν₂(2r+s)=1 and ν₂(s)=ν₂(DL). Set

    k=r+s,     w=r−s,     kw=1+L,     (w−k)(w+3k)=8DL.

Each odd prime of L divides exactly one of w+3k and w−k,
since it cannot divide k. Put its entire power in A in the
first case and in 4B in the second. Put the entire two-part of
L in 4B. Thus L=4AB, A is an odd square, and B is an even
square divisible by four. In particular

    m=(w+3k)/(4A),         n=(w−k)/(4B)

are positive integers with m odd and n even, since w−k is
divisible by twice the two-part of L. They satisfy

    mn=2D≡−1 mod 3,    k=mA−nB>0,    k(mA+3nB)=4AB+1.          (1)

## Descent to the boundary

Keep m,n fixed. Require A positive odd, B positive even and
(1), without square restrictions during descent. Set

    x=A−nk,      y=mk−B,       z=4mx−k.

Expansion of (1) gives

    4Bx=k²−1,     4Ay=3k²+1,     mx+ny=k,
    4xy=kz+1,     3k−z=4ny.

Since x is odd it cannot vanish, so k>1. Both x,y are positive
odd and z is positive odd. Define

    A'=3x−nz,       B'=(mz−y)/3,        k'=mA'−nB'.

Indeed mz−y≡m²x−mk−y=−(mn+1)y≡0 modulo three. Here A' is
odd and B' even. Using the displayed identities gives

    4yA'=z²+3,         12xB'=z²−1,
    mA'+3nB'=z,        k'z=4A'B'+1,
    k'=k−Tz,           T=(4mn−2)/3.

For example, the product identity follows by substituting
3k'=4mA'−z and mz=3B'+y. Thus A'>0, B'≥0 and 0<k'<k.
Strict descent must end at B'=0, where z=1 and (1) forces
m=A'=k'=1. Since m never changes, m=1 throughout.

## A square cannot occur on the return

Now T=(4n−2)/3≡2 modulo four. With m=1 we have
B=((n−1)A+x)/n². The descent sends (A,x) to

    (A−3Tx, (1+3T²)x−TA).

Its inverse matrix is

    M = [[1+3T², 3T], [T, 1]].

Consequently the original pair occurs at some j≥1 in
(A_j,x_j)ᵗ=M^j(1,1−n)ᵗ. Write B_j=((n−1)A_j+x_j)/n².
Then B₀=0 and B₁=T. By determinant one and trace P=2+3T²,

    B_j=T U_j,    U₀=0,    U₁=1,    U_{j+2}=P U_{j+1}−U_j.

As P is even, U_j has the parity of j. Since 4 divides B_j,
j is even. Write j=2^s r with r odd and s≥1. For V_i=tr(M^i)
we have V₀=2, V₁=P and the same recurrence. The two eigenvalues
are reciprocal, giving

    U_{2i}=U_i V_i,      V_{2i}=V_i²−2,
    V_i²−(P²−4)U_i²=4.

As P≡−2 modulo eight, V_i≡2(−1)^i modulo eight by induction.
Hence V_r/2 is positive and three modulo four. Some odd prime
p≡3 modulo four divides it to an odd power. But

    B_j=T U_r V_r V_{2r} ⋯ V_{2^(s−1)r}.

That prime cannot divide T because V_r≡2 modulo T by recurrence.
It cannot divide U_r by the product identity with right side four.
Nor can it divide any subsequent trace, which modulo p is first
−2 and then always 2. Thus p has odd valuation in B_j,
contradicting that the original B is square. This proves the theorem.

## Application and scope

In the terminology of [Runs27](Runs27.md), the gap T₋ Q T₊
now passes at the adjacent T₋ for all admissible cofactors.
Indeed V^H=2Dζ−1 has full degree by the uniformiser test at
three, and the norm of 1−4JV is exactly the excluded number.
The discriminant is −3 times that element before taking the
norm, and −3 is square in the base field. This includes the
seed. Together with Local26 this passes the endpoint after
any Orders18 prefix ending in Q, regardless of earlier T₋ steps.
The conditional finiteness argument of Orders19 is no longer
needed for the initial single gap. Global prime accounting still
uses the earlier field and height inputs.

A T₊ before Q has a different critical value. This argument
does not remove all obstructions involving that map, and does
not prove unrestricted finiteness.

More generally add every single Q gap after T₋ to the allowed
gaps of Runs27. All earlier critical values still agree at
the input of T₋ and hence at its output and after Q. When
testing T₊ after this gap, the last intervening map for any
earlier quadratic is T₋, so the two-embedding argument of
Local26 applies. For T₋ as endpoint the full norm works.
This proves the enlarged rule by the same backwards induction.
The T₊ Q T and T₊ Q₂ Q T₊ gaps are still outside this rule.

[Exact controls](descent29.py) and [output](descent29.log) cover
4,848 recurrence and descent instances, 2,424 trace obstructions
and 213,260 factor pairs for L=(4h)² with 1≤h≤50,000.
The direct check enumerates all positive D for each such L
by solving for D from the two factors. The proof above has
no cutoff.
