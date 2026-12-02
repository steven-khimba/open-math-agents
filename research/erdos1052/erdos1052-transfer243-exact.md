# Exact seed completion at binary transfer 243

Binary transfer \(243\) is impossible at every binary exponent
\(a=v_2(n)\), regardless of the residual core. This includes
\(3^7\to547\to137\to23\), the remaining transfer-243 case in the
four-row residual enumeration.

The [shape theorem](erdos1052-transfer243-exponent-shapes.md) and
[layer exclusions](erdos1052-transfer243-localisation.md) leave odd
prime exponents and powers of two. At an odd prime \(a>80\), one
copy of 3 occurs directly in \(2^a+1\), so the simple rows return
only four copies. The [exact search](erdos1052-transfer243-exact.cpp)
exhausts the relaxation with at most four row returns. Its abundance
margin bounds the power-of-two phase; a second exact search using
the Fermat root conditions then exhausts that phase as well.

## The integer state

Start with the simple binary forest from the
[compressed-supplier decomposition](erdos1052-compressed-suppliers.md).
List its simple primes in increasing order. In a prefix let \(C\)
be the sum of the costs \(v_2(p+1)\), \(H\) the sum of its returns
to 3, and \(R\) the product of those prefix rows with no parent yet
in the prefix. Set

\[
 e=C+7,\qquad x=3^{5-H}R,\qquad G=x-2^e,\qquad W=243/128.
\]

All simple child factors cancel in the prefix abundance. Its value
is \(A=W2^e/x\). The completed abundance is \(W/(1+2^{-a})\),
so every prefix of a genuine forest has \(G>0\). At completion
\(e=a\), and the exact binary seed equation is \(x=2^e+1\),
equivalently \(G=1\). This identity includes the direct seed 3 when
the simple rows return only four copies.

For a candidate next row write \(p+1=2^c m\), with
\(m=3^j\prod_{q\in S}q\), where \(S\) is a subset of the current
roots. Then \(m\mid x\) and the update is

\[
 e'=e+c,\qquad x'=2^c x-x/m,\qquad G'=2^cG-x/m.
\]

The row replaces its children in the list of roots and uses \(j\)
copies of the remaining budget. The search tries all subsets of
the current roots and every allowable \(j\). All the children of
a genuine next row are in the prefix since they are strictly smaller
than their parent. Some row values tested by the primality filter
may be pseudoprimes. The filter uses only necessary conditions for
primality, so it only enlarges the search.

## A finite horizon for each prefix

The next row must exceed the last prefix row and \(2^e/G\),
since otherwise even its own abundance factor takes the prefix to
at least \(W\). For a proper completion the final exponent is at
least \(e+1\), so the required relative abundance gain is at least

\[
 1-\frac{A}{W/(1+2^{-(e+1)})}=\frac{2G-1}{2x}.
\]

To bound the relative gain when the first omitted row is above a
cutoff \(Y\), assign every omitted row to one visible root or one
unseen terminal below it. The rows assigned to one endpoint lie
on its unique ancestor chain. Along that chain successive primes
satisfy \(p'\ge2p-1\). If the first one is \(p\), the inverse
abundance deficit of the chain is at most \(2/(p+1)\), by the
telescoping product with upper endpoint \((p+1)/(p-1)\). For all
chains combined we can add these deficits, using
\(1-\prod_i(1-d_i)\le\sum_i d_i\).

Thus \(r\) visible roots contribute at most \(2r/(Y+1)\).
An unseen terminal is \(p=2^c3^j-1\). At the dyadic cutoff
\(Y=2^k-2\), the verifier enumerates every possible terminal
successor \(p+1\) in \([2^k,2^E)\) with
\(E=\max(k+14,31)\). It sums the individual upper bounds
\(2/(p+1)\), rounded upwards to multiples of \(2^{-k-32}\).
The later pure terminals contribute at most \(4/2^E\) by a
geometric sum over all exponents. At most \(b\) later terminals
spend charge if \(b\) copies remain, so their additional deficit
is at most \(2b/2^E\).

The verifier increases \(k\) until the combined bound is strictly
below \((2G-1)/(2x)\). Any proper completion then has a next row
at most \(2^k-2\). It is enough to enumerate next rows inside
that horizon. GMP handles the exact products and comparisons. A
state limit, horizon limit or exact relaxed completion ends the
program unsuccessfully. Only an exhausted stack gives an exclusion.

## The abundance margin and the Fermat case

The same exhausted four-copy search gives an ordinary abundance
gap. At each prefix, let \(t\) be the relative-gain upper bound for
the discarded horizon. It satisfies \(t<(2G-1)/(2x)<G/x\).
A forest taking an omitted continuation has abundance at most
\(A/(1-t)\). Its absolute deficit below \(W\) is therefore at least

\[
 W-\frac{A}{1-t}=\frac{W(G/x-t)}{1-t}\ge G/x-t.
\]

A forest ending at the prefix itself also obeys this bound. The
verifier keeps an integer \(b\) with \(2^{-b}\le G/x-t\) at every
prefix. Any forest below \(W\) either ends at a visited prefix or
first leaves the explored tree at a discarded horizon, so exhaustion
proves that its deficit is at least \(2^{-b}\). With four copies
the result is \(b=73\), without residual-core omissions.

If \(a=2^s\), the seed \(2^a+1\) is 2 modulo 3 and coprime to 3.
It has a simple prime divisor \(p\equiv2\pmod3\), whose row returns
at least one copy of 3. Delete this seed root, retaining all other
simple rows. The remaining forest returns at most four copies and
has abundance

\[
 A'=\frac{W}{(1+2^{-a})(1+1/p)}.
\]

When \(a\ge80\), a root \(p\ge2^{74}\) would give
\(W-A'<W(2^{-a}+1/p)\le W(2^{-80}+2^{-74})<2^{-73}\),
contradicting the four-copy gap. Thus at least one charged seed
root is below \(2^{74}\). Every prime divisor of a Fermat seed
with \(s\ge2\) has order \(2^{s+1}\) for 2 and is \(1\bmod 2^{s+2}\)
by quadratic reciprocity. Therefore \(s\le71\). The earlier
[seed certificates](erdos1052-transfer243-localisation.md#further-exact-seed-exclusions)
also exclude all stages through 19 and 26 further stages in this
range.

The `fermat` search spends up to five copies. Once all five are
spent, a genuine continuation must keep a charged seed root among
its visible roots, since every later row has successor prime to 3.
The verifier tests the surviving root candidates by modular squaring
across the allowed stages, using the bound \(p<2^{74}\). If spending
the last copies would leave no candidate among the unchanged roots,
the new row itself must be a qualifying seed root. It must then have
cost one since a Fermat seed root is 1 modulo 4. These tests are
necessary conditions and allow pseudoprime candidates.

## Replay

The [finite Pratt certificate](erdos1052-pratt-transfer.md#direct-supplier-checks-for-the-three-survivors)
covers every \(a\le80\), and the [seed witness replay](erdos1052-transfer243-pratt-sieve.gp)
covers the other omitted stages at or below 71. The four-copy run tests
\(G=1\) at every prefix with \(e\ge81\), including when charge
remains. The `fermat` run tests the remaining power-of-two exponents
with the five-copy budget. In `general` mode only the repeated prime
3 is excluded from the simple forest. The optional `core` mode
additionally excludes the already occupied simple rows 23, 137 and
547 in \(3^7\to547\to137\to23\).

```sh
python3 erdos1052-pratt-transfer-replay.py
python3 erdos1052-transfer243-exponent-shapes.py
python3 erdos1052-transfer243-localisation.py --deep --pratt
c++ -O3 -std=c++20 erdos1052-transfer243-exact.cpp \
  $(pkg-config --cflags --libs gmpxx) -o /tmp/transfer243-exact
/tmp/transfer243-exact general 4
/tmp/transfer243-exact general fermat
```

```text
Exhausted 12655557 states, horizon 2^72 - 2, maximum expanded roots 11, maximum prefix exponent 417, abundance gap at least 2^-73
Exhausted 12856895 states, horizon 2^72 - 2, maximum expanded roots 11, maximum prefix exponent 417
```

The earlier fixed-width abundance intervals can contain relaxed
forests. This replay uses the cost of each prefix to constrain the
exact seed equation at a completion. There is no prescribed bound
on the number of roots, terminals or forks.
