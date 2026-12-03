# An unrestricted-number exclusion for pure chains of charge at most three

Consider a collection of disjoint pure ordinary supplier chains
in the repeated-3 setting. Chains can be finite or infinite,
and there is no bound on their number, their lengths, or their
gaps. Their initial vertices must be ordinary leaves, and the
total charge expended at these leaves is at most three.
Then their combined gain cannot be any of the targets
\[
                        3^J/2^D\in(1,2),\qquad 1\le |J|\le19 .
\]
This is a statement about the gain of the pure-chain collection
itself. An additional component with arbitrary gain changes
the target.

The [exact replay](check_unrestricted_pure_chain_gain.py)
checks all 38 targets. The charge-at-most-one replay uses the
cutoff \(2^{31}-1\) throughout, excluding 8,936 small-start
subsets at maximum depth 34 and live width 1,250.
The charge-at-most-two replay selectively refines that cutoff
to \(2^{61}-1\), excluding 50,585 start subsets at maximum
depth 46 and live width 9,560. The charge-at-most-three replay
uses the same two cutoffs and an adaptive coordinate sweep:
196,545 bounded subsets and refinements close at coordinate
depth at most 55 and pending stack width at most 33.
Every remaining high-start collection, of arbitrary cardinality,
is covered by a rational tail bound.
[Charge one counts](unrestricted-pure-chain-gain.out)
[Charge two counts](unrestricted-pure-chain-charge-two.out)
[Charge three counts](unrestricted-pure-chain-charge-three.out)

## The unbounded tail of starting leaves

A chain with initial prime \(p\) has gain
\[
                       G_p=(p+1)/\lambda_p ,
        \qquad         p-1<\lambda_p\le p.
\]
For a finite chain, \(\lambda_p\) is the normalized terminal
prime; for an infinite ray it is the limiting normalized
prime. Hence \(1+1/p\le G_p<1+2/(p-1)\).
A starting leaf has \(p+1=2^k3^j\), with \(j\) its charge.
Every later pure-chain vertex is neutral, because its predecessor
is an ordinary prime different from 3.

Fix \(Y=2^{31}-1\). Above \(Y\), uncharged starting leaves
are Mersenne primes with prime exponents \(k\ge32\).
Starts are globally distinct. Their aggregate upper
increments \(2/(p-1)\) therefore have sum at most
\[
 u_{\rm neutral}
     =\sum_{\substack{32\le k<96\\k\ {\rm prime}}}
                              \frac{2}{2^k-2}
       +\frac{8}{2^{96}} .
\]
Here the final geometric tail even allows all integer exponents
\(k\ge96\), since \(2/(2^k-2)\le4/2^k\).
If \(c\) units of a budget \(e\) have already been spent
on selected starts at most \(Y\), the charged high increments
sum to at most \(2(e-c)/(Y-1)\).

In particular, the entire high-start gain \(G_{\rm high}\),
with no assumption on cardinality, obeys
\[
             1\le G_{\rm high}\le U_c,\qquad
             U_c=\frac{1}{1-u_{\rm neutral}-2(e-c)/(Y-1)} .
\]
For nonnegative increments of sum \(u<1\), the product
is at most \(1/(1-u)\), by expanding each finite product
and comparing its degree-\(j\) terms to \(u^j\). Passage
to the limit proves the same statement for infinitely many
components. This step requires no rate of growth for the
actual Mersenne exponents.

## Exact prefixes including finite terminal chains

For any finite or infinite pure chain with marks \(s_i\),
\[
                         \lambda_p=p-\sum_i 2^{-s_i}.
\]
At depth \(t\), keep the integer \(a_t=\lceil2^t\lambda_p\rceil-1\).
Its cell is \((a_t/2^t,(a_t+1)/2^t]\), including the **upper**
endpoint. If \(\lambda_p\) is a finite terminal value, this
chooses the binary representation with an all-one tail, so
it makes no spurious marked primes after the terminal.
More explicitly, after every position the remaining mark sum
scaled to that position is in \([0,1)\). Equality to one
would require all future shifts to be unit, impossible in an
infinite prime ray by a modular return to its starting prime.
Thus \(\lceil2^t\lambda_p\rceil\) is odd exactly when \(t\)
is an actual mark, finite or infinite. Its value then equals
the actual marked prime.

The prefix transition is \(a_{t+1}=2a_t+e\), \(e\in\{0,1\}\).
When \(e=0\), the new odd value must be prime and 1 modulo 3.
Every rejected composite in the replay has a small divisor
or a failed strong Fermat test at a stated base. A prime
passes these tests by Fermat's theorem and uniqueness of the
two roots of \(x^2=1\) in its field. A passing value is merely
retained as a candidate. The replay also discards repeated
marked primes, both within and between selected chains.
The starting primes themselves are enumerated by trial
division.

## Finite product bands

Enumerate every possible subset of starting leaves at most
\(Y\), restricting the sum of their charges to the given budget.
For a subset with \(c\) paid units and target \(R\), put
\[
                    K=\frac{\prod_{p\ {\rm selected}}(p+1)}{R}.
\]
The product of its mantissas must lie in the **closed** band
\([K,K U_c]\), since it equals \(K G_{\rm high}\).
In particular exact equality at the lower end includes
the case with no high-start spectators. Empty selected subsets
can be ruled out immediately by \(R>U_c\).

The product of a prefix box of half-open coordinate cells
\((a_i/2^t,(a_i+1)/2^t]\) lies in the half-open interval
with endpoints \(\prod_i a_i/2^{rt}\) and
\(\prod_i(a_i+1)/2^{rt}\), where \(r\) is its width in
coordinates. Discard boxes disjoint from the closed target
band, retaining upper-endpoint equality. Integer
cross-multiplication does the whole interval test exactly.
The replay produces an empty layer for every otherwise
admissible starting subset. It follows that neither
terminated chains with dyadic mantissas nor arbitrarily many
high-start spectators can attain the target.


## Sharpening and refining the tail for charge two

In the charge-two replay, the neutral tail sum can omit any
\(32\le k<96\) for which \(2^k-1\) has an explicit compositeness
witness. The same strong tests used for marked primes are
sufficient. Every true Mersenne prime is retained, whether or
not the test detects all composites. This removes the putative
neutral starts with prime exponents between 31 and 61 and
substantially shrinks the tail.

For each remaining charge \(j\ge1\), check consecutive forms
\(2^k3^j-1>Y\) until the first not excluded by a compositeness
witness, or until a finite check limit is reached. The first
unexcluded or unchecked form is a lower bound \(m_j\) on every
true charged start of cost \(j\) in the tail. Thus the charged
increment per paid unit is at most
\(\max_j 2/[j(m_j-1)]\). Multiply by the unspent charge
to get a safe tail increment. This need not assume any
screened form is actually prime.

If a selected subset's band at cutoff \(2^{31}-1\) does not
yet empty, refine that subset only. Enumerate both presence
and absence of every eligible screened start between
\(2^{31}-1\) and \(2^{61}-1\), retaining combinations within
the remaining charge budget. Use the same tail bound from the
larger cutoff and the same half-open exact product sweep.
No candidate is removed by the refinement itself. The replay
closes every refined band. Its charge-two flags are
--charge 2 --sieve-tail --refinement-cutoff 61.


## Adaptive exact boxes for charge three

Coordinates can be refined at different depths. At depths
\(d_1,\ldots,d_r\), the box has product endpoints
\[
  \frac{\prod_i a_i}{2^{d_1+\cdots+d_r}},
  \qquad
  \frac{\prod_i(a_i+1)}{2^{d_1+\cdots+d_r}},
\]
with only the upper endpoint included. At each refinement, the
charge-three sweep chooses an axis of largest relative width
\(1/a_i\), and splits just that axis. Both children are checked
against the same necessary prime and product-band tests as
before, including duplicate primes between axes at different
depths. A depth-first traversal keeps the pending stack small.
In particular, a huge starting prime is not refined at the
same rate as a much smaller prime whose mantissa uncertainty
dominates the product.

This changes only the order of subdivision, never the set
retained by any local test. An empty stack is therefore an
exact certificate. Both initial bands and selectively refined
bands use this subdivision in charge-three mode. Its flags
are --charge 3 --adaptive --sieve-tail --refinement-cutoff 61.
