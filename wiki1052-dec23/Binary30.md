# Descent with an odd denominator

Let ζ be a primitive sixth root, N,t coprime positive integers,
N odd and 4|t. Suppose D is a positive integer congruent to
one modulo three. If

    N²+t²−2Dt²ζ is a square in ℚ(ζ),                               (1)

then N>1 and

    D ≤ N⁴.                                                        (2)

For any fixed N there are only finitely many pairs (t,D).
The bound (2) is elementary. The last finiteness assertion
uses Siegel's theorem. For L=(b/a)^H with H even and positive
coprime a,b, taking N=a^(H/2), t=b^(H/2) applies these results
to 1+L−2DLζ whenever 4|t.

A universal exclusion for *arbitrary* odd denominators would be
false. For N=13,t=4,D=13 the square root is 21−16ζ.
This example does not have the size and origin of the parameters
in the seed test below.

## The descent and its new boundary

Use [Descent29](Descent29.md). The square root is r+sζ with
r,s integers, r>|s| and s<0 after choosing its sign. We have

    r²−s²=N²+t²,       s(2r+s)=−2Dt².

As N²≡1 modulo eight, exactly the same two-adic and odd-prime
allocation works. In detail r is odd and 4|s, so ν₂(s)=ν₂(Dt²).
Set k=r+s, w=r−s. Each odd prime of t divides just one of
w−k and w+3k, since kw=N²+t² and gcd(N,t)=1.
Allocate the full powers from t² to 4B and A respectively,
putting the two-part in 4B. Thus A is an odd square, B an
even square, t²=4AB, and

    m=(w+3k)/(4A) odd,       n=(w−k)/(4B) even,        mn=2D,
    k=mA−nB>0,               k(mA+3nB)=4AB+N².                    (3)

In particular mn≡−1 modulo three. The case N=1 is excluded by
Descent29, so assume N>1.

Allow any positive odd A and positive even B during descent,
keeping m,n,N fixed and k>0. Define

    x=A−nk,      y=mk−B,      z=4mx−k.

Expansion gives

    4Bx=k²−N²,     4Ay=3k²+N²,     mx+ny=k,
    4xy=kz+N²,     3k−z=4ny.                                     (4)

The next values are

    A'=3x−nz,      B'=(mz−y)/3,     k'=mA'−nB'=k−Tz,
    T=(4mn−2)/3.

These are integral since mz−y≡−(mn+1)y modulo three.
The parities of A,B are preserved, and

    4yA'=z²+3N²,       12xB'=z²−N²,
    mA'+3nB'=z,        k'z=4A'B'+N².                              (5)

Here x,y are odd, y>0, and k,z are odd. If k>N and z>N
then A',B',k' are positive and k'<k. Iterate until one of
these inequalities fails.

### The boundary B'=0 is impossible

Suppose k>N and z=N. Then B'=0 and mA'=N. This time m need
not equal one. On the coordinates (A,x) the inverse descent is

    M = [[1+3T², 3T], [T, 1]].

This follows from A'=A−3Tx and x'=A'−nk'. Also
B=((mn−1)A+x)/n². Starting at the boundary with A₀=N/m,
B₀=0, we get B₁=m² T A₀=mNT by substitution. The determinant
of M is one and its trace is P=2+3T². Consequently

    B_j = mN T U_j,       U₀=0, U₁=1, U_{j+2}=P U_{j+1}−U_j.

There is an important primitivity point here. The original A,B
are coprime, and the inverse map on (A,B) is integral. Indeed
its first row is (1+3T²−3T(mn−1), 3n²T) by substituting for x.
The second row is (m²T, P−1−3T²+3T(mn−1)) by the computed
first entry and trace. Thus A₀ divides both original coordinates,
forcing A₀=1. Therefore m=N and B_j=N² T U_j. Since N is odd,
T has two-order one and B_j is an even square, j must be even.
The trace obstruction in [Descent29](Descent29.md#a-square-cannot-occur-on-the-return)
excludes a square T U_j. This also excludes the boundary z=N.

### The other boundaries bound D

If k≤N then k<N since 4Bx=k²−N² and x is odd. We have

    A≤(3k²+N²)/4≤N²,       B≤(N²−k²)/4≤N²/4,
    |x|≤N²/4,              y≤N².

Now n=(A−x)/k and m=(B+y)/k are both at most 5N²/4, giving
D=mn/2<N⁴.

Otherwise k>N, x>0 and z<N. If z<0 then k≤N² by (4).
Also m=(k+z)/(4x)≤N²/4, n=(3k−z)/(4y)≤k≤N²,
since z>−k. Again (2) follows.

Finally if 0<z<N then A'>0 and B'<0. By (5),

    0<mA'+n|B'|=k'≤N²/z≤N²,

giving both m,n≤N². This finishes the elementary bound.

## Fixed denominator

Taking the rational norm of (1) gives an integer square

    Z²=N⁴−2(D−1)N²t²+(4D²−2D+1)t⁴.

For each of the finitely many D allowed by (2), the quartic
has four simple roots. Indeed as a quadratic in t² it has
nonzero constant term and discriminant −12D²N⁴. Its smooth
projective model has genus one, so [Siegel's theorem on integral
points](https://arxiv.org/abs/0907.2097) gives only finitely
many integral t. This argument makes no assertion of an
effective height bound for those t.

## Application to Q T₊ Q T₊ after the seed

Use the notation of [Switch28](Switch28.md). The critical
output of the seed is 1/(4J₀). For the first Q of power h
and cofactor E, then T₊ of cofactor J, put

    X=(4J₀)^h+1,        Y=2E(4J₀)^h,
    a/b=(X²−XY+Y²)/(J Y²)       in lowest terms.

The last Q has power H and cofactor D. Full downstream degrees
are given by Switch28. A seed split requires (1) with
N=a^(H/2), t=b^(H/2). Indeed start with the square
1−4J₀U at the inverse seed output U, using that −3 is square
in ℚ(ζ). Norms through the first Q and T₊ give the square

    X²−XY+Y²−JY² V

where V^H=2Dζ−1. The final norm raises any common scalar
to the even power H. Thus (1) follows. Here 4|t since the
numerator is odd, and every prime of a is one modulo three.
To see the latter, divide X,Y first by their gcd. Their removed
gcd can leave no prime in a, since its square also divides
the denominator. The reduced norm has no prime three since
X≡Y≡−1 modulo three, and other primes have order six for
the ratio of the two arguments.

Consequently any split must satisfy

    D ≤ a^(2H).

For fixed h,H, bounded a forces **all four cofactors** bounded.
Indeed t and then b are bounded by the fixed-denominator result.
Writing g=gcd(X,Y)=gcd(X,2E), we have (Y/g)²|b by coprimality
of the reduced norm with Y/g. Since g|2E, this bounds (4J₀)^h
and therefore X and g. It follows that Y and E are bounded,
and then J is bounded by the displayed fraction. In a limiting
binary seed family this implies J₀=1 by the prime-order argument
in Fork28. The result leaves moving denominators and possible
bounded exceptional tuples unresolved.

There are two further square conditions. Both g and
gcd(J,(X²−XY+Y²)/g²) must be squares. Apply the unramified
inverse residue argument of [Binary28](Binary28.md#odd-cancellations-anywhere-in-the-word)
to X−Y W after the first Q and to the next norm displayed above.
There is no prime two or three in either cancellation. In particular
a differs from the primitive value of the binary quadratic form
only by a square factor.

## Checks

For odd 1≤m<40, even 2≤n≤40 with mn≡−1 modulo three, odd
1≤A≤49 and even 0≤B≤18, direct integer checks verified the
inverse matrix on both coordinate systems and the products in
(5) on 22,750 tuples, formally substituting k(mA+3nB)−4AB
for N². For odd 1≤N≤149 and multiples 4≤t≤400 of four with
gcd(N,t)=1, enumeration of all factor pairs kw=N²+t²
gave 49 positive integral D≡1 modulo three passing the square
test, all within (2). The example (13,4,13) is among them.
