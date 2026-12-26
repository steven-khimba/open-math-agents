# A bound of 26/87 from repeated division

Let a,t,b,c,V,R be positive integers, q=b·2^t−1≥3, and suppose

    (cq−1) R = V(2^a+1).                                         (1)

No primality or coprimality is required. With binary logarithms,

    3t ≤ a + O(1+log(bV)).                                        (2)

The implied constant is absolute. The point is that c and R are
unrestricted. This gives an elementary bound on a return to 2 through
a divisor of 2^a+1 with extra inputs, without the geometric hypotheses
in [ReturnSurface](ReturnSurface.md).

## Proof

Otherwise there is a sequence with 3t−a positive and
(1+log(bV))/(3t−a) tending to zero. Write L=1+log(bV).
We first have 2t≤a+O(L). Indeed cq−1≥2^(t−1) gives t≤a+O(L)
and R≤4V 2^(a−t). If t>a we use that
q divides V(2^a+1)+R by (1). In detail,
when t>a multiply that divisibility by b·2^(t−a). The positive
integer V+b·2^(t−a)(V+R) is divisible by q and has log O(L).
When t≤a, multiply instead by b. Then q divides the positive
integer V2^(a−t)+b(V+R), giving the asserted bound.

Put r=max(0,a−2t), s=max(0,2t−a), C=V2^r, W=Vb²2^s and Z=C+W.
Thus log W=O(L) and (t−r)/L tends to infinity. Multiplying
(1) by b²2^s gives

    (cq−1)b²2^s R = C(q+1)² + W.

Reduction modulo q defines a positive integer M by

    b²2^s R=Mq−Z.

Substitution, cancellation of the constant terms and division
by q give the exact second identity

    N=cM−C,             Nq=cZ+M+2C.                              (3)

In particular N is a positive integer.

Since c,M≥1, equation (3) gives Nq≤(Z+3)cM and Z/q→0.
Therefore cM≤2C eventually, and

    N ≤ 2C(Z+3)/q ≤ 2^(2r−t+O(L)).

It follows that r/L tends to infinity and N=o(2^r). Also
M≤2C/c≤4CZ/q, as
Nq=cZ+M+2C≥q and M≤2C=o(q) give cZ≥q/2.
In particular M=o(2^r).

Now q≡−1 modulo 2^r. Equation (3) gives

    2^r divides cW + M + N.

The expression is positive. Since M+N=o(2^r), we obtain
c≥2^(r−O(L)), whence M≤2^O(L). Multiply this same divisibility
by M and use cM=C+N. It gives

    2^r divides NW + M² + NM.

This positive integer is at most 2^(2r−t+O(L))+2^O(L), which
is o(2^r). This contradiction proves (2).

## Application with arbitrarily many paths

Let n be unitary perfect and a=ν₂(n). For odd primes p|n write
X_p=p^ν_p(n), t_p=ν₂(X_p+1) and h_p=(X_p+1)/2^t_p.
Let S be the primes dividing F=2^a+1 and let

    V=(∏_{p in S} X_p)/F,           H=∏_{p outside S, p odd} h_p.

For any q outside S paid by a seed p, meaning q divides X_p+1,
take R=VF/X_p, c=(X_p+1)/q, b=(q+1)/2^t_q. Here b is integral
by parity and lifting, and b≤h_q. Thus

    3t_q ≤ a + O(1+log(V h_q)).

For q paid only by nonseeds, q divides H so t_q≤1+log H.
Seeds themselves have t_p≤2 by the order obstruction modulo 8.
Consequently

    3 max t_q ≤ a + O(1+log(VH)).                                 (4)

By the product identity, n≥2^(3a−Σ_S t_p) VH, since
the abundance on the other odd rows is at most two.
If log n=3a+o(a), then |S|=o(a) by |S|!≤F. Hence
max t_q≤a/3+o(a). The next section sharpens this further.

## A cubic reduction improves one third to three tenths

Under (1) we actually have

    10t ≤ 3a + O(1+log(bV)).                                     (5)

Suppose otherwise, taking (10t−3a)/L tending to infinity. By (2)
we may set r=max(0,a−3t), s=max(0,3t−a) with s=O(L).
Now (t−3r)/L tends to infinity. Put C=V2^r, W=Vb³2^s and Z=C+W.
In this section write ≲ for inequality up to a factor 2^O(L).
Again we have a positive integer M with

    (cq−1)b³2^s R=C(q+1)³+W,         b³2^s R=Mq−Z.

Expanding and cancelling gives

    N=cM−C(q+3),                Nq=cZ+M+3C.                     (6)

In particular N≥1. Since c,M≥1, Nq≤(Z+4)cM, so N=o(cM).
Hence cM≲2^(t+r), N≲2^(2r). Two more positive integers are

    D=cN−C,       Dq=c²Z+3Cc+3C+N,
    E=MN−CZ,      Eq=M²+3CM+Z(3C+N).                            (7)

These follow by multiplying (6) by c and M respectively.

If M≥q/3 then c≲2^r and the first equation of (7) gives
q≤Dq≲2^(3r), impossible. Thus M<q/3, and since N≥1 we have
cZ≥Nq/2 eventually. It follows that MN≲2^(2r), hence
M≲2^(2r) and E≲2^(4r−t). More precisely, multiplying the
second equation of (7) by N² yields

    EN² q = (CZ+E)² + 3CN(CZ+E) + Z(3C+N)N².                    (8)

In the second equation of (7) the last term is ≲2^(3r)=o(q),
and C=o(√q), so M≥√q/2 eventually. Thus N≲2^(2r−t/2).
Inserting these bounds in (8) gives EN²≲2^(4r−t).
In particular r/L tends to infinity.

Replace q by b·2^t−1 in (8) and expand Z=C+W. After moving EN²
to the right, discard all terms containing C³ or higher. The sum
left on the right is the positive integer

    K=C²(W²+2E+3NW+3N²)
        + C(2WE+3NE+3WN²+N³) + E²+WN³+EN².

Since t>3r this is divisible by 2^(3r). But W≤2^O(L),
E≲2^(4r−t) and N≲2^((4r−t)/2). Since (t−3r)/L tends to
infinity, every term is o(2^(3r)), a contradiction. This proves
(5). In particular

    log n=3a+o(a)   implies   max t_q ≤ (3/10+o(1))a.

[Exact controls](check_cubic_division_bound.py) and [output](cubic_division_bound.log).

## Excluding equality at three tenths

We can push (5) to

    87t ≤ 26a + O(1+log(bV)).                                    (9)

Suppose (87t−26a)/L tends to infinity. By (5), r=a−3t is positive
with r/L tending to infinity. Put h=max(3r−t,0). Then t≥3r−h,
t≤3r+O(L), and (r−9h)/L tends to infinity. In particular
2^t dominates 2^(2r) by more than any fixed power of 2^L.
Use the same cubic equations (6) and (7). As before cM≲2^(t+r),
N≲2^(2r).

If M≥q/3, then c≲2^r. Equation (7) gives D≲2^h and
cN=C+D, so N≲2^r/c. Also D≥1 forces c²≳2^(t−r), as the
terms 3Cc+3C+N are negligible compared to q. Thus N≲2^(h/2).
Multiplying the first equation of (7) by N² gives

    DN² b2^t = (C+D)² Z + 3CN(C+D)+3CN²+N³+DN².

After dropping C³ the right side is a positive multiple of
2^min(t,3r) of size ≲2^(2r+h), impossible.

Otherwise cZ≥Nq/2, so MN≲2^(2r) and E≲2^(4r−t) as before.
In fact Nq=cZ+M+3C and cM≲2^(t+r) give N≲2^(2r)/M.
From Eq=M²+3CM+Z(3C+N) we need M≳2^(t/2) unless
ZN itself is large. To check that exception, use MN=CZ+E
and E≥1. Substituting N=(CZ+E)/M gives

    E(q−Z/M)=M²+3CM+3CZ+CZ²/M.                                 (10)

If M<√q/3, equation (10) gives EM≲2^h, since M²≤Eq/9
and 3CM+3CZ+EZ/M=o(Eq). Multiply (10) by M and replace
q by b2^t−1. Dropping C³ on the right leaves the positive sum

    M³+3CM²+3CZM+2C²W+CW²+EZ+EM,

divisible by 2^min(t,3r), again impossible by M,E≲2^h.
We now have M≥√q/3 and therefore N≲2^((r+h)/2). Since
E≲2^(r+h), (8) gives EN²≲2^(r+h).

For the last step put z=C³/2^t, a rational with denominator ≤2^O(L)
and z≲2^h. Put P=K/2^t, using K from the cubic reduction.
The denominator of P is also ≤2^O(L) since 2^min(t,3r) divides K.
Using the above bounds gives K≲2^(3r+h), so P≲2^(2h).
By the expanded identity

    bEN² = zC + 3zN + G,           G=2zW+P.

We have K≥2^min(t,3r). From its formula K≲2^(2r)(1+E+N²)
since E≤2^(2r), N≤2^r eventually. Therefore either E or N²
is at least 2^(r−h−O(L)). Since EN²≲2^(r+h), this implies
N≲2^h or E≲2^(2h).

Use the divisibility of E²+WN³+EN² by 2^r from K.
Write U=3zN+G. Substitutions modulo 2^r below are understood
after multiplying through by the square of the common denominator
2^max(t−3r,0) of z and P. This costs a factor at most 2^O(L).

* If N≲2^h multiply by b²N⁴ and substitute bEN²=U modulo 2^r.
  The resulting positive sum U²+Wb²N⁷+bN⁴U has size ≲2^(7h).
* If E≲2^(2h), multiply instead by (bE)². Substitute bEN²=U
  twice to obtain

      b²E⁴ + W(3zU+GbEN) + bE²U.

  This is positive and has size ≲2^(8h)+2^(r/2+9h/2).
  Indeed N≲2^((r+h)/2)/√E, so E² zN≲2^(r/2+9h/2)
  and EGN≲2^(r/2+7h/2). The remaining terms obey the same
  bound directly.

In either case clearing denominators gives a positive integer
divisible by 2^r and strictly smaller, by (r−9h)/L tending to
infinity. This proves (9). In particular the upper limiting
share of a single payment at log n=3a+o(a) is at most 26/87.
