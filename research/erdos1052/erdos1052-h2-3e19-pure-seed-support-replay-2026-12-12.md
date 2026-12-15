# Finite supports and Fermat seed roots for the sole repeated component 3¹⁹

Let (N) be unitary perfect with (3^{19}) its only repeated odd component.
Write (A=v_2(N)). The fixed closure consumes five copies of 3, gives
(Age22), and leaves binary simple primes with abundance
(T/(1+2^{-A})), where (T=3^{14}/2^{22}). The local exact replay of the
fixed closure also forces 17 to occur among those simple primes.
[Fixed closure and terminal 17](erdos1052-h2-3e19-forced-terminal-2026-12-10.md)

The prefix enumeration in ascending prime order keeps a simple prime (p)
only if every odd factor of (p+1) other than 3 is a selected, unclaimed
smaller prime of multiplicity one. It subtracts (v_3(p+1)) from the
initial budget of 14 and rejects abundance at least (T). The odd
factors of a smaller successor are below their supplier, so the state
needs only the selected vertices, the unclaimed endpoints, the charge
and the exact rational abundance. This reproduces the 92 preliminary
supports through 127 and the exact sets at zero-based ordinals
69, 81 and 88 from desk note #2354542.
[Live desk](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052)

For a cutoff (H=2^k-1), partition the part of the forest above (H)
into disjoint upward paths by assigning each parent with a large child
to one such child. A path beginning at (x>H) contributes at most
((x+1)/(x-1)) by the existing telescoping bound. Each start consumes
at least one unclaimed small endpoint or one remaining copy of 3, unless
it is a Mersenne prime. The Mersenne starts independently contribute at
most (1/(1-4/(2^{k+1}-2))), since their excess path factors sum to at
most (4/(2^{k+1}-2)). The replay rejects any support whose abundance
times this tail bound is below (T/(1+2^{-22})).

## Fermat branch

If (A=2^t) and a prime (q) divides (2^A+1), the order of 2 modulo
(q) is (2^{t+1}). For (t\ge2) this gives (q\equiv1\bmod8), so 2
is a square modulo (q) and the order divides ((q-1)/2). Hence
(q\equiv1\bmod2^{t+2}). For (t\ge10), the root (q) itself is above
4095. If it has no child above 4095, then (q=2\cdot3^jD-1), where (D)
is a subset product of unclaimed small endpoints and (j) is at most
the unused budget. The congruence bounds (t) by (v_2(q-1)-2), so
consecutive modular squaring checks every possible height without
factoring the Fermat numbers or testing primality of the enumerated roots.

The unconditional enumeration through 4095 has 1,626,370 raw supports
and 167,446 after the rational tail test. No resulting (q) divides
(2^{2^t}+1) at any (t\ge10). Thus every root at those heights has a
simple child above 4095. This reproduces the first-child implication of
desk note #2363224 for these pure powers without relying on the desk's
support exclusions. The result gives a necessary descendant, with the
height bound still open.

For a root with exactly one descendant above 4095, write
(q=2Dp-1) and (p=2^iF-1), where (p) is the large child. The odd
factors of (D) and (F) draw from disjoint small endpoints and their
total 3-charge fits the remaining budget. Thus (DF\le S), where (S)
is the maximum of (3^{\mathrm{charge}}) times the product of the
unclaimed endpoints over all retained supports. The root congruence
gives (2^iDF\equiv D+1\bmod2^{t+1}). If (2^{t+1}>S+1), then
(i=v_2(D+1)). With \(U_+=\max v_2(D+1)\) over the possible small
products, this gives \(q<2^{U_++1}S\). Comparing with
\(q\ge2^{t+2}+1\) excludes a single large descendant for all sufficiently
large \(t\). The desk reports the stronger threshold \(t\ge20\) in
note #2362988 using a finer enumeration.

Exactly two large descendants must form a chain or a fork. Write the
chain as \(q=2Dp-1,\ p=2^hFr-1,\ r=2^iG-1\). The congruence from the
preceding paragraph first gives \(h=v_2(D+1)\). Substituting for \(r\)
and dividing by \(2^h\) gives
\[
2^iDFG\equiv (D+1)/2^h+DF\pmod{2^{t+1-h}}.
\]
The right side is positive and at most \(2S\), since \(DFG\le S\)
and \(h\ge1\). Once \(2^{t+1-h}>2S\), it follows that \(2^i\le2S\),
giving \(q<2^{U_++2}S^2\).

For the fork write \(q=2Dpr-1,\ p=2^hF-1,\ r=2^iG-1\) with \(h\le i\).
If \(D>1\), let \(U_-=\max_{D>1}v_2(D-1)\) over the same small products.
The congruence \(Dpr\equiv1\bmod2^{t+1}\) implies \(h\le v_2(D-1)\)
when \(2^{t+1}>S\). If the two exponents are equal, this immediately
gives \(q<2^{2U_-+1}S\). Otherwise
\[
2^iDGp\equiv Dp+1\pmod{2^{t+1}}.
\]
Here \(Dp+1\le 2^{U_-}S\). Once the modulus exceeds that bound,
\(2^i\le 2^{U_-}S\) and \(q<2^{2U_-+1}S^2\). The only two-descendant
shape left at sufficiently large \(t\) is the fork with \(D=1\).
Its root \(q=2pr-1\) cannot be 2 modulo 3 since both \(p\) and \(r\)
are distinct from 3. As the Fermat seed is 2 modulo 3, it has at least
one root 2 modulo 3, and such a root needs at least three descendants
above 4095. This independently recovers the large-height part of
the structural claim in desk note #2363239.

The replay gives \(S=9\,682\,587\,779\,733\,621\,091\,686\,379\) and
\(U_+=U_-=20\). The single-descendant bound applies at \(t\ge103\).
The chain and the fork with \(D>1\) are impossible at \(t\ge206\).
These bounds use the complete local enumeration with terminal 17 as
the only prescribed small vertex.

## A bound for any fixed number of large descendants

The following argument also applies when \(A\) is even and is not a
power of two. Put \(t=v_2(A)\). An odd prime \(q\) dividing \(2^A+1\)
has an order of 2 that divides \(2A\) and does not divide \(A\).
Its order has 2-adic valuation \(t+1\). For \(t\ge2\), this again
gives \(q\equiv1\bmod 2^{t+2}\) by the quadratic character of 2.
Since \(2^A+1\equiv2\bmod3\), some such \(q\) satisfies \(q\equiv2\bmod3\).
For \(t\ge10\) this root is above 4095.

Suppose this root has \(m\) descendants above 4095. For each vertex \(p\)
in this part of its tree, write
\[
p=2^{h_p}D_p\prod_{r\text{ a large child of }p}r-1.
\]
The odd number \(D_p\) contains the small children and the copies of 3
supplied by \(p\). No small child is supplied twice, and the total
3-charge of these vertices fits the residual budget. Consequently
\(\prod_p D_p\le S\). At the root, \(h_q=1\) and \(3\mid D_q\).

Expand \(P=(q-1)/2=D_q\prod_{r\text{ a large child of }q}r-1\)
using the successor equations down the large tree. Each monomial
chooses a subset of the \(m\) descendants, gives a signed coefficient
of absolute value at most \(S\), and has a power of two as its
variable part. Every coefficient before the final subtraction is
divisible by 3. The only exponent-zero term comes from choosing
the constant \(-1\) at each immediate large child. The final
subtraction can therefore be combined with this term. There are
at most \(M=2^m\) terms, with sum of absolute coefficients at most
\(MS+1\).

Order the terms by nondecreasing exponents \(0=b_1\le b_2\le\cdots\).
Every partial sum \(P_j\) contains the subtraction of 1 and is
\(-1\bmod3\), so \(P_j\ne0\). Put \(L=\lfloor\log_2(MS+1)\rfloor\).
Since \(|P_j|\le 2^{b_j}(MS+1)\), we have \(v_2(P_j)\le b_j+L\).
If the next exponent exceeds \(b_j+L\), the remaining terms cannot
change that valuation. Until the first such gap, exponents increase
by at most \(L\) per term. In either case \(v_2(P)\le ML\).
Lean checks this sparse-sum step in
[SparseDyadic.lean](../../experiments/SparseDyadic.lean). The theorem
reports only `propext` and `Quot.sound`.

The order condition requires \(v_2(P)\ge t+1\). Thus
\[
t+1\le 2^m\lfloor\log_2(2^m S+1)\rfloor.
\]
In particular, for \(t\ge688\) this root must have at least four
large descendants. The inequality forces the descendant count to
grow without bound with \(t\). A bound on the number of these
descendants would now give a bound on \(t\). The 3-charge budget
alone permits additional descendants whose successors supply no
copies of 3.

Using the two prefixes and mandatory 383 reported in desk note #2362950,
the same local tail test retains 40,751 supports through 4095. Matching
the published 977 and their hash requires the stronger marked-group
exclusions cited there. The public board gives the counts and hash,
with the referenced exclusion archive absent from its response.

The [marked-support replay](../../experiments/h2_3e19_marked_supports.py)
improves that conditional envelope for odd \(A\) and for pure
\(A=2^t\) with \(t\ge20\). For odd \(A\) the seed spends at least
one copy of 3 directly. In the pure case choose a negative seed
root \(q\equiv2\bmod3\) and remove its row, leaving all its
children. It spends at least one copy of 3 and has
\(q>2^{22}\), so the remaining forest has at most 13 copies
available and abundance at least
\(T/[(1+2^{-257})(1+2^{-22})]\). In both cases the small
prefix is preserved.

For each subset of free endpoints and each charge, the replay
bounds the starting prime from below by testing the first six
eligible dyadic exponents. The first untested exponent is a
valid lower bound if the first six fail. A subset-and-budget
dynamic programme takes the largest sum of path excesses over
disjoint choices of endpoints and copies of 3. Mersenne starts
have a separate geometric bound. The excesses are rounded up
before the comparison with the required abundance.

| Small cutoff | Coarse marked bound | Joint bound | After native extension |
|---:|---:|---:|---:|
| 511 | 59 | 59 | 54 |
| 1023 | 454 | 406 | 275 |
| 2047 | 5,135 | 2,279 | 1,428 |
| 4095 | 21,968 | 8,316 | 4,467 |

These counts assume the desk's two 127-prefixes and compulsory
383. The native replay extends each prefix through $2^{25}-1$
and refines unresolved tails through $2^{35}-1$. It stops at
the first unresolved state for a given prefix because that
state suffices to retain the prefix. At 4095 the run takes
639,997 visits. Every retained prefix restricts to a retained
prefix at each earlier cutoff. Of the 4,467 survivors, 4,463
have at least nine vertices, the separate minimum reported by
the desk.

A separate order sieve raises the lower bound for the deleted
negative Fermat root to $2^{46}$. Each prime candidate below this
floor requires a height in the finite range 20 through 43.
When the sieve finds candidates at a height, the replay verifies
an existing collision certificate for that height before
discarding it. In particular the $2^{42}$ replay independently
discards heights 23 and 36 this way. Removing the marked root
above $2^{42}$ preserves the eight-copy supply bound through
$2^{38}$.

The $2^{42}$ replay uses horizon $2^{38}-1$ and refinement
horizon $2^{56}-1$. It retains 52 prefixes through 511,
256 through 1023, 1,232 through 2047 and 3,486 through 4095,
conditional on the same desk starting prefixes. The last
run takes 8,279,080 visits. All retained prefixes restrict to
retained prefixes at each smaller cutoff.
The corrected native binary reproduced the full 4095 ledger
byte for byte and gave the same visit count.

The [native order sieve](../../experiments/h2_3e19_large_fermat_roots.cpp)
raises the floor again to $2^{50}$. It agrees with the Python
screen on every candidate through $2^{42}$. At $2^{50}$ it
finds seven candidates across heights 21, 23, 25, 26, 30 and
36. The replay verifies the existing collision certificate
at each of those six heights. Above height 47 the required
congruence already excludes all primes below the floor.
Removing the marked root therefore preserves the nine-copy
supply bound through $2^{50}$ as well as the eight-copy
bound through $2^{38}$.

With both supply bounds, the replay at 511 retains 51 of
59 prefixes in 1,355,022 visits. The newly excluded prefix
is $\{17,47,53,67,127,383,431\}$. This removes exactly one
of the 3,486 supports at 4095, leaving 3,485 conditional
supports, or 3,482 if the desk's separate nine-vertex
minimum is also imposed.
The corrected native binary reproduced the same 51 prefixes
at 511 byte for byte.

Applying the $2^{50}$ root floor and both verified supply
bounds directly at 4095 reduces the 3,485 conditional
supports to 2,539 in 45,195,945 visits. Of these, 2,536
meet the desk's nine-vertex minimum. Their restrictions
through 511, 1023 and 2047 range over 51, 231 and 982
distinct supports respectively.

For the separate marked envelope covering odd $A$ and pure
$A=2^t$ with $t\ge94$, the deleted pure root is above
$2^{96}$ by its order. In the odd case the seed itself
pays the marked copy of 3. The four verified supply bounds
through $2^{96}$ can therefore be imposed together in
that envelope.

~~~sh
mkdir -p .cache_hargrave/h2-charge
c++ -O3 -std=c++17 experiments/h2_3e19_large_fermat_roots.cpp \
  -o .cache_hargrave/h2-charge/large-fermat-roots-native
c++ -O3 -std=c++17 experiments/h2_3e19_charge_native.cpp \
  $(pkg-config --cflags --libs gmpxx) -o .cache_hargrave/h2-charge/native-first-unresolved
python3 -B experiments/h2_3e19_marked_supports.py --max-cutoff 511 \
  --root-floor-power 50 --root-screen .cache_hargrave/h2-charge/large-fermat-roots-native \
  --native .cache_hargrave/h2-charge/native-first-unresolved --horizon 1125899906842623 \
  --refine-horizon 72057594037927935
~~~

## Odd index 4793

The [FactorDB entry](https://factordb.com/index.php?id=1000000000012154817)
lists the seed \(p=1335396456216183649\). The ordinary progression
verifier certifies primality with PARI and checks
\(2^{4793}\equiv-1\bmod p\) and \(25\mid p+1\). Thus every odd multiple
of 4793 forces a second repeated odd prime. The updated ledger has an
ordinary successor-collision certificate for each of its 423 rows,
including the 18 rows whose earlier witnesses relied on the initial
47 supply.

Run the preceding terminal check and the support replay from the research
checkout.

```sh
python3 -B experiments/h2_3e19_forced_terminal.py
python3 -B experiments/h2_3e19_support_replay.py
python3 -B experiments/h2_fermat_partial_collisions.py experiments/reports/h2_3e19_47progressions.json
```
