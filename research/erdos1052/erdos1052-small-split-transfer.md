# Small transfer to genuinely split primes

Let $D>1$ be the [binary transfer to genuinely split receivers](erdos1052-split-transfer-layers.md).
For odd $3\le D\le113$, the replay and layer arguments below leave
only $N=90$ at $D=3$. This allows every nonsplit odd base to occur
at an arbitrary exponent.

## The full-primary replay

The [fixed-transfer enumeration](erdos1052-small-binary-transfer.py)
already treats every residual row as a prime power. Its exact
remaining abundance is $2^b/D$ and its dyadic cost is $b$, where
$b=1+\lfloor\log_2 D\rfloor$. Each prime dividing $D$ must have
exponent at least two in the residual, since it is genuinely split.

The [new binary replay](erdos1052-small-split-transfer.py)
enumerates odd full primary rows in increasing order. The successor
of a row is a power of two times some unconsumed full earlier rows
times part of the transfer. Each nonsplit receiving primary is
paid in full by one row, so this covers every option, and each
base can be used once. Among unsearched paths, each visible head
and each unspent transfer unit can account for at most one path.
The remaining terminals are Mersenne primes. If the next row is
above $H$, the log-abundance tail is bounded by $c/H$, where
$c=2(\#\text{heads}+\#\text{unspent units})+8$. This follows by
telescoping along paths, then summing the Mersenne geometric tail.
The verifier picks $H$ making the resulting rational upper bound
strictly below the transfer mantissa. An exact finite bound on
$a=v_2(N)$ follows from the largest such upper bound. For each
remaining $a$ the binary seed determines the nonsplit full
descendants uniquely. A second payment to any nonsplit base,
or a payment to an unavailable residual base, rejects the seed.

Run `python3 erdos1052-small-split-transfer.py` from this directory.
The replay visited 301,110 residual states and 3,460 binary forest
states, with largest horizon 1,697. It checked 14 full seeds.
The only ledger requiring a different proof is $D=25$, with
residual rows $7,13,25$. The earlier
[small-transfer result](erdos1052-small-binary-transfer.py)
uses transfer to all repeated bases and requires simple binary
rows. The proof below allows full binary primaries in that ledger.

## An independent exclusion for split transfer 3

Here $b=2$ and the residual abundance is $4/3$. The full power
$3^e$ lies there, with $e\ge2$. There must be exactly one other
row, whose value is $3(3^e+1)/(3^e-3)$. This is 5 for $e=2$
and less than 5 for $e\ge3$. The residual is therefore $5,9$.

Any pure forest of full odd primaries omitting the bases 3 and 5
has abundance bounded by
$$
 P=\frac87\frac{14}{13}\frac{104}{102}\cdot
         \frac{16}{15}\frac{64}{63}\frac{192}{191}
  =\frac{4194304}{3068415}.
$$
To see this, every row is $1\bmod3$ by closure, and unary
edges have odd dyadic cost. The path starting at terminal 7,
if present, can pass through 13. After 13 its next row is at
least 103: the unit step gives the forbidden power 25, and a
merge or higher unary step is larger. If it skips 13, its
next row is at least 55, which gives a smaller total bound.
The other terminal paths start at Mersenne primes at least
31. Starting at 31 and 127 and then overcounting all odd
Mersenne exponents at least 9 gives the last three factors
in $P$. The path bound at terminal $t$ is $(t+1)/(t-1)$.

When $a$ is odd, the seed supplies 3 directly and uses the
only transfer unit. The binary forest is pure and must have
abundance $(3/2)/(1+2^{-a})$. This exceeds $P$ at $a\ge5$.
At $a=3$ the seed supplies two copies of 3, so only $a=1$
remains, giving $90$.

When $a$ is even, the seed is $2\bmod3$, and has no direct
transfer to 3. Thus exactly one binary seed row $y$ is
$2\bmod3$. It spends the one transfer unit. Removing this
root leaves a pure forest omitting 3 and 5. We have $y\ge17$,
since the only smaller eligible prime power is 11, whose
base-2 half-order is odd. At $a\ge6$ the bound $P(18/17)$
is already below the required abundance. The seed 5 at
$a=2$ would supply the forbidden residual base 5, and the
seed row 17 at $a=4$ sends two units to 3. Thus $90$ is the
only solution with split transfer 3.

## Transfer 25 at odd exponents and multiples of four

In the residual ledger $7,13,25$, the rows pay all of their
receivers except 5, which receives both its copies from the
binary group. Because 5 is genuinely split, those two copies
must come from distinct suppliers. At odd $a$ and at $4\mid a$,
the seed is coprime to 5, so both suppliers are odd rows.

At odd $a$, the seed pays the entire nonsplit row $3^e$, so
no binary row is $2\bmod3$. At $4\mid a$, put $k=2^{v_2(a)}$.
The seed is $2\bmod3$, so a unique seed root $y\equiv2\bmod3$
pays the entire row $3^e$. Every seed prime has order divisible
by $2k$, so $y\ge2k+1$ and $y\equiv1\bmod8$. Other than $y$ and
$3^e$, every binary row and each of its nonsplit children is
$1\bmod3$. A donor to 5 among these rows has even dyadic cost
and is at least 19. The same holds at odd $a$ where $y$ is absent.

Suppose $e\ge2$. Delete both charged rows and their ancestors.
The retained pure forest has no terminal 3 or 7, so its abundance
is at most $R=(16/15)(64/63)(192/191)$. A donor at $3^e\ge9$
contributes at most $5/4$ along its path, and an ordinary donor
contributes at most $10/9$. If the even-phase root $y$ is a donor,
it contributes only its own factor, at most $10/9$. Thus the
full binary odd abundance is at most $(25/18)R$. This is below
$50/33$, the required abundance at $a=5$, and hence also below
the required abundance at $a\ge8$. The row 3 is simple.

Delete row 3, so that the limiting abundance target is $75/64$.
For an ordinary row the successor is $2^u5^c$ times its full
children, with $c=0$ or $1$. Those children are $1\bmod3$, so
$u$ is odd for $c=0$ and even for $c=1$. At an even exponent
the verifier allows one exceptional seed root $y$. Its cost is
one by $y\equiv1\bmod8$, so its successor is $6\cdot5^c$ times
its remaining children. It must have a child other than 3, since
otherwise it would be 5 or 29, both $5\bmod8$. The verifier never
leaves this seed root available as a child. It still lies on a
path with a remaining child, so the same tail bound applies.

The exact searches with and without the exceptional root visit
6,341 and 3,407 states respectively, both with largest horizon
464,174,153,480. Both caps force $a\le34$. Exact seed closure
rejects every odd $a\ge5$ and every multiple of four through 34.
The residual cost of five excludes $a<4$.

## Transfer 25 at twice an odd exponent

Write $a=2m$, with $m$ odd. The seed contains $5$ with valuation
$1+v_5(m)$, so $5\nmid m$ and precisely one unit comes from an
odd donor. The seed factors as the coprime Sophie Germain halves
$S^{\pm}=2^m\pm2^{(m+1)/2}+1$. Their nonsplit full-primary forests
are disjoint. The seeds at $m=1,3$ give too little supply or
force the forbidden residual base 13 respectively. Take $m\ge7$.

If the direct and odd payments lie in different halves, the half
with only direct payment has a pure forest of abundance
$5\cdot2^C/S^{\pm}$. For $m\ge9$, its dyadic cost is $m-2$
and the abundance lies between $640/545$ and $640/481$, strictly
between $R$ and $4/3$. At $m=7$ the corresponding abundance is
$32/29$, also in that interval. The forest cannot contain simple
3 because its abundance is below $4/3$. It omits 7 as well,
so its pure path cap is $R$, a contradiction.

Thus the payments lie in the same half. The positive half
cannot be pure: its abundance would be at least $256/145$,
above the entire binary odd abundance $25/16$. The negative
half is pure. Write $m=2h+1$ and $x=2^h$. Its cost is $m$
and its abundance is $2x^2/(2x^2-2x+1)<x/(x-1)$. Every row
exceeds $x-1$, so each Mersenne terminal costs at least $h+1$.
There is exactly one terminal and therefore one chain with
root $S^-$. The binary expansion of its deficit
$2^m-S^-=2^{h+1}-1$ forces the terminal $2x-1$ followed by
$h$ unit steps. Its rows are $P_j=2^{j+1}(x-1)+1$ for
$0\le j\le h$. Primality at the terminal makes $h$ even.
The direct 5 lies in $S^+$, so $m\equiv1,7\bmod8$, giving
$h\equiv0\bmod4$. The verifier checks a non-primary $P_j$
for every such $h$ from 4 through 52.

If $h\ge56$, then $29$ must divide $x-1$. Otherwise the
order 28 of 2 modulo 29 gives at least two rows divisible
by 29, requiring a repeated base. Hence $28\mid h$. Put
$z=2^{h/7}$. The row at $j=h/7-1$ is
$$
z^8-z+1=(z^2-z+1)(z^6+z^5-z^3-z^2+1).
$$
Both factors exceed one. The second reduces to $5-2z$
modulo the first, so a common prime must divide 19.
But $z$ has odd order modulo 19 because $4\mid h/7$,
whereas a root of $z^2-z+1$ modulo 19 has order 6.
The factors are coprime, contradicting a full prime power.
This closes the twice-odd case and finishes the classification.

## A bound for prime transfer at twice an odd exponent

The pure negative-half contradiction holds for any split
transfer. The only step using the direct factor 5 narrowed the
finite witnesses to $h\equiv0\bmod4$. The same verifier checks
every even $h$ from 4 through 54, and the large-$h$ proof is
unchanged. Thus at every odd $m\ge7$, the negative half must
send at least one unit to a split prime.

If the whole split transfer is a prime $D$, the positive half
must be pure. Set $b=1+\lfloor\log_2D\rfloor$. For $m\ge2b+5$
the positive half's abundance is at least
$2/(1+2^{(1-m)/2}+2^{-m})>D/2^{b-1}$, exceeding the
binary abundance budget. Therefore $m<2b+5$ for prime split
transfer at $a=2m$, with no bound assumed on the nonsplit
exponents or count.
