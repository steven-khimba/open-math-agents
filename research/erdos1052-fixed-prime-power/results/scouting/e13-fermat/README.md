# The large even exponent branch for the \(3^{13}\) core

If the fixed-core balance holds for \(q=3\), \(e=13\), and
\(a=2^t m\) with \(m\) odd and \(t\ge25\), then \(m=1\).

The [charge partition](../../cyclotomic/q3-charge-bounds.md) for \(t\ge7\)
leaves either the single Fermat packet at charge nine, or \(m=\ell\)
prime with Fermat charge seven and a second packet of charge two.
In the latter case the exact charge-two prefix search, with the
\(3^{13}\) core primes excluded, enumerates 108 prefixes with 16
surviving cuts. Every cut includes one of the families
\[
  \{11,47,127,751\},\qquad \{23,31,47,61,367\}.
\]
Thus the Fermat packet must avoid one whole family.

Remove a terminal prime \(r\equiv2\bmod3\) from the Fermat packet.
Such a prime exists since the Fermat seed is itself \(2\bmod3\).
The factor \(r\) is \(1\bmod2^{t+2}\), using the multiplicative
order and the quadratic residue criterion for 2. At \(t\ge54\)
this gives \(r\ge2^{56}+1\). For \(25\le t\le32\), the forced
ordinary collisions from [the Fermat replay](../e11-fermat/README.md)
already exclude these exponents for any \(3^e\). For \(33\le t\le53\),
the complete modular scan up to \(2^{57}\) has just two candidates,
at \(t=36,38\). The first has a child 7 already in the \(3^{13}\)
core, and the second yields an ordinary collision at 5 independently
of the core.

After the removal the charge cap is six. The normalized deficit
from 2, using scaling \(2/(2187/2048)\), is less than
\(2^{-2^t+1}+2/r<2^{-55}\). The exact packet-gap replay excludes this
interval with either family forbidden. The two jobs finish in
239,562 nodes and one node, respectively. This excludes the split.

## The remaining pure Fermat branch

When \(a=2^t\) the packet spends nine charges and the target gain is
\(19683/16384\). The exact gap at charge at most five excludes
\((2-2^{-60},2)\) after scaling to target 2. This replay finishes in
2,567,160 nodes.

For \(t\ge62\), four or more units spent by terminal vertices would
allow deleting at most four terminals and leaving charge at most
five. By the terminal-prime bound the deficit after deletion is at
most \(2^{-2^t+1}+8/2^{t+2}<2^{-60}\), a contradiction. So at most
three units are spent by terminal vertices. Removing up to four full
upward paths from vertices \(p\ge2^{65}\) similarly loses at most
\(2^{-2^t+1}+16/(2^{65}+1)<2^{-60}\) of the normalized gain. Thus at
least six charges are supplied below \(2^{65}\).

Replay with GMP available using the command below. The certificates
restrict the exponent and localize the charges. The pure Fermat branch
remains open.

    GMP_PREFIX="$(brew --prefix gmp)" python3 replay.py
