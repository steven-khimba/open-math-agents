# Fixed odd divisors force radical outside every finite list

Use [Mixed9](Mixed9.md) with its conditional geometric inputs.
Take a sequence of unitary perfect numbers with a=ν₂(n) tending
to infinity and log₂ rad(n)≤Ca. Suppose infinitely many distinct
odd primes each divide a eventually. Then, for every fixed k,

    Σ_{q | n outside the k largest prime bases} log₂ q ≥ (1−o(1))a.   (1)

No divergence of the reciprocal sum of the fixed primes is needed.
In particular the tight case of [Rotation9](Rotation9.md) is
impossible here. This conclusion concerns all primes of n. Some
individual large factors of the binary shift may be present.

Equivalently for any infinite list of different odd primes, any
C,k and ε>0, some finite initial product suffices as a divisibility
condition on a to force the bound (1−ε)a for all sufficiently large
a under that radical cap. Otherwise take a diagonal sequence with
growing initial products.

## More general form

Use the notation of Mixed9 with scale T, lists V, finite limiting
radical R, external radical E and diffuse internal radical D.
Choose distinct rows P_i=p_i^f_i with positive limiting log rates
h_i and f_i tending to infinity. Suppose **for each i** there
are infinitely many different fixed odd primes dividing f_i on
the ultrafilter. Different rows may use different lists. Then

    Σ_i h_i ≤ E+D.                                                   (2)

The sum means the supremum over finite selections. There is no
internal multiplicity budget. For unitary perfect numbers take
the binary row, T=a and E=0 to get (1). Indeed after removing
k bases the remaining radical rate is at least D. The assertion
for ordinary sequences follows by passing to a witnessing
ultrafilter on any violating subsequence.

## Why no visible factor belongs to the initial field

Write P=p^f for a selected row. If a positive-rate prime q dividing
P+1 belongs to K=k(U), then so does the integer (P+1)/q.
Use the first-step Laurent argument of [Rotation9](Rotation9.md#why-a-single-variable-suffices)
with p in place of 2. It needs no tightness when q already
belongs to K. In a common lattice the primitive direction t of
P satisfies t^N=P/c with c small and N fixed. Since log p=o(T),
t/p^floor(f/N) is small. The two integer factors are polynomials
over k in Y=p^floor(f/N), with nonzero constant terms. Hence

    q=G(Y),       G(Z) | 1+p^b Z^N,       b=f mod N.

The polynomial G is irreducible, and stays irreducible under
every further subdivision with the appropriate power of p in
the substitution. Indeed every positive-degree factor evaluated
there has positive real log rate by its leading term, with
denominator of log o(T). The numerator of at most one such
factor can contain q, and that numerator would already have
log rate at least that of G. This rules out two factors.

Pick a fixed odd prime l|f with l not dividing N. Write
f/l=Nd+s with 0≤s<N, and Y=p^c X^l where X=p^d and
c=floor(ls/N). The polynomial J(Z)=G(p^c Z) divides

    1+p^(ls) Z^N.

For a root α of J this gives α^N=(−p^(−s))^l. Since l and N
are coprime, α is an l-th power in k(α), by Bézout. Therefore
J(X^l) has a root of degree at most deg J, and is reducible.
This contradicts the preceding irreducibility. The same proof
shows that every fixed odd prime dividing f must divide every
valid subdivision index N of a visible prime factor in K.

## Paying once for all shifts

The shifts P_i+1 of any fixed selection have combined distinct
radical rate Σ h_i. Indeed the P_i are independent over k by the
torus argument of [PrefixTorus](PrefixTorus.md) since a nontrivial
monomial in distinct prime powers has positive height rate.
Mark 0,∞,−1 on their lines. The axes cost o(T), and the shifts
must supply the full sum by the truncated inequality.

Let B be the rate of the visible internal primes in this union,
counted once. They all belong to the first detected set P₀ of
Mixed9, since they detect K and none belongs to K. The remaining
rate Σ h_i−B is external or diffuse. It must be deducted from
the available budget **before** charging the new marks of Mixed9.
Indeed every chosen mark in every level of that proof has
negligible overlap with the original union, since the P_i+1
are in the older field at each level. Apply the same finite
selection and cutoff argument there to levels 0 through l,
including this original union in the count. It gives

    (Σ h_i−B) + Σ_{j=0}^l B_j ≤ E+D + Σ_{j=0}^l B_{j+1}.

Now B≤B₀ and B_{l+1} tends to zero by summability. This proves
(2). The bound does not prohibit the required diffuse radical,
or constrain all exponents with only finitely many fixed prime
divisors.

## Removing the cap in (1)

In fact (1) needs **no bound on the radical or size**. Suppose
the tail after k bases is ≤(1−ε)a along a subsequence. By the
[global tail inequality of Escape8](Escape8.md#a-local-cut-and-a-global-tail)
the largest log full power is O_k(a). Hence even the k removed
bases cost O_k(a), so the entire radical is bounded on this
scale after all. This gives the contradiction above. The
finite initial product formulation also holds without C.

## The exact list of possible concentrated contributions

Keep the binary application but now take an arbitrary ultrafilter
with a tending to infinity. Write A for the set of fixed odd
primes dividing a in the ultrafilter. If it is infinite take the
empty list of weights. Otherwise take all fixed odd integers s
dividing a, including one. Put

    R_s = ∏_{p in A : ps divides a} p,
    w_s = φ(R_s)/(s R_s).

If ν₂(a)=1 on the ultrafilter replace each w_s by two entries
w_s/2. All divisibilities in this definition are on the
ultrafilter. Write W_k for the sum of the k largest entries,
padding with zeros. Then

    lim Σ_{q | n outside the k largest bases} log₂ q / a ≥ 1−W_k.    (3)

The limit is along the ultrafilter, allowing infinity. Thus (1)
is one case. A stronger version replaces W_k by the sum of
weights actually realised by removed primes of the type below.
For each fixed s the candidate is

    Φ_{2 R_s}(2^{a/(s R_s)}),                                       (4)

or one of its two rational factors in the dyadic split case
of [CompositeStrip](CompositeStrip.md#all-irreducible-factors-including-the-split-at-two).
A weight is realised only when a single removed prime divides
this integer with cofactor of log o(a). There is at most one
such prime per entry. This list describes possible rates,
without claiming that any entry is realised by actual examples.

### Proof of the list

If the left side is finite we have bounded radical rate by
Escape8 as before. Let B* be the sum of b_q over visible prime
divisors of P+1 in K. The proof of (2) now works with these
primes omitted from the original support charge. The remaining
visible primes all belong to P₀ of Mixed9. Consequently

    D ≥ 1−B*.

In particular the remaining radical after removing k bases is
at least one minus the mass of just the removed visible K
divisors of P+1. If A is infinite there are none. Otherwise
each such divisor is a prime polynomial on a fixed subdivision
and remains irreducible on all refinements as above.

Take a subdivision index N for that prime, replacing N by a
multiple of four. Set M equal to the odd part of gcd(N,a).
On this subdivision the shift factors first as

    ∏_{h|M} Φ_{2h}(2^{a/M}).

Here each displayed expression is interpreted as a polynomial
in 2^floor(a/N). The factorisation of CompositeStrip gives
one irreducible factor per h, except for two equal-degree
factors per h when ν₂(a)=1. Its rational irreducibility applies
over k as the coefficients are fixed after fixing a modulo N.
Thus q is an associate of one such factor, and its log rate is
φ(h)/M, halved in the split case. As q divides the evaluation
up to a small scalar, it divides the actual integer factor with
small cofactor (fixed denominator clearing would also suffice).

Set s=M/h. Necessarily rad(h)=R_s. The forward inclusion follows
from s h | a. Conversely, if ps divides a but p does not divide
h, refine N to pN. Then M becomes pM and the old factor becomes
the product indexed by h and ph, since

    Φ_{2h}(Z^p)=Φ_{2h}(Z) Φ_{2ph}(Z)       for odd p not dividing h.

This contradicts persistence of irreducibility. In the split
case the two new h factors each have 1/p of the former half
degree and the two ph factors each have (p−1)/p of that
degree, so neither former half can persist either. The reverse
inclusion follows. Now Φ_{2h}(Z)=Φ_{2 rad(h)}(Z^{h/rad(h)}),
which gives (4) and the displayed rate. For any finite choice
of primes one takes a common subdivision, so there is no double
counting. Indeed distinct primes cannot be associates over k,
and the two halves have the indicated distinct factors.

For finite A the weights sum to one. For each p let t_p be
the limiting p-order of a, possibly infinite. The local weights
for j=ν_p(s) are (1−1/p)p^(−j) for 0≤j<t_p, with one final
p^(−t_p) if t_p is finite. Multiply the finite collection of
geometric distributions. In particular with tight radical every
positive weight must be realised somewhere among the visible
binary factors, since B*=1. If A is empty this requires a
single prime of rate one, or two primes of rate one half in
the split case. If A={3} with t_3 infinite and there is no
dyadic split, the necessary rates are 2/3, 2/9, 2/27, … .

For instance, on a sequence where a itself runs through odd
primes, if every prime divisor of 2^a+1 is at most 2^((1−ε)a)
for fixed ε>0, the entire unit of radical rate is forced outside
every fixed list, with no size cap. Here A is empty and the
unique entry cannot be realised. Merely summing the log sizes
of the prime factors of 2^a+1 would allow a fixed list to
capture them all.

[Subdivision checks](check_cyclotomic10.py) and
[output](cyclotomic10.log) include the factor splitting in
302 cases, without testing the geometric inputs.
