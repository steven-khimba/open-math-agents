# Repeated odd parts and a subpower threshold for the order of two

Use the definitions of [SharedExponent](SharedExponent.md), with
d an odd prime power dividing an odd exponent e_x of a nonseed
prime x. Write L=log₂ d, D=ord_d(2) and E=E_x for the charge
to the actual recipients of the primitive factor A_x. All logs
are binary. Fix C>0 and δ≥0, with log x≤C L^δ.

Suppose at most k odd primes split, with k fixed. Then

    log D ≪_{C,δ,k} (1+E)^((k+1)/(k+2)) log L.                    (1)

In particular, for E≤C L the order is at most
2^O(L^((k+1)/(k+2)) log L)=d^o(1). Thus a low charge requires
a much smaller order than the fixed-power threshold in the
previous argument. Equivalently,

    1+E ≫_{C,δ,k} (log D/log L)^(1+1/(k+1)).

For example if D≥2^(L^θ) with θ>(k+1)/(k+2), every such row
has E/L tending to infinity. These inequalities hold for each
eligible pair (x,d), and their costs add under the bound
Σ E≤log(ZW).

## Counting the first recipients

Since D≤d the desired bound is automatic for
E≥(L/log L)^(1+1/(k+1)). In the remaining range E≤L². Put

    Y=(1+E)^(1/(k+2)),   h=ceil(8(2+Y)^(k+1)).

If h log L is at least a sufficiently small fixed multiple
of L, (1) follows from D≤d. Otherwise the first h prime copies
of A_x, ordered by size, exist and have

    log q_i ≤ (1+L+E+log x) (1+C₁ L log x)^(i+1).              (2)

This is the intermediate-product bound of
[PrimePowerSieve](PrimePowerSieve.md#bounding-the-first-factors).
The initial height includes E since the log of the product of
odd parts is at most E. The possible correction at x^(d/r)
accounts for the extra step. If there were fewer than h copies,
the final cutoff d log x would satisfy the same bound at i=h,
impossible since the log of that bound is O_{C,δ}((h+1) log L).

Remove every copy whose prime is repeated in n or outside R.
Since q_i≥2d+1 each such copy costs at least (log q_i)/2.
There are at most 2E/L such copies. In the
nontrivial range h log L≪L this is o(h) since E/h≤Y and
Y=o(L). The remaining q_i are distinct and simple in n.

Write q_i+1=2^t_i u_i with u_i odd. At most E/Y≤h/8 copies
have log u_i>Y. Among the surviving simple recipients, there
are at most 2(2+Y)^(k+1) distinct values of u_i with log u_i≤Y.
For those supported on split primes, count the exponent vectors.
For the others, choose an unsplit odd child and follow unsplit
children until a terminal row. The terminal successor is at
most 2u_i and supported on two and the split primes. The paths
are disjoint because each unsplit vertex has a unique supplier,
and their roots are larger than all the terminal successors
since q_i≥2d+1 and Y=o(L). Thus this second count bounds the
number of such recipients even with repetitions of u_i.

At least two remaining primes therefore have the same u_i,
which must be supported entirely on split primes. Their t_i
are distinct and satisfy 2^(t_i−1) u_i≡1 modulo d, forcing D
to divide the difference. In particular D≤max_i log(q_i+1).
Taking logs in (2) proves (1).

## Structure when the charge is small

For E≤C L, the same count can use the first
floor(c L/log L) copies for a sufficiently small fixed c>0.
For any fixed 0<γ<1/(k+1), take Y=L^γ. Then the discarded
copies and the number of available values of u_i are both
o(L/log L). Consequently all but o(L/log L) of these copies
are simple in n and have u_i supported entirely on split
primes. Some one value occurs ≫ L^(1−γ(k+1))/log L times.
For this value the corresponding t_i are all in one residue
class modulo D. The proof does not require the indices t_i
to be prime.

## Using the exponents of split primes

Put J=Σ_{s split, odd} e_s. Independently of k, under E≤C L,

    log D ≪_{C,δ} (1+J+√E) log L.                               (3)

Among the first floor(c L/log L) copies, at most O_C(1)
are repeated in n or outside R. For each remaining q_i with
u_i>1, either it supplies a split prime directly or it leads
by unsplit steps to a terminal row. The terminal may supply a
split prime, or its successor is a power of two. At most J
of these choices pay a split prime, since the suppliers are
distinct by descent and unique supply. For this disjointness
restrict first to log u_i≤√(1+E), which leaves out at most
√E copies and ensures that all descendants are smaller than
the initial primes.

The terminal successors that are powers of two are distinct
and at most 2u_i, so there are at most 1+√(1+E) of them.
This proves that at most O_C(1+J+√E) copies in this prefix
fail to be simple Mersenne primes. If the bound covers the
whole prefix, (3) follows from D≤d. Otherwise there is a
Mersenne prime q_i=2^t_i−1 at position O_C(1+J+√E).
Its index t_i is prime and t_i≡1 modulo D by the order
condition on q_i. Hence D≤t_i−1 and (2) proves (3).

In particular when J=o(L/log L) all but o(L/log L) of the
first floor(c L/log L) copies are distinct Mersenne primes.

The order bound leaves room for small D and high charges. The
proof is written and awaits independent review. Finite checks
covered 1,391 pairs of integers at the order spacing and 245
comparisons for the exponent-vector bound.
