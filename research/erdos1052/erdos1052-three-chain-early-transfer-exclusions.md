# Early transfer exclusions in the large seed branches

These exclusions use the [prime predecessor theorem](erdos1052-three-chain-unrestricted-terminal-descent.md#the-first-odd-transfer-and-its-following-row).
The outer hypothesis is a full odd-primary cover by three increasing
divisibility chains. Write $a=v_2(N)$, $p$ for the moving large seed
prime and $e=v_p(N)=2^v$. We take $a$ sufficiently large and
$e\ge2^{44}$, so no small terminal factor can divide $p^e+1$.
Indeed every odd prime divisor has order $2e$ for base $p$, hence
exceeds the cutoff for the other two terminal bases.

The immediate row below $p^e$ is consequently the prime
$q_1=(p^e+1)/2$. The next row, which exists and is prime by the
same theorem at the first pure row, is a large prime factor of
$(p^e+3)/2$. In particular, every bounded prime dividing
$p^e+3$ must receive outside the selected link and is therefore
a terminal base. This does not depend on the exponents of the
other two terminal primaries.

## Prime-index branch

Write $a=bm$, $b=2^u\in\{2,4,8,16\}$ and $m$ a large prime.
Let $r=2^b+1$, so $rp=2^a+1$. If $p^e\equiv4\bmod7$, then
7 divides $p^e+3$ and must be a terminal base. The other
two terminal bases are already $r$ and $p$. The two bounded
ones are shared by the [two-shared-base theorem](erdos1052-three-chain-two-shared-bases.md),
and hence neither can occur as a simple row.

The exact replays now fix terminal support to $\{7,r,p\}$,
credit one guaranteed seed copy of $r$, and reserve one slot
for $p$. They reject the rows 7 and $r$, and impose the
[profile at 3](erdos1052-three-chain-three-supply.md).
Both the supply and absence constraints are necessary, regardless
of how the full powers of 7 and $r$ are ultimately assembled.
In all seven remaining phase and donor combinations,
the abundance tree terminates. The largest expansion cutoff
for any successor is $7{,}689{,}518{,}833{,}998{,}452$ and
each cap gives $2^a<2^{100}$. Since $p$ eventually exceeds the
cutoff, the reserved slot is valid. The caps contradict large $a$.

The modular test can be expressed without constructing $p$ or $e$.
If $m\equiv1\bmod3$, then $p\equiv1\bmod7$. If $m\equiv2\bmod3$,
then $p\equiv4\bmod7$ when $u$ is even and $p\equiv2\bmod7$
when $u$ is odd. The condition $p^e\equiv4\bmod7$ is therefore
equivalent to $m\equiv2\bmod3$ and $u\equiv v\bmod2$.
This rules out that entire congruence branch for sufficiently
large $a$ and $e\ge2^{44}$.
Run `python3 erdos1052-primary-chain-terminal-probe.py --prime-index-terminal-seven` to reproduce the exclusion.

The parallel search found a wider finite grid. Use the 96
invertible residues of $m$ modulo 360 and the 24 residues
of $v$ modulo 24. For each phase $b$ test primes $t\le10^7$,
$t\ne r$, with odd part of $t-1$ dividing $2^{24}-1$ and
$2^{360b}\equiv1\pmod t$. These conditions make $p^e\bmod t$
depend only on the two grid coordinates. Each tested divisor
of $p^e+3$ must be the same remaining bounded base, so two
distinct divisors exclude the cell. The terminal-7 certificate
also excludes any cell with divisor 7. The combined counts
are $608,640,656,672$ out of $2304$ cells for phases
$2,4,8,16$ respectively, in either remaining donor profile.

## Fermat branch

Write $a=2^u$, so $p=2^{2^u}+1$. Since $p$ is prime,
$p\bmod t$ is nonzero for every fixed prime $t$ under
consideration once $a$ is large. For the primes in the
finite replay, the odd part of $t-1$ divides $2^{24}-1$.
Thus for $u,v\ge24$ the residue $p^{2^v}\bmod t$ depends
only on $u$ and $v$ modulo 24. The finite arithmetic
traverses the 576 pairs using representatives 24 through 47.

For a chain staying pure until row $j$, the row must be
$$
z_j=\frac{p^e+2^j-1}{2^j}.
$$
The prime predecessor theorem makes each of the first
six pure rows prime, if reached. For each of the 576
pairs the replay finds some prime
$t\in\{7,11,19,29,41,43,61,113\}$ and $2\le j\le6$
dividing this candidate. An actual pure prime row would
eventually exceed $t$. Hence the first odd transfer has
index $i\le j-1\le5$. Since the first link is pure, its
index lies in $\{1,2,3,4,5\}$, and the offset
$2^{i+1}-1$ lies in $\{3,7,15,31,63\}$.
This finite cover was found in the parallel research pass.

A second modular cover finds at least three distinct small
prime divisors of $p^e+3$ in 70 of the 576 pairs. Each
would occupy a bounded terminal, so those pairs are
impossible. Additionally, $p^e\equiv4\bmod7$ exactly
when $u\equiv v\bmod2$. In those classes 7 must be a terminal.

For the supplier-11 profile, 7 is necessarily simple.
Indeed, if 7 is absent or repeated, the two outside chains
start at least at 13 and 19 and contribute at most $35/27$.
The chain starting $3,11$ has its next row at least 43:
the multiplier is even and is $1\bmod3$.
Its abundance is at most $(4/3)(12/11)(44/42)=32/21$.
The total cap $1120/567$ is below the target at $a=20$.
Therefore 7 cannot occupy a shared terminal in that profile,
excluding the equal-parity classes. The union with the triple
factor cover excludes 304 residue pairs for supplier 11.
Run `python3 erdos1052-primary-chain-terminal-probe.py --fermat-early-transfer` to replay both finite covers.

## Evidence boundary

These cases illustrate the
[proof-by-exclusion stages in the Zeta23 repository](https://github.com/HMarcusWH/zeta-23-lean#the-proof-route).
The fingerprint here is a divisibility of $p^e+3$. The
prime predecessor theorem prevents the divisor from moving
into a selected chain row. The terminal budget then fixes or
limits the shared support, and the final finite replay proves
the contradiction under those hypotheses. The analytic input
is a written proof using effective Diophantine estimates.
The finite replay checks arithmetic and the stated search
bounds, and its certificate has the branch scope above.
