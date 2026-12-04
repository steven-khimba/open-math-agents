# Terminal supply constrains full-primary chain covers

Let \(N\) be unitary perfect and partition its full odd prime-power
components into \(h\) increasing chains, with \(x\mid y+1\) at each
link. Call the largest row on each chain its terminal. The odd
valuation identity implies the following restrictions for any \(h\),
with arbitrary link multipliers and arbitrary repeated primes.

## Which primes have to be terminals

Write \(a=v_2(N)\). If \(p^e\) has an immediate larger row \(y\) on
its chain, then \(p^e\mid y+1\). This one contribution consumes the
entire demand \(e\) in
\[
 v_p(2^a+1)+\sum_{z\parallel N,\ z\text{ odd}}v_p(z+1)=e,
\]
where the sum is over full odd prime-power components. Thus no other
row, including the binary component, can supply \(p\).

It follows that every odd prime dividing \(2^a+1\) is the base of a
terminal. For an odd row \(y\) with immediate smaller row \(x\), every
odd prime dividing \((y+1)/x\) is also the base of a terminal. Here
\(x=1\) if the chain starts at \(y\). If \(x>1\), its own prime
cannot divide that quotient because its demand is saturated. All other
prime factors must be terminals since \(y\) is outside their selected
incoming link.

Consequently any sorted prefix of a proposed chain cover identifies a
set \(S\) of forced terminal bases by factoring these quotients. The
recipient rows need not yet have appeared. If one already appears, its
chain cannot extend. If \(|S|>h\), the prefix is impossible. The
stronger inequality with the binary seed included is
\[
 \big|S\cup\{p:p\mid 2^a+1\}\big|\le h.
\]

## Bounded exponent when all terminal bases are fixed

If \(|S|=h\), every seed prime is in \(S\). More generally take any
fixed set \(S\) containing every seed prime. For \(p\in S\) such
that the order of 2 modulo \(p\) is even, let \(d_p\) be half that
order. A prime of odd order never divides the seed. For a seed prime
\(p\), the quotient \(a/d_p\) is odd, and odd lifting gives
\[
 v_p(2^a+1)=v_p(2^{d_p}+1)+v_p(a/d_p).
\]
In particular, for
\(K_S=\prod_{p:\,d_p\text{ defined}}p^{v_p(2^{d_p}+1)}\),
one has \(2^a+1\mid K_Sa\). This makes the exponent bound explicit.
For example \(d_p\le(p-1)/2\) gives
\(a\le\max(3,\sum_{p\in S}(p+1))\), using \(\log_2 a\le a/2\) for
\(a\ge4\). Thus a finite prefix search for an exponent bound may
retire a branch as soon as it fixes every terminal base.

## One terminal base free

Suppose \(|S|=h-1\) and put \(B=\max(\{9\}\cup S)\).
For \(a>B^3\), write \(a=bm\) with \(b\) a power of 2 and \(m\) odd.
Then exactly one of these alternatives holds.

1. \(m=1\) and \(2^a+1\) is prime.
2. \(b\le B\), \(m>B^2\) is prime, all prime factors of \(2^b+1\)
   lie in \(S\), and \((2^a+1)/(2^b+1)\) is a power of a single prime
   outside \(S\).

For each \(d\mid m\), [Zsigmondy's theorem](https://doi.org/10.1007/BF01692444)
provides a prime of order \(2bd\) dividing \(2^{bd}+1\), and hence
the seed, except when \(bd=3\). Distinct layers give distinct
primes, and each layer with \(bd>B\) requires a terminal outside
\(S\). There is at most one such terminal. If \(b>B\), the first
and last layers therefore force \(m=1\). The seed then has no
prime factor in \(S\), so is an odd prime power \(q^j\). If \(j\)
had an odd prime divisor, factoring \(q^j-1=2^a\) would give an odd
factor greater than one. If \(j\) were even, the two even factors
\(q^{j/2}-1\) and \(q^{j/2}+1\) would be powers of 2 differing by
two, forcing \(a=3\). Hence \(j=1\).

If \(b\le B\), then \(m>B^2\). A composite \(m\) would have a proper
divisor at least \(\sqrt{m}>B\), so that divisor and \(m\) itself
would give two layers outside \(S\). Thus \(m\) is prime. The prime
outside \(S\) has order \(2bm\) and does not divide \(2^b+1\).
Every seed prime \(p\in S\) already divides \(2^b+1\) because its
half-order divides \(bm\) and is less than \(m\). Its valuation there
equals the seed valuation by odd lifting, since \(p\ne m\). This
gives the second alternative.

For example, the three-chain prefix
\((3,5,1459),(7,13),(67)\) forces \(S=\{17,73\}\), since
\(1460/5=4\cdot73\) and \(68=4\cdot17\). Among powers of 2,
only \(b=4\) has \(2^b+1\) supported on this set. Indeed
\(\operatorname{ord}_{17}(2)=8\) and
\(\operatorname{ord}_{73}(2)=9\).
Beyond \(a=73^3\), this prefix therefore requires a prime Fermat
seed or a prime odd index with \(a=4m\) and
\((2^{4m}+1)/17\) a prime power.

Without fixing any prefix, the same layers give
\(\tau(m)-[b=1\text{ and }3\mid m]\le h\). This is a necessary
bound for all full-primary covers, independent of prime exponents.

## Classification at odd binary exponent for three chains

If \(a\) is odd, the seed \(2^a+1\) supplies at least one factor of 3.
Thus 3 is a terminal base from the start, and the known incoming supply
of 3 includes one copy before the search sees any odd row.

With this seed constraint the three-chain ceiling audit terminates.
Its six successive layers contain `[3, 5, 7, 4, 2, 0]` live prefixes.
For this audit all three terminal slots remain available, including
branches with a complete support set. At each visited prefix the
replay records its abundance and the tail bound at the first odd row
beyond the cutoff, as in the two-chain census. The maximum is
\(160/81\), so \(2^a\le80\) and \(a\le6\). The only odd possibilities
are \(1,3,5\). For each, the replay uses the exact seed and exact target
\(2^{a+1}/(2^a+1)\). The only matches are \(6\) and \(90\), both
attaining \(a=1\).

Run `python3 erdos1052-primary-chain-terminal-probe.py --odd-census`
from this directory to reproduce the bound and classification.

## Two large binary suppliers are impossible for three chains

Let $L=22{,}732{,}654{,}077{,}552$. In a three-chain cover, at most
one prime greater than $L$ divides $2^a+1$. More generally, if $a\ge69$ then at most one terminal base exceeds $L$. The two reserved slots in the replay do not require a supply from the binary component.

To test the contrary, reserve two terminal slots for the two seed
prime factors greater than $L$. Prefix rows $y$ with $y+1\le L$
can collectively force at most one other terminal base. The abundance
search therefore allows at most one forced base from the prefix,
keeping all three physical chains and dropping a tail bound only
when its terminal has already appeared. The two large seed primes
cannot be supplied by any inspected row.

The replay visits 24 successive layers, with no live prefix in the
last layer. The largest $y+1$ allowed by any expansion cutoff is
exactly $L$. Thus every row actually considered is small enough
for the reserved-slot assumption. Every prefix ends or exits beyond
its cutoff. The maximum over those two cases is
$$
 M=\frac{263723465977797583831040000000000000}
         {131861732988898791915823891843593309},
 \qquad
 \frac{M}{2-M}<2^{69}.
$$
It follows that $a\le68$, whereas two seed primes greater than
$L$ require $2^a+1\ge(L+1)^2>M/(2-M)+1$. This contradicts the
bound $2^a\le M/(2-M)$.

Run `python3 erdos1052-primary-chain-terminal-probe.py --two-large-seed-primes` to replay this exclusion.

For $b=2^{v_2(a)}\ge 2^{44}$, a primitive prime from any seed
layer is greater than $L$. The layers at $b$ and $bm$
would therefore give two such primes if $m>1$. Hence $a=b$,
and all prime factors of the Fermat seed $2^a+1$ are greater
than $L$, so the seed is prime by the prime-power argument above.

There is also a global two-form reduction for $a>L^2$. If $m$
is composite, its largest proper divisor $d$ satisfies
$bd\ge\sqrt{ba}>L$. The layers at $bd$ and $a$ would yield
two seed primes greater than $L$. If $m=1$, the Fermat seed
must again be prime. The remaining case is $m$ prime and
$b\le L/2$, since otherwise both the first and final layers are
too large. Here $m>L$, so every seed prime at most $L$ belongs
to $2^b+1$ and has its full seed valuation there. It follows
that $(2^a+1)/(2^b+1)$ is a single prime power, and $2^b+1$
has at most two distinct prime factors.

## Unrestricted three-chain probe

The [finite-depth replay](erdos1052-primary-chain-terminal-probe.py)
uses the same upper envelope as the [two-chain census](erdos1052-two-primary-chain-census.md),
dropping the tail factor for a chain already closed by terminal supply.
It discards prefixes with more forced bases than terminal slots and
retires those that fix all slots. With one slot left, a child that
keeps it free must have \((y+1)/x\) supported on \(\{2\}\cup S\).
The replay generates those quotients directly by enumerating products
of powers of the allowed primes.

The unrestricted probe retains 30,336 live prefixes at depth eleven.
It leaves the even-exponent part of the width-three classification
open.
