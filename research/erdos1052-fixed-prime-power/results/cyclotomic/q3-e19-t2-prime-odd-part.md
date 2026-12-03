# At \(v_2(a)=2\), the \(3^{19}\) core requires a prime odd part

Write \(a=4m\), with \(m\) odd. If the odd repeated part is
\(3^{19}\), then \(m\) is prime.

The Fermat packet is \(\{17\}\) and spends two units of
charge. After removing its gain \(18/17\), the available
gain for other packets is below
\[
  \frac{17}{18}\frac{4782969}{4194304}
  =\frac{9034497}{8388608}.
\]
The remaining charge is 12. The Fermat packet alone would
leave this charge unused, so \(m>1\).

Write \(U\) for the normalized cyclotomic seed of another
packet and \(g=3^v/2^k\) for its gain lane before dividing
by \(U\), where \(v\) is the charge. For even support,
\(1<U\le17/16\); for odd support, \(16/17\le U<1\). A neutral
even-support packet would give gain at least \(2/(17/16)\),
above the available gain. Neutral odd-support packets
require \(t\ge7\), by the
[residue bounds](neutral-packet-residue-bounds.md).
Thus each remaining packet spends positive charge.

A squarefree odd-support packet has \(X=16\) in its
normalization. In the notation of the
[seed bounds](seed-packet-bounds.txt), its inverse
normalized size is at least
\[
  W_0=1+\frac1{16}-\frac{(1/16)^3}{1-1/16}.
\]
With the gain bound above, its possible pairs \((v,k)\)
are only \((5,8)\) and \((12,19)\). An even-support
packet can have only \((2,3),(7,11),(12,19)\). For
a higher prime-power label \(d=\ell^j\), \(j\ge2\),
its odd-support normalization has \(Y\ge4096\), so
its possible pairs are only \((7,11),(12,19)\).
These are finite rational interval checks.

If \(m\) had two distinct prime divisors, their two
first packets would each spend five units. The even
packet indexed by their product would spend two and
would need gain at least \((9/8)/(17/16)=18/17\).
This is impossible. The fixed core and the Fermat
packet exclude the small labels through 17 and also
23 and 31. The smallest possible charged leaf of
charge two is 71; the two smallest leaves each of
charge one are 47 and 191. The neutral leaves begin
at 127, and the next possible Mersenne prime is 8191.
The [residue path caps](residue-path-gain-caps.md)
give exact bounds \(5694117/5501888\) in the former
case and \(76253385/72310528\) in the latter. Both
are below \(18/17\), even allowing infinitely many
neutral leaf starts.

It follows that \(m=\ell\) or \(m=\ell^2\). The latter
would spend five units in the packet indexed by \(\ell\)
and seven in the packet indexed by \(\ell^2\).
The charge-five packet would have gain
\[
 \frac{4131/4096}{1+16^{-\ell}} .
\]
For \(\ell\ge37\) this lies within \(2^{-126}\) of
\(4131/4096\). For each prime \(\ell\le31\) the exact
center is used separately. The all-leaf-count prefix
and continuation bounds exclude the entire large-prime
interval and every small prime except 3 and 7, with
no capped runs. For \(\ell=3\), the binary seed at
\(a=36\) supplies 241, whose shift contains \(11^2\).
For \(\ell=7\), the binary seed at \(a=196\) supplies
7057, which forces 3529 and then fixed-core prime 5.
Both violate supplier uniqueness. Thus \(m=\ell^2\)
is impossible.
[Exact output](q3-e19-t2-prime-square-replay.out)

## The remaining prime packet

If \(m=\ell\) is prime, the non-Fermat seed is
\(F_\ell=(16^\ell+1)/17\). Its ordinary forest spends
twelve units of charge and has gain
\[
 G_\ell=\frac{9034497}{8388608(1+16^{-\ell})}.
\]
The core vertices and 17 are forbidden, with the latter
already supplied by the Fermat packet. The replay below
excludes all prime \(\ell\le31\) by seed collisions. The
paths start at seed divisors whose primality is checked
by trial division or, at \(\ell=23\), by Pocklington's
criterion. At \(\ell=17\) the seed supplies 17 twice.
At \(\ell=41\), the seed supplies the prime 13121, whose
shift equals \(2\cdot3^8\). It is therefore an isolated
ordinary terminal spending eight units of charge. The
residual forest has at most four charged units. The
arbitrary-leaf path bound, even after multiplying by
\(13122/13121\), is below \(1.064<G_{41}\).

Each remaining seed prime \(p\) has order \(8\ell\) for
2, since order 8 would give the already removed 17.
It is \(1\bmod8\), so 2 is a quadratic residue and
\(p\equiv1\pmod{16\ell}\). In particular its shift has
two-adic valuation one. The replay excludes a root
with no ordinary children by testing \(p=2\cdot3^j-1\)
for every \(0\le j\le12\). It also excludes a root
with exactly one ordinary child if that child is a leaf.
Indeed its leaf \(u=2^b3^h-1\) would give
\(3^ju\equiv1\pmod8\). For \(b\ge3\), the left side
is \(-1\) or \(-3\pmod8\). The remaining \(b=1,2\)
cases with \(j+h\le12\) are finite. The checker uses
trial division, the necessary divisor \(\ell\mid(p-1)/16\),
and the exact modular seed test.

## Descent from a full prime packet

If the whole non-Fermat seed \(F_\ell\) is prime, its
ordinary tree has a fork by depth six. Indeed let
\(E=4\ell\) and start at \(r_0=F_\ell\). If the first
three vertices each have a single ordinary child,
their successive labels are
\[
 r_i=(2^{E-i}+c_i)/17,\qquad
 (c_0,c_1,c_2,c_3)=(1,9,13,15).
\]
For \(i=0,1,2\), the displayed label is neutral modulo
3 and its shift has exactly one factor of 2. Hence its
sole ordinary child must be \(r_{i+1}\). The last label
is neutral too, and
\[
 r_3+1=32F_{\ell-2}.
\]
Delete these four vertices, making the children of
\(r_3\) the new seed roots. The original seed product
and the telescoping gain change by
\[
 \prod_{i=0}^3\frac{r_i+1}{r_i}
     =2^8\frac{F_{\ell-2}}{F_\ell}
     =\frac{1+2^{-(E-8)}}{1+2^{-E}}.
\]
The fixed core, Fermat root 17 and ordinary charges
are preserved. This gives another witness with binary
exponent \(4(\ell-2)\), so \(\ell-2\) must be prime.
If \(r_3\) also has just one ordinary child, that child
is the full prime \(F_{\ell-2}\). If three further
vertices are unary, the same removal forces \(\ell-4\)
prime. Since \(\ell,\ell-2,\ell-4>3\), one is divisible
by 3. Thus degrees one throughout depths zero through
six are impossible. The same recurrence rules out a
leaf at each of those depths while no earlier fork
has occurred, since the residual odd seed or the
displayed unary candidate is greater than one.

Any ordinary child \(p\) of the full root satisfies
\(2^{E-1}\equiv-9\pmod p\). Multiplying by 2 shows that
\(-2\) is a square modulo \(p\), since \(p\ne3\) and
\(E\) is even. Thus \(p\equiv1,3\pmod8\). An ordinary
leaf of dyadic shift at least three cannot be a direct
child of the full root. The necessary leaves among
47, 53 and 71 all have depth at least two in this
full-prime case.

## An antichain bound on arbitrary shift sizes

Choose \(k\ge1\) pairwise incomparable vertices in this
packet, with shifts \(u_i+1=2^{b_i}K_i\) for odd \(K_i\).
Put \(E=4\ell\), \(b=\min_i b_i\), and \(S=\sum_i b_i\).
Then \(S+b\le E+k-3\).
At equality every selected vertex is Mersenne, and each
terminal component contains at least one selected vertex.
Also \(b\equiv7\pmod8\) for odd \(k\), or
\(b\equiv3\pmod8\) for even \(k\).
For \(k=1\) equality cannot occur, so every ordinary
shift has dyadic valuation at most \(2\ell-2\).

Use the signed ancestor evaluation from the
[Fermat antichain argument](fermat-antichain-shifts.md),
replacing each \(u_i\) by \(-1\). It suffices to consider
\(S+b\ge E+k-3\). The total dyadic budget \(E-23\)
then implies \(b\ge k+20\). Let \(F_*\) be the
resulting signed terminal product and \(a_i\) the total
dyadic shift of the proper ancestors of \(u_i\). The
selected vertices cannot be seed roots, so \(a_i\ge1\).
Put \(B_*=\min_i(b_i+a_i)\). Polynomial transport gives
\(17F_*\equiv1\pmod{2^{B_*}}\), since \(17F_\ell=2^E+1\)
and the complete packet dyadic budget is \(E-23\).
The integer \(1-17F_*\) is nonzero. Put
\(m=|1-17F_*|/2^b\), \(q=B_*-b\ge1\), and \(d=E-S-b\).
The same ancestor bound gives
\[
 m\prod_i K_i\le 2^d\mathcal E\prod_i(2-2^{-a_i}),
 \qquad
 \mathcal E=\frac{1+2^{-E}}{1-17\cdot2^{-b-1}}
           \prod_i(1-2^{1-b_i})^{-1}<\frac{16}{15}.
\]
Here \(2^q\mid m\), and the changed correction follows
from \(17|F_*|\ge m2^b-1\). The product correction is
at most \((1-2k/2^b)^{-1}\), and \(b\ge k+20\) gives
the strict bound.
When \(q=1\), one selected vertex is the immediate
child of a seed root. Since seed roots are \(1\bmod8\),
the shallow-parent calculation in the linked argument
still bounds the product factor by \((7/12)2^k\).

If \(d\le1-k\), the coarse bound gives \(m=2\), and
the \(q=1\) refinement then gives \(m<2\). If
\(d=2-k\), the same two bounds give \(m=2\) or 4 and
\(\prod_i K_i=1\). All \(b_i\) are then odd, since a
Mersenne prime with exponent at least 3 has odd exponent.
But \(E-S-b\) has parity \(k+1\), unlike \(2-k\).

At equality \(d=3-k\) the coarse bound gives
\(m\in\{2,4,6,8\}\). The shallow-parent refinement
excludes 6. For 8 one has \(q\le3\), so some \(a_i\le3\)
and its factor is at most \((15/16)\cdot2\), excluding
8. For 2 and 4 the same bounds force \(\prod_i K_i=1\).
Now the sign of \(1-17F_*\) is \((-1)^{k+1}\), and 2
has order 8 modulo 17. Reducing the signed difference
modulo 17 excludes \(m=4\), because \(b\) is odd. The
remaining congruence with \(m=2\) gives the stated
values of \(b\). An untouched seed root would divide
\(F_*\), forcing \(2^{b+1}\equiv\pm1\) modulo a prime
at which 2 has order \(8\ell\). This is impossible
since \(0<b+1<4\ell\).

For one selected vertex, equality would require
\(b=2\ell-1\), which is 1 or 5 modulo 8 because
\(\ell\) is odd. This contradicts the equality residue
\(b\equiv7\pmod8\).

## Small leaf counts

Every leaf of the remaining packet is \(2^b3^j-1\),
with \(b\ge1\) and \(0\le j\le12\). The smallest possible
label is 47. As each vertex is on an upward leaf path,
every ordinary label is at least 47, and any mixed
parent of a prime \(p\) is at least \(94p-1\). This allows
six levels of exact unary refinement of the
[residue-dependent path caps](residue-path-gain-caps.md).
The product of path bounds over all leaves is an upper
bound, allowing double-counting at merges. A charge
knapsack through \(10^{14}\), with geometric bounds for
larger leaves, implies that at least two of 47, 53 and 71
are leaves. This does not impose a leaf-count bound.

Put \(R=9034497/8388608\). The product of the three
largest refined path caps is below \(1.072395<R-2^{-14}\).
For exactly four leaves and gain at least \(R-2^{-14}\),
the generic path cap \(1+2/(p-1)\) bounds the fourth leaf
by 473. Enumerating this finite range leaves three
tuples, each beginning \((47,53,71)\), with fourth leaf
107, 127 or 191.

The exact search excludes gain in \([R-2^{-41},R)\) for
these tuples. It starts with all four leaves and their
gains included, then visits nonleaves in increasing
order. A possible next prime has the form
\(p=2^b3^j\prod_{u\in U}u-1\), where \(U\) is a nonempty
subset of the open vertices. If the current gain is
\(g\), it must satisfy \(g(1+1/p)<R\). If the next prime
is \(p\) and there are \(n\) open vertices, the later
vertices lie on at most \(n\) paths above the open
vertices. The remaining log gain is at most
\(2n/(p-1)\). Since \(G-g\le G\log(G/g)\) for a final gain
\(G\ge g\), reaching the lower endpoint bounds \(p\) by
\(1+2nR/(R-2^{-41}-g)\). In the additional parent bound,
an open vertex \(u\) can be supplied below the search
cutoff either by an enumerated candidate or by a parent
with an additional, as yet unseen, child \(v\). The
latter parent is at least \(2uv-1\). Factor tests only
certify compositeness, so they can retain extra labels.
There are no early stops from state caps.

Consequently the packet has at least five leaves. Its
fifth leaf is strictly below \(2^{45}\). To see this,
remove the union of upward paths from the fifth and all
larger leaves. The first four leaves remain and the
retained forest is downward closed. If the fifth leaf
were \(p_5\ge2^{45}\), the omitted log gain would be at
most \((18+77/30)/(p_5-1)\), from the charged and neutral
path sums respectively. Together with the seed error
\(R-G_\ell<R16^{-37}\), this puts the retained gain
above \(R-2^{-14}\), so its four leaves form one of the
three tuples. These spend at least six units of charge,
improving the numerator of the omitted log gain to
\(9+77/30\). The retained gain is then in the excluded
bit-41 interval, a contradiction.

The fourth-leaf argument also gives the same fifth-leaf
bound for any retained five-leaf forest of gain in
\([R-2^{-44},R)\), with total charge at most twelve.
Enumerating the five leaves below that bound, using the
refined path cap at each selected leaf and the generic
decreasing path cap at each unselected one, gives 111
tuples. Applying the same exact search to these tuples
excludes \([R-2^{-51},R)\). The non-Fermat packet thus
has at least six leaves. Its sixth leaf is below
\(2^{55}\): deleting the sixth and all later leaf paths
at that cutoff leaves gain in \([R-2^{-44},R)\), so the
retained five leaves belong to one of the 111 tuples.
Every such tuple spends at least six units of charge.
The tighter omitted log gain bound then places the
retained gain in the excluded bit-51 interval.

Run `python3 check_q3_e19_t2_prime_leaves.py` in this
directory. [Checker](check_q3_e19_t2_prime_leaves.py)

## Six-leaf exclusion

The sixth-leaf bound \(p_6<2^{55}\) also holds when the
initial gain deficit from \(R\) is at most \(2^{-54}\).
Using that interval and the first-five bound, path
caps give 1,145 candidate six-tuples. The largest
remaining sixth leaf is 4,274,901,208,793,087. The
following fixed prefixes have been completely replayed
in the interval \([R-2^{-63},R)\), with zero
hits in every shard.

| First four leaves | Tuples |
| --- | ---: |
| \(47,53,71,107\) | 166 |
| \(47,53,71,127\) | 505 |
| \(47,53,71,191\) | 329 |
| \(47,53,71,383\) | 69 |
| \(47,53,71,431\) | 3 |
| \(47,53,107,127\) | 72 |
| \(47,53,107,191\) | 1 |

All 1,145 tuples closed in 6,425,192 nodes, with zero
window hits. To replay a prefix, append it as one
comma-separated argument to the command above.
The optional arguments `--range FIRST STOP` before
the prefix restrict the replay to an index interval
in the sorted candidate list. For prefix
\((47,53,71,127)\), ranges \([0,49)\) and \([49,505)\)
closed in 2,769,048 and 2,938,503 nodes respectively.

A surviving packet has at least seven leaves, with
seventh leaf \(p_7<2^{67}\). If \(p_7\) were at least
that large, removing all seventh-and-later leaf paths
would leave six leaves and a gain in \([R-2^{-54},R)\).
The six leaves therefore belong to the projected menu,
where each tuple spends at least six units of charge.
The refined omission bound then places the retained
gain in \([R-2^{-63},R)\), the excluded window.

## Seven-leaf exclusion

When there are exactly seven leaves, the deleted
vertices lie on just one path. The path cap gives
\(p_7<2^{65}\), with the sharper \(p_7<2^{64}\) when
\(p_7\) is charged. The size and independent path caps
leave 6,817 tuples. A joint charge bound reduces this
to 5,034 tuples. To compute it, expose up to three
unary steps of multiplier below 94 on each path.
The exposed unary prefixes are disjoint, since leaf
paths can first meet only at a mixed parent. Spend
the corresponding charges jointly by a finite
knapsack. A first multiplier of at least 94 is
covered by a generic path cap above \(94p-1\), and
the remainder after a three-step prefix uses the
ordinary individual path cap. The joint calculation
only spends the charges of the explicitly exposed
steps, which keeps it an upper bound.

For numerical continuation, fix the first six leaves
and delay insertion of the seventh. Process all
ordinary nonleaves and the seventh leaf in increasing
order. Before insertion, add the largest cap of any
still-eligible seventh-leaf path to the bound by
multiplying it with all pending-parent caps. This
allows all seventh leaves with a shared first-six
tuple to use one initial search. With the arithmetic
cutoffs, the exact-seven menu is partitioned as follows.

| First four leaves | Tuples after the charge cut |
| --- | ---: |
| \(47,53,71,107\) | 782 |
| \(47,53,71,127\) | 2,787 |
| \(47,53,71,191\) | 1,125 |
| \(47,53,71,383\) | 108 |
| \(47,53,107,127\) | 232 |

The prefixes \((47,53,71,107)\), \((47,53,71,191)\),
\((47,53,71,383)\), and \((47,53,107,127)\) close at bit
126. Their wider-cutoff searches included 1,809, 4,262,
802 and 1,195 tuples respectively. In the 191 branch,
the one capped group with first six
\((47,53,71,191,383,8191)\) was replayed in 813,086
nodes. In the last class, the one capped group with
first six \((47,53,107,127,191,383)\) was replayed in
921,079 nodes. Neither replay reached the window.
For prefix \((47,53,71,127)\), all 426 first-six
groups closed. They cover the 2,787 tuples in that
prefix in 39,599,896 completed nodes. Group 48, with
first six \((47,53,71,127,383,8191)\), closed its 33
tuples in 13,991,535 nodes with the joint parent bound.
Across all five prefixes the successful replays used
43,540,851 nodes and excluded the entire exact-seven
menu. [Replay totals](q3-e19-t2-prime-seven-replay.out)
Use `--seven-charge PREFIX FIRST STOP 65` for a
bounded-cutoff replay. `STOP=0` runs to the end of
the sorted list of groups; an optional final integer
sets the node cap per group. A reported cap leaves
that group open.

The GMP continuation uses the same exact inequalities
and an independent compositeness test. To reproduce
its ordered input for the primary prefix, run

```sh
python3 check_q3_e19_t2_prime_leaves.py --seven-input 47,53,71,127 65 > groups
c++ -O3 -std=c++17 check_q3_e19_t2_seven_continue.cpp -lgmpxx -lgmp -o continue-seven
c++ -O3 -std=c++17 -DJOINT_MASS_BOUND check_q3_e19_t2_seven_continue.cpp -lgmpxx -lgmp -o continue-seven-joint
python3 check_q3_e19_t2_prime_leaves.py --seven-charge 47,53,71,127 0 46 65
python3 check_q3_e19_t2_prime_leaves.py --seven-charge 47,53,71,127 100 426 65
for row in 0 7 9 44 181 230; do
    ./continue-seven "$row" "$((row+1))" 5000000 < groups
done
./continue-seven 46 48 10000000 < groups
./continue-seven 49 100 7000000 < groups
./continue-seven-joint 48 49 15000000 < groups
```

The last command takes the first group index, exclusive
stop index, and per-group node cap. Some platforms
require adding their GMP include and library paths.
The input has 426 groups and SHA-256
`46650f017b79f6f5760f650101b26693853dbd68dfb6ecd28753ed1cdd90e5df`.

For an individual group, two additional arguments
choose a half-open range of its final leaves and run
them separately. Compiling with `-DJOINT_MASS_BOUND`
enables an extra exact bound on the remaining log gain.
Use the first parent of each open vertex. A listed
parent contributes once, even if it supplies several
of those vertices, and it spends its own charge.
Unknown parents contribute a generic upper bound for
each open vertex with no charge cost. A finite
knapsack maximizes the sum over disjoint subsets of
open vertices and any remaining leaf option. All
coefficients are rounded upwards on a denominator
\(2^{60}\) before this comparison. With
`-DFULL_PARENT_CUT`, this bound uses all listed parents
within the exact next-label cutoff and retains the
largest mass for each child subset and charge.

A surviving packet has at least eight leaves and
\(p_8<2^{130}\). The same seven-leaf size and joint
charge conditions give the same 5,034 tuples even in
the wider interval \([R-2^{-66},R)\). Indeed the
bound for \(p_7\) in a seven-leaf forest tolerates an
initial deficit of \(2^{-66}\) before the last path
is removed, since both the charged and neutral
omission bounds still leave a six-leaf gain in its
excluded bit-63 window. If \(p_8\ge2^{130}\),
deleting the eighth and later leaf paths leaves a
seven-leaf forest in the bit-66 interval. Its tuple
spends at least six charges. The tighter omitted gain
bound \(R(9+77/30)/(p_8-1)\), together with seed error
\(R16^{-37}\), then puts the seven-leaf gain in the
excluded bit-126 window.

## Exactly eight leaves

For exactly eight leaves, \(p_7<2^{65}\) and
\(p_8<2^{127}\). Deleting the seventh and eighth paths
uses the bit-63 six-leaf gap. Their combined log gain
is at most \(4/(p_7-1)\), giving \(p_7<2^{66}\).
If either leaf is charged, replace 4 by \(7/2\) to
obtain \(p_7<2^{65}\). If both are neutral, the
intermediate interval contains no Mersenne prime.
Deleting just the eighth path and using the bit-126
seven-leaf gap gives \(p_8<2^{127}\) when charged and
\(p_8<2^{128}\) when neutral. The neutral intermediate
interval also contains no Mersenne prime. If
\(p_8\ge2^{67}\), one further gets \(p_7<2^{64}\).
Otherwise \(p_7\) would be charged because the
interval \([2^{64},2^{65})\) contains no Mersenne
prime. Then the separate coefficients \(3/2\) at
\(p_7\) and 2 at \(p_8\) put the retained six-leaf
gain in its excluded interval.

The independent path caps leave 66,276 candidate
tuples. To test any prefix, remove all later leaf
paths and bound their lost log gain using the
individual residue-dependent caps. If the kept rank
falls in an earlier projection interval, its leaves
must be in that rank's certified menu. This removes
6,035 tuples, and the joint charge bound removes
another 12,358.

Among the 47,883 resulting tuples, exactly one has
a first-seven prefix outside the certified seven-leaf
menu. Its leaves are \((47,53,107,127,383,1151,6143,8191)\),
and the exact bit-126 search excludes it in 130 nodes.
Thus all 47,882 remaining tuples begin with one of
the previously certified first-seven prefixes. Run
`python3 check_q3_e19_t2_prime_leaves.py --eight-menu`
for the [projection replay](q3-e19-t2-prime-eight-menu.out).

A sharper deletion compares the retained gain with
the excluded windows at ranks four through seven.
If the omitted paths have joint cap \(C\), the
retained gain is at least \(G_\ell/C\). Thus its
deficit from \(R\) is at most
\(R16^{-37}+R(1-1/C)\). Using the simultaneous charge
cap for the omitted paths removes 53, 21, 56, and
5,652 tuples at ranks four, five, six, and seven
respectively. This leaves 42,100 tuples. Their
largest eighth leaf is
\(71778311772385457136805581255138607103<2^{126}\).
Independently, of the thirteen possible leaf labels
\(2^b3^j-1\) in \([2^{126},2^{127})\), only two pass
the compositeness tests. For both, the single-path
omission bound is within the excluded bit-126
seven-leaf window.

| First four leaves | Tight tuples | Status |
| --- | ---: | --- |
| \(47,53,71,107\) | 5,282 | Excluded |
| \(47,53,71,127\) | 25,903 | Excluded |
| \(47,53,71,191\) | 8,538 | Excluded |
| \(47,53,71,383\) | 511 | Excluded |
| \(47,53,107,127\) | 1,866 | Excluded |

The four classes outside the primary prefix cover 16,197 tight tuples.
Their disjoint replays closed in 16,912,143 nodes.
[Exact-eight replay totals](q3-e19-t2-prime-eight-replay.out)

Use `--eight-input`
for the wider input or `--eight-tight-input` for this
smaller projection, followed by the comma-separated
first-four prefix. The GMP continuation accepts the
resulting seven-leaf groups. Compile with
`-DRESIDUE_PARENT_BOUND` for a stronger optional bound
at known parents, which adds two levels of permissible
unary multipliers below 94 and uses the generic path
cap for larger multipliers. The ordinary labels have
minimum 47, so a mixed parent is covered by the same
larger-multiplier alternative.

In the primary class \((47,53,71,127)\), the tighter
input has 2,749 groups and 25,903 tuples. Its SHA-256
is `bafe2ccd71dc7023a165e6e5c2ab1c2108649f807dbe85f231d033c113a431a3`.
The low-cap pass covers group ranges \([0,646)\),
\([646,1000)\), \([1000,1375)\), and \([1375,2749)\).
The residue-parent replay takes over the explicitly
capped groups.

The [primary audit](q3-e19-t2-prime-eight-primary.out)
records all 2,749 groups and 25,903 tuples closed in
206,667,765 successful nodes. The last two groups
were 478 and 519. In group 478, its split replay has
the following parts. Its local
bit-80 gap excludes indices \([26,36)\), the necessary
annulus excludes \([20,26)\), and fixed replays
exclude indices 0, 1, 3, 4 and 5. A direct shared replay of
\([8,20)\) closes those twelve options in 4,304,801
nodes. In group 519, the local bit-80 gap excludes
indices \([34,45)\), the necessary annulus excludes
fourteen options, and four fixed replays exclude
indices \([0,4)\). A direct shared replay of fourteen
middle options closes thirteen further tuples in
7,140,053 nodes, and two fixed replays close indices
5 and 6. The full parent-charge replay excludes group
478 with last leaf 131071 in 23,055,556 nodes and
with last leaf 524287 in 18,124,647 nodes, completing
the group. The last tuple belongs to
group 519 and has leaves
\((47,53,71,127,383,8191,131071,524287)\).
Its least nonleaf must be 211. The fixed-leaf
continuation exhausts the two choices in
\([281,317)\) in 6,175,965 nodes and every larger
choice in \([317,1532)\) in 454 nodes.
All second nonleaf choices except 421 then close.
From the resulting prefix \((211,421)\), the third
nonleaf ranges \([563,751)\), \([761,1277)\), and
\([1277,5052)\) close in 2,764,777, 892,472, and
351,728 nodes respectively. Thus the sole surviving
tuple must begin with nonleaves \((211,421,751)\).
Its fourth nonleaf is either 1523 or 1531. All other
twelve fourth choices close in disjoint replays.
If the fourth nonleaf is 1531, the fifth must be
3061. The range \([3407,18372)\) closes in 169,862
nodes. If the fourth is 1523, the fifth must be 1531.
The range \([2297,20682)\) closes in 1,264,153 nodes.
The fourth-nonleaf 1531 branch subsequently closed
in 12,036,354 nodes. The last unreplayed prefix is
\((211,421,751,1523,1531)\). Its sixth nonleaf must
be one of 9011, 9137, 10103 and 10223. All sixth
choices of at least 16381 close in 354,077 nodes.
The final sixth ranges \([9011,9138)\) and
\([10103,10224)\) close in 1,901,752 and 268,565
nodes respectively. This completes the exact-eight
exclusion. The successful stages across all five
classes used 223,579,908 nodes.

For group 7 the full shared replay exceeded its cap,
so split the options for the final leaf, indexed from
zero. Fixed-leaf continuations exclude indices
\([0,8)\). For a specific final leaf \(p\) with path
cap \(C(p)\), the retained first-seven gain must lie
in \([(R-2^{-126})/C(p),\;R/(1+1/p))\).
This necessary annulus excludes nine options in
\([8,26)\) and leaves indices
\(8,9,10,11,12,14,15,18,19\). A continuation using
these nine options excludes them together. For the
last ten indices \([26,36)\), the single retained
prefix has an independently verified bit-80 gap, and
the smallest omitted leaf exceeds \(2^{82}\). Its
path cannot add enough gain to fill that gap. The
group's successful proof stages used 22,199,949 nodes.

In the GMP replay, a single additional integer after
the node cap checks the retained prefix at that
dyadic bit width. Two additional integers select
fixed final-leaf indices. Appending `annulus` to
those two integers tests the necessary gain interval
instead of performing the full continuation. A
reported window hit in this mode keeps that option
for full replay.

For Mersenne leaves in the last replay groups, a
neutral unit path starting at \(2^b-1\) can reach a seed root only
if \(\ell\mid2^{b-1}-1\). After \(u\) consecutive
steps \(p\mapsto2p-1\), its final label minus one is
\(2^{u+1}(2^{b-1}-1)\). A root is \(1\bmod16\ell\),
which proves the divisibility. For any of 8191,
131071 and 524287, the leaf is \(15\bmod16\) and its
first unit parent would be \(13\bmod16\), so neither
label can be a root. For 131071 the first unit
candidate is 262141, divisible by 11. For 8191 and
524287 the second unit candidates are \(32761=181^2\)
and 2097145, divisible by 5. Thus the 131071 path
must depart from unit shifts at its first edge, and
the paths from 8191 and 524287 must depart by their
second edge. These are componentwise restrictions
for any number of seed roots.

## The ninth leaf

The same tight 42,100-tuple envelope holds for an
eight-leaf forest with gain at least \(R-2^{-128}\)
and total charge at most twelve. To obtain the
necessary eighth-leaf bound in this wider interval,
the generic one-path omission first gives
\(p_8<2^{128}\). The finite band
\([2^{127},2^{128})\) contains no eligible leaf
label. The subsequent path-cap projections give
the same tuple counts as before. Run
`python3 check_q3_e19_t2_prime_leaves.py --eight-envelope`
for the [exact replay](q3-e19-t2-prime-eight-envelope128.out).

A surviving packet has at least nine leaves and
\(p_9<2^{133}\). If \(p_9\ge2^{133}\), deleting all
ninth-and-later paths leaves an eight-leaf forest
with gain in \([R-2^{-128},R)\), since the lost log
gain is at most \((18+77/30)/(p_9-1)\). This is in
the excluded envelope. If there are exactly nine
leaves, the omitted ninth path has coefficient at
most \(3/2\) when charged and 2 when neutral. Its
gain together with the seed error puts the retained
forest in the excluded envelope at thresholds
\(2^{129}\) and \(2^{130}\), respectively. The neutral
intermediate band contains no Mersenne prime. Thus
exactly nine leaves imply \(p_9<2^{129}\).

## The exact-nine projection

For exactly nine leaves, deleting the last three
paths gives \(p_7<2^{66}\) by the bit-63 six-leaf gap.
The omitted log gain is at most \(6/(p_7-1)\). In
addition, the band \([2^{128},2^{129})\) contains no
eligible leaf label \(2^b3^j-1\), so \(p_9<2^{128}\).
The existing fifth- and sixth-leaf bounds, these
last bounds, and the independent path caps yield
296,601 tuples. The joint charge bound and the
certified smaller-forest windows remove 93,754,
leaving 202,847.

The two labels still possible above \(2^{126}\) are
\(P=143556623544770914273611162510277214207\) and
\(M=2^{127}-1\). The individual omitted path cap for
either label makes the retained eight-leaf deficit
from \(R\) less than \(3\cdot2^{-128}\). At this wider
deficit, the tight eight-leaf envelope adds exactly
5,609 tuples to the 42,100 already excluded at bit
126. Of the added tuples, 618 end in \(P\) and 4,991
end in \(M\). This envelope uses the generic omission
bound to bound the eighth leaf below \(2^{129}\) and
the finite band checks to bring that cutoff below
\(2^{127}\). All earlier-rank bounds still apply.

The retained eighth leaf is strictly smaller than
the omitted ninth leaf. Hence the wider envelope
rules out \(P\) as ninth leaf and reduces \(M\) as
ninth leaf to the 618 pairs ending in \((P,M)\). The
combined omitted gain of that pair leaves the first
seven leaves within deficit \(2^{-125}\), and those
first seven have at most nine charge units because
\(P+1\) spends three. The 618 resulting seven-leaf
prefixes all close at bit125 with reserve three in
355,595 nodes. Thus every exact-nine survivor has
\(p_9<2^{126}\).

The prefix \((47,53,71,383)\) closes its 1,018 tuples
in 403 first-eight groups and 226,905 nodes. This
class is disjoint from the top-band replay. The
remaining projection has 155,608 tuples.

| First four leaves | Projected exact-nine tuples | Replay status |
| --- | ---: | --- |
| \(47,53,71,107\) | 15,127 | Excluded |
| \(47,53,71,127\) | 106,128 | Continuation in progress |
| \(47,53,71,191\) | 27,724 | Excluded |
| \(47,53,107,127\) | 6,629 | Excluded |

The compiled continuation excludes the full
\((47,53,71,107)\) class in 4,481 groups and
8,174,830 successful nodes. The first low-cap pass
uses the ranges \([0,900)\) and \([900,4481)\) at
150,000 nodes per group. Replays close the seven
reported caps, indices 177, 178, 193, 428, 597,
1369 and 1980. Use the `--nine-input 47,53,71,107`
input with the same GMP continuation flags as below.
[Side-class audit](q3-e19-t2-prime-nine-side-replay.out)

The remaining menu gives \(p_5<2^{40}\), \(p_6<2^{47}\),
\(p_7<2^{61}\), and \(p_8<2^{113}\). These bounds
concern exactly nine leaves. The full exact-nine
branch remains open.

Run `python3 check_q3_e19_t2_prime_leaves.py --nine-menu`
for the [projection](q3-e19-t2-prime-nine-projection.out).
The same checker emits the two completed input
shards with `--nine-top-input` and
`--nine-input 47,53,71,383`. Using the GMP continuation
with `-DJOINT_MASS_BOUND -DRESIDUE_PARENT_BOUND -DFULL_PARENT_CUT`,
the corresponding arguments are `0 310 300000 prefix-gap 125 3`,
`310 618 300000 prefix-gap 125 3`, and `0 403 800000`.
[Replay totals](q3-e19-t2-prime-nine-replay.out)

### Completed continuation for first four \(47,53,71,191\)

The [continuation audit](q3-e19-t2-prime-nine-191-replay.out)
closes all 7,272 groups and 27,724 tuples in 15,342,926
completed nodes. Generate the input with
`--nine-input 47,53,71,191` and use the same compilation flags
as above. The first passes use node cap 160,000 on group
ranges \([0,1800)\), \([1800,3600)\), \([3600,5400)\),
and \([5400,7272)\). Rerun each of the 12 indicated groups
at node cap 4,000,000. The audit checks group indices and
the tuple count for each row against the input.

The [two side continuations](q3-e19-t2-prime-nine-side-replay.md)
also exclude the first-four classes \(47,53,71,107\) and
\(47,53,107,127\). Every surviving exact-nine tuple therefore
begins with \(47,53,71,127\), and its remaining projected menu
has at most 106,128 tuples. The initial GMP passes on that last
class use `--nine-input 47,53,71,127` and consecutive ranges of
2,800 groups up to group 22,258 at cap 160,000. The two
disjoint audits cover [groups below 2,800](q3-e19-t2-prime-nine-primary-low.md)
and [groups from 2,800 onward](q3-e19-t2-prime-nine-primary-high.md).
The lower range uses per-option annuli and then exact fixed-leaf
replays, with disjoint intervals of first and second nonleaves
for the hardest options. The higher range also uses exact
retained-prefix gaps after omitting one or two of the large leaves.
The unfinished options remain open.

## Replay

Run from this directory. The case ell=0 is the single
rational interval covering every \(\ell\ge37\).

    replay=$(mktemp -d)
    python3 check_q3_e19_t2.py "$replay"
    gmp_dir=$(brew --prefix gmp)
    c++ -O3 -std=c++17 -I"$gmp_dir/include" -L"$gmp_dir/lib" check_q3_two_packet_continue.cpp -lgmpxx -lgmp -o "$replay/continue"
    for ell in 0 3 5 7 11 13 17 19 23 29 31; do
        stop=$(wc -l < "$replay/$ell.prefixes")
        "$replay/continue" "$replay/$ell.prefixes" 32768 1000000000000 0 25000 0 "$stop" 19t2 5L "$(cat "$replay/$ell.lane")" > "$replay/$ell.continuation"
    done
    python3 check_q3_e19_t2.py "$replay" verify

The [offset-cut argument](prime-index-offset-depth-cuts.md)
also applies to this prime packet. It excludes shift
valuation \(2\ell-2\) and larger, and minus-one
valuation \(2\ell-1\) and larger, without restricting
its leaf count.

The [half-precision residue bound](fermat-positive-depth-cuts.md#a-forbidden-interval-for-positive-residues-at-half-precision)
also forbids every residue \(r>1\) up to \(2^{2\ell/3}\)
at precision \(2\ell\), provided the label exceeds
\(r\). On the negative side, it forbids residues
\(-r\) when \(r+2\le2^{2\ell/3}\).
