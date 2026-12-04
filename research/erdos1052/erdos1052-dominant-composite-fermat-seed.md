# A dominant prime factor of a composite Fermat seed

Let $a\ge16$ be a power of two, $R=2^{a/2}$, and
$2^a+1=kp$ with $p$ prime. The seed can be composite.
As usual, overlap counts distinct odd suppliers with an
upward payment across the same cutoff.

## Excluding a square return

Assume $R>16(a+1)k^2$. At overlap at most one, the
largest row cannot be $p^2$ with sole odd supplier
$x=(p-R)^2$, where $q=p-R$ is prime.
Only two local consequences of overlap one are used.
The same exclusion holds at greater overlap if no
row below $x$ pays any row strictly above $x$ and
at most one smaller row pays $x$.

Write $P=(p-2R+k)/2$, so $x+1=2pP$. Each prime
factor of $kp$ is $1\bmod 2a$ because two has order
$2a$ at that prime. Hence $k,p\equiv1\bmod 2a$,
$p>k$ and $P$ is odd with $0<P<p/2$.

Let $J$ be the rows strictly above $x$, with $h=|J|$.
The only odd supplier from below this cut is $x$,
since any other would overlap $x\to p^2$. Its input
is therefore $p^2 D k'$ with $D\mid P$ and $k'\mid k$,
where $k'$ is the other binary input to $J$. Put
$D'=P/D$. If $x$ received nothing from below, its
cut would have only binary input and the
[size-cut inequality](erdos1052-upward-supplier-height.md#exact-threshold-inequality)
would give $x<(a+1)(kp+1)$. But $R/p<1/16$ gives
$x>p^2/2$, and the hypothesis implies
$p>4(a+1)k$. Thus $x$ receives from below. At most
one smaller row pays it, and that row cannot pay
it in full. Also $q>k$ so the binary seed cannot
pay $q$. Consequently some row in $J$ pays $q$.

Let $K$ be the odd output from $J$ to its exterior
times $2^C$, where $C$ is the dyadic cost of $J$.
The cut abundance is $A_J=K/(p^2Dk')$. Write
$$
 K=(p^2+h)Dk'+E .
$$
Since the rows in $J$ lie between $x$ and $p^2$,
the same binomial bounds as in the
[prime-seed square cut](erdos1052-upward-supplier-height.md#the-cut-between-the-two-squares-is-impossible)
give $0\le p^2(A_J-1)-h<6hR/p$. Indeed
$p^2/x\le1+3R/p$ and
$(1+1/x)^{h-1}\le1+2R/p$, using $h/x<R/p$
and $R/p<1/16$. Thus
$$
 0\le ED'=Pk'\bigl(p^2(A_J-1)-h\bigr)<3hRk'.
$$

Because $q\mid K$, reduce $2D'K$ modulo $q$.
Here $p\equiv R$ and $R^2\equiv kR-1$, so
$$
 2ED'\equiv k'\bigl((h-1)R-hk\bigr)\pmod q.
$$
The two sides differ by less than $7hRk'<q$,
the last inequality following from
$7hRk'/p<7/16$ and $q/p>15/16$. They are therefore
equal as integers. Substitution then gives
$$
 2D' K=k' q\bigl(pq+h+1\bigr).
$$
Since $kp\equiv kq\equiv1\pmod R$,
$k^2(pq+h+1)\equiv1+k^2(h+1)\pmod R$. Also
$k^2\equiv1\pmod{4a}$ and $4a\mid R$. As
$h+2\le a+3<4a$, the valuation of $pq+h+1$ is
$v_2(h+2)<h+1$. The left side instead has valuation
$C+1\ge h+1$, a contradiction.

## Forcing the square return with bounded exponents

Fix constants $M,C_0$. For all sufficiently large $a$
as above with $1\le k\le a^{C_0}$, suppose an odd prime
$q$ and $e,f\ge2$ satisfy
$$
 q^f\le p^M,\qquad q^f<p^e,\qquad p^{e-1}\mid q^f+1.
$$
Then $e=f=2$ and $q=p-R$.

First, every odd integer $Q>1$ whose residue lies in
$\langle2\rangle\bmod p$ satisfies $Q\ge p/(4k)$
once $p\ge4k$. It suffices to check $Q<p/2$.
The subgroup has representatives $\pm2^j$ with
$0\le j<a$. The residue $\pm1$ gives no such $Q$,
so write $Q=|2^j-tp|$ with $1\le t\le k$:
$t=0$ would make $Q$ even, and a nearest multiple
of $p$ has $t\le k$ as $2^j<kp/2$. Now
$2^j>p/2$ and
$$
 kQ=\left|2^j(k-t2^{a-j})-t\right|\ge 2^j-t>p/2-k .
$$
The coefficient of $2^j$ is odd. This proves the
subgroup bound.

Write $n=e-1<M$ and $f=md$, with $m$ a power of
two and $d$ odd. The order of $q\bmod p$ is $2m$.
If $m>a$, the residue of $q^{m/a}$ has order $2a$
and hence lies in $\langle2\rangle$. The bound just
proved gives $q^f\ge(p/(4k))^a>p^M$ for sufficiently
large $a$. Otherwise $q$ itself lies in the subgroup
and $q\ge p/(4k)$. Since $n$ is bounded and $k$ is
at most polynomial in $a$, the inequality $q^f<p^{n+1}$
forces $f\le n+1$. The order of $q\bmod p^n$ divides
$2mp^{n-1}$, so $d$ is coprime to this order.
It follows that $q^m\equiv-1\pmod {p^n}$. The case
$m=1$ is impossible since an odd positive representative
of $-1$ is at least $2p^n-1$.

For $m\ge2$, put $R_m=2^{a/m}$, with $R_m^m=kp-1$.
The roots of $-1$ for the $m$th power have lifts
represented by the two signs of
$$
 U=R_m^j\sum_{i<n}\frac{(j/m)_i}{i!}(kp)^i,
 \qquad j\text{ odd},\quad 1\le j<m ,
$$
where $(b)_i=b(b+1)\cdots(b+i-1)$ and $(b)_0=1$.
Indeed the series is the truncation of
$R_m^j(1-kp)^{-j/m}$, and the derivative is a unit
modulo $p$. As in the original lift proof, the
coefficients have dyadic denominators only and are
at most one. Since $m,n$ are bounded, $U$ is even
for sufficiently large $a$, and
$U<(kp)^n/R_m<p^n/2$. An odd positive representative
of either lift is at least $p^n/2$. Thus
$q^f<p^{n+1}$ requires $nf\le n+1$ for large $a$,
forcing $n=1,f=2$. The unique odd root below $p$
is $p-R$.

In particular, at overlap one, if the largest row
is $p^e$ with $e\ge3$ and the upward chain into it
has bounded length, those hypotheses cannot persist
as $a$ grows with $k\le a^{C_0}$. Its sole odd
supplier has size at least $2p^{e-1}-1$, so the cut
through it needs input from below, and therefore
its exponent is at least two. The chain size bound
with seed $kp$ yields $q^f\le p^M$ for fixed $M$,
and the forced squares contradict the square cut.
For $e=2$, the same argument applies when the sole
odd supplier has exponent at least two.

## An explicit threshold without a chain-length bound

The same square conclusion holds from just
$q^f<p^e$ and $p^{e-1}\mid q^f+1$, with $e,f\ge2$,
if $a\ge8eL$ where $L=\lceil\log_2(4k)\rceil$.
In fact $p>(4k)^{e+1}$, so the subgroup argument
rules out $m>a$ using $(p/(4k))^a>p^{a/2}>p^e$,
and then gives $f\le e$. The cancellation of the
odd part of $f$ works as before. If $n=e-1=1$,
we get the required square root.

For $n\ge2$, take the same lift at depth $t$ with
$H=\sum_{i<t}(j/m)_i(kp)^i/i!$ and $U=WH$,
$W=R_m^j$. The exact denominator of $H$ is
$D=2^{s(t-1)+v_2((t-1)!)}$, with $s=\log_2 m$
and $DH$ odd.
If $2\le n\le5$, take $t=1+\lfloor e/f\rfloor$,
so $tf>e$. The
[short-lift bound](erdos1052-upward-supplier-height.md#short-lifts-give-a-near-linear-lower-bound-on-chain-length)
gives $m((s+1)(t-1)+1)\le16$ here, so $W>D$.
For all depths used below we have $mt\le4e$,
so $m(1+t\log_2 k)\le4eL<a$. This ensures
$U<(kp)^t/R_m<p^t/2$. When $W>D$, $U$ is even
and odd representatives are at least $p^t/2$.
For the short lift this gives a contradiction since
$tf>e$ and $p>2^f$.

If $n\ge6$, take successive depths
$t=\lfloor e/f\rfloor+2,\lfloor e/f\rfloor+3$,
both at most $n$, with $(t-1)f>e$. The case $W>D$
again fails. If $W<D$, the reduced denominator is
$D_0=D/W$ and
$$
 0<D_0U=DH<2D(kp)^{t-1}<p^t/2.
$$
Indeed $\log_2 D\le(s+1)(t-1)\le3e$, so
$\log_2(4D k^{t-1})\le2+3e+(e/2+2)\log_2 k
\le4eL<\log_2 p$. A positive integer representative
of either sign differs from it by a nonzero multiple
of $p^t/D_0$ and is therefore greater than
$p^t/(2D_0)>p^{t-1}$, again impossible.
Thus both depths would require $W=D$, though $D$
increases and $W$ stays fixed.

Consequently, if $R>16(a+1)k^2$ and at overlap one
the largest row is $p^e$ with $e\ge3$, then
$e>a/(8L)$. Indeed $p>k$ gives exactly one binary
copy and one odd supplier to $p^e$. The odd
supplier has size at least $2p^{e-1}-1>
(a+1)(kp+1)$ and therefore needs at least one
smaller supplier. That smaller row cannot pay
the supplier in full, so its exponent is at least
two. Below the threshold the preceding arithmetic
forces the excluded square return. The same
exclusion holds at $e=2$ if its sole odd supplier
has exponent at least two and $a\ge16L$.

## Exact replay for the eighth Fermat number

For $a=256$, the
[Brent–Pollard factorisation](https://maths-people.anu.edu.au/brent/F8.html)
has $k=1238926361552897$ and $p$ the complementary
62-digit prime. The size-cut bound $x<B^a$ with
$B=(a+1)(kp+1)$ gives $n=e-1\le328$ for the sole
odd supplier $x$ to the largest row $p^e$ at overlap
one, since $2p^n\le x+1\le B^a$.

To check a repeated supplier $x=q^f$ throughout this
range, write $f=md$, $m$ dyadic and $d$ odd. If
$m>a$, replace $q$ by $Q=q^{m/a}$ and $f$ by
$F=ad$; otherwise use $Q=q$ and $F=f$. The reduced
dyadic part $m'=\min(m,a)$ is at most $256$, and
the subgroup bound gives $Q\ge p/(4k)$. Comparing
this with $Q^F<p^{n+1}$ gives $F<441<p$ throughout
the replay. Therefore the odd part
cancels as in the lift proof, and $Q^{m'}\equiv-1
\pmod {p^n}$. The case $m'=1$ cannot have a positive
odd representative below the required height.

The [exact replay](erdos1052-composite-fermat-f8-replay.gp)
checks each dyadic $m'\ge2$ by lifting one simple
root $2^{a/m'}$ to depth $328$ and enumerating its
odd powers with both signs at each depth. Since
$Q^{m'}\le Q^F<p^{n+1}$ implies $Q<p^n$, it suffices
to test the least nonnegative representative.
The only candidate is $Q=p-2^{128}$ at $n=1$
and $m'=2$. In particular $Q=q$, but it ends in
$5$ and is composite. This rules out a repeated
supplier. It also rules out $e\ge3$, since the
size cut forces such a supplier to be repeated.

For $e=2$ and a prime supplier $x=2jp-1$, no smaller
row can pay $x$. Any other upward payment crossing
its cutoff would overlap $x\to p^2$ just above $x$.
Thus $x<B$ and $j\le159202037459547264$.
All rows above $x$ other than the seed can then
be reconstructed in decreasing order, since their
only input from an odd row below the interval is
the residual odd part of $j$.

The replay certifies the factorizations of $p^2+1$
and the three successors in a descending prime
chain $G>H>T$, where $G\mid p^2+1$, $H\mid G+1$
and $T\mid H+1$. Every other primary in these
outputs before processing $T$, including the binary
cofactor $k$, is below $2p-1$ even after multiplying
by the largest possible $j$. Also $G,H,T$ each
exceeds that $j$ and occurs exactly once in its
earlier source, so no input from $j$ can enhance
these rows. Descending reconstruction therefore
forces just the prefix of this chain above $x$.
If $T>x$, then $T<4p-1$ forces $j=1$, and both odd
factors of $T+1$ are new primes smaller than $2p-1$.
The replay verifies these comparisons and checks
that none of $G,H,T$ is $-1\bmod p$. No upper
successor can therefore pay the prime $x$. This
excludes $e=2$ as well.

Thus when the dominant prime of $F_8$ is the base
of the largest odd row at overlap one, its exponent
must be one.

## Exact replay for the fifth through seventh Fermat numbers

The [F5–F7 replay](erdos1052-composite-fermat-f5-f7-replay.gp)
gives the same conclusion for each larger prime factor
$p$ of $F_5,F_6,F_7$, using
[the known factorisations](https://www.fermatsearch.org/factors/faclist.php).
The size cuts give $n\le52,97,239$, respectively.
For a repeated donor the only reduced lift in each
replay is again $n=1$, $m'=2$, $Q=p-2^{a/2}$.
The three values are composite, divisible by
$3,5,5$ respectively.

For a prime donor $x=2jp-1$, the replay verifies a
descending chain starting from $p^2$ of respective
lengths two, three and one, counting rows below $p^2$.
It checks each exact successor factorisation and that
the total fixed valuation at every chain base is one.
All chain bases exceed the allowed bound on $j$ and
therefore cannot receive from the donor's remaining
output. All off-chain odd primaries in the combined
ledger, including the binary cofactor, are below
$2p-1$. Even multiplied by $j$ they remain below
$x$. The reconstruction therefore takes just the
prefix of the chain above $x$, and none of those
rows can supply $x$: no chain base is $-1\bmod p$
and every off-chain prime is less than $x$.
