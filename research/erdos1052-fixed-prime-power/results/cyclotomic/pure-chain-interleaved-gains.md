# Pure-chain gain exclusion through charge six

For the repeated prime \(3\), an arbitrary collection of disjoint pure
supplier chains starting at ordinary leaves, with total charge at most
six, cannot have any of the 38 gains
\[
        R=3^J/2^D\in(1,2),\qquad 1\le |J|\le19 .
\]
The chains may be finite or infinite. In fact their gains miss the
open interval of radius \(2^{-1441}\) about every listed \(R\).
The selected charge-six certificates use 267,965,389 nodes in
total. The [charge-five replay](pure-chain-interleaved-charge-five.out)
gives radius \(2^{-1268}\) in 59,737,535 nodes, and the
[charge-four replay](pure-chain-interleaved-charge-four.out) gives
radius \(2^{-1122}\) in 8,600,906 nodes.

## Deciding starts and ray prefixes in the same search

An ordinary leaf has the form \(p=2^b3^j-1\), where \(b\ge1\),
\(j\ge0\), and its charge is \(j\). List every such start through
\(2^{100}-1\) whose primality has not been disproved by trial factors
or strong compositeness witnesses. A pure chain from \(p\) has gain
\((p+1)/\lambda\), where its mantissa \(\lambda\) obeys the
[one-sided ray prefix convention](unrestricted-pure-chain-gain.md).
At floor \(f\) and depth \(d\) it belongs to
\((f/2^d,(f+1)/2^d]\). In particular a finite chain ends at an included
upper endpoint. Every further prefix choice either inserts a screened
prime successor or skips the corresponding position. If the screen
allows only a skip, follow that forced branch until the next possible
prime successor. This contracts successive single-child branches
without changing the set of allowable mantissas.

For the still undecided starts, keep a suffix knapsack of gain
increments by remaining charge. The summand for a start \(p\) is
an upper bound on its chain gain minus one. For example, if its first
screened pure successor is at least \(s\), use
\[
   \frac{p+1}{p}\left(1+\frac{2}{s-1}\right)-1.
\]
The successor bound tests the first 20 shifts. If none survives,
\(s=2^{21}p-1\) suffices. For starts beyond the numerical cutoff
\(Y=2^{100}\), the geometric bound for the neutral leaves contributes
at most \(4/(Y-2)\). With \(c\) units of charge still available, the
other omitted starts contribute at most \(2c/(Y-2)\), since there
are at most \(c\) such starts. Round every summand upward with
denominator \(2^{124}\). A total upper bound \(u<1\) for the sum
gives \(1/(1-u)\) for the gain product from undecided starts.

Each state contains ray prefixes for the selected starts and an index
into the sorted list of optional starts. Split the least current
prefix, or decide the next start if its label is even smaller.
Reject selected starts or screened ray vertices that duplicate a
label already in the state. If there are no selected rays at a
state, use gain one for the selected portion. In every case
the product interval for the selected rays, multiplied on its upper
side by the undecided gain cap, must contain \(R\).

## Exact separation margins

Let \(N\) be the product of \((p+1)2^d\) over selected rays,
and let \(L\) and \(H\) be the products of their current \(f\)
and \(f+1\), respectively. With \(u=U/S<1\), the two pruning
comparisons are strict comparisons against \(N/H\) and
\(NS/[L(S-U)]\). If the target denominator is \(D_R\), separation
from either rational endpoint is at least
\[
 \frac{1}{D_R H}\quad\text{or}\quad
 \frac{1}{D_R L(S-U)},
\]
respectively. The replay records upper bounds using the bit lengths
of these denominators. Their common bound at charge five is \(1268\) bits. The
branching choices depend only on the prefix state, so the same
finite rejection tree covers the whole stated interval around \(R\).

Reproduce the two certificates with

~~~sh
python3 check_interleaved_pure_chain_gain.py --charge 4 --bits 100 --max-precision 90 --max-steps 2500000
python3 check_interleaved_pure_chain_gain.py --charge 5 --bits 100 --max-precision 95 --max-steps 12000000
~~~

The unlimited-charge option uses a geometric tail over all virtual
shifted labels. It does not certify the 38 targets without a
charge cap.

## Reproducing charge six

The charge-six sweeps skip unaffordable optional starts. Their
disjointness is automatic: a pure interior label determines its
predecessor as the odd part of its shift. Repeating that step
recovers a unique leaf. An ordinary predecessor is coprime to
three and exceeds one, whereas an ordinary leaf has odd shift
part \(3^j\). Two distinct roots therefore cannot converge.

The [negative](pure-chain-interleaved-charge-six-negative.out) and
[positive](pure-chain-interleaved-charge-six-positive.out) sweeps
use the first pair of commands below. The next pair reproduces
the harder \(J=-14,3,15\) trials.

~~~sh
python3 check_interleaved_pure_chain_gain.py --compress-starts --charge 6 --bits 100 --max-precision 95 --max-steps 18000000 --exponents $(seq -19 -1)
python3 check_interleaved_pure_chain_gain.py --compress-starts --charge 6 --bits 100 --max-precision 95 --max-steps 18000000 --exponents $(seq 1 19)
python3 check_interleaved_pure_chain_gain.py --compress-starts --charge 6 --bits 100 --max-precision 95 --max-steps 65000000 --exponents -14 -9
python3 check_interleaved_pure_chain_gain.py --compress-starts --charge 6 --bits 100 --max-precision 95 --max-steps 65000000 --exponents 3 15
~~~

[Negative retry](pure-chain-interleaved-charge-six-negative-retry.out) ·
[Positive retries](pure-chain-interleaved-charge-six-positive-retry.out)

The remaining two trials \(J=-9,-2\) use the
[earliest-event schedule and target-skip rule](pure-chain-earliest-event.md).
[Minus-nine replay](pure-chain-earliest-event-charge-six-minus9.out) ·
[Minus-two replay](pure-chain-earliest-event-charge-six-minus2.out)

At charge seven, 31 of the 38 targets have closed in the current
replay. The seven incomplete targets are
\(J=-19,-14,-9,-2,3,10,15\).
[Earliest-event ledger](pure-chain-earliest-event.md) ·
[Additional six trials](pure-chain-earliest-event-charge-seven-final-six.out)
