# The adjacent cofactor needs at least three distinct primes

In the adjacent test of [Local26](Local26.md) suppose

    U=2Dζ−1,    V^H=U,    K=ℚ(ζ),     H≥2 a power of two,

and 12JV−3 is square in K(V). Use the same positive odd
cofactors J,D with J≡D≡1 modulo three. Then **at least
three distinct primes divide J**. More precisely, in the
allocation L=AB of Local26, odd primes are needed in all
three groups

    p|B,      p|A and p|v+1,      p|A and p|v−1.

This uses the original square condition in the extension.
No height assumption is involved.

## Stop the norm at a quadratic extension

Put N=(4J)^(H/2), L=N² and Z=V^(H/2). Since −3 is square
in K, taking the norm of 1−4JV to K(Z) shows that

    τ²=1−NZ

for some τ in K(Z). Indeed V has degree H by the local
argument at three, and the conjugates over K(Z) give this
norm by X^(H/2)−Z. Let σ send Z to −Z over K. Write

    z=τ στ,       λ=(τ+στ)/2,
    z²=1+L−2DLζ,        2λ²=1+z.                                   (1)

Here λ is integral and λ≡1 modulo two. To see the sign
carefully, at two the field K is unramified with residue
field of order four. The element Z−1 has order 1/2 in
the valuation with ord(2)=1, since Z reduces to one and
(Z−1)(Z+1)=2(Dζ−1) has order one. Thus K(Z) is totally
ramified above two. Since τ²≡1 modulo four, (τ−1)/2 is
integral, also directly by its monic equation

    X²+X+NZ/4=0.

The two conjugates of this element agree in the residue
field, so their sum λ−1 reduces to zero. This proves the
claim since λ belongs to K. In particular z≡1 modulo four.

Write z=r+sζ. The sign of this root is the one chosen
in Local26. Indeed for the root with r positive we have
4|s and v=r+s≡1 modulo four there, so r≡1 modulo four.
The opposite sign is excluded by (1).

## Three allocation groups

Write λ=a−b√−3 with √−3=2ζ−1. The integers a,b exist
because the ζ coefficient of λ is even. By (1),

    s=−8ab,      v+1=2(a+b)(a−3b).

Since s<0 we can change the sign of λ to have a,b positive,
and then a>3b. Also a,b have opposite parity. From
s(2r+s)=−2DL and ord₂(2r+s)=1 we get

    ord₂(ab)=2H−3.

Let C be the product of the full odd prime powers in A
with primes dividing v+1. Thus C is square. For each such
prime power p^d we have p^d dividing both s and v+1, by
the allocation and p^d|v²−1. Hence z+1 is divisible by
p^d in the integer ring of K. Equation (1) gives divisibility
of λ by p^(d/2), by taking valuations at every prime above p.
Consequently √C divides both a and b since it is odd.

Set a₀=a/√C, b₀=b/√C. One is divisible by 2^(2H−3),
so a₀>3b₀ implies a₀≥2^(2H−3). Put Y=a₀−3b₀≥1.
Then

    (v+1)/(2C)=(4a₀−3Y)Y ≥ 4a₀−3,

because the difference is (Y−1)(4a₀−3Y−3)≥0. Thus

    v+1 ≥ C(2^(2H)−6).

If all odd primes of A belonged to C, we would have
A=2^(2H) C. But Local26 gives v<2A/5, incompatible with
this bound since 2^(2H)≥16. Therefore some odd prime of
A divides v−1. Local26 already supplies an odd prime of
A dividing v+1 and a prime of B. These are distinct.

The argument leaves cofactors meeting all three conditions
unresolved.

## For H=2 a fourth prime is necessary

Let E=A/(2^(2H) C). Every prime power p^d exactly dividing
E divides a₀b₀, and p cannot divide both factors since
p|v−1. For H=2 we have

    (v+1)/(2C) < 16E/5+1/(2C).

If E were a prime power, either a₀≥E or b₀≥E. Both imply
a₀≥E, hence the left side is at least 4E−3. This contradicts
the displayed bound since E is an odd square greater than one.
In fact the same argument shows the primes of E must occur
in both a₀ and b₀. Thus at least four distinct primes divide
J for the final pure square.
