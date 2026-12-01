# Ancestor returns strengthen the path bound

Let \(p^E\) be an odd repeated component of a unitary perfect
number. A simple row \(x\) in its forest supplies \(h=v_p(x+1)>0\).
Let \(k\) be the number of simple edges from \(x\) to its simple
root. Let \(L\) be the sum of all \(p\)-valuations returned by
the strict ancestors on this path. Then
\[
  2h+L\le E.
\]
Write \(g=E-2h-L\). The [half-return depth inequality](erdos1052-half-return-depth.md)
can be sharpened to
\[
  h < (k+1)g + k\log_p4+\log_p30.                      \tag{1}
\]
Thus the relevant shortfall on a path is from the joint
constraint \(2h+L\le E\). This allows arbitrary side branches
and arbitrary costs on the ancestors.

In the equality case \(g=0\), let \(d_2=\operatorname{ord}_p(2)\).
Then
\[
  p^h+1 < 2^{d_2}(1+p^{-L}).
\]
In addition, if \(E=2^t\) with \(t\ge1\), equality forces
the whole odd successor to be the one simple root in question,
the returning row has \(x+1=2p^h\), and \(p^h\equiv3\bmod4\).

For example, three returns of size \(E/4\) cannot be stacked
on one path when \(E=2^t\) and \(t\ge3\).
At the lowest site we would have \(2h+L\ge E\),
so equality would require the even power \(p^{E/4}\)
to be \(3\bmod4\). More generally, if the external deficit
is \(d=O(\log E)\) at fixed \(p\), a site with
\(h\) a positive fraction of \(E\) must have
\(E-2h-L\gg_p E/\log E\) for any fixed bound on \(d/\log E\).

## The denominator of the reverse sum

Use the notation of the [path and cofactor identities](erdos1052-half-return-depth.md#path-and-cofactor-identities).
Thus the exact root relation is \(z=Mx-V\), where \(M\)
is the product of the even path multipliers and
\(r=(M+V)/M\) is the reverse sum of their partial reciprocals.
Write \(x=Up^h-1\), \(Q=(p^E+1)/z\), and
\[
 B=(1+Q(M+V))/p^h,\qquad
 p^{E-h}+B=QMU .
\]
Here \(Q\) and \(U\) are units at \(p\), and \(v_p(M)=L\):
the factor removed at each step is its simple child,
which is distinct from \(p\). The full returned exponent
\(H\) is less than \(E\), by the forest abundance and
the even cofactor. Thus \(L<E-h\), and the last identity
gives \(v_p(B)=L\). With \(s=E-2h\), the previous bound
\(B<2p^s\) forces \(L\le s\).

As before, \(\theta=UB/p^s\) lies strictly above \(r\),
with \(\varepsilon=\theta-r<15p^{-h}\). The reduced
denominator of \(\theta\) is now exactly \(p^{s-L}=p^g\).
For a truncation of \(r\) whose final partial product is
\(P\), the next multiplier is strictly less than \(4p^g\)
if \(P\le1/(2p^g\varepsilon)\), by rational separation.
The full product \(M\) is at least \(1/(p^g\varepsilon)\).
Crossing the threshold therefore gives
\[
 p^{h-g}/30< (4p^g)^k.
\]
This proves (1). In the case \(d=O(\log E)\) the old cost
bound \(k\le C<d\log_2 p\) gives the claimed lower bound
on \(g\) for large \(h\).

If \(g=0\), the bound on \(B\) forces \(B=p^s\).
Putting \(Y=p^h\), the exact relation becomes
\[
 r=U\,\frac{Y-p^{-s}}{Y+1}.
\]
It follows from \(r<2\), \(Y\ge3\) and even \(U\) that
\(U=2\). Thus \(\theta=2\) and
\(\varepsilon=2(1+p^{-s})/(Y+1)\). Every multiplier
before the threshold \(1/(2\varepsilon)\) is reached
must equal two. A run of \(d_2-1\) such steps from \(x\)
would produce \(2^{d_2-1}(x-1)+1\), a multiple of \(p\)
larger than \(p\), contrary to primality. The threshold
is therefore strictly less than \(2^{d_2-2}\), yielding
the bound on \(Y+1\).

Also \(QM=p^s(Y+1)/2\) and
\(M-V=M(2-r)=(p^s+1)/Q\). Hence \(Q\mid p^s+1\).
If \(E\) is a power of two, every odd prime divisor of
\(p^E+1\) has order \(2E\) for \(p\), and \(0\le s<E\).
It follows that \(Q\) has no odd prime divisor and
\(Q=2\) since \(v_2(p^E+1)=1\). This also forces
\(Y+1\) divisible by four, proving the equality claims.

## Large sites cannot share their entire depth budget

For each return site, take its initial upward path through
the first step at which the product of its multipliers exceeds
\(T=1/(2p^g\varepsilon)\). If \(T<1\), keep only the site.
For the resulting suffix with \(\ell\) edges, every
multiplier is less than \(4p^g\) and
\[
 \ell>\frac{h-g-\log_p30}{g+\log_p4}.
\]
The right side is negative when \(T<1\). Otherwise the
inequality follows from the same crossing argument.

Take two sites with respective returns and gaps \(h_i,g_i\)
and \(h_j,g_j\). If \(h_i>g_j\) and \(h_j>g_i\), the
two suffixes are disjoint. At a shared ancestor either
one distinguished site is that ancestor, or the two
sites lie in different child trees of their first common
ancestor. Entering that ancestor from the other site
would use a multiplier at least \(2p^{h_i}\), from
the ancestor's own return or from the sibling subtree.
A simple subtree containing a return of \(h_i\) has
root value at least \(p^{h_i}\) by multiplication of
its row equations. In either case the multiplier exceeds
\(4p^{g_j}\) because \(p\ge3\) and \(h_i>g_j\).
This is incompatible with reaching that vertex on the
suffix.

In particular, two sites both returning more than \(E/3\)
have disjoint suffixes, since each \(g_i\le E-2h_i<E/3\).
Let \(\rho=E-h_1-h_2\). Their combined depth must be paid
from the same full forest cost \(C\). In the preceding
lower bound replace \(g_i\) by \(s_i=E-2h_i\), which
weakens it. The resulting bound is convex as a function
of \(s_i\) for \(E\ge4\), since it equals
\((E/2-\log_p30+(3/2)\log_p4)/(s_i+\log_p4)-3/2\).
Averaging at \(\rho=(s_1+s_2)/2\) gives
\[
 C > \frac{E-3\rho-2\log_p30}{\rho+\log_p4}.
\]
This forces
\(\rho>(E-C\log_p4-2\log_p30)/(C+3)\). In particular,
a small cost cannot be used twice by placing two
near-half returns on a common trunk.

The [path replay](erdos1052-half-return-depth.py) includes an
actual successor path with \(L>0\) and checks the sharper
denominator.
