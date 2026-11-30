# Congruences of pairs of ternary rotations

Let \(X=\sum_{i=0}^{N-1}b_i3^i\) be a positive canonical ternary
word with \(b_i\in\{0,1\}\). Let \(u/D=X/(3^N-1)\) in lowest
terms and \(x_j=\{3^j u/D\}\). Indices on rotations or digits
are taken modulo \(N\), using nonnegative representatives
in congruences for powers. Then \(0<x_j\le1/2\), and
\(3x_j-x_{j+1}=b_{N-1-j}\).

## Exact lifting of a pair-sum congruence

If \(3^a+3^b\equiv 3^c+3^d\pmod D\), multiplying by \(3^ju/D\)
shows that \((x_{j+a}+x_{j+b})-(x_{j+c}+x_{j+d})\) is integral.
Both pair sums lie in \((0,1]\), so this difference is zero.
Subtracting the identity at \(j+1\) from three times the
identity at \(j\) gives the same exact equality for the digits.
The converse also holds if the digit identity holds for all
\(j\): the rotations are repeating base-three fractions and
the equality holds term by term.

## Words with two overlapping periods

Let \(A,B\mid N\), put \(g=\gcd(A,B)\), and suppose
\(N=\operatorname{lcm}(A,B)\). The following are equivalent:

1. \(D\mid(3^A-1)(3^B-1)\).
2. In each residue class of positions modulo \(g\), the digits
   are periodic under one of the two steps \(A,B\). The choice
   may depend on the class.

Indeed, the congruence gives the exact mixed difference
\((T^A-1)(T^B-1)b=0\), where \(T\) shifts positions by one;
both signs of the shift give equivalent equations. In a class
modulo \(g\), the Chinese remainder theorem identifies positions
with a product of cycles of lengths \(A/g\) and \(B/g\). Step
\(A\) advances along the second factor by a generator, and
step \(B\) along the first factor by a generator. Thus the
mixed difference implies vanishing of all rectangular
differences, by summing the generator-step differences.
A function on the product with vanishing rectangular differences
has the form \(f(i)+h(j)\). If both functions vary then its range
has width at least two: the functions have integer differences
and nonzero width, and the two extrema can be chosen independently.
A zero-or-one function therefore depends on at most one coordinate.
Conversely, each residue class with one of the two periods makes
the mixed digit difference zero, which gives the congruence.

There are exactly \((2^{A/g}+2^{B/g}-2)^g\) such binary words
with leading zero allowed. The subtraction accounts for the two
constant assignments in each class. Complementation pairs the
words beginning with a one with those beginning with a zero.
At \(N=p^a q^b\) for distinct primes \(p,q\), use
\(A=N/p\) and \(B=N/q\), so \(g=N/(pq)\).
The words of exact least period \(N\) in this class number
\[
(2^p+2^q-2)^g-2^{gp}-2^{gq}+2^g
\]
before enforcing the leading one. Here a word of smaller period
has period dividing \(A\) or \(B\), whose intersection consists
of the words of period dividing \(g\).

For \(N=p^a q^b\), condition 1 is equivalent to the absence
of a full prime-power component of \(D\) of order \(N\).
If there is no such component, each local order divides
\(A\) or \(B\). Conversely, if the local order at \(\ell^e\)
is \(N\), then \(\ell\) is odd because orders at powers of
two are powers of two. The order at \(\ell\) contains the
whole prime-to-\(\ell\) part of \(N\). It cannot divide
both \(A\) and \(B\), which remove one factor of each of
two distinct primes. So at most one of \(3^A-1,3^B-1\)
is divisible by \(\ell\), and neither is divisible by
\(\ell^e\). Their product cannot be divisible by \(D\).
This gives an exact description of the missing-order
words, including when the proper orders share primes.
For \(g=1\) the entire word must repeat with period
\(A\) or \(B\).

In this case the missing-order condition is also equivalent
to the digit polynomial vanishing at a primitive \(N\)-th
root of unity. The mixed digit difference vanishes at every
position. Its evaluation at such a root is the digit
polynomial times two nonzero factors, so the polynomial
vanishes there. Conversely, vanishing gives divisibility
by \(\Phi_N\). Evaluating the cyclotomic factorisation at
three shows that \(D\) divides
\[
\frac{3^N-1}{\Phi_N(3)}
=\frac{(3^A-1)(3^B-1)}{3^g-1},
\]
which implies condition 1.

## A lower bound on the denominator

Suppose the digit polynomial
\(F(Z)=\sum_i b_i Z^i\) does not vanish at a primitive \(N\)-th
root of unity \(\zeta\). A sufficient condition is that
some prime \(\ell\mid D\) has order \(N\) for the base 3.
Indeed, if \(\Phi_N\mid F\), then \(\Phi_N(3)\mid X\),
and the full power of \(\ell\) in \(3^N-1\) occurs in
\(\Phi_N(3)\), since \(\ell\) divides none of the shorter
cyclotomic values. This would remove \(\ell\) from \(D\).

Evaluating the pair-sum digit identity at \(\zeta\) and
cancelling \(F(\zeta)\) yields
\(\zeta^a+\zeta^b=\zeta^c+\zeta^d\).
If the sum is nonzero it determines the pair of points on
the unit circle up to order. Their midpoint determines
the chord, including a repeated singleton. The only
alternative to identical multisets is that both are
antipodal pairs, whose sum is zero.

For each \(t\mid N\), put \(n=N/t\), \(D_0=\gcd(D,3^t-1)\)
and \(D_1=D/D_0\). Define the residues
\[
z_i=(3^{ti}-1)/D_0\pmod{D_1},\qquad 0\le i<n ,
\]
Pair-sum congruences between the \(z_i\) give pair-sum
congruences between the unscaled powers modulo \(D\),
by multiplication by \(D_0\). In particular the \(z_i\)
are distinct, since \(z_i=z_j\) gives
\(\zeta^{ti}+\zeta^{t0}=\zeta^{tj}+\zeta^{t0}\).

If \(n\) is odd, the \(n\)-th roots in the subgroup have
no antipodal pairs, so all ordered differences with
distinct indices are distinct. Thus
\[
\frac{D}{\gcd(D,3^t-1)}\ \ge\ n(n-1)+1 .
\]
For odd \(N\) this gives \(D\ge N(N-1)+1\). For any
width, taking \(t=N/p\) for an odd prime \(p\mid N\) gives
a quadratic lower bound on the denominator remaining
after the part dividing \(3^{N/p}-1\) is removed.

For even \(n\), put \(h=n/2\) and \(s=3^t\). If the nonzero
difference at \((i,j)\) is repeated, the pair-sum equality
shows that its only possible partner is \((j+h,i+h)\),
with indices modulo \(n\). The \(n\) antipodal pairs
\(j=i+h\) are fixed by this map. In particular
\(D_1\ge n^2/2+1\). More precisely, set
\[
H=\operatorname{ord}_{D/\gcd(D,s^h+1)}(s),
\]
with order one for modulus one. The modulus of \(H\)
divides \(s^h-1\), since \(D\mid(s^h-1)(s^h+1)\).
In particular \(H\mid h\). The partner has the same
difference exactly when \(D\mid(1+s^h)(s^i-s^j)\),
which is equivalent to \(H\mid i-j\).
The number of distinct nonzero differences is therefore
\[
n(n-1)-\tfrac12\bigl(n(n/H-1)-n\bigr)
=n^2-\frac{n^2}{2H}.
\]
There are \(n(n/H-1)\) qualifying pairs with different
indices, and exactly \(n\) of them are fixed. This count gives
another lower bound on \(D_1\) after adding one for zero.
No coprimality between \(D_0,D_1\) is required.
