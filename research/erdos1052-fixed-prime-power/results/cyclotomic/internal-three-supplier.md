# The internal supplier of ordinary 3 at high binary height

Let \(q\ge7\) be the repeated prime, \(t=v_2(a)\ge2\),
\(\nu=v_q(2^a+1)\), and \(u=w+\nu\le180\), where \(w\)
is the charge spent by ordinary binary shifts. Suppose the ordinary
binary seed \((2^a+1)/q^\nu\) is \(1\bmod3\). Then any witness
has even core exponent and an internal ordinary supplier of \(3\).
If \(q=17\), that supplier must be \(5\) or \(11\). For every
other allowed \(q\), it must be **5**. If \(q\equiv\pm2\pmod5\),
the core exponent must also be a multiple of four.

This treats the seed residue complementary to the
[uniform high-height exclusion](uniform-high-height-charge-cut.md).
It allows arbitrary width and forks and makes no assumption that
the internal supplier belongs to a particular packet.

The same pooled charge count applies here, including when the
ordinary binary seed is empty and its gain is one. The binary
normalization cannot be doubled, since this would force core
gain below one. Thus the core span is still at most
\(\lfloor\log_2(q^u)\rfloor\).

## The exceptional root cannot be terminal

The seed condition implies \(q\equiv2\pmod3\) and odd \(\nu\).
Since \(q\mid2^a+1\), the order of 2 modulo \(q\) has
2-valuation \(t+1\ge3\), so \(q\equiv17\pmod{24}\).
If \(e\) were odd, the core seed would contain ordinary \(3\).
Uniqueness would then rule out all other ordinary labels
\(2\bmod3\), since each would supply a second copy of \(3\).
The pooled charge argument applies directly with isolated \(3\),
and the full gain lower bound is stronger than its lower bound
after deletion. This excludes odd \(e\).

For even \(e\), the core seed \((q^e+1)/2\) is \(1\bmod3\),
as is the ordinary binary seed. If ordinary \(3\) were absent,
the same pooled upper bound would apply: including a fictitious
factor \(4/3\) only enlarges it. Thus \(3\) has an ordinary
supplier \(r\equiv2\pmod3\), and no other ordinary label is
\(2\bmod3\). As both seed products are \(1\bmod3\), neither
can have \(r\) as a terminal. In particular \(r\) has an ordinary
parent. Also neither seed can contain the negative-residue
ordinary prime \(5\). If \(q\equiv\pm2\pmod5\) and
\(e\equiv2\pmod4\), then \(5\mid q^e+1\), a contradiction.

The sole small exponent \(a=4\) in this residue case would have
\(q=17\) and empty ordinary binary packet. Its ordinary core span
is at most four by exact balance, since
\(2^a+1=17\) and the total span including the core seed valuation
is five. If ordinary \(3\) were absent, all ordinary vertices
would be at least seven, giving gain at most \((8/7)^4\).
If \(3\) is present, its shift costs two span units and its
supplier \(r\) at least one. The parent of \(r\) must therefore
have local shift valuation one, spending the final span unit.
That parent is \(1\bmod3\), so its multiplier on \(r\) is
\(1\bmod3\). With valuation one this requires a positive
\(17\)-charge, and the parent is at least \(34r-1\ge169\).
The three-vertex gain is at most
\((4/3)(6/5)(170/169)<(8/7)^4\).
In both cases the gain is below the required
\(2/[(1+1/16)(1+17^{-2})]\). Hence it suffices to take \(a\ge8\).

## Deleting the internal path

Remove \(r\) and all its ancestors up to its terminal. The
remainder is downward closed, with isolated ordinary \(3\).
The first removed parent above \(r\) has positive residue and
is at least \(4r-1\): its multiplier on \(r\) is even and
\(1\bmod3\), including any charge and extra ordinary factors.
The gain of the deleted path is at most
\[
                  \frac{r+1}{r}\frac{4r}{4r-2}.
\]
For \(r\ge23\) this factor is at most \(16/15\). The isolated-3
neutral cap and the global count \(u+\lfloor\log_2(q^u)\rfloor\)
of charged starts bound the gain of the remainder as before.
The gain of the original forest is at least
\(2/[(1+1/256)(1+1/q^2)]\).

For \(r=11\) and \(q\ge73\), its parent is either \(43\) or at
least \(307\). Indeed the neutral unary multiplier must be a
power of four, \(16\cdot11-1=175\) is composite, a fork needs
at least multiplier 28, and a charged parent uses multiplier
at least \(2q\). If the parent is \(43\), its next supplier is
at least \(601\), since the unary candidates at multipliers
2 and 8 are the composites \(85,343\). The deleted path gain
is therefore at most
\[
       \max\left\{\frac{12}{11}\frac{308}{306},
                  \frac{12}{11}\frac{44}{43}\frac{602}{600}\right\}
       =\frac{28}{25}.
\]
The prime \(17\) cannot be \(r\), as its shift contains \(3^2\).
Thus \(28/25\) bounds the deleted gain for every \(r\ne5\)
when \(q\ge73\).

## Excluding all remaining large suppliers

An ordinary seed of residue one requires that the order of 2
modulo \(q\) have two-valuation at least three. Trial order
checks leave only \(q=17\) below \(73\). For this prime the
refined pooled upper cap times \(16/15\) is smaller than the
required total gain, so every \(r\ge23\) is excluded.

For \(73\le q<500\) the same order check leaves just
\(q=257,353,401,449\). For each, the exact upper cap times
\(28/25\) is too small. To compute the upper cap, take the exact
eligible charged starts through \(100{,}000\) and apply the
six-level path refinement to each. Add the first
\(180+\lfloor\log_2(q^{180})\rfloor\) surviving labels of the
generic progression above the cutoff, keeping their generic
path caps. Even if an early refined cap is smaller than a
later generic one, sorting the two lists together and taking
the largest admissible number of caps gives a valid bound.

Finally, for \(q\ge500\), the
[integral estimate](uniform-high-height-charge-cut.md#a-bound-independent-of-how-charge-is-allocated)
with \(3N\le92q\) gives \(U\le55/(12\cdot499)\). Here use
\(\log(92\cdot500/4)<10\) and \(\log(q/500)\le(q-500)/500\).
The refined neutral cap times \((1-U)^{-1}\) times \(28/25\)
is strictly below the required total gain already at \(q=500\).
[Exact replay](check_internal_three_supplier.py) ·
[Output](internal-three-supplier.out)

## Inherited core roots restrict the height of \(e\)

If \(s=v_2(e)\), then \(q^{2^s}+1\mid q^e+1\). Every odd
prime divisor of this smaller number is therefore an actual core
terminal. One forced terminal suffices to rule out the height if
it is \(2\bmod3\), if its descendant closure supplies an ordinary
prime twice, or if its closure contains a supplier of ordinary
\(3\) forbidden by the theorem above.

A [second exact replay](check_internal_three_core_heights.py)
checks 56 such obstructions for the applicable repeated primes
below 500. It verifies each displayed divisor by trial division
and modular exponentiation, then factors the forced shifts
recursively. These are individual height exclusions, so they
hold for all odd parts of \(e\) at the indicated height.

| Repeated prime | Excluded positive \(v_2(e)\) |
| ---: | :--- |
| 17 | 1–7, 12, 13 |
| 257 | 1–9, 11–18, 20 |
| 353 | 1, 3, 5, 7, 8, 11, 14 |
| 401 | 1–6, 9–11, 15, 18 |
| 449 | 1, 3, 5–7, 9, 12–15, 17 |

In particular, this branch forces \(2^8\mid e\) for \(q=17\)
and \(2^{10}\mid e\) for \(q=257\).
[Exact output](internal-three-core-heights.out)
