# Exact unmatched ratio gaps for signed binary layers

For an odd prime index \(m\), let
\(S_\pm=2^m+1\pm2^{(m+1)/2}\). The actual signed seed factors
are \(G_\pm=S_\pm/c_\pm\), where \(\{c_+,c_-\}=\{1,5\}\).
Let \(T_\pm\) be the total repeated payments from the signed
halves, counting both seed and simple supplier payments. Put
\(Q=c_+T_+/(c_-T_-)=P/R\) in lowest terms, and write
\(H(Q)=\max(P,R)\). All results here concern necessary conditions
on an actual binary cut.

## Forced large payments and fixed-ratio uniqueness

Start with the odd prime multiplicities of \(S_+\) and \(S_-\)
in two separate incoming accounts. Using the full signed factors
includes the adjusted initial factor five, which must be
stopped at 5. This is equivalent to using \(G_\pm\) and
recording the adjustment in the final exponent at 5.

Process the odd prime values in decreasing order. Let the input
at the current prime \(p\) be \(u\) on the plus side and \(v\)
on the minus side. Future simple rows are smaller than \(p\),
so they cannot change either account at \(p\). There are three
transition rules.

1. With \(u+v=0\), skip \(p\).
2. With \(u+v=1\) and \(p\ne5\), either expand \(p\) as simple,
   adding the odd factors of \(p+1\) to its side, or stop at
   \(p\) and charge \(u-v\) to \(v_p(Q)\).
3. With \(u+v\ge2\), or with \(p=5\), stop at \(p\) and charge
   \(u-v\) to \(v_p(Q)\).

These rules follow from uniqueness of the incoming unit at any
actual simple row. Stopping at a one-input prime is allowed in
this relaxation because other components can supply it. All
simple descendants lie strictly below their parent.

For a proposed height cap \(K\), the portion above \(K\) is
deterministic. A single input must expand except at the forced stop 5, and that
stop must satisfy the cap. Unequal multiple
inputs contradict the cap, and equal multiple inputs stop
with a compulsory common payment to the two halves. These
equal high payments, multiplied together with their exact
multiplicities, divide the common factor \(L\) in
\[
 c_+T_+=P L,\qquad c_-T_-=R L,\qquad
 5T_+T_-=PR L^2 .
\]
This gives a height-profile certificate without factoring
successors of the stopped high primes.

For any specified reduced \(Q\), the *whole* scan is deterministic.
At a one-input prime \(p\ne5\), the required exponent \(v_p(Q)\)
selects expansion if it is zero, or stopping if it equals
\(u-v\). Any other exponent excludes the proposed ratio. At
multiple inputs or at 5, compare the required value with
\(u-v\). A prime in the support of \(Q\) that never receives any
input also excludes it. Thus each proposed \(Q\) determines at
most one pair of simple forests and at most one pair \(T_+,T_-\).

The only other binary seed factor is the initial five. Its
transfer \(D_0\) is one of \(1,3,5\): repeated 5 supplies five
directly, simple 5 supplies 3, and a simple 3 is terminal.
Consequently a known \(Q\) leaves at most three candidate total
binary transfers \(D=D_0T_+T_-\), subject to initial 3/5
input compatibility. A specified \(D\) must satisfy
\(5D/D_0=PR L^2\), so the squareclass of \(5D/D_0\)
must equal that of \(PR\).

## Exact branch-and-bound replay

When \(Q\) is unspecified, the one-input decisions are the
only branches. At each prime the numerator or denominator of
the reduced ratio is multiplied by its final unmatched
power. The prime is never revisited, so a branch's numerator
and denominator are nondecreasing. This permits exact
branch-and-bound against the best completed ledger.

The search also enforces two necessary bounds on the selected
simple rows. The dyadic budget is \(2m+1\) in the ordinary
search and \(m\) in the dominant-transfer search. The latter
follows from \(C+\operatorname{clog}_2D=2m+1\) and
\(C\le\operatorname{clog}_2D\). The partial abundance product
must be strictly below \(2/(1+2^{-2m})\) in both searches,
since even the binary row supplies the omitted factor
\(1+2^{-2m}\). Both checks use exact integers, with independent
rational verification of each returned minimising ledger.

Run the Python driver with PARI/GP installed.

    python3 erdos1052-signed-layer-optimise-fast.py --worker 19
    python3 erdos1052-signed-layer-optimise-fast.py --worker 71
    python3 erdos1052-signed-layer-optimise-fast.py --ceiling 229

PARI proves every factorisation. The few inline root hints
come from [Cunningham Table 2LM](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt)
and are independently certified, with their reconstructed
cofactors.

| Prime index \(m\) | Prior antichain lower bound on \(H(Q)\) | Exact minimum in the relaxed search |
|---:|---:|---:|
| 13 | 5 | 15 |
| 17 | 27 | 729 |
| 19 | 229 | 457 |
| 23 | 13 | 169 |
| 29 | 81 | 675 |
| 31 | 3 | 9 |
| 71 | 244,140,625 | 5,428,576,984,375 |
| 97 | 823,543 | 26,401,359,985 |

For these entries the dominant dyadic cap gives the same
minimum. The row \(m=19\) also has a short exact explanation.
A cap below 457 forces simple 457 on the minus side. Its
successor \(2\cdot229\) supplies a second unit at the minus
seed factor 229, forcing \(229^2\) into the denominator.
Stopping at 457 instead permits the relaxed ledger
\(Q=15/457\). At \(m=71\) the optimum is
\(Q=5428576984375/1461718629\), certified by 76,916 search calls.

The 15-second-per-index run completed 41 of the 49 odd prime
indices through 229, improving the dyadic-antichain lower bound
in 37 cases. The eight optimisation timeouts were
191, 193, 197, 199, 211, 223, 227 and 229. Runtime depends on
host load. The separate signed Pratt replay proves exclusion of
adjusted equality \(Q=1\) at all 49 indices.

The optimum is a necessary lower bound for a unitary perfect
number. A minimising relaxed ledger supplies no odd residual
completion. The fixed-runtime search may leave longer cases
unresolved, independently of the simpler signed Pratt test.
