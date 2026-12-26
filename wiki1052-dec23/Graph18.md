# The first pair can always be crossed at full starting rate

Use [Graph17](Graph17.md), starting at W=(X²−X+1)/B, where
ν₃(B)=1, B is positive odd, x=2^m and m is odd. Suppose
q=W(x) is a large prime, its exponent has 2-part two and its
selected child r=(q²+1)/(2d) has odd exponent. Here d is a
positive odd integer, necessarily 1 modulo four since every odd
prime divisor of q²+1 is. Write T=1+2d. The second mark of
this pair in X is

    H(X)=(X²−X+1)²+B² T.

**No local test is necessary to obtain a prime of at least the
original rate w after these two steps** under the earlier tight
field hypotheses. More precisely, for all N≥1 with b=m mod N
and gcd(m,N) a power of three:

* Either H(2^b Z^N) is irreducible of degree 4N,
* or H is a product of two monic quadratics, one of which
  stays irreducible of degree 2N after the substitution.

The latter possibility is real. It prevents removal of all
tests if the intended conclusion is that the entire W factor
still goes to one prime. The polynomial statements themselves
do not assume any height conjecture.

## The nonsplit case

Over E=ℚ(√−T), solve α²−α+1=B√−T. If the discriminant
is nonsquare the unsubdivided degree is four. The local index
of E at 3 is at most two and √−T is integral, so the trace
test of Graph17 excludes cubes. At two, −T≡1 modulo four,
so E is unramified there. The last quadratic splits at two
by its simple reductions zero and one, since √−T reduces to one.
The unit branch excludes squares and negative four times fourth
powers when N is even (b is odd), and an odd p dividing N
could give a p-th power only if p divides b, leaving only
p=3. The binomial criterion proves the first alternative.

## The split case

If the discriminant is a square in E, write

    (u+v√−T)²=−3+4B√−T,     u,v rational.

Then u²−v²T=−3 and uv=2B, so u is a rational root of the
monic integral equation

    u²(u²+3)=4B² T.                                                (1)

Hence u is an integer and 3 divides u, by reduction modulo
three. In particular ν₃(u²+3)=1. As T≡3 modulo eight, the
right side is 12 modulo 32. Testing u modulo 16 in (1)
gives u≡±3 modulo 16. Choose the simultaneous sign so that
u≡3 modulo 16. This choice need not be positive. Direct
multiplication gives

    H(X) = H₊(X) H₋(X),
    H₊(X)=X²−(1+u)X+(u²+u+2)/2,
    H₋(X)=X²−(1−u)X+(u²−u+2)/2.

Let α be a root of H₊. Its field has degree two since its
discriminant is −(u²+3)<0. It is unramified at two, because
−(u²+3)/4≡1 modulo four. Its norm (u²+u+2)/2 is odd, so it
is a unit at every place above two. As before this excludes
all binomial obstructions except a cube. At three,

    α+1=(3+u±√(−u²−3))/2

has order exactly 1/2, since u is a multiple of three. A cube
root would reduce to −1 and lie in a quadratic field, so its
distance order from −1 is at least 1/2. Its cube then has
distance order at least 3/2, impossible. This proves persistence
of H₊ through the required substitutions.

The cube calculation also holds at H₋. At two its
norm has order two and its trace has order one. Each root
has order one (divide the root by two to get an integral
element of odd norm). An odd p dividing N could now divide
1−b rather than b, so the previous roughness argument does
not by itself settle H₋.

## The cost and an explicit failure of the original test

Under the field and tightness hypotheses of Graph17, B and d
have negligible log size. By (1) so do the coefficients of H₊.
Using the single-variable factorisation on the persistent mark
gives one prime of rate 2w in the nonsplit case and one of rate
w in the split case. As usual its value is supported in n up
to negligible denominators, and the marked line gives its
full radical rate. The selected prime need not retain the
original quadratic coordinate W in the split case.

For B=3,d=1 the selected primitive factor in W is W²+3.
Modulo three it has only the double root zero. Its lifted
quadratic discriminant is a square because (1) has u=3,
v=2. Thus **both** tests in Graph17 fail. Here

    H₊=X²−4X+7,       H₋=X²+2X+4.

At odd m write Z=2^((m−1)/2). Then
H₋(2^m)=4(Z²+Z+1)(Z²−Z+1).
This failure also occurs with actual prime inputs and m a
power of three. At m=9 we have q=87211 and r=3802879261,
both prime. The next odd part is

    (r+1)/2 = 7·13·241·277·313.

This is a finite prime-chain example, not a unitary perfect
number or a proof that this case persists along an infinite
family. In particular it does not rule out using the remaining
hypotheses of the problem to exclude the split case entirely.

**Finite controls.** Exact integer checks verified the residue
list modulo 16 and the primality and product in the example.
For all u between −500 and 500 with u≡3 modulo 16 and 3|u,
both m=3,9 and every N from 1 through 6, SymPy verified
irreducibility of the substituted H₊ in all 252 cases.

## The same conclusion after a preliminary odd step

Replace 1 in X²−X+1 by a positive even C, and allow even B
with ν₂(B)=ν₂(C), 3|B and ν₃(4C−1)=1. The conclusion
on H holds unchanged with this new C, for T≡3 modulo eight.
This covers the first odd step of OddChain13 since C=1+B₀,
B₀≡3 modulo nine, and hence 4C−1≡6 modulo nine.

In the nonsplit case the simple reductions zero and one still
apply at two. At three, α and 1−α still reduce to −1, so the
same trace proof applies. In the split case the new integer
equation and the two factors are

    u²(u²+4C−1)=4B²T,
    X²−(1±u)X+(u²±u+2C)/2.

Again 3|u, so u²+4C−1 has 3-order one. Both conjugate pairs
pass the cube test since their values shifted by one have
3-order 1/2. Their field is still ℚ(√−T), unramified at
two. If u is odd the two norms differ by u, so one is odd.
If u is even the two traces are odd, so each quadratic has
at least one root that is a dyadic unit. This supplies the
needed unit place in either case. The new retained factor
generally has a different linear coefficient. This argument
does not iterate in the original W coordinate.
