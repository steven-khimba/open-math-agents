# Small local multipliers force signed terminal geometry

Consider an ordinary supplier forest of distinct primes with finite total \(q\)-charge and rational gain. Suppose that for every sufficiently large ordinary supplier \(p\) and every ordinary child \(r\) of \(p\), the edge multiplier satisfies
\[
 \frac{p+1}{r}<32.
\]
There is no bound on the number of Mersenne leaves. After removing finitely many entire finite components, the remaining forest has the following form.

1. Every component is a finite pure chain from a Mersenne leaf \(2^k-1\).
2. Its gap word consists of an initial unit run and a bounded suffix. More precisely, it has at most seven noninitial steps, and the total dyadic span \(B\) of its root satisfies
   \[
   k\le B\le k+2\cdot2^{v_2(k-1)}+O(1).
   \]
3. Every terminal of every cut in this remaining forest admits the [signed terminal geometry](terminal-signed-window.md) with a bounded number of signed deficit terms, all of exponents at least \(k-1\) in relative normalized coordinates. This holds even when its unary depth is unbounded.

These are local multiplier assumptions. The conclusions do not assume periodicity of entire prime paths.

## Proof of the chain shape

There are finitely many charged vertices because each uses at least one charge. There are also only finitely many vertices that supply 3 or 5 when those primes are ordinary, by uniqueness of suppliers. Choose a numerical cutoff above all of these vertices and above any exceptions to the local multiplier bound. Above the cutoff every vertex is 1 modulo 3 and is not 4 modulo 5. This holds even if 3 or 5 is the repeated prime, since every high vertex is neutral. It also exceeds 7, so nonzero residues modulo 7 can be used freely.

For any high parent with two or more children, each child has to be bounded: given one child, its ratio multiplier includes 2 times every other child. Thus every child would be below 16, and the parent would be bounded by 32 times its largest child. Raise the cutoff to exclude this possibility. A high nonleaf is therefore pure unary, with shift \(p'=2^g p-1\) and \(2^g<32\). Its mod-3 residue forces \(g\) odd, leaving only 1 and 3.

The high mod-5 states are 1, 2 and 3. Their transitions for shifts 1 and 3 are
\[
 1\xrightarrow{1}1,\quad 1\xrightarrow{3}2,\quad
 2\xrightarrow{1}3,\quad 3\xrightarrow{3}3.
\]
Every other transition either gives a multiple of 5 or would supply 5 again. Thus above the cutoff the gap word has a unit run, optionally the transition \((3,1)\), then a run of gap 3. Starting from state 2 or 3 simply omits the corresponding initial parts. A gap-3 run has length at most five, since \(8p-1\equiv p-1\pmod7\) and seven consecutive labels would include a proper multiple of 7. A unit run cannot continue forever from an actual prime \(p>2\): its values are \(1+2^j(p-1)\), and at \(j=\operatorname{ord}_p(2)\) the value is a larger multiple of \(p\). Hence no component contains an infinite upward path. Every component meeting the finite low region is finite, since it is finitely branching below that region and unary above. Remove those entire finite components. Each remaining chain starts at a neutral leaf, so its label is a Mersenne prime with prime exponent \(k\).

Let \(d=2^{v_2(k-1)}\). In an initial unit run from the leaf, step \(j\) gives \(1+2^{j+1}(2^{k-1}-1)\). Modulo \(2^d+1\) this is \(1-2^{j+2}\). The step \(j=2d-2\), if reached, is a proper multiple of \(2^d+1\), because \(2^k-1>2^d+1\). Thus the initial run has length at most \(2d-3\). This proves the total span bound after adding the bounded suffix. This is the unit case of the [variable Fermat-divisor lemma](fresh-mersenne-constant-gap.md). The fixed primitive-root moduli in that note also give \(B\le(1+2/m)k+O(1)\) with the explicit odd modulus \(m=4{,}674{,}281{,}300{,}714{,}025\).

A unit run of length \(t\) has normalized terminal polynomial value \(1-2^{1-k}+2^{-(k+t)}\). Each subsequent shift adds just one signed term at its new span. Therefore the signed presentation for any terminal has bounded size and minimum relative exponent at least \(k-1\), including in a cut through the middle of a chain.

## Consequences for infinitely many leaves

Remove the finite exceptional components just described. This divides the rational gain by a fixed rational number. Order the remaining finite chains by their distinct least leaf exponents, take the cut consisting of the first whole chains, and let \(h\) be the next leaf exponent. There are no attachments to old roots in these cuts. For fixed \(C>0\), whenever \(S\le Ch\), the [positive span count](mixed-forest-attachment-density.md) requires
\[
 \sum_{h\le k\le2S}2^{v_2(k-1)}\gg_C (h/\log h)^{1/\lceil2C\rceil}.
\]
Here and below each sum runs over the actual remaining leaf exponents. Indeed, the number of early future vertices is bounded above by a constant times the displayed sum, by the local chain shape, and bounded below by the span-density argument with no attachment mass.

If \(S\le(2-\eta)h\) for a fixed \(\eta>0\), the [periodicity restart with no old attachments](leaf-only-window-periodicity.md) strengthens this to
\[
 \sum_{h\le k<2h}2^{v_2(k-1)}\gg_\eta h/\log h.
\]
It counts nonleaves in disjoint logarithmic windows before \(2h\). In particular, if the number of leaf exponents in \([h,2h)\) is \(h^{o(1)}\), then at least one such exponent has \(v_2(k-1)\ge(1-o(1))\log_2 h\). This is a necessary arithmetic restriction on the leaf exponents, rather than a bound on the number of leaves.

There is also a way to invoke the signed-window test automatically. Suppose the number of leaf exponents per dyadic interval is bounded. The span bound gives \(S\le C_0 k_{\rm last}\), with \(k_{\rm last}\) the largest leaf exponent in the cut. The open-cut inequality gives \(S\ge h-O(\log h)\); thus \(k_{\rm last}\gg h\). Its terminal prime has the bounded signed presentation above and is a valid test terminal. Choose \(U/h\) a fixed amount above an upper bound \(C\) for \(S/h\), with \(\lfloor U/h\rfloor\le\lceil C\rceil\), and start the window at \(S+O(\log h)\). The [mixed signed-window test](mixed-terminal-signed-density.md) with no attached primes gives
\[
 \sum_{h\le k\le U}2^{v_2(k-1)}\gg_C(h/\log h)^{1/\lceil C\rceil}.
\]
The sum has boundedly many terms by the occupancy hypothesis. Consequently at least one future exponent in each such window satisfies \(v_2(k-1)\ge\log_2(h)/\lceil C\rceil-O(\log\log h)\). This still permits isolated long ladders at highly divisible exponents; no full exclusion follows.

## A two-gap variant

The same mod-5 transition proof works if high edges instead permit at most one fixed odd gap in each of the classes 1 and 3 modulo 4. A run of any fixed gap \(g>1\) has bounded length: modulo a prime divisor of \(2^g-1\), each step translates by \(-1\). Thus the only possible unbounded component length comes from the unit gap when it is on the list, and that run is initial when the leaf is large. If the list omits the unit gap, all such components have bounded size. In that case rational gain is impossible under bounded dyadic occupancy of the leaf exponents, by the [positive tail density bound for bounded templates](rational-gain-fresh-leaf-density.md).
