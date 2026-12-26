# What equality forces on the exponents across the network

Use only the fixed-loss rational abc assumption and definitions of
[GlobalSupplierEntropy](GlobalSupplierEntropy.md). Suppose along a
sequence that D/B→0 and E/B≤2+o(1). For example this holds with at
most four individual suppliers per odd root if D=o(B) and
(a+1) log(a+1)=o(B), allowing unrestricted suppliers at 2.

Choose a root s with probability H_s/B. Then **in probability**,

    φ(2e_s)/e_s → 1,
    Σ_{l odd prime dividing e_s} 1/l → 0.                          (1)

Also the distinct odd primes r dividing X_s+1 with ord_r(s)=2e_s
have combined log weight (1−o(1))H_s in probability. In particular
for any fixed odd m>1, the roots with m|e_s carry o(B) height.
These conclusions require no truncated Vojta input.

## Stability of the geometric comparison

Instead choose s with probability T_s/(B+1), which changes probabilities
by O(1/B). Write x_i=w_i/T_s for its decreasing exit shares, padding
with zeros. Their expected Shannon entropy tends to 2. Indeed the
incoming and outgoing totals differ by O(log(B+1)) as in the
global proof, and (2) there gives the matching lower bound.

In the same tree let c_s be the sum of d_q over all exits, counting
multiplicity of sites. Then Σ c_s≤K D+E/log K for every K>1 by
the large and small payment split. Therefore Σ c_s=o(B). It follows
that c_s/T_s and d_s/T_s tend to zero in probability, H_s tends to
infinity and e_s tends to infinity. In particular the log base of
every target of that tree is at most c_s. By the prefix comparison
on w−d_q, for each fixed j and each λ>0,

    Σ_{i≤j} x_i ≤ (1−2^(−j))(1+λ+C_λ d_s/T_s) + c_s/T_s.

Take any subsequential weak limit of the laws of the decreasing
lists in the compact product space [0,1]^N. By the preceding bound
and then λ↓0, almost surely each limiting prefix is bounded by the
corresponding prefix of g=(1/2,1/4,…). No mass disappears. Indeed
the expected sum beyond j is at most (2+o(1))/log(j+1), since those
entries are at most 1/(j+1). Pass to the limit for finite prefixes,
then let j increase. Expected entropy in the limit is at most 2
by passing to the limit first for finite entropy sums.

For completeness a decreasing probability list x with these
prefix bounds has entropy at least 2, strictly unless x=g. At each
0<t<1 its sum of (x_i−t)_+ is at most that for g by maximising
over prefixes. Equivalently Σ min(x_i,t) is at least the geometric
counterpart. Integrating their difference against dt/(t ln 2)
gives the entropy difference since

    ∫_0^1 min(u,t) dt/t = u + u ln(1/u).

The individual integrals of the sums are understood by monotone
convergence. Equality forces identical continuous hinge sums on
(0,1), and their slopes determine every positive entry. Hence every
limiting law is concentrated on g. In particular each fixed x_i
tends to 2^(−i) in probability.

Now apply [PrimitiveGeometric](PrimitiveGeometric.md). If any
conclusion failed on a set of probability bounded away from zero,
select a subsequence and a root from that set with e_s→∞,
c_s/H_s→0 and the first j shares within 1/j of their limits at
step j. This contradicts the deterministic result there.

## An abstract model showing why extra arithmetic matters

For m≥1 use levels i=0,…,m with n_i=4·2^(m−i) vertices each,
height H_i=4·2^i per vertex and abstract base cost one. Each edge
pays one quarter of its target height. Within each level send to
the cyclic successor, and at the top and bottom also to the cyclic
predecessor. Every vertex below the top sends one edge up, two
senders per target. To fill a lower level i list all higher vertices
once in level order, then repeat the top level. This list has n_i
entries. Send each to the corresponding vertex of level i, and for
i=0 also to its cyclic successor. The duplicate top occurrences
are separated cyclically by at least four positions.

There are four distinct suppliers at each vertex and the graph is
strongly connected. Below the top each row sends the geometric list
down through a unit entry plus one more unit. The top sends two
copies of the list starting at H_m/4 down to one plus two further
units. Thus all rows balance. Subtracting one per edge gives the
geometric prefix bounds even with A_s=H_s. Yet E=2B exactly and
D/B<1/(2(m+1)). This is an abstract flow, without the shifted
prime-power identities. The [checks](four_levels.log) verify the
routing through eleven levels. The model also shows why the
[fractional moment result](ConcaveSuppliers.md) can coexist with
two-bit entropy. At p<1 the low levels carry substantial moment,
and their base costs are significant in that moment.
