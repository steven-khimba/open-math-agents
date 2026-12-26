# The sign of the adjacent square and a test at five

In the actual adjacent inversion of [Local26](Local26.md) put
L=(4J)^H. Thus H≥2 is a power of two, J,D are odd, and
D≡1 modulo three. If the quadratic splits, the following
necessary conditions hold without any height hypothesis.

* D≠1 for every H.
* For H≥4, D is composite and D≡1 modulo five. If D is a
  prime power it must be p^(4e) with e≥1, p≡1 modulo three,
  p≡±2 modulo five and p² dividing 1+L.
* For H=2 a prime D must be −1 or 2 modulo five.

The proof uses the actual cofactor conditions of [Orders18](Orders18.md).
In particular every prime of J divides a value of X²−X+1 and
differs from three, hence is 1 modulo three by order six.
Every prime of D divides an Hth power plus one and is odd,
hence is 1 modulo 2H. Thus 5∤J and also 5∤D when H≥4.

## Audit of the adjacent norm test

Use the positive-r choice of Local26. The integral root
Z=r+sζ has r²−s²=1+L and s(2r+s)=−2DL. Odd squares modulo
eight give r odd and 4|s. Then ν₂(2r+s)=1, so ν₂(s)=2H.
Writing v=r+s, w=r−s gives 0<v<w, vw=1+L. All odd
primes of L are allocated in full to exactly one of w−v and
w+3v, since a common such prime would divide v. The two-part
of w−v is 2^(2H+1). With L=AB as there, put

    n=(w−v)/(2A),       m=(w+3v)/(4B).

These are positive odd integers with mn=D. In particular

    v=mB−nA/2,     w=mB+3nA/2,     r=mB+nA/2,      s=−nA,
    4m²B²−3n²A²+4(mn−1)AB=4.                                    (1)

The last identity is just vw=1+AB. The bound B≥k+2v of
Local26 also follows from B=k+2nv. The inequality l<3v/2
uses B≥2v+1 in l=(3v²+1)/B, so is strict. Then A=4mv−l
exceeds 5v/2. If the odd prime powers allocated to A all
divide v−1, then A/2 divides v−1 since v≡1 modulo four.
This is impossible. The argument for at least two distinct
odd primes of J is sound. Rerunning [local26.py](local26.py)
matched the [recorded checks](local26.log).

## The lift fixes the sign

Let K=ℚ(ζ), V^H=2Dζ−1 and W=V^(H/2). Splitting requires
1−4JV to be a square in K(V), since −3 is already square.
The local uniformiser at three gives the full degree H.
Take the norm only to K(W). Then

    1−(4J)^(H/2) W

must be a square there. Write a root as U+T W with U,T in K.
Squaring and taking the norm to K gives

    U² = X₊ or X₋,      X±=(1±Z)/2,
    X₊ X₋ = (L/4)(2Dζ−1).                                        (2)

The sign cannot be chosen freely. In ℤ[ζ] the prime 2 is inert
since X²−X+1 is irreducible modulo two. Since r≡v≡1 modulo
four, X₊ reduces to 1 modulo two, and ν₂(X₋)=2H−2 by (2).
The unit X₋/2^(2H−2) has ζ coefficient −s/2^(2H−1), which
is 2 modulo four. Its reduction modulo two is 1, so a square
root would reduce to 1 and its square would be 1 modulo four.
This is impossible. Thus X₊ must be a square. The same unit
argument gives r≡1 modulo eight and therefore m≡1 modulo
eight, using B an odd square and 16|A.

At three the valuation of 2Dζ−1 is one in K, normalised
by the uniformiser √−3. Both X± are integral and their
product has valuation one, so X₊ must be a unit. Reducing
ζ to −1 gives Z≡w≡m modulo three since B≡1 modulo three.
Hence m≡1 and also n≡1 modulo three.

Writing a square root of X₊ as (X−Y√−3)/2 with X,Y rational
integers of equal parity, comparison gives 2XY=nA. Hence
X,Y are even, and after changing both signs if needed we get
positive integers x=X/2,y=Y/2 satisfying

    x²−3y²=(1+mB)/2,          8xy=nA.                               (3)

## The residue test

For H≥4 we have A=B=1 modulo five. Both m,n are nonzero
there. Equation (1) leaves only (2,3) and (3,2) modulo five.
Equation (3) leaves only (3,2). Thus neither factor equals
one. If both are powers of the same p, then p is ±2 modulo
five and both exponents are odd with sum divisible by four.
Since m≡1 modulo three this gives p≡1 modulo three. Both
v,w are divisible by p, so p² divides 1+L. This argument
does not rule out a common factor of m and n.

For H=2 each of A,B is ±1 modulo five. The following replay
checks both identities modulo five, allowing a zero factor
of D when H=2.

```python
for H in (2, 4):
    powers = {pow(t,H,5) for t in range(1,5)}
    squares = {((2*(x*x-3*y*y)-1)%5, (8*x*y)%5)
               for x in range(5) for y in range(5)}
    pairs = {(m,n) for m in range(5) for n in range(5)
             if H == 2 or m*n % 5
             if any((4*(m*B)**2-3*(n*A)**2+4*(m*n-1)*A*B-4)%5 == 0
                    and (m*B%5,n*A%5) in squares
                    for A in powers for B in powers)}
    print(H, sorted(pairs))
```

The outputs are

    2 [(0,0),(0,2),(0,3),(1,4),(2,1),(2,3),(3,2),(3,4),(4,1)]
    4 [(3,2)]

In particular (1,1) never occurs. When D is prime, one actual
factor is one, proving the stated restriction at H=2. These
are necessary tests on the adjacent inversion. They leave
composite J and D unresolved.
