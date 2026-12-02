# Finiteness of seed-five triples with one possible weighted step

Fix three positive odd anchors and paths whose later vertices are
prime. Suppose all steps are \(x\mapsto2^u x-1\), with \(u\ge1\),
except a single possible step of the form \(x\mapsto5\cdot2^u x-1\).
There are finitely many endpoint triples satisfying
\(5P_1P_2P_3=2^a+1\). The proof rules out an unbounded family
by enumerating exact reverse prefixes with odd step product
dividing 5.

This gives a [fixed-transfer finiteness theorem](erdos1052-terminal-heavy-fixed-transfer.md)
with one possible interior multiplier 5 and arbitrary terminal
outputs at each fixed power of 5.

The [charged layer count](erdos1052-charged-layer-count.md)
forces \(a=2m\) for growing odd primes \(m\), and the three
endpoints grow and have order \(4m\) for the base 2. Thus each
endpoint is \(1\bmod4\). Counting residues in their product
modulo 8 shows that an odd number are \(5\bmod8\). It suffices
to exclude all three having that residue.

## The first three gaps in that stratum

Write \(V_i\) for the weighted reverse shift of each endpoint,
so \(5V_1V_2V_3\equiv-1\) at every fixed precision. All three
shifts would be 3 modulo 8, having bits 0 and 1 set and bit 2
unset. Their product modulo 16 forces an odd number of bit-3
markers, since \(5\cdot3^3\equiv7\pmod{16}\) and each bit-3
marker toggles the residue by 8 even if its odd weight is 5.

The [small odd-charge certificate](erdos1052-seed-five-odd-charge.md)
rules out charging the final edge, so each gap to its bit-1
marker is a pure unit step. The endpoint and its predecessor
are then \(1\bmod3\): otherwise the predecessor is a bounded
multiple of 3 (prime 3 or the fixed anchor), contradicting that
the endpoint grows. A pure gap of two from that marker to bit 3
forces the earlier vertex to be \(2\bmod3\). The vertex before
that earlier vertex on the forward path is divisible by 3,
whether its step is pure or weighted by 5. Thus it is a bounded
rerooting anchor and the rerooted shift is exactly 11.

Two arms with such bounded rerooting anchors and fixed shifts
are impossible. After fixing the odd multiplier products of
the two rerooted arms, each normalised endpoint tends to a fixed
odd integer. The original seed equation would then give
\(EP/2^j\to1\) for the remaining endpoint with fixed odd \(E>1\).
The [single-root argument](erdos1052-charged-layer-count.md#a-single-root-cannot-absorb-a-growing-layer)
excludes precisely this asymptotic when \(E>1\), including for
bounded odd multipliers. Consequently all three cannot have a
bit-3 marker: at least two of those markers would be pure.

## The two exact branches

Exactly one arm has a bit-3 marker. If this marker is pure, its
shift rerooted at the bounded vertex is 11, and the two other
shifts satisfy \(55V_2V_3\equiv-1\). The latter start with 3
modulo 16 and have a remaining odd step budget dividing 5. The
[verifier](erdos1052-seed-five-rotation.py) rejects this pair at
45 bits. It permits the charge only where consistent with the
already verified odd-cost restriction through position 22.

If the bit-3 marker carries the charge, that arm's weighted
prefix is \(3+5\cdot 2^3=43\), and the other two prefixes are
3. There are no further charges. The verifier then uses the
[weighted residue reconstruction](erdos1052-three-charged-prefix.md#the-weighted-residue-sieve)
to couple the three endpoint masks with the common classes of
\(m\). Any mask consisting only of \(-1\) at some auxiliary
prime forces the preceding vertex to be that fixed prime or
the original fixed anchor. Such an arm has a fixed shift after
rerooting. The two-bounded-anchor argument above therefore
allows pruning whenever two arms have such masks. This branch
closes at 148 bits.

## The unique low-phase arm and the next bit

There is now just one shift \(3\bmod8\), with the other two shifts
\(7\bmod8\). Modulo 16 there must be an even number of bit-3
markers, since \(5\cdot3\cdot7^2\equiv-1\pmod{16}\). If the
low-phase arm has such a marker, exactly one of the high arms
has it too. Both high prefixes, 7 and 15, consist entirely of
unit steps, so they cannot have carried the charge. As above, a
pure low-arm bit-3 marker freezes that arm at shift 11. The
other two prefixes 7 and 15 fail the exact pair test at 43 bits.
If the low-arm marker is charged, the triple starts with shifts
43, 7 and 15 and fails the exact test at 129 bits. Therefore
the low-phase shift is \(3\bmod16\). The other shifts are
either both \(7\bmod16\) or both \(15\bmod16\).

Suppose both high-phase shifts are \(7\bmod16\). The initial
prefixes are 3, 7, 7, and \(5\cdot3\cdot7^2\equiv-1\pmod{32}\)
forces an even number of bit-4 markers. A bit-4 marker on a
high arm has gap two, so if pure it freezes that arm at shift
23 by the same modulo-3 argument. A bit-4 marker on the low
arm has gap three, which cannot carry the charge.

- If both high arms have a bit-4 marker and both are pure,
  they freeze. If one is charged, its prefix is 87 and the
  other high arm freezes at 23. The remaining pair of prefixes
  3 and 87 fails the test at 47 bits.
- If the low arm and one high arm have a bit-4 marker, the
  low prefix is 19. If the high marker is pure, its shift is
  23 and the remaining pair starts at 19 and 7, rejected at
  47 bits. If the high marker is charged, the three prefixes
  87, 19 and 7 fail the test at 142 bits.

Thus in this case none of the shifts has bit 4. In the case
where the two high shifts are \(15\bmod16\), every possible
step at bit 4 has odd cost, so that bit cannot carry the charge.
Since earlier odd-cost charges were already ruled out, the
charge cannot occur before bit 5 in either case.

## A charge at the fifth bit

Suppose the single charge occurs at bit 5. All steps at earlier
bits are pure. If the prefixes modulo 32 are 3, 7, 7, the
charge has to be on the low arm, because the two high-arm
gaps are odd. An odd number of arms has a marker, since
\(5\cdot3\cdot7^2\equiv31\pmod{64}\).
If both high arms have markers, each has two unit gaps
followed by a gap of three. Modulo 5 the two unit gaps leave
the current vertex in \(\{1,4\}\). The gap of three then forces
the next vertex to be \(4\bmod5\), so its predecessor on the
forward path is divisible by 5. The charge is already on the
low arm. Both high arms therefore freeze, which is impossible.
If neither has a marker, the prefixes 163, 7, 7 fail the
exact test at 164 bits.

Otherwise the prefixes modulo 16 are 3, 15, 15. A high arm
with a bit-4 marker has an odd gap to bit 5. A high arm without
one has followed three pure unit gaps, so its vertex is
\(1\bmod5\). It cannot accept a weighted predecessor,
which would require the current vertex to be \(4\bmod5\).
Thus the charge must be on the low arm. This excludes a
bit-4 marker on that arm, since the gap from bit 4 to bit 5
is odd. Because \(5\cdot3\cdot15^2\equiv15\pmod{32}\),
exactly one high arm has a bit-4 marker.

The prefixes modulo 32 are now 3, 31, 15. Since
\(5\cdot3\cdot31\cdot15\equiv-1\pmod{64}\), exactly one high arm
joins the low arm in marking bit 5. If that arm has prefix 15,
its pure gap of two forces a bounded predecessor modulo 3,
giving fixed shift 47. The remaining pair of prefixes 163 and
31 fails at 22 bits. If the marked arm has prefix 31, the
triple of prefixes 163, 15, 63 fails at 86 bits. These cases
exhaust a first charge at bit 5.

## Charges at bits 6 through 10

The verifier starts from the only remaining prefixes modulo 16,
\((3,7,7)\) and \((3,15,15)\). For each candidate charge
position it enumerates pure markers at bits 4 up to that position,
where exactly one marked gap carries the charge. The parity of
the markers is fixed by the low congruence, and the charge
must carry an even gap by the small odd-charge certificate.
Each step retains every allowable predecessor residue at
each sieve prime. Once the charge is spent, two frozen arms
are impossible as before.

With a frozen arm, the verifier applies the pair test to the
remaining shifts. Other cases use the coupled triple test.

| Charge position | Pair cases | Pair rejection by | Triple cases | Triple rejection by |
| ---: | ---: | ---: | ---: | ---: |
| 6 | 5 | 62 bits | 1 | 42 bits |
| 7 | 7 | 47 bits | 1 | 142 bits |
| 8 | 12 | 45 bits | 1 | 115 bits |
| 9 | 14 | 48 bits | 5 | 135 bits |
| 10 | 16 | 53 bits | 3 | 100 bits |

## Excluding the two high endpoints \(9\bmod16\)

The only branch with two endpoints \(9\bmod16\) has reverse
prefixes \(3,7,7\) modulo 32. The markers at bit 5 are pure
and odd in number. If the low arm has a marker, its gap of
four forces the current vertex to be \(2\bmod3\), freezing
the arm with shift 35. If only that arm has a marker, the
pair with initial shifts \(7,7\) is rejected at 29 bits.

A high arm with a marker at bit 5 is \(4\bmod5\) there. Its
preceding vertex must be divisible by 5 unless its next
reverse step carries the charge. If all three arms have
markers, at least one high arm freezes alongside the low
arm, because only one charge is available. If just a high
arm has a marker and it freezes, its shift is 39 and the
pair starting \(3,7\) is rejected at 62 bits.

The remaining case requires the next reverse marker on
the marked high arm to carry the charge. While that arm is
held at shift 39, the other two arms grow by pure markers
and satisfy \(195V_2V_3\equiv-1\) at each bit before the
charge. The verifier follows that pure pair, starting at
\(3,7\) modulo 64. Its last state disappears at 34 bits, so
the charge has to occur at one of positions 11 through 33.
At each such position it tests the charge on the held arm,
allowing any parity-compatible ordinary markers on the
other two. After dropping states with two frozen arms, this
gives 34 frozen-arm cases and five fully growing prefixes.
The pair branches close by 63 bits. The five triple branches
occur at positions 11, 13, 15, 19 and 23 and close by 162 bits.

## Remaining residues modulo 64

Starting from the remaining shifts \(3,15,15\) modulo 16,
all markers through bit 5 are pure. There are ten allowed
prefixes modulo 64. Two have two frozen arms modulo 3.
Three have one such arm and fail the pair test by 50 bits.
Negate each remaining shift modulo 64 to obtain the five
possible sorted endpoint triples
\[
(1,1,13),\quad (1,33,45),\quad (13,33,33),\quad
(33,49,61),\quad (45,49,49).
\]
With these five classes fixed, the same first-charge enumeration
rejects four more positions.

| Charge position | Pair cases | Pair rejection by | Triple cases | Triple rejection by |
| ---: | ---: | ---: | ---: | ---: |
| 11 | 16 | 51 bits | 7 | 121 bits |
| 12 | 22 | 52 bits | 6 | 136 bits |
| 13 | 27 | 57 bits | 11 | 132 bits |
| 14 | 68 | 55 bits | 14 | 123 bits |

## Two more exclusions by early freezes

In the class \((1,33,45)\bmod64\), all paths through pure
markers encounter a frozen arm by bit 8. In the class
\((45,49,49)\bmod64\), all do so by bit 7. These markers
are pure because the charge is at position 15 or later.
The verifier stops each path at its first freeze.

If two arms freeze at primes other than 5, the two bounded
predecessors are unavoidable. Otherwise the verifier selects
an arm frozen at a prime other than 5 whenever one exists.
The frozen shift becomes another factor in the congruence, and
the other two arms can carry the still available charge. This
rejects eight pairs for the first class and four for the second
by 61 and 63 bits, respectively. These counts also cover the
case when the selected arm freezes only modulo 5 and its next
reverse step is pure.

In the remaining case the selected arm freezes only modulo 5.
Its next reverse marker has to carry the charge to avoid a fixed
predecessor. As above, hold this arm's shift constant until that
marker. This reduces the wait to a pure pair test whose five
instances all close by 39 bits. At each possible charge position
the verifier allows any parity-compatible markers on the other
two arms and tests the resulting charged prefixes.

| Excluded endpoint residues modulo 64 | Pair cases after the charge | Pair rejection by | Triple cases after the charge | Triple rejection by |
| --- | ---: | ---: | ---: | ---: |
| \((1,33,45)\) | 23 | 61 bits | 5 | 115 bits |
| \((45,49,49)\) | 2 | 34 bits | 0 | |

## Remaining residues modulo 128

The three remaining classes modulo 64 have ten candidate
extensions modulo 128. Six encounter an early freeze by bit
7. Their frozen pair branches close by 53 bits. Only one
selected arm freezes solely modulo 5. Its wait congruence
closes at 16 bits without admitting any legal charge prefix.
The four remaining sorted endpoint triples modulo 128 are
\[
(1,1,77),\qquad (1,13,65),\qquad (13,97,97),\qquad (61,97,113).
\]
### Complete exclusions using common exponent classes

Use the common-exponent test even before the charge occurs.
Each pure or weighted prefix restricts the possible residues
of each endpoint modulo the auxiliary primes. Their products
must agree with \((4^m+1)/5\) for the *same* exponent class
at every prime. Test this by intersecting the permitted
classes of \(m\), as in the coupled triple sieve.

At each position, test all admissible charges from the
uncharged prefixes that still have three growing arms.
Continue the pure prefixes with the common-exponent filter,
splitting off the first frozen arm as above.

| Endpoint residues modulo 128 | Pure frontier ends at | Branches with two permanent freezes | Frozen pairs and final rejection | Held-arm waits and final rejection |
| --- | ---: | ---: | ---: | ---: |
| \((1,1,77)\) | 54 bits | 118 | 394 by 96 bits | 110 by 72 bits |
| \((1,13,65)\) | 71 bits | 876 | 3,397 by 102 bits | 830 by 91 bits |
| \((13,97,97)\) | 88 bits | 2,201 | 7,884 by 122 bits | 1,870 by 104 bits |
| \((61,97,113)\) | 171 bits | two-freeze test applied | by 213 bits | 14,166 by 190 bits |

After applying the common-exponent test, the direct charges
and held-arm charges supply the remaining cases.

| Endpoint residues modulo 128 | Charged pairs and final rejection | Charged triples and final rejection | Peak states in a triple replay |
| --- | ---: | ---: | ---: |
| \((1,1,77)\) | 486 by 82 bits | 130 by 121 bits | 1,277 |
| \((1,13,65)\) | 4,100 by 110 bits | 937 by 131 bits | 508 |
| \((13,97,97)\) | 9,914 by 132 bits | 2,229 by 140 bits | 1,312 |
| \((61,97,113)\) | by 213 bits | 16,471 by 230 bits | 4,359 |

These four classes exhaust the remaining charged branches. An
unbounded family with no charge would have survived the
[200-bit unweighted certificate](erdos1052-three-root-coupled.md).
Thus neither odd step product 1 nor odd step product 5 can
produce an unbounded family under the stated assumptions.

Run `python3 erdos1052-seed-five-rotation.py` in this directory.
