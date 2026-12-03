# The large even exponent branch for the \(3^{19}\) core

If the fixed-core balance holds for \(q=3\), \(e=19\) and
\(a=2^t m\) with \(m\) odd and \(t\ge19\), then \(m=1\).

By the exact [charge partitions and path caps](../../cyclotomic/q3-charge-bounds.md),
if \(t\ge7\), \(m>1\) must be prime and each of the two packets must
spend seven charges. The Fermat packet has gain
\[
  \frac{2187/2048}{1+2^{-2^t}}.
\]
At least one terminal prime \(r\) of this packet is \(2\bmod3\),
because the Fermat seed is itself \(2\bmod3\) and prime to 3.
It satisfies \(r\equiv1\bmod 2^{t+2}\), by the order of 2 modulo \(r\)
and the quadratic residue criterion for 2. Removing \(r\) leaves a
downward-closed packet with charge at most six. Its gain, multiplied
by \(2/(2187/2048)\), equals
\[
  \frac{2}{(1+2^{-2^t})(1+1/r)}.
\]

For \(t\ge45\), we have \(r\ge2^{47}+1\). For \(19\le t\le44\),
the complete modular scan up to \(2^{47}+256\), using the
required residue class and \(2^{2^t}\equiv-1\bmod r\),
has six candidate roots. Each leads by ordinary shift factors
to an ordinary prime already used by the core.

| \(t\) | Candidate and downward path |
| --- | --- |
| 19 | \(70525124609\to5\) |
| 21 | \(4485296422913\to10487\to23\) |
| 23 | \(167772161\to27962027\to103\to13\) |
| 25 | \(25991531462657\to165883\to367\to23\) |
| 26 | \(76861124116481\to12810187352747\to37\to19\to5\) |
| 36 | \(2748779069441\to7\) |

In both ranges, \(2/r+2\cdot2^{-2^t}<2^{-46}\). The normalized
packet gain is consequently in \((2-2^{-46},2)\). The exact
packet search rules out that interval at charge at most six, with
all ordinary core primes excluded. It terminates with 34,649 nodes
and no capped or unresolved state. This contradicts the charge-seven
Fermat packet and proves the restriction.

The Python replay verifies the core, charge arithmetic and collision
paths. The modular scan uses exact integer arithmetic with 128-bit
intermediate products. The existing C++ engine verifies the gain gap
with directed integer rounding and discards a candidate on primality
grounds only when GMP certifies it composite. Run the following on a
Homebrew installation, or omit the environment setting if GMP is on
the compiler's default search path.

    GMP_PREFIX="$(brew --prefix gmp)" python3 replay.py

The pure Fermat branch \(m=1\) remains open.

## Charge localization in the remaining pure Fermat branch

A second gap certificate excludes \((2-2^{-60},2)\) at charge at
most nine and target gain \(4782969/4194304\), the charge-14 target
when \(a=2^t\). This replay terminates after 2,521,197 nodes.

For \(t\ge62\), suppose at least five charges came from terminal
vertices. We could remove at most five of those vertices carrying
at least five charges. The remainder would have charge at most
nine. Its normalized deficit from 2 would be at most
\(2^{-2^t+1}+10/2^{t+2}<2^{-60}\), since every terminal prime is
at least \(2^{t+2}+1\). This is excluded. Thus at most four charges
come from terminal vertices. An odd number of them are charged, so
the number of charged terminal vertices is one or three.

More generally, suppose at least five charges came from primes
\(p\ge2^{65}\). Remove the upward paths of at most five such primes
carrying at least five charges. Removing their ancestors preserves
downward closure. The gain of any such path is at most
\((p+1)/(p-1)\) by the minimum growth \(p_{\rm next}\ge2p-1\).
The normalized gain loss is therefore at most
\(2^{-2^t+1}+20/(2^{65}+1)<2^{-60}\). The same certificate excludes
this possibility. At least ten binary-side charges are supplied
strictly below \(2^{65}\).
