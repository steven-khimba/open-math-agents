# A factorial tail bound for merges and a compulsory finite fork

Let an ordinary supplier forest have distinct ordinary labels,
unique suppliers, fixed core \(q^e\), and bounded total charge.
The orientation is from child to its unique larger supplier.
A finite downward cut may be contracted as follows. Keep its
*open* terminal labels, namely those with a future supplier,
as boundary atoms. Add all fresh leaves outside the cut as
other atoms. Ignore terminal labels with no future supplier.
Every remaining vertex has a finite nonempty set of atoms
below it. Its rank is the size of that atom set.

Write \(W=\sum_a 1/a\) for the reciprocal mass of the atoms
and suppose every atom is at least \(Y>1\). If the gain
of the rank-at-least-\(r\) vertices is \(G_{\ge r}\),
then for every \(r\ge2\),
\[
 \boxed{\quad
   \log G_{\ge r}
   \ \le\ \sum_{|S|=r}\frac{1}{\prod_{a\in S}a-1}
   \ \le\ \frac{W^r}{r!(1-Y^{-r})}.
 \quad}                                                     \tag{1}
\]
The bound does not require bounded arity, finitely many forks,
or even finitely many atoms.

In fact the first expression also bounds the weighted sum
\[
             \sum_v \binom{\operatorname{rank}(v)}r
                          \log(1+1/v).
\]
To see this, fix a tuple \(S\) of distinct atoms having a
common supplier. The common ancestors form one upward chain,
starting at their least common supplier \(v_S\). Multiplying
the shift equations downward gives
\(v_S+1\ge2\prod_{a\in S}a\).
Indeed each subtree below a child can be bounded below by the
product of its selected atoms. At each internal vertex its
label is at least the product of those child labels, and the
last shift at \(v_S\) has a factor 2.
On the chain above \(v_S\) the distance from 1 at least doubles
on each step. The sum of reciprocal labels is at most
\(2/(v_S-1)\le1/(\prod_{a\in S}a-1)\).
A tuple with no common supplier contributes zero.
Summing the chain bounds counts each vertex with the stated
multiplicity. The last inequality in (1) follows from the
degree-\(r\) elementary symmetric sum, since each \(r\)-element
set occurs \(r!\) times in the expansion of \(W^r\).

## The dyadic cost of the lower-rank part

Suppose the full gain is \(R=A/B\) rational in lowest terms.
Adjoin all rank-less-than-\(r\) vertices to the original cut.
Rank is nondecreasing upwards, so the resulting set is still
downward closed. If it is finite, let \(S\) be its total
shift valuation and \(j\le e\) its charge. Its exact gain
is \(2^S q^j/P\), where \(P\) is the new terminal product.
If any rank-at-least-\(r\) vertex remains, this gain is
strictly below \(R\). Integer separation gives
\[
 \log\frac{R}{2^S q^j/P}
     \ge \frac{AP-B2^S q^j}{AP}
     \ge \frac{2^{-S}}{Aq^e}.
\]
Here \(P\le2^S q^j\) by nonnegativity of the cut's gain.
Combining with (1) yields
\[
 S\ \ge\ r\log_2(1/W)+\log_2(r!)
                   +\log_2(1-Y^{-r})-\log_2(Aq^e).
 \tag{2}
\]
Thus placing the remaining gain in merges of many atoms
requires a corresponding dyadic span below those merges.

For a finite binomial packet with gain
\(R\,2^E/(2^E+1)\), the same conclusion holds up to an
absolute additive constant whenever \(E-S\) is sufficiently
large in terms of \(A,B,q,e\). Indeed write
\(D=AP-B2^S q^j>0\). The exact relative excess above
the cut has numerator \(2^{E-S}D-Bq^j\), which is at least
\(2^{E-S-1}\) if \(2^{E-S}\ge2Bq^e\).
This gives a lower bound of constant times \(2^{-S}\)
for the remaining log gain, and (1) again applies.

## The gain set of pure-chain collections is compact

Fix \(q=3\) and a charge budget \(e\). Take collections of
disjoint finite or infinite pure chains starting at ordinary
leaves, with total charge at most \(e\). Their **combined
gains** form a compact subset of the positive reals.

For a fixed starting prime \(p\), use the mantissa cells
\((a/2^t,(a+1)/2^t]\) of the
[finite-chain prefix convention](unrestricted-pure-chain-gain.md).
At an irrational mantissa limit, all prefix floors at any
fixed depth eventually stabilize. Thus such a limit gives an
actual infinite prime ray. A rational non-dyadic limit is
impossible: its odd rounded prefixes are stable in a
two-sided neighborhood at every fixed depth, but its rational
orbit has a composite odd return by the
[prime-shadow argument](paired-ray-reciprocal-shadows.md).
At a dyadic boundary, approaches from the right likewise
encounter a composite in a fixed finite prefix. Approaches
from the left use the all-one tail of the half-open cells,
so every marked prime is stable up to and including the last
mark. The result is a finite pure chain. The lower boundary
\(p-1\) cannot be attained from the left within the allowed
mantissa interval. This proves closure for a single start.

Now pass to a diagonal subsequence over all eligible starting
primes, stabilizing presence or absence and the mantissas of
the present ones. Finite marked data stabilize, so different
chains in the limit cannot share any marked ordinary prime.
The charge budget holds for every finite subcollection
and hence globally. Finally the contribution of starts above
\(Y\) tends uniformly to 1:
neutral starts have distinct Mersenne exponents and the charged
ones number at most \(e\), so their total log gain is
\(O_e(1/Y)\). Consequently the limit of the original gains is
exactly the gain of the limit collection.

In particular the [pure-chain exclusions](unrestricted-pure-chain-gain.md)
for charge at most three and \(R=3^J/2^D\in(1,2)\),
\(1\le |J|\le19\), are genuine **positive gaps**, not just
failure of exact equality. For each such \(R\) there is
\(\eta>0\) such that every allowed pure-chain collection of
gain at most \(R\) has gain at most \(R e^{-\eta}\).

This gap can also be made effective directly from an integer
grid, without enumerating equal-endpoint exceptions. In the
tail calculation let \(u\) be the total rational increment
bound. It includes a geometric remainder \(8/2^{96}\), so
\(u\ge2^{-93}\). The actual tail gain is at most \(e^u\),
which is bounded above by
\[
        U_0=1+u+\frac{u^2}{2(1-u)} < \frac1{1-u}.
\]
This follows term by term from \(1/j!\le1/2\) for \(j\ge2\).
Round \(U_0\) up on the grid with denominator \(5\cdot2^{200}\),
using the next numerator not divisible by 5. The resulting
\(\widetilde U\) is still below the verified tail upper bound
\(1/(1-u)\): the slack is at least \(u^2/2\ge2^{-187}\),
whereas the rounding adds less than \(2/(5\cdot2^{200})\).

For every selected starting set, its mantissa product band has
lower endpoint \(K=\prod(p+1)/R\) and can use this stricter
upper endpoint \(K\widetilde U\). Both the numerator
\(\prod(p+1)\) and the target \(R\) have prime support in
\(\{2,3\}\). The reduced denominator of \(K\widetilde U\)
therefore contains 5, so it cannot equal the lower endpoint
of a dyadic box. An excluded prime-compatible box at its
certified depth has either its upper endpoint strictly below
\(K\), or its lower endpoint strictly above \(K\widetilde U\).
Every such comparison has integer-grid margin at least
\[
                    \frac1{5A\,2^{200+Nd}},
\]
where \(A\) is the numerator of \(R\), \(d\) is the number of
selected starts, and \(N\) is the largest certified depth.
The initial gain-envelope rejections satisfy the same strict
comparison at depth zero. For an empty selected set this is
the comparison of its product 1 with the target band.
A refined-cutoff rejection is treated at its own cutoff
and certified depth.

For example, the charge-three certificate has every selected
start at most \(2^{61}-1\) and depth at most 55.
Its sieve admits seven neutral starts through \(2^{31}-1\)
and just one more through \(2^{61}-1\). Together with at
most three charged starts this gives \(d\le11\). Replacing \(R\) by a varying \(R'\) in a neighborhood
of \(R\) changes the two endpoints by at most
\(4\cdot2^{61d}|R'-R|\) when \(R'>1/2\).
Since \(A<2^{32}\), the common choice
\(\lvert R'-R\rvert<2^{-1536}\) preserves every exclusion.
This conservative explicit gap suffices for an effective
bounded-fork consequence. It can be sharpened case by case
using the actual small-start subsets rather than \(d\le64\).

## A bounded-label fork is compulsory in the low-charge regime

Suppose a repeated-3 supplier forest has total gain one of
the above rational targets, and total charge at most three
throughout the forest. Then at least one of the following
must occur, with finite bounds depending only on the target
and the charge budget.

- A charged **nonleaf** vertex has bounded label.
- Two bounded leaf labels have a least common supplier
  whose label is also bounded.

To prove this, use the actual forest leaves as the atoms in
(1). The rank-one part consists of separate chains from
these leaves. Stop each such chain immediately before its
first charged nonleaf, if it has one. The retained forest
is now a disjoint collection of pure chains with charge
at most three. It has gain at most \(R e^{-\eta}\) by the
preceding positive gap.

Choose \(Y\) large. The reciprocal mass \(W_{\rm high}\) of
leaves above \(Y\) is \(O_e(1/Y)\), and the total leaf mass
\(W\) is uniformly bounded. Therefore all leaf-pair ancestor
contributions in (1) involving at least one high leaf sum
to at most \(2WW_{\rm high}\). Choose \(Y\) so this is below
\(\eta/2\). There are at most \(N=\lfloor\log_2(Y+1)\rfloor+e\)
low leaves. If every least common supplier of two low leaves
exceeds \(Z\), their total ancestor contribution is at most
\(N(N-1)/(Z-1)\). Finally, if every charged nonleaf exceeds
\(Z\), the rank-one portions discarded after those charged
vertices have reciprocal sum at most \(2e/(Z-1)\). Choose
\(Z\) so these last two contributions sum to less than
\(\eta/2\).

The removed vertices would then have log gain less than
\(\eta\), contradicting that their removal left a pure
collection of gain at most \(R e^{-\eta}\).
This argument applies to arbitrarily many leaves and merge
vertices. It identifies a finite part of the actual forest
where a non-pure operation has to occur.

For instance, the explicit gain gap above allows
\(Y=2^{1544}\) and \(Z=2^{1561}\). In the repeated-3
case \(W\le1+3/5<2\), and \(W_{\rm high}<7/Y\)
by the geometric neutral estimate and the three charged
leaves. The high-pair contribution is therefore below
\(2^{-1539}\). At most 1,547 leaves lie below \(Y\)
by the trivial count of their exponents and charges.
The low-pair and charged-path contributions are together
below \(2^{22}/(Z-1)<2^{-1538}\).
The total is less than the log-gain gap \(2^{-1537}\)
implied by the gain gap \(2^{-1536}\) and \(R<2\).

## Extension through charge four

The [interleaved replay](pure-chain-interleaved-gains.md) gives
an exclusion radius \(2^{-1122}\) for the same 38 targets for
pure chains of combined charge at most four. The existing
rank argument now applies to a whole forest of charge at most
four, with \(Y=2^{1130}\) and \(Z=2^{1150}\). If its gain is a
tested \(R\), then either a charged nonleaf has label at most
\(Z\), or two leaves each at most \(Y\) have a least common
supplier at most \(Z\).

Indeed \(W<2\), and the reciprocal sum of the charged leaves
above \(Y\) is at most \(4/Y\). The geometric cap for the neutral
leaves is less than \(2/Y\), so the contribution from pairs with
a high leaf is at most \(2WW_{\rm high}<24/Y\).
There are at most \(1134\) low leaves. The remaining contributions
from their pairs and the at most four charged nonleaves are
bounded by \((1134\cdot1133+8)/(Z-1)\) if all the proposed
low witnesses are absent. The combined bound is less than
\(2^{-1123}\), the log-gain gap implied by \(R<2\) and the
pure-chain gain exclusion.

The same statement holds through charge five with
\(Y=2^{1276}\) and \(Z=2^{1297}\). The exclusion radius is
\(2^{-1268}\), \(W<2\), and \(W_{\rm high}<7/Y\). There are at
most \(1281\) low leaves, so the two contributions together
are bounded by \(28/Y+(1281\cdot1280+10)/(Z-1)<2^{-1269}\).

Through charge six use \(Y=2^{1449}\) and \(Z=2^{1470}\).
The exclusion radius is \(2^{-1441}\). The estimates
\(W<2\), \(W_{\rm high}<8/Y\), and at most \(1455\) low leaves
give the log-gain bound \(32/Y+(1455\cdot1454+12)/(Z-1)<2^{-1442}\)
if neither bounded configuration is present.

## Application to the fixed cores \(3^5\) and \(3^7\)

The [complete computer-assisted fixed-core searches](../erdos1052-fixed-3-power-cases.zip)
exclude both cores. The argument below records how the pure-chain
obstruction transfers to fixed-core forests, independently of
those searches. The same method with a sharper merge count also
applies to the [open \(3^{11}\) Fermat branch](e11-forced-fork.md).

For either core, every H2 witness with \(a\ge1198\) has a charged
binary nonleaf of label at most \(2^{1224}\), or two binary leaves
of labels at most \(2^{1203}\) with a least common supplier at
most \(2^{1224}\).

For \(e=5\), the forced core component is \(61\to31\). For \(e=7\),
it is \(547\to137\to23\), with one charge from each of \(137\)
and \(23\). The prime factorizations follow from
\(3^5+1=4\cdot61,\ 61+1=2\cdot31,\ 31+1=32\) and
\(3^7+1=4\cdot547,\ 547+1=4\cdot137,\ 137+1=6\cdot23,\
23+1=24\). Hence for either core the seed times its ordinary
gain is \(2^8 3^{e-5}\). The binary packet supplies five copies
of 3, including any from the binary seed, and its ordinary
gain is \(G=R/(1+2^{-a})\) for \(R=243/128\).

For this specific \(R\), the [charge-five row with \(J=5\)](pure-chain-interleaved-charge-five.out)
gives radius \(\delta=2^{-1195}\). If \(a\ge1198\), then
\(R-G<\delta/4\). Removing the non-pure portion produces a
pure collection of charge at most five and gain at most
\(R-\delta\). The removed portion has logarithmic gain at
least \(3\delta/8\), since \(G<2\). If the two proposed
alternatives fail, the same rank-tail argument bounds that gain
by \(28/2^{1203}+(1208\cdot1207+10)/(2^{1224}-1)<3\delta/8\).
