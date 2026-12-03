# Exact half-span bound for ordinary shifts in a Fermat packet

Let \(E=2^t\) with \(t\ge3\), and take the ordinary forest
with seed \(2^E+1\) in a pure binary Fermat witness
for any fixed odd prime power core. If \(v\) is any
ordinary vertex in that forest, then
\[
              v_2(v+1)<E/2 .
\]
This holds for arbitrary numbers of roots, leaves,
and branches. There is also a quantitative restriction
when \(v_2(v+1)\) is close to \(E/2\).

## The one-variable transport

Write \(v=2^bK-1\) with \(K\) odd. Let \(r\) be the root of
its component and \(P=(2^E+1)/r\) the product of all other
seed roots. Along the upward path from \(v\) to \(r\),
absorb the actual side children and charges into the
upward multipliers. Each step is \(x\mapsto m x-1\) with
an even integer \(m\ge2\). Their composition gives
\(r=Cv-D\) with \(C\ge1\) and \(0\le D<C\).

Consequently, for \(A=PCK\) and \(T=P(C+D)\),
\[
                  2^E+1=A2^b-T,\qquad 0<T<2A .
\]
It follows that \(2^b<2^E+3\), hence \(b\le E\).
Write \(T+1=2^b m\), with \(m\ge1\) an integer.
Then
\[
    A=2^{E-b}+m,\qquad
    (2^b-2)m\le 2^{E-b+1}.
    \tag{1}
\]
The weak inequality uses \(T+1\le2A\).
Since \(E\ge8\), (1) rules out \(b>E/2\):
already at \(b=E/2+1\), its left side is at least
\(2^{E/2+1}-2>2^{E/2}\).

Suppose \(b=E/2\), so \(b\ge4\). Equation (1)
gives \(m\le2\). Since \(T<2PC\),
\[
 K=\frac A{PC}<\frac{2A}{T}
     =\frac{2(2^b+m)}{2^bm-1}<3.
\]
Thus \(K=1\), so \(v=2^b-1\). But \(b=2^{t-1}\)
is even and at least 4. This label is composite.
Hence \(b<E/2\).

## How a large shift restricts the rest of the seed

For \(b\ge2\) put \(d=E-2b>0\). Equation (1)
gives \(m\le4\cdot2^d\).
The complementary seed product \(P\) divides both
\(A=2^{E-b}+m\) and \(T=2^b m-1\). Therefore
\[
    P\mid m A-2^d T=m^2+2^d,\qquad
    P\le17\cdot2^{2d}.
\]
Moreover \(K<2A/T\) gives \(K<6\cdot2^d/m\).
Thus the seed root above a large shift has
\(\log_2 r\ge 4b-E-\log_2 17\), and that shift's
odd factor and complementary seed both obey
explicit upper bounds.

In particular, if \(E/2-b\) remains bounded along
an escaping sequence, \(P\) remains bounded and
must eventually equal 1, since every Fermat root
is \(1\bmod2^{t+2}\). In a packet with at least two
roots the same argument gives the explicit gap
\[
    E/2-b\ge\frac{t+2-\log_2 17}{4}.
\]
If there are \(N-1\) other seed roots, the numerator
can be replaced by \((N-1)(t+2)-\log_2 17\).

## The next shift below half for core \(3^{11}\)

For \(t\ge95\) this core also excludes \(b=E/2-1\).
Here \(d=2\), so the bound \(P\le272\) makes the seed
a single Fermat prime. Removing it gives a witness
with odd binary exponent \(E-1\), which must be
prime for this fixed core. Thus \(t\) is odd, since
even \(t>2\) would make \(2^t-1\) composite.
[Odd-exponent transfer](fermat-exact-seed-transport.md)

With \(X=2^b\), the same estimate gives
\[
  K<\frac{2(4X+m)}{Xm-1}
      \le\frac{2(4X+1)}{X-1}<9.
\]
Only \(K=1,3,5,7\) are possible. The option \(K=1\)
gives the Mersenne label at exponent
\(b=2^{t-1}-1\), which is composite for odd \(t\ge95\).
The option \(K=3\) puts a non-root charged vertex
above \(2^{95}\), violating the established charge
cutoff. The ordinary prime 7 belongs to the fixed
core, and 5 is already supplied by 19, forced
for this range of heights. Neither can occur as
a child at this large shift.
[Charge and supplier restrictions](../scouting/fermat-e11-reserved-cuts.md)

The half-bound inequality, the boundary odd-part
identity, and the complementary-factor divisibility
are [checked in Lean](FermatHalfSpanTransport.lean).
