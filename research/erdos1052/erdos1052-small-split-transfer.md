# Small transfer to genuinely split primes

Let $D>1$ be the [binary transfer to genuinely split receivers](erdos1052-split-transfer-layers.md).
For odd $3\le D\le211$, the replay and layer arguments below leave
only $N=90$ at $D=3$ and [Wall's number](https://doi.org/10.4153/CMB-1975-021-9)
at $D=125$. This allows every nonsplit odd base to occur at an
arbitrary exponent.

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
The previous replay through 113 visited 301,110 residual states
and 3,460 binary forest states, with largest horizon 1,697. It
checked 14 full seeds. Its special ledger was $D=25$, with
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

## Extending the exact residual search

At remaining abundance $N/M$ and cost $w$, each mandatory
base $p$ needs its own row of size at least $p^{\max(1,v_p(M))}$.
If the next row is at least $x$, multiplying the individual
abundance bounds gives a stronger cutoff than using $x$ for
every remaining row. If $w-1$ bases are mandatory, a row of
any other base must use the only spare dyadic unit. It has
$x+1=2d$. Every factor of $d$ outside the mandatory bases must
cancel in full against $N$, since it cannot cancel against $x$.
This permits direct generation of those $d$. The new and old
enumerators give identical ledgers through 113, with 41,395
states in the new enumeration versus 301,110 before.

The only new special ledger through 211 is $D=125$ with
residual rows $(79,157,313,625)$. There is no residual ledger
at 127. The full run visits 1,320,772 residual states and
10,521 ordinary binary forest states, with 45 direct seed
checks before the two special-ledger arguments.

## Transfer 125

The binary odd abundance is $(125/64)/(1+2^{-a})$. Put
$R=(4/3)(16/15)(64/63)(192/191)$, the pure-forest cap in
the absence of row 3. Deleting a donor $z$ and all its
ancestors costs a factor at most $(z+1)/(z-1)$.

For odd $a$, the seed pays the full nonsplit row $3^e$.
There are three odd units to 5 and all other rows are
$1\bmod3$. For an ordinary donor spending $c$ of them, its
dyadic cost has parity $1-c\bmod2$. The smallest rows for
$c=1,2,3$ are bounded below by $19,49,499$ respectively.
Among distinct one-unit donors only one can be below 79:
the next even-cost terminal after 19 is 79, and a donor
with an odd child other than the reserved 3-row has
successor at least $20\cdot7$. For any partition of up to
three units these bounds give inflation at most $(10/9)^2$.

For $4\mid a$, again there is no direct 5 and there are three
odd units. The unique seed root $y\equiv2\bmod3$ pays $3^e$.
Seed primes are $1\bmod8$ by their order, and the quadratic
character of 2 gives the stronger residue $1\bmod16$.
Thus $y$ has cost one and contributes at most $18/17$ if
charged. Ordinary donors have the same bounds as above.
In either phase, if $e\ge3$ then row $3^e$ can charge only
if $e\equiv2\bmod4$, hence $3^e\ge729$, with inflation at
most $365/364$. In the four-divisible phase, if both $y$
and $3^e$ charge, at most one other unit remains. The pure
cap times these inflation bounds excludes $e\ge3$ in both
phases.

For twice-odd $a$, at least one unit comes from the seed,
leaving at most two odd units. If $e\ge3$, the unique
supplier $y$ to $3^e$ has size at least 53. If $y$ charges,
its successor includes $3^e\cdot5$ in its odd part. An
ordinary donor containing $y$ as a child is also large.
All other donors satisfy the preceding bounds. Each of the
at most two charged paths therefore inflates by at most
$10/9$. If the binary group has no row at base 3, all its
odd rows are $1\bmod3$ and the same bound holds. Thus
$R(10/9)^2$ excludes both absence of base 3 and $e\ge3$
when $a\ge6$. At $a=2$ the seed alone cannot pay all three
units.

The [binary replay](erdos1052-split-transfer-125.py) deletes
row 3 or 9. Deleting 9 removes one payment to 5 and leaves
target $225/128$ instead of $375/256$. When there is an
exceptional supplier to the deleted row, the replay uses the
fixed factor 3 or 9 in that supplier's successor. It leaves
no head for this row if it is a seed root. When it can be a
terminal of the reduced forest, it gets one additional path
allowance. Ordinary rows are $1\bmod3$, so their cost parity
follows from the odd factor of their successor. The searches
give $a\le34$ for odd and four-divisible phases, and exclude
row 9 in the twice-odd phase above $a=4$.

For $a=2m$ with $m$ odd and simple row 3, take $m\ge83$.
Neither Sophie Germain half can be pure. The positive half
would exceed the entire binary abundance, and the negative
half is excluded by the preceding chain argument. Of the
three units, one half therefore spends exactly one. Its
abundance is $(5/4)/(1\pm2^{(1-m)/2}+2^{-m})$, within
$2^{-40}$ of $5/4$ and below $4/3$. It omits row 3 and its
supplier. Its full rows are $1\bmod3$, with at most one
odd unit going to 5. The two exact half-open gap checks
around $5/4$ exclude both signs. This leaves $a\le162$.

Exact seed closure rejects the remaining odd and
four-divisible exponents. The twice-odd seeds use
[PARI/GP proven factorisation](erdos1052-split-transfer-125.gp).
The only accepted exponent is 18. The check verifies the
entire unitary-product identity. The transfer supplies three
units to 5 and residual row 79 supplies its fourth unit, so
5 is genuinely split. The main verifier invokes this check
and requires `gp` on the path.
