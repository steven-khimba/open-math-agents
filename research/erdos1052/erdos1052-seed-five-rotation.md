# A mod-16 restriction on one charge at seed 5

Fix three positive odd anchors and paths whose later vertices are
prime. Suppose all steps are \(x\mapsto2^u x-1\) except a single
possible step of the form \(x\mapsto5\cdot2^u x-1\). In any
unbounded family satisfying \(5P_1P_2P_3=2^a+1\), exactly one
endpoint is \(13\bmod16\). The other two are either both
\(1\bmod16\) or both \(9\bmod16\). In the latter case the three
residues modulo 32 are \(29,25,25\), respectively. The charge
cannot occur before reverse position 5.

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

Run `python3 erdos1052-seed-five-rotation.py` in this directory.
The remaining unique-low-phase strata are open for one weighted
step.
