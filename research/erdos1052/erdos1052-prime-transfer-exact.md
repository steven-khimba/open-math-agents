# Exact exclusion of prime transfers below 524,289

There is no unitary perfect number with prime binary transfer
\(5<q<524289\). In the initial range \(q<112919\), the screen
gives an exponent bound \(a\le43\) and checks all resulting
binary closures. The sole remaining case \(q=65537,\ a=16\)
is excluded by the [complete residual certificate](erdos1052-residual-65537-complete.py).
The [extension certificate](erdos1052-prime-transfer-131073.py)
excludes all 1,558 prime transfers in \([112919,131073)\).
The [next extension](erdos1052-prime-transfer-262145.py) excludes
the 10,749 primes in \([131073,262145)\).
The [third extension](erdos1052-prime-transfer-524289.py) excludes
the 20,390 primes in \([262145,524289)\).
The result allows any number of binary terminals and any
repeated odd prime powers.

The [pointwise shape theorem](erdos1052-one-return-layer-gaps.md#exponent-shapes-for-all-prime-transfers)
restricts \(a\) to \(2^s,\ell,2\ell\), with \(\ell\)
an odd prime. Write \(T_q=q/2^{\lfloor\log_2 q\rfloor}\).

## Prime-index layers

For \(a=k\ell\), \(k=1,2\), the noninitial
prime-index layer spends the sole return at \(q\). Its exact
abundance is the dyadic mantissa of
\[
  T_q(1+2^{-k})/(1+2^{-k\ell}).
\]
Call the mantissa of \(T_q(1+2^{-k})\) the target \(W_k\).

The initial layer supplies simple 3 for both \(k=1,2\), and
also simple 5 for \(k=2\). Every simple vertex of the
prime-index layer is therefore 1 modulo 3, since a vertex
2 modulo 3 would supply a second factor of 3. For \(k=2\)
it must also avoid 4 modulo 5. The replay applies these
restrictions to eligible vertices in the existing one-return
forest search and checks half-open gaps
\([W_k-2^{-b},W_k)\), counting at most one return at \(q\).
The upper endpoint is excluded from the search because the
actual normalized abundance approaches it from below.

Whenever \(k\ell\ge b+2\), the normalized value
\(W_k/(1+2^{-k\ell})\) is strictly inside the gap. It is
greater than the lower endpoint, which is above 1, so the
dyadic normalization stays in the same interval. For all
10,690 primes in the range, the replay finds \(b\le42\) at
\(k=1\) and \(b\le42\) at \(k=2\). Thus the first two
shapes give \(\ell\le43\) and \(2\ell\le38\), respectively.
## The power-of-two exponents

Let \(a=2^s\), \(s\ge6\). The replay checks that \(q\) does
not divide the seed \(2^a+1\) for the finitely many small
indices where its size permits this. A prime divisor
\(p\) of this seed has order \(2a\) for 2, and
\(p\equiv1\bmod4a\): the order gives \(p\equiv1\bmod2a\)
and quadratic reciprocity gives that 2 is a quadratic
residue, so its order divides \((p-1)/2\).
The replay checks direct seed divisibility by modular
exponentiation at indices 6 through 41. At \(s\ge15\),
the lower bound \(4a+1\) exceeds 112919.

All seed roots are simple. The seed is 2 modulo 3, so
exactly one root \(p_3\) supplies simple 3. Since
\(p_3\equiv1\bmod4a\), its successor has dyadic cost one.
It cannot be 17 modulo 18, since that would supply
\(3^2\). If it is 11 modulo 18, the odd remaining part
\((p_3+1)/6\) is 2 modulo 3, so it must contain the
only prime allowed to have that residue, namely \(q\).
All its other factors are simple vertices different
from the removed root and hence 1 modulo 3.

Removing \(p_3\) and 3 leaves a forest of abundance
\[
  \frac{W}{(1+2^{-a})(1+1/p_3)},\qquad W=3T_q/4 .
\]
This forest has at most one return at \(q\) and all its
simple vertices are 1 modulo 3. If \(W\le1\) it cannot
exist. Otherwise the replay finds a gap
\([W-2^{-b},W)\) with \(b\le42\). It rules out
\(p_3>3\cdot2^b\) for \(a\ge b+2\), since the deviation
from \(W\) is at most \(W(2^{-a}+1/p_3)<2^{-b}\).
The bound \(p_3\ge4a+1\) already suffices at \(s\ge42\).

At \(s=6,7,8,9\), one known prime seed factor in each
case is 2 modulo 3, so it must be \(p_3\). The certificate
checks its seed divisibility by modular exponentiation
and its primality by recursively verifying the full
factorisation of its predecessor and Lucas witnesses.
The factors at \(s=6,9\) supply \(3^2\). Those at \(s=7,8\)
exceed \(3\cdot2^{42}\). The factor data are available
in the [Fermat Search factor tables](https://www.fermatsearch.org/factors/composite.php),
and the replay verifies every factor used.

For gap widths at most 34, the Python replay enumerates every
possible small \(p_3\le3\cdot2^{34}\) for \(10\le s\le33\)
in the progression \(1\bmod4a\) with residue 2 modulo 3.
The C++20 enumerator handles the fourteen targets of width 38
and five of width 42, extending the ranges for \(p_3\) and \(s\)
to \(3\cdot2^{38}\) and 37, or \(3\cdot2^{42}\) and 41,
respectively. The width-38 group checks 25,753,581 moduli and
leaves the same two candidates for every member:
\[
 (s,p_3)=(11,974849),\qquad(19,70525124609).
\]
The width-42 group checks 411,943,825 moduli and retains those
two candidates together with
\[
 (s,p_3)=(21,4485296422913),\qquad(36,2748779069441).
\]
Both enumerators test seed divisibility by modular exponentiation,
so they never construct the large Fermat number. Their sieves permit
composite moduli as candidates after ruling out small prime divisors;
this can only retain extra cases. For each candidate still
compatible with \(q\), the replay certifies a gap below
\(C=Wp_3/(p_3+1)\), or uses the fact that \(C\le1\).
The actual abundance is \(C/(1+2^{-a})\), strictly below
\(C\) and inside the certified gap. This excludes every
power-of-two exponent \(a\ge64\).

## Exact residual checks

The replay follows the complete small binary seeds at the
remaining powers of two and prime-index exponents. It
spends exactly one unit at \(q\), rejects duplicate
supplies, and checks the exact dyadic cost. This leaves 15
binary closures over ten primes. It then uses exact
[residual-component enumeration and abundance bounds](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite).

In particular, when simple 3 already has its supplier
in the binary forest, a residual simple vertex must be
1 modulo 3. The residual components have a known
combined dyadic cost and must include a power at least
\(q^2\). The abundance bound lets each available prime
use either its most abundant repeated component or its
allowed simple component, and overestimates the
contribution of large primes. Where this bound does
not suffice, each exact residual tuple shares a prime
base with the binary closure. These checks exclude 14 of
the 15 closures. The remaining closure has \(q=65537\) and
\(a=16\), since \(2^{16}+1=65537\) transfers directly.
It has no simple binary vertices. Its residual problem is
an abundance of \(2^{17}/65537\) at dyadic cost 17,
with a repeated power of 65537 as a compulsory component.

The separate [65537 frontier replay](erdos1052-residual-65537-prefix.py)
forces the increasing prefix \((3,5,7,13)\). It then finds
fifth components 67, 73 and 109. The exact segmented replay
excludes 67 in 842,233 prefix states, leaving 73 and 109.
With fifth component 109, the sixth-component screen
leaves 157, 193 and 241. The
[narrow 109 replays](erdos1052-residual-65537-109-caps.py)
exclude \((3,5,7,13,109,193,841,9340957)\) and
\((3,5,7,13,109,241,457,33493)\), checking 26,269 and
2,298 prime powers. The [full sixth-component replays](erdos1052-residual-65537-109-sixth.py)
use these exclusions and close the entire 193 and 241
branches in 1,468,605 and 2,838,488 prefix states.
The only remaining sixth component after 109 is 157.
Four [local replays](erdos1052-residual-65537-109-138637.py)
exclude its seventh components 138637, 138793, 138937 and
139177 after checking 12,237, 8,149, 2,953 and 1,272 prime powers,
respectively. An [exact graph check](erdos1052-residual-65537-109-157-scc.py)
applies throughout the continuation after 109 and 157.
After removing the four terminal vertices 3, 5, 7 and 13,
every remaining vertex belongs to the single strongly connected
component containing 65537. The
[six-component exclusion](erdos1052-residual-65537-109-157-six.py)
also applies to the whole prefix after 109 and 157. Only
two optional bases can receive factors from the compulsory
even powers if there are six further components. Phase
and abundance checks rule out this case, including an
exact scan of 13,857 relaxed first values. Every continuation
therefore has exactly eight further components, each
of dyadic cost one and congruent to 1 modulo 12. The
[exponent-floor replay](erdos1052-residual-65537-109-157-eight-11.py)
then excludes exponents 6, 8 and 10 at 11 throughout this
eight-component continuation, giving an exponent of at
least 12.
At the start
\((3,5,7,13,109,157,138577)\), the frontier replay
rules out a five-component tail and leaves seven
unit-cost components. In that tail the repeated
exponent at 65537 cannot have 2-adic valuation
0, 1, 2, 3, 4 or 6. A [further phase replay](erdos1052-residual-65537-109-phases.py)
excludes 5, 9, 12, 15 and 17. The ten vertices outside
\((3,5,7,13)\) must be strongly connected. A
[separate successor check](erdos1052-residual-65537-109-simple.py)
forces at least one of the three optional components
to be a repeated prime power. A
[replay of the first optional component](erdos1052-residual-65537-109-first-repeat.py)
forces the exponents at 65537, 11, 79 and 6299 to be at least
128, 18, 14 and 16, respectively. One optional component
must exceed \(65537^{40}\). The smallest is confined to
\([2258799706,4517599413]\). The replay excludes all 901
repeated prime powers eligible to be the smallest. A
[segmented replay](erdos1052-residual-65537-109-simple-certificate.py)
then checks 16,100,243 eligible first primes. The sole first
prime with no new successor base leaves a four-integer
interval without a value 1 modulo 12. All other candidates
fail the joint support and abundance checks, closing 138577. The
[next branch at 138841](erdos1052-residual-65537-109-138841-simple.py)
also closes. Its repeated exponents are divisible by 128 at
65537 and by 16 at 11, 79 and 6311. Two replays check 194
repeated prime powers and 597,624 eligible first primes.
The sole first prime with a smooth successor would force
the middle component to be divisible by 5. The
[139021 replay](erdos1052-residual-65537-109-139021-simple.py)
uses the [odd abundance ratio](erdos1052-two-adic-cut.md#the-prefix-ending-at-139021)
to limit the odd successor of 65537 to two optional slots.
The phase replay forces the exponent at 65537 to be divisible
by 128. It then checks 129 repeated prime powers and 339,401
first primes. The remaining middle candidates fail the
prime-power and successor support checks, closing the
whole 139021 branch. A
[two-slot replay](erdos1052-residual-65537-109-caps.py)
also excludes the later prefix
\((3,5,7,13,109,157,139393,30072613)\) after checking 11,779
prime powers. The
[whole 139393 replay](erdos1052-residual-65537-109-139393.py)
uses this exclusion and closes all continuations after 139393
in 1,489,084 prefix states. A
[separate abundance check](erdos1052-residual-65537-109-139753-16349197.py)
excludes the later prefix ending in \((139753,16349197)\).
The five compulsory bases there leave only one optional slot
for the odd successor of 65537, and the resulting abundance
cap is below the exact target. The
[same whole-prefix runner with argument 139753](erdos1052-residual-65537-109-139393.py)
uses that exclusion to close the entire branch in 1,413,275
prefix states. The [two-slot replay](erdos1052-residual-65537-109-caps.py)
also excludes the later prefixes ending in \((139981,15258037)\)
and \((140401,11091757)\) after checking 19,488 and 540 prime
powers, respectively.

A [separate exponent check](erdos1052-residual-65537.py)
excludes all odd exponents at 65537. In the 73 branch
the [local replay](erdos1052-residual-65537-73-simple.py)
excludes the whole prefix \((3,5,7,13,73,541,27361)\).
Three optional components would be needed. One must
exceed \(65537^{10}\), and the smallest must be simple.
An exact segmented sieve checks 1,948,162 first-prime
candidates, with the final successor and abundance
checks excluding every continuation. A
[second 73 replay](erdos1052-residual-65537-73-19256353.py)
also excludes \((3,5,7,13,73,541,27409,19256353)\).
The support and abundance bounds force the smaller
additional component into the integer interval
\([56874569,56874576]\), where none is 1 modulo 12.
A [third local replay](erdos1052-residual-65537-73-1463941.py)
excludes \((3,5,7,13,73,541,27889,1463941)\). Its exact
interval \([69740141,69740152]\) contains one value
1 modulo 12. That value's successor would supply
the already saturated prime 5. The
[fourth local replay](erdos1052-residual-65537-73-383161.py)
excludes \((3,5,7,13,73,541,29473,383161)\). The sole value
1 modulo 12 in \([68656166,68656177]\) is a product of three
distinct primes. A
[fifth local replay](erdos1052-residual-65537-73-293221.py)
excludes \((3,5,7,13,73,541,30181,293221)\). In the decisive
interval \([100564803,100564827]\) the first value congruent to
1 modulo 12 oversupplies 7 and the other is composite. A
[sixth local replay](erdos1052-residual-65537-73-187489.py)
excludes \((3,5,7,13,73,541,32041,187489)\). In
\([99431182,99431206]\) the two values 1 modulo 12 are
divisible by the saturated 7 or fail to be a prime power.

The [complete residual certificate](erdos1052-residual-65537-complete.py)
now closes all continuations. The [corrected frontier replay](erdos1052-residual-65537-73-frontier.py)
leaves seven sixth components after 73. The [541 certificate](erdos1052-residual-65537-73-541-closed.py)
excludes all 99 even exponents up to its ordered abundance
cap. Corrected exact replays exclude the other six sixth
components. After 109, the only possible sixth components
are 157, 193 and 241. The [157 certificate](erdos1052-residual-65537-109-157-closed.py)
forces \(v_{65537}(n)=128\), then excludes two possible
abundance bands using the factors of \(65537^{128}+1\).
The [193 and 241 replay](erdos1052-residual-65537-109-sixth.py)
closes both other branches.

The separate [small-transfer classification](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite)
includes \(q=3,5\) and finds only \(90\) at transfer 3.

## A pointwise restriction for larger prime transfers

At an odd prime exponent \(a=\ell>3\) and \(q>5\), the
initial simple 3 is isolated and the other seed factor
is \((2^\ell+1)/3\equiv3\bmod8\). Every prime divisor
has order \(2\ell\) for 2 and is 1 or 3 modulo 8, by
the quadratic character of 2. A simple root 3 modulo 8
has dyadic cost two. It must spend the return at \(q\)
and \(q\equiv2\bmod3\), since the root and all its
simple children are 1 modulo 3. If \(q\) is not direct,
the root product forces at least one such root, hence
exactly one. If \(q\equiv1\bmod3\), it must instead be a
direct divisor, giving \(\ell\le(q-1)/2\).

If \(a=2^s\ge8\) and the Fermat seed is itself a single
simple prime, removing that prime and halving the
binary component leaves another unitary perfect number
with the same transfer and dyadic exponent \(a-1\).
Indeed the removed prime's successor is
\(2(2^{a-1}+1)\). The pointwise theorem forces this
odd exponent to be prime. Thus for \(q\equiv1\bmod3\),
the direct-divisor bound after this removal gives
\(a\le(q+1)/2\) in the single-root case.

Run the certificate with:

~~~sh
python3 erdos1052-prime-transfer-exact.py
~~~

The focused width-38 and width-42 enumerations require a C++20 compiler
available as `c++`. The Python certificate compiles
`erdos1052-prime-transfer-fermat-candidates.cpp` in a temporary
directory with `c++ -O3 -std=c++20`, runs both groups, and deletes the
temporary executable.

## The extension to 131,073

The same prime-index and Fermat shape arguments apply across the next
1,558 primes. For the finite exponents the extension checks 17,811
binary closures and finds none. For the remaining powers of two, the
Fermat gaps have width at most 34 except for six transfers. Five use
the existing width-38 root search. For \(q=112919\), the required gap
width is 43, but the centre and the seed correction bound the necessary
root search by 11,366,798,721,025. That lies inside the existing width-42
search window. The certificate checks the shifted gaps for every
eligible root from these two searches.

The sole direct Fermat transfer in the extension at exponent at least
64 is \(q=114689\), dividing \(2^{4096}+1\). The two distinct seed
primes 26,017,793 and 63,766,529 are both \(2\bmod3\). They would both
supply 3, which must be simple when the binary transfer is \(q\) alone.
The certificate checks their primality and seed divisibility directly.

Run the extension with `python3 erdos1052-prime-transfer-131073.py`.
It also uses the temporary C++20 root search.

## The extension to 262,145

The [second extension](erdos1052-prime-transfer-262145.py) again uses
the prime-index and Fermat shape arguments. Its finite screen checks
119,739 binary closures and leaves only \(q=174763,\ a=19\). The
[residual check](erdos1052-prime-transfer-174763.py) rules that out by
exact abundance intervals and successor constraints. The largest
Fermat window, at \(q=225983\), uses a [separate exact scan](erdos1052-prime-transfer-fermat-225983.cpp)
and checks its surviving root by a shifted gap.

Run `python3 erdos1052-prime-transfer-262145.py` with a C++20 compiler
available as `c++`.

## The extension to 524,289

The [third extension](erdos1052-prime-transfer-524289.py) checks
226,606 finite binary closures and finds none. For the 32 wider
Fermat gaps it reuses the exhaustive root catalogue for the
transfer-independent class \(p\equiv5\pmod{18}\). The other residue
class, \(p\equiv11\pmod{18}\), requires \(q\mid p+1\) and leaves only
332 moduli to test. Two direct Fermat cases have conflicts at the
simple prime 3.

Run `python3 erdos1052-prime-transfer-524289.py` with a C++20 compiler.
