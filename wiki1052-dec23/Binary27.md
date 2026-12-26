# Four prime groups in the adjacent test through power 32

Use the actual adjacent square of [Adjacent27](Adjacent27.md).
In addition use the actual cofactor restrictions from
[Orders18](Orders18.md#maps). Every prime of J is 1 modulo
three and every prime of D is 1 modulo 2H, by the orders six
and 2H in the two supplier equations.

**For H=2,4,8,16,32 a square requires at least four distinct
primes dividing J.** For every larger fixed H the same holds
apart from an effectively bounded finite test. In the possible
exceptions one prime must be 7 or 13. More precisely, the
entire odd part allocated to v−1 must be 7^H or 13^H.
These necessary conditions use no height assumption.

## One additional split of the allocation

Use L=AB=(4J)^H, v,w,s from [Local26](Local26.md) and C from
Adjacent27, the product of the full odd prime powers of A
assigned to v+1. Write

    Q=A/(4C),    c=(w−v)/(2A),    e=(w+3v)/(4B),     D=ce.

These are positive integers by the allocation, since v,w≡1
modulo four. The three groups proved nonempty in Adjacent27
are the prime factors of C, B and the odd part of Q. They
are mutually disjoint. In particular C≥7²=49.

Take the trace square λ of Adjacent27 and write

    λ=√C (F−G√−3),       F>3G>0,      ν₂(FG)=2H−3,
    S=F²−3G²,       T=2FG,       K=(S−T)(S+3T).

The letters F,G denote its a₀,b₀. They are integers of
opposite parity. Equating real and imaginary parts in
2λ²=1+r+sζ gives

    2CS−1=eB,        T=cQ,
    v=2C(S−T)−1,     w=2C(S+3T)−1.

Every odd prime p of Q divides only one of F,G. Indeed it
divides FG, but if it divided both then v≡−1 modulo p,
whereas its allocation gives v≡1. Thus the odd prime powers
of Q can be allocated in full to F and G separately. We show
both must occur in the stated range.

From vw−1=4CQB we get C K−S−T=QB. Consequently

    D = T(2CS−1)/(C K−S−T),
    D(K−E)=2TS,       E=(S²+3T²)/(2CS−1).                         (1)

Here 0<E<F²/30, since S>2F²/3, S²+3T²=(F²+3G²)²<16F⁴/9
and C≥49. Keeping E in this identity avoids any integrality
assumption on the coefficient of Z in the square root over K(Z).

## The small factor is still larger than D

Put z=F−3G, a positive odd integer. Then

    K=96G³z+72G²z²+16Gz³+z⁴,
    4FS=72G³+96G²z+36Gz²+4z³.

We have K−4FS>F²/30. For z≥3 the difference is

    (96z−72)G³ + (72z−96)G²z + (16z−36)Gz² + (z−4)z³.

The first term dominates 9G²/30. The third term covers
z²/30 as well as the loss 27 at z=3, and the second covers
6Gz/30. For z=1 the difference is 24G³−24G²−20G−3,
greater than (3G+1)²/30 for G≥2. The remaining pair G=1,
F=4 has ν₂(FG)=2, impossible. By (1) we conclude

    D<G.                                                           (2)

Also K=z(F+G)(S+3T)>zFS+F²/30, since GS>2F²/3.
Thus (1) gives Dz<4G.

For H=2 each of F,G has two-part at most two. If either
received no odd prime of Q, it would therefore be at most
2c by T=cQ. Since F>3G>3c, F must receive an odd prime.
To see that G is odd in this case, put U=eB. We have
U≡1 mod 4 and

    U²−1 = 3c²A²/4 − (D−1)AB,

by v=U−cA/2, w=U+3cA/2. As D≡1 mod 4 this gives U≡1
modulo 2^(2H+1). Hence CS=(U+1)/2≡1 mod 8. Also C≡1
mod 8 as an odd square, so S≡1 mod 8. For H=2 the even
one of F,G has valuation one. If it were G then S≡5 mod 8.
Thus G is odd and would be ≤c without a prime of Q, contrary
to (2). This proves the four-group assertion at H=2.

## Explicit bounds for the unsplit case

Take H≥4. Now the even one has valuation 2H−3≥5. The same
S≡1 mod 8 forces F odd, since F even would give S≡5.
Therefore F receives an odd prime of Q by (2). Suppose G
receives none. Write

    M=2^(2H−3),      Q=2M q^H,        q>1 odd,
    F=c_f q^H,       G=M c_g,         c=c_f c_g,     D=c_g d.

The positive integers c_f,c_g divide D, so each is 1 modulo
2H. Also d≥c_f. By (2) and Dz<4G we have d<M and
z<4M/d. The first equation of interest is d(K−E)=4MFS.
Multiplying by z and subtracting 3MK/4 gives

    (dz−3M/4)K = Mz(42G²z+24Gz²+13z³/4) + dzE.                  (3)

The left coefficient is a positive integer. Since z<4G,
F<7G and d<M, the right side is strictly below
192 M G² z². Indeed the three displayed terms cost at most
42+96+52 in these units and the last costs less than 49/30.
As K≥96G³z we obtain

    G < 2Mz,       F < 7G < 56M²/c_f,
    c_f² q^H < 56M² < 16^H.

Every prime factor of q is 1 modulo three, so q is exactly
7 or 13. For fixed H and q this bounds c_f, hence also F
and G. Equation (1) bounds D, and C is determined by
E=K−2TS/D and its definition. This also bounds B and J.

## Exact finite replay

For each c_f there are at most two possible c_g, since
0<F−3M c_g<4M. The final check uses just the necessary open
interval 2TS/K<D<2TS/(K−F²/30). The upper endpoint can be
included for an upper bound on survivors.

```python
from math import isqrt
for H in (4,8,16,32):
    M = 1 << (2*H-3)
    n = t = u = 0
    for q in (7,13):
        for cf in range(1,1+isqrt(56*M*M//q**H),2*H):
            F = cf*q**H
            n += 1
            for cg in (F//(3*M), F//(3*M)-1):
                if cg < 1 or cg%(2*H) != 1:
                    continue
                G = M*cg
                z = F-3*G
                if not 0 < z*cf < 4*M:
                    continue
                t += 1
                S = F*F-3*G*G
                T = 2*F*G
                K = (S-T)*(S+3*T)
                if 2*T*S//K < 60*T*S//(30*K-F*F):
                    u += 1
    print(H,n,t,u)
```

The columns count the power, candidate pairs (q,c_f), triples
passing the c_g and z tests, and survivors of the interval test.

    4   2      2   0
    8   3      0   0
    16  23     0   0
    32  8114   0   0

The argument leaves cases with four prime groups open. It
also does not exclude every unsplit allocation for H≥64.
