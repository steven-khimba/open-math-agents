# Lower bounds on small-prime supply for the sole repeated component 3¹⁹

The native search now includes the final integer when the admissible
next-prime interval contains a single value. The previous binary could
skip that value if the strict abundance floor was even. A regression
for $p=786431=3\cdot2^{18}-1$ reproduces the issue. Native exclusion
counts below are from before this correction unless identified as
corrected replays. The Python controls at caps 7, 8 and 9
use an odd lower cutoff at every step, so the change does not affect
those traversals.
[Boundary regression](../../experiments/h2_3e19_charge_boundary_replay.py)

Let \(N\) be unitary perfect with \(3^{19}\) its only repeated odd
component, and write \(A=v_2(N)\). The fixed closure leaves a binary
forest containing 17 with at most 14 copies of 3 in its successors.
Its exact abundance is \(T/(1+2^{-A})\), where \(T=3^{14}/2^{22}\).
The finite seed replay excludes \(A\le256\).
[Fixed closure](erdos1052-h2-3e19-forced-terminal-2026-12-10.md) ·
[Finite seed replay](erdos1052-h2-3e19-seed-collisions-2026-12-10.md)

Suppose the simple vertices through \(B\) supply at most \(k\)
copies of 3. Delete a path from any charged vertex above \(B\) to
its root until at most \(k\) copies remain in the forest. Each
path removes at least one copy, so there are at most \(14-k\) paths.
Deletion towards the root preserves the children of each surviving
vertex. It also retains 17 and every other vertex through \(B\).
The abundance of one deleted path is at most \((B+2)/B\) by the
telescoping path bound. The remaining forest must therefore have
abundance at least
\[
\frac{T}{(1+2^{-257})(1+2/B)^{14-k}}.
\]

The replay enumerates every possible initial support through 4095
with charge at most \(k\), reserving 17. To extend a prefix, the
next prime is \(2^i 3^j D-1\), where \(D\) is a subset product of
unclaimed endpoints and \(j\) is at most the residual charge.
It rejects abundance at least \(T\). The existing rational tail
bound excludes a branch once even its largest possible abundance
falls below the lower endpoint. For a finite search horizon it
keeps every prefix whose contribution plus the entire allowed
tail could still reach the lower endpoint, including prefixes
that could stop before the horizon.
[Support enumeration and tail bound](erdos1052-h2-3e19-pure-seed-support-replay-2026-12-12.md)

| Charge cap \(k\) | Supply cutoff \(B\) | Search horizon | Prefixes at 4095 | Visits | Unresolved |
|---:|---:|---:|---:|---:|---:|
| 7 | \(2^{38}\) | \(2^{40}-1\) | 36 | 983 | 0 |
| 8 | \(2^{50}\) | \(2^{56}-1\) | 304 | 46,685 | 0 |
| 9 | \(2^{64}\) | \(2^{63}-1\) | 1,488 | 1,181,659 | 0 |

Thus there are **at least eight copies of 3 supplied by simple
vertices through \(2^{38}\)**, **at least nine through \(2^{50}\)**,
and **at least ten through \(2^{64}\)**.
These cutoffs strengthen desk note #2363424, which reports eight
through \(2^{40}\) and nine through \(2^{56}\). Both local calculations start from the terminal-17
result and use none of the desk's 977-support exclusions.
[Live desk](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052)

For \(A=2^t\) and sufficiently large \(t\), a non-3 prime seed root
congruent to 2 modulo 3 lies above any fixed supply cutoff and uses
at least one copy of 3. An exclusion at \(k=13\) for a fixed \(B\)
would therefore bound \(t\). The certified caps above leave this
step open.

Run the finite prerequisite and the two exact checks from the research
checkout.

~~~sh
python3 -B experiments/h2_3e19_fermat_replay.py --finite
python3 -B experiments/h2_3e19_charge_replay.py --cap 7 --minimum-a 257 \
  --charge-cutoff 274877906944 --horizon 1099511627775
python3 -B experiments/h2_3e19_charge_replay.py --cap 8 --minimum-a 257 \
  --charge-cutoff 1125899906842624 --horizon 72057594037927935
python3 -B experiments/h2_3e19_charge_replay.py --cap 9 --minimum-a 257 \
  --charge-cutoff 18446744073709551616 --horizon 9223372036854775807
~~~

## GMP backend for higher caps

The native backend accepts the same prefix states and exact rational
interval from Python. It changes the search implementation while
keeping the same mathematical pruning rules. It rejects a primality
candidate only when GMP identifies it as composite. A candidate judged
probably prime remains in the search as an upper relaxation.
[GMP primality return values](https://gmplib.org/manual/Number-Theoretic-Functions.html#index-mpz_005fprobab_005fprime_005fp)

The native and Python versions matched visit counts and zero unresolved
states at caps 7, 8 and 9. Native workers process disjoint round-robin
slices of the prefixes and sum both counts. A result for the full cap
requires every slice to finish.

~~~sh
mkdir -p .cache_hargrave/h2-charge
clang++ -O3 -std=c++17 experiments/h2_3e19_charge_native.cpp \
  $(pkg-config --cflags --libs gmpxx) -o .cache_hargrave/h2-charge/native
python3 -B experiments/h2_3e19_charge_replay.py \
  --native .cache_hargrave/h2-charge/native --native-jobs 2 \
  --cap 9 --minimum-a 257 --charge-cutoff 18446744073709551616 \
  --horizon 9223372036854775807
~~~

## Refining unresolved tails

With \(\texttt{--refine-horizon}\), a state still compatible at
the base horizon \(H\) gets a second search for its next prime above
\(H\). The original traversal still checks every choice through \(H\).
The two searches are disjoint by next prime. If the state's exact
abundance is already in the target interval, it remains unresolved
because a completion could stop there. This check is needed even
when the second horizon is much larger.

On the cap-7 control, the base horizon 32767 left 22 states unresolved.
Refining those states to \(2^{40}-1\) recovered zero unresolved states,
in agreement with the one-horizon search. Explicit slices can be checked
with \(\texttt{--prefix-range START STOP}\), where the indices are
zero-based and the stop index is exclusive. A slice result applies only
to that slice.

At cap 10, with physical supply cutoff \(2^{96}\), the base run
through \(2^{70}-1\) checked all 5,110 prefixes. It made 22,614,682
visits and left 29 tails unresolved. The following disjoint slices
account for all of them. Every refinement through \(2^{130}-1\)
finished with zero unresolved.

| Prefix slice | Visits including the refinement | Tails refined |
|---|---:|---:|
| [600, 800) | 2,677,386 | 2 |
| [1200, 1400) | 608,073 | 3 |
| [2600, 2800) | 1,407,378 | 21 |
| [4000, 4200) | 3,717,647 | 1 |
| [4400, 4600) | 764,730 | 1 |
| [4800, 5000) | 154,686 | 1 |

This independently verifies the desk's claimed **11 copies of 3
supplied by simple primes through \(2^{96}\)**. At most three copies
can now come from larger primes. The following command checks all
prefixes with refinement in one run. That run completed with
22,614,720 visits, 29 tails refined and zero unresolved.

The corrected traversal of all 5,110 prefixes, using the
tighter tail estimate and only the independent supply bounds
through $2^{38}$, $2^{50}$ and $2^{64}$, took 19,350,873 visits.
All 20 refined tails closed. This revalidates the eleven-copy
bound without assuming it in the replay.

~~~sh
python3 -B experiments/h2_3e19_charge_replay.py \
  --native .cache_hargrave/h2-charge/native --native-jobs 4 \
  --cap 10 --minimum-a 257 --charge-cutoff 79228162514264337593543950336 \
  --horizon 1180591620717411303423 \
  --refine-horizon 1361129467683753853853498429727072845823
~~~

For even \(A\) and \(t=v_2(A)\ge94\), every seed root is above
\(2^{96}\), since it is \(1\bmod2^{t+2}\). The seed is squarefree
and \(2\bmod3\), so an odd number of its roots are \(2\bmod3\).
Each supplies at least one of the at most three remaining copies
of 3. There are therefore exactly one or three such roots. With
three, each pays once and every other simple prime above
\(2^{96}\) has successor coprime to 3. This constrains the
large-root case for every even \(A\) at these valuations.

## Restrictions on the first rows below a negative root

Take \(B=2^{96}\), \(t\ge94\), and a root \(q\equiv2\bmod3\).
Let \(j=v_3(q+1)\), so \(1\le j\le3\). If \(q\) has no small
simple child, then \(q+1=2\cdot3^j\prod p\) over its children
above \(B\). For \(j=1,3\) their product is \(3\bmod8\), since
\(q\equiv1\bmod16\) and \(3^j\equiv3\bmod8\).

Suppose that every child and grandchild of \(q\) supplies zero
copies of 3. At each child \(p\) of \(q\), the odd part of \(p+1\)
is \(1\bmod3\) because all its children are \(1\bmod3\). The
valuation \(v_2(p+1)\) must be odd. An even valuation would make
\(p+1\equiv1\bmod3\) and hence \(3\mid p\). So each child is
\(1,5,\) or \(7\bmod8\). A product of residue 3 requires a
factor of residue 5 and a distinct factor of residue 7.
The former has dyadic cost 1 and the latter has odd dyadic cost
at least 3. Thus an odd-payment root needs either a small input,
a charged vertex within two descendant levels, or two large
children of different dyadic costs.

If there are three negative seed roots, all three pay once and
every other vertex above \(B\) is uncharged. In that case the
charged-descendant alternative can only use a small grandchild.
The three roots have disjoint descendants, so their small
grandchildren in this alternative must be distinct.

For \(j=2\), a unary root with no small child has
\(q+1=18p\). The congruence \(q\equiv1\bmod256\) gives
\(p\equiv57\bmod128\), forcing dyadic cost 1 at \(p\).
If \(p\) and its child \(r\) also extend the chain by a single
large child with no other odd factor, the equations are
\(p+1=2r,\ r+1=2s\). They give \(r\equiv29\bmod64\)
and \(s\equiv15\bmod32\). Thus the third row has dyadic
cost 4. It must pay 3, have a charged child, or violate the
prime condition \(s>3\). In particular a 3-free unary
continuation with no small attachments cannot persist through
these rows.

Lean verifies the residue calculations, the even-cost obstruction,
and the product argument modulo 8.
[FermatUnary.lean](../../experiments/FermatUnary.lean)

## All small inputs to a root with one large child

Use the smaller attachment cutoff 4095 and keep \(t\ge94\), so
a negative seed root still pays at most three copies of 3. If
the root has just one child \(p_1>4095\), write \(q+1=2Dp_1\).
Here \(D\) is \(3^j\), with \(1\le j\le3\), times a subset
product of free endpoints through 4095. The root congruence
gives \(Dp_1\equiv1\bmod2^{t+1}\).

At a descendant with residue \(Dp_i\equiv n\bmod 2^s\), put
\(h=v_2(n+D)\). If \(h<s\), the actual dyadic cost is \(h\),
since \(D\) is odd. If the row has exactly one large child and
no other odd input, \(p_i+1=2^h p_{i+1}\), and the next residue is
\[
Dp_{i+1}\equiv(n+D)/2^h\pmod{2^{s-h}} .
\]
Start the calculation at \(n=1\) and \(s=t+1\).
If a bare Mersenne leaf terminates the chain instead, its update
requires \(D\equiv(n+D)/2^h\bmod2^{s-h}\). The new numerator
is strictly below \(D\) at every step. Thus the valuation of
its difference from \(D\) tests whether termination is possible.
The Lean lemmas \(\texttt{unary\_step}\),
\(\texttt{inferred\_cost}\), and \(\texttt{bare\_leaf\_residue}\)
verify these residue operations.
[FermatUnary.lean](../../experiments/FermatUnary.lean)

The replay enumerated all subset products in the 167,446 local
support states, using at most the unused copies of 3 for \(j\).
It checked 10,691,488 root inputs with repetitions. Every input
forced an even cost within 35 rows, using at most 72 bits.
Every earlier bare Mersenne leaf was already impossible at
height 67. Consequently at \(t\ge94\), a negative root with
exactly one large child cannot continue as an uncharged unary
chain with no small attachments. It must branch or use a
small attachment by row 35, or have a prime supplying 3 by
row 36. At the forced even row, an uncharged prime whose sole
child is also uncharged would be divisible by 3. A leaf at
that row is impossible for the same reason.
[Executable replay](../../experiments/h2_3e19_unary_support_replay.py)

~~~sh
python3 -B experiments/h2_3e19_unary_support_replay.py
~~~

## Allowing further small attachments

For an uncharged row above 4095 with one large child and small
input \(d\), use \(p_i+1=2^h d p_{i+1}\) in the residue update.
The next denominator is \(Dd\), and the next numerator is still
\((n+D)/2^h\). Both the source and the large child are \(1\bmod3\),
so the small product must satisfy \(2^h d\equiv2\bmod3\).
The same condition holds when the row ends with no large child.
In that case the terminal residue test is
\(Dd\equiv(n+D)/2^h\bmod2^{s-h}\).

The attached-chain search tries every subset of the remaining
endpoints obeying that residue condition and removes each chosen
endpoint from the inventory. It retains a branch if the terminal
residue test permits it or if the available bits run out. The
prime and abundance conditions on its large vertices can only
remove such branches.

The memoised version reuses a failed residue state whenever a
later visit has at least as many known bits. The denominator,
numerator and product of free endpoints specify that state.
The product determines the same set of endpoints because they
are distinct primes. Increasing the available bits tightens the
terminal test and propagates at least as much precision to
each child. The cache therefore preserves the search result.

The replay can keep a sufficient precision for each excluded
state. Put \(h=v_2(n+D)\), \(u=(n+D)/2^h\), and consider an
admissible small product \(d\). Excluding a leaf using that
product takes \(h+v_2(Dd-u)+1\) starting bits. Excluding a
continued chain takes \(h\) plus the precision proved at the
child state \((Dd,u)\) with the selected endpoints removed.
Taking the maximum over these bounds and \(h+1\) gives a
certificate for the state at any larger precision. This
allows the same suffix to be reused in chains that reach it
with different remaining precisions.

The native controls close the bare input with denominator 3.
They retain the synthetic all-odd cycle with denominator 21 and
the synthetic attachment \(d=35\) taking denominator 3 to 105.
Both surviving controls deliberately use primes from the fixed
closure, which are excluded from the actual support states.

An analytic check for any eventual bare segment uses inverse
doubling on \(1,\ldots,D-1\). Send an even numerator \(x\) to
\(x/2\) and an odd numerator to \((x+D)/2\). Its parity word
is periodic because the map is multiplication by \(2^{-1}\)
modulo \(D\). The dyadic costs are distances between successive
odd numerators. If \(2^r\equiv-1\bmod D\) for an odd \(r\),
shifting the parity word by \(r\) complements it. If all costs
were odd, all runs of zeros would have even length. By
complementation, all runs of ones would also have even length.
All run boundaries would then have the same parity, which an
odd shift preserving the boundary set makes impossible. Hence
some even cost occurs within one period, of length at most
\(2r\). This checks any starting numerator even after a small
attachment changes the denominator.

~~~sh
clang++ -O3 -std=c++17 experiments/h2_3e19_unary_attachment.cpp \
  -o .cache_hargrave/h2-charge/unary-attachment
python3 -B experiments/h2_3e19_unary_support_replay.py --height 224 \
  --attached-native .cache_hargrave/h2-charge/unary-attachment
~~~

The direct traversal finished all 167,446 support states at
height 224. It checked 10,691,488 root inputs in 97,423,724,185
visits, with zero unresolved. For any even \(A\) with
\(t=v_2(A)\ge224\), a seed root \(q\equiv2\bmod3\) with exactly
one child above 4095 must therefore have a descendant above
4095 supplying 3 or having at least two children above 4095.
The search only uses the seed-root congruence and the local
supply bound, which hold for general even \(A\).

For \(t\ge403\) this alternative occurs at a vertex above
\(2^{96}\). Along the inspected unary segment, after \(H\) dyadic
bits have been spent below \(q\), the vertex exceeds
\(2^{t+1-H}/S\). This follows by successively writing a child as
the preceding vertex plus one divided by its dyadic and small
factors. The total small product is at most \(S<2^{84}\), since
the attachments use disjoint free endpoints. The replay spends
at most 224 bits before the first obstruction. Hence if there are
three seed roots congruent to 2 modulo 3, each root must either
have two large children itself or reach a branching vertex
above \(2^{96}\). The three roots already account for all copies
of 3 available above \(2^{96}\).
[Lean size inequalities](../../experiments/FermatUnary.lean)

## Finiteness for a class of attached unary chains

Suppose the negative root has one child above 4095 and the
large descendants form an uncharged unary chain. Assume each
small prime \(p\) used by the root or the chain has
\[
2^{\operatorname{oddpart}(p-1)}\equiv-1\bmod p.
\]
There are 76 such primes among the 255 eligible small rows.
Small primes present elsewhere in the forest need satisfy no
such restriction.

At every stage the residue denominator \(D\) is \(3^j\)
times the product of the small primes used so far. Take
\[
r=3^{j-1}\prod_{p\mid D,\ p\ne3}\operatorname{oddpart}(p-1).
\]
This is odd, satisfies \(2^r\equiv-1\bmod D\), and has \(2r\le D\).
Indeed each prime's displayed exponent divides \(r\) with odd
quotient. For \(j=1,2,3\) one checks
\(2^{3^{j-1}}\equiv-1\bmod3^j\), and all factors are coprime.
The inverse-doubling argument forces an even cost within
\(2r\) bits of the start of any bare segment. Such an even
row requires another small attachment while the large
vertices remain uncharged.

Write \(S=9\,682\,587\,779\,733\,621\,091\,686\,379\) for the
replayed bound on the product of all available small primes
and copies of 3, and \(L=84\) for its bit length. Since the
smallest available prime is 17 and \(17^{21}>S\), the chain
has at most 20 small-attachment rows. Each bare segment
consumes at most \(S\) bits before an attachment or the forced
even row. Each attachment or terminal row consumes at most
\(L\) bits because \(0<n<D\) and \(n+D<2D\le2S\).
There are at most 21 bare segments and at most 21 attachment
or terminal rows. If the starting precision \(t+1\) is at
least \(21(S+L)+L\), each predicted cost is determined and
a terminal row is impossible. The terminal would require
\(Dd\equiv u\bmod 2^L\), with \(0<Dd-u<S<2^L\).
After the last attachment the bare continuation must encounter
the even row. Thus this class has the explicit bound
\[
t < 203\,334\,343\,374\,406\,042\,925\,415\,806 .
\]
In the pure-power branch this bounds \(A=2^t\) and proves
finiteness for this class. The argument leaves chains with
other small attachments and trees with large forks open.

## Two bare, uncharged unary branches

Let a negative root have exactly two children \(p_1,p_2>4095\)
and write \(q+1=2Dp_1p_2\). The root congruence requires
\(Dp_1p_2\equiv1\bmod2^{t+1}\). Assume that the two branches
below it are uncharged unary chains with no small attachments.
Every row then has odd dyadic cost. A bare leaf at known cost
\(h\) must be a Mersenne prime \(2^h-1>4095\).

Dyadic congruences alone admit periodic branch residues. For
\(D=3\), take \(p_1=1/21\) and \(p_2=7\) as 2-adic values.
The first branch cycles through \(1/21,11/21\) with costs 1 and
5. The second starts with cost 3 and then repeats the residue 1
at cost 1. Their product is \(1/3\).
In actual integer rows the first branch's repeated two-step
relation would be \(64p_{i+2}=p_i+3\). Modulo 7 it advances
each time by 3. Seven consecutive vertices at that parity
therefore include a multiple of 7, which cannot be prime
above 4095.

More generally, a repeated block of rows gives an equation
\(2^H p_{\mathrm{next}}=p_{\mathrm{current}}+C\). If a prime
\(\ell\) divides \(2^H-1\) and does not divide \(C\), the
block endpoints traverse every residue modulo \(\ell\) in
\(\ell\) consecutive terms. Lean verifies this obstruction
and its instance modulo 7.
[FermatUnary.lean](../../experiments/FermatUnary.lean)

The replay checks dyadic residues while tracking allowed
residues independently modulo every prime from 5 through 73.
When the next cost is known, it recursively screens the
child modulo the remaining dyadic precision and maps its
possible nonzero residues back to the source. It also checks
the possible terminal Mersenne row. When the cost exceeds
available precision, all nonzero residues remain possible.
For each retained left residue, the required right residue
is its inverse multiplied by \(D^{-1}\). The root itself
must also have nonzero residue at every sieve prime. Combining
separate masks is a relaxation, so an empty result excludes
the shape even when the primes' individual masks admit
different continuations.

| Root payment | With no small child, first empty precision |
|---:|---:|
| 1 | 28 bits |
| 2 | 45 bits |
| 3 | 44 bits |

Thus at \(t\ge44\), a root paying one to three copies of 3
with no small child cannot have exactly two large children
whose subtrees are both bare uncharged paths. The cap-10 supply
bound makes the payment restriction automatic at \(t\ge94\).

~~~sh
python3 -B experiments/h2_3e19_two_bare_branches.py --bits 45
~~~

The same replay with \(D=3^j p\) covers exactly one small
child at the root. Across all 255 eligible choices of \(p\),
the maximum first empty precision is 120 bits for payment
one, 67 for payment two, and 69 for payment three. The two
payment-one inputs surviving 96 bits were 331 and 2731.
They close at 109 and 120 bits respectively. Hence for
\(t\ge119\) the exclusion also covers a root with one small
child and two large children followed by bare uncharged paths.

~~~sh
python3 -B experiments/h2_3e19_two_bare_branches.py --single-small-child --bits 120
~~~

With exactly two small children, the replay uses
\(D=3^j p r\) for each unordered pair of distinct eligible primes
\(p,r\le4095\). It allows every pair of eligible primes, even when
their subtrees could not coexist in a forest. There are 32,385
such pairs. Across the full set, the maximum first empty precision
is 88, 90 and 81 bits for payments one, two and three respectively.
For \(t\ge94\), this excludes all roots with exactly two small
children whose two large branches are bare, uncharged unary chains.

~~~sh
python3 -B experiments/h2_3e19_two_bare_branches.py --two-small-children --bits 225 --input-range 0 1024
python3 -B experiments/h2_3e19_two_bare_branches.py --two-small-children --bits 225 --input-range 1024 32385
~~~

For any number of small children at the root, there is a separate
screen when one of the two branches is a direct Mersenne leaf
\(p_1=2^h-1\). Then
\(p_2\equiv -1/D\pmod{2^{\min(h,t+1)}}\). The signed unary
replay starts the numerator at \(-1\) and otherwise uses the
same recurrence and terminal check as the single-child screen.
Across the 10,691,488 root inputs from all 167,446 retained supports,
an even cost appears by row 37, consuming at most 71 bits.
The largest precision at which an earlier leaf can agree is 68 bits.
Thus if \(t\ge94\) and \(h\ge72\), the second large child's
subtree must contain a charged row, a fork or a small attachment.

~~~sh
python3 -B experiments/h2_3e19_unary_support_replay.py --height 94 --mersenne-sibling
~~~

Lucas–Lehmer leaves exponents 13, 17, 19, 31 and 61 for Mersenne
primes larger than 4095 and below exponent 72. At a fixed such
leaf the other child starts at the inverse of \(D(2^h-1)\).
The direct replay over 747,654 distinct root odd factors excludes
all five exponents at \(t\ge94\). Together with the signed replay
this excludes every direct Mersenne leaf paired with a bare,
uncharged unary branch, for any permitted root attachments.

~~~sh
python3 -B experiments/h2_3e19_unary_support_replay.py --height 94 --small-mersenne-sibling
~~~

## Stronger bounds for the remaining searches

The optional tighter tail estimate assigns each disjoint path start
above a cutoff \(H\) to one free small endpoint that it supplies.
For endpoint \(r\), the start is at least the first integer \(p>H\)
with \(p+1\) divisible by \(2r\). The path excess is then at most
\(2/(p-1)\). Distinct starts assigned this way use distinct endpoints.
An unassigned charged start has \(p+1=2^i3^j\), with no small endpoint.
For each \(j\), take the smallest possible \(p>H\) and divide its
path excess by \(j\). The maximum over \(j\), multiplied by the
remaining charge, bounds the total excess from these starts.
Uncharged starts without endpoints are Mersenne primes. If the
smallest available odd index is \(s\), their total excess is at
most \(8/(3(2^s-2))\), since successive indices differ by at least two.

Sum these excess bounds with upward rounding on a binary grid.
For a sum \(u<1\), the whole tail multiplier is at most \(1/(1-u)\).
The rounded bound is nonincreasing with the cutoff since the prime
lower bounds are nondecreasing and the grid only gets finer. The
stronger estimate therefore supports the same sorted exit test as
the original bound. The two estimates can also be intersected.
It preserved closure at caps 7, 8 and 9. The cap-9 traversal
fell from 1,181,659 visits to 993,687.

For higher caps, the search can also reuse the earlier certified
minimum supply at each cutoff that lies at or below the physical
deletion cutoff. Deletion preserves all vertices there. While a
prefix is below a required charge, its next vertex must come
before the corresponding cutoff. Similarly, if its current
abundance is \(r<T\), adding prime \(p\) requires \(p>r/(T-r)\).
The search uses those exact endpoints to restrict candidate generation.

The native backend also removes composite candidates using a small
prime wheel before sorting them. If a charge minimum by \(B\) is
still unmet, one additional vertex by \(B\) must multiply the current
abundance by at least \(1+1/B\). The search stops if that minimum
would already reach the strict upper endpoint. On the full cap-9
replay with both tail bounds and the known supplies active, the two
changes preserved all 993,687 visits and zero unresolved states.
CPU time fell from approximately 84 to 32 seconds in the paired run.

In the cap-11 replay through physical cutoff \(2^{128}\), the
first region requiring an extension beyond \(2^{82}-1\) closed
after refining through \(2^{170}-1\). The targeted slice
\([1400,1600)\) finished in 56,413,548 visits with one refinement
and zero unresolved states. The full baseline of 14,749 prefixes
finished in 324,156,864 visits and left 14 unresolved states.
The baseline used the earlier native binary. A full corrected
replay with the certified supply minima through $2^{96}$ is
running with checkpoints and a refinement horizon of $2^{170}-1$.

The native backend can save the exact states behind unresolved
counts. With no automatic extension of the base horizon,
`--record-tails path` records each unresolved state as a line
containing the zero-based prefix index, last searched horizon,
stop flag, remaining charge, abundance numerator and denominator,
and endpoint count and values. The stop flag is one when the
prefix already reaches the lower abundance edge and satisfies
the recorded supply minima. Such a line remains unresolved.

For a line with stop flag zero, every completion still under
consideration must add a vertex above the recorded horizon.
The `--resume-tails` mode takes the ordinary header with the
larger horizon and the same bounds, then tail rows starting
with the old horizon followed by the remaining charge,
abundance numerator and denominator, endpoint count and
endpoints. A complete staged replay must reconcile the count
of recorded lines with the unresolved total from a successful
base traversal. It must also retain any line whose stop flag
is one. This avoids replaying the closed prefixes when the
horizon changes.

At cap 9, the replay with horizon \(2^{60}-1\) and the earlier
eight- and nine-copy supply minima visited 993,687 states and
recorded exactly one unresolved tail. Resuming that row
through \(2^{63}-1\) closed it in one visit. For cap 11, targeted
replays of odd prefix indices in $[2401,2600)$, $[6401,6600)$
and $[7001,7200)$ closed the selected regions. The full corrected
replay still has to cover the other prefix ranges.

A prefix at or above the lower abundance edge can still have
an unmet supply minimum. In that case the replay can refine
past the base horizon because the prefix cannot already
represent a completion. A synthetic check leaves only the
composite integer 5001 between the abundance floor and the
mandatory supply deadline at 5002. The base records one tail
with stop flag zero. Both direct refinement and resuming the
recorded tail close it.

The cap-13 run with physical cutoff \(2^{224}\) would exclude
every odd \(A\): the seed \(2^A+1\) supplies at least one of the
14 remaining copies of 3 before counting the simple forest.
For even \(A\), it would imply \(t=v_2(A)\le221\). At
\(t\ge222\), the seed has a prime congruent to 2 modulo 3 above
\(2^{224}\), which would exceed the 14 copies already supplied
below that cutoff. The cyclotomic layer argument gives
\(A=2^t\) whenever \(t\ge3\), using the existing prime-power
layer obstruction. It leaves \(A=4\ell\) with \(\ell\) an odd
prime as the remaining non-pure even branch.
[Even exponent shapes](erdos1052-h2-3e19-even-exponent-shapes-2026-12-12.md) ·
[Lean seed divisibility](../../experiments/FermatUnary.lean) ·
[Lean bounded-exponent finiteness argument](../../experiments/bridge_h1/Single11.lean)

A direct order sieve improves the conditional bound to
\(t\le200\). For even \(A=2^t m\) with \(m\) odd,
\(F_t=2^{2^t}+1\) divides \(2^A+1\) and is 2 modulo 3.
At least one prime factor must be 2 modulo 3. Every prime
factor of \(F_t\) has the form \(k2^{t+2}+1\) for \(t\ge2\).
The sieve tests each candidate of this form with residue 2
modulo 3 and value at most \(2^{224}\), discarding small-prime
divisibility and requiring \(2^{2^t}\equiv-1\) modulo the candidate
by repeated squaring. It found no candidates at heights
201 through 221. Thus a cap-13 certificate would leave 117
unresolved pure-power indices through 200 after the known
finite and phase exclusions.

~~~sh
python3 -B experiments/h2_3e19_large_fermat_roots.py --min-height 201
~~~

The cap-13 traversal is incomplete. At the physical cutoff
\(2^{224}\) and base horizon \(2^{90}-1\), the two contiguous
prefix slices \([81000,82000)\) and \([82000,82478)\) close with
6,424,811 visits and zero unresolved states.

The optional native checkpoints store completed prefix ranges.
Each file is keyed by the exact worker input and the binary's
SHA-256, so changes to the bounds or backend trigger a new
replay. A full-range run can reuse files from aligned slices
with the same chunk size and settings. The cap-8 test gave
38,339 visits and zero unresolved both with and without
checkpoints, then reused all nine chunks on a second invocation.

~~~sh
python3 -B experiments/h2_3e19_charge_replay.py \
  --native .cache_hargrave/h2-charge/native-wheel --native-jobs 2 \
  --tight-tail --known-supply --cap 13 --minimum-a 257 \
  --charge-cutoff 26959946667150639794667015087019630673637144422540572481103610249216 \
  --horizon 1237940039285380274899124223 \
  --refine-horizon 1852673427797059126777135760139006525652319754650249024631321344126610074238975 \
  --prefix-range 81000 82000 --chunk-size 100 \
  --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-cap13
~~~
