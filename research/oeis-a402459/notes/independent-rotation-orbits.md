# Independent rotation orbits in A402459

Let \(X\) have \(N\) canonical ternary digits, all zero or one. Write
\(\theta=X/(3^N-1)=u/D\) in lowest terms. Multiplication by 3 modulo one
rotates the \(N\) digits, so the orbit of \(\theta\) lies in \((0,1/2]\).

## Coprime orders

For a finite subset \(A\) of the circle, let \(w(A)\) be the length of a
shortest closed arc containing it. If \(A\) has at least two points and is
invariant under multiplication by 3, then \(w(A)\ge1/4\). To see this, use a
lift \([a,a+w]\) of a shortest arc, with both endpoints in \(A\). The
tripled endpoints are \(3w\) apart. They lie in integer translates of the
original arc, and their distance exceeds \(w\). The translates are
distinct, so their distance is at least \(1-w\).

Suppose \(A+B\) modulo one lies in \((0,1/2]\). Each set lies in an arc of
length strictly less than \(1/2\), by fixing a point of the other set.
For \(A\), the complementary gap of length \(1-w(A)\) is uniquely
largest. The point \(a_*\) immediately after that gap is the first
point of every translate \(A+b\) in the interval \((0,1/2]\). Indeed, in
each such translate the gap from the last point to the first, across
zero, exceeds \(1/2\), and every internal gap is less than \(1/2\).
Thus the points \(\{a_*+b\}\) lie in \((0,1/2-w(A)]\). Finiteness of
\(B\) gives \(w(A)+w(B)<1/2\).

Now split \(D=D_1D_2\) with coprime factors and decompose \(\theta\) as
\(u_1/D_1+u_2/D_2\) modulo one, where each numerator is a unit at its
denominator. The component rotation periods are
\(L_i=\operatorname{ord}_{D_i}(3)\). If \(L_1,L_2>1\) are coprime, the
Chinese remainder theorem on the rotation exponent gives every sum
of the two component orbits. Each has width at least \(1/4\), contrary
to their strict sum bound. Therefore any two active factors in such a
split have periods sharing a prime.

Equivalently, form the graph of full prime-power divisor components
of \(D\) with order greater than one. Join two vertices when their
orders share a prime. This graph is connected whenever it is nonempty,
since any separation would split \(D\) into factors of coprime
nontrivial order. Components of order one can go on either side.

## Repunit allocation

For a hypothetical pair of squares \(B^2,Y^2\), put
\(R_N=(3^N-1)/2\), \(d=Y-B\) and \(e=Y+B\). Then \(de=R_N\), and
\(\theta=(e-d)^2/(8de)\). The ternary size bounds give
\(1/3<\theta\le1/2\), hence \(4<e/d<6\). At every odd prime \(q\), the
reduced denominator of \(\theta\) has exponent
\(\lvert v_q(d)-v_q(e)\rvert\), by cancelling \(\gcd(d,e)^2\).

Suppose \(N\) is odd and \(\gcd(N,R_N)=1\). The possible factor of two
in the reduced denominator has order one, since \(R_N\) is odd. Each
active local order equals its order at the underlying prime \(q\),
since the full order divides \(N\), and lifting from \(q\) changes the
order only by a power of \(q\). By the radical period saturation
proved using the exclusion of repeated words, the least common
multiple of these active orders is \(N\). Therefore every partition
of the primes dividing \(N\) into two nonempty sets has an
asymmetrically allocated prime \(q\) whose order contains a prime from
each set. If no such \(q\) exists, the two sets of active local orders
are both nonempty and have coprime least common multiples.

In particular, let \(N=pr\) for odd primes \(p<r\) with \(r\nmid R_p\).
Here \(p\nmid R_N\), and \(r\mid R_N\) would require order \(p\) at \(r\),
so \(\gcd(N,R_N)=1\). Some prime of order \(N\) must be allocated with
unequal exponents. Write \(R_N=P_N I_N\), with \(P_N\) the product of
the full powers of primes of order \(N\). If \(P_N=\ell^k\) and \(k\)
is even, an unequal allocation differs by at least two exponents.
The larger ratio between the resulting factors, in one of the two
directions, is then at least \(\ell^2/I_N\). Hence
\(\ell^2\ge6I_N\) eliminates the width. For odd \(k\), the same
argument uses \(\ell\ge6I_N\).

The coprime-order obstruction agreed with exhaustive enumeration of
all 262,143 canonical zero-or-one words through width 18. The check
through total width 105 found 719 close factor pairs with the correct
parity and square value window. All passed this necessary condition
for a counterexample.
