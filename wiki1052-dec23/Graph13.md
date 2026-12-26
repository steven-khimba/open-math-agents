# The large odd supplier at a repeated Fermat prime

Let n be unitary perfect with a=ν₂(n) and Q=2^a+1 prime
and repeated in n. For a≥4 write x=2^(a/2) and y=Q−x.
As in [Graph12](Graph12.md), an even row r² at an odd base
is balanced if it receives one payment r² or two payments r.
All exponent-two rows are balanced. Put

    M = max( { (X+1)/2 : X an odd full power of odd exponent }
           ∪ { r : r² an unbalanced odd full power of even exponent }
           ∪ {0} ).

**Exclusion.** For x≥256,

    M > Q+2x.                                                     (1)

More generally, along any such sequence with a tending to infinity,

    (M−Q)/x → ∞.                                                  (2)

The first result is elementary. The second uses the classical
p-adic Subspace Theorem. In particular with all odd rows simple
or balanced, even a cap 2Q+C√Q on every simple prime is impossible
for any fixed C eventually. There is no bound here on the number
of simple primes or on the number of balanced split rows.

## The second payment to Q

Assume M≤Q+Cx with C≥2 fixed, taking C=2 for (1) and x sufficiently
large otherwise. Primality forces a=2^(v+1), so x=2^(2^v).
The row at Q cannot have odd exponent ≥3. If its exponent is even
and ≥4 its root is at least Q², and it is unbalanced since the
binary row supplies only Q. Thus its exponent is two.

Every odd even-exponent root is ≤Q+Cx. Otherwise the largest
such root exceeds Q and is balanced. A payment to it must be
at least that root, beyond every odd-exponent supplier and the
binary output. By the larger-parent argument of Graph12 it has a
strictly larger root as supplier, impossible.

An odd-exponent supplier to Q must have X+1=2Q, since
Q+Cx<2Q. But 2Q−1=2^(a+1)+1 is divisible by 3. If it is
a power 3^e of odd exponent then e≥3 and the 2-adic valuation
of 3^e−1 equals one, impossible. The other supplier therefore
has odd root z≡±x modulo Q, with z≤Q+Cx<2Q−x.
This gives z=Q±x. The plus sign is impossible since
x²+x+1 is divisible by 3 exactly once for x≡1 modulo 3,
and is greater than 3. Hence z=y.

## The root y must itself be balanced

If y is composite, it is a prime power b^j with j≥2.
But y=x²−x+1 lies strictly between
(x−1)² and x², excluding even j. For odd j,
ν₂(b^j−1)=ν₂(b−1). Since x divides y−1 this forces b≥x+1,
again impossible. In particular y is prime.

## Excluding an odd payment to y

Such a payment must have X=2y−1, because Q+Cx<2y. Write X=p^e
with e odd. Then (p+1)/2>1 divides the prime y. Thus X=p and

    p = 2x²−2x+1.

No odd-exponent supplier can send p, since its available odd part
is ≤Q+Cx<p. Nor does Q send it via the binary row. Therefore some
odd root t≤Q+Cx<p satisfies t²≡−1 modulo p. As
(2x−1)²+1=2p and t is odd, this forces t=2x−1.

The Mersenne number 2x−1=2^(2^v+1)−1 is a prime power.
It is 7 modulo 8, so its exponent is odd. Factoring b^j+1
for an odd j>1 leaves an odd factor greater than one, hence
this Mersenne number must be prime. Its index 2^v+1 must
then be prime, forcing v even for v≥2 (odd v>1 gives a
multiple of 3). But then 2^v≡4 modulo 12 and x≡3 modulo 13.
Consequently p is divisible by 13 and exceeds it, a contradiction.

## The gap to a larger parent

The binary row sends nothing to y, so there is a strictly larger
odd root r paying y. Put h=r−y. Then

    0<h≤(C+1)x,      h²+1=k(x²−x+1),     k a positive integer.    (3)

For C=2 and x≥256 we have k<10. Since h is even and y≡1
modulo 4, k≡1 modulo 4. The value 1 is impossible because
x²−x lies strictly between (x−1)² and x². The value 9 gives
h²≡8 modulo 16. For k=5 we have h²≡4 modulo x. Thus h/2
is an odd square root of one modulo x/4, which gives
h≡±2 modulo x/4 by factoring the difference of squares.
But (3) implies

    2.2 < h/x < 2.237,

which lies farther than 2/x from every multiple of 1/4 for
x≥256. This proves (1).

For fixed C along any infinite sequence, (3) allows passage
to a fixed k. We have

    h−√k x+√k/2 = O_k(1/x).

Apply [Schlickewei’s Subspace Theorem, Bilu Theorem 2.3](https://arxiv.org/pdf/0907.2098#page=4)
to (h,x,1) with this linear form and the last two coordinates
at infinity, and the coordinate forms at 2. The forms at each
place are independent. The product at infinity is bounded,
and the product at 2 is at most 1/x since x is a power of two.
The norm of the primitive integral vector is comparable with x.
Thus infinitely many points lie in a fixed proper rational
linear subspace. This requires h to be affine in x on an
infinite subsequence. Squaring would make kx²−kx+k−1 the
square of a linear polynomial, impossible since its discriminant
is k(4−3k)≠0. This proves (2).

The proof leaves open larger odd powers, higher unbalanced
roots and composite binary outputs.


## Arithmetic controls

For v from 3 through 16 exact integer checks verified that
x²+x+1 has 3-adic valuation one, that either 3 divides 2^v+1
or 13 divides 2y−1, and that k y−1 is nonsquare at k=1,5,9.
These controls do not require Q to be prime.
