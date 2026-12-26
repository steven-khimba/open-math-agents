# A uniform distance from one chain after arbitrary cancellation

Use the arbitrary-multiplier recurrence attributed to V-sion-V in
[the earlier gap proof](../erdos1052-research/research/erdos1052/erdos1052-effective-chain-abundance-gap.md).
That proof already gives effective finiteness at a fixed number of
exceptions using a terminating search. Here we give a direct bound
in terms of a **reduced denominator**, without searching a tree,
and a statement about reciprocal weight even for infinitely many
exceptions. The estimates are elementary and very large.

Let 0<P<Q be integers. For a finite or infinite sequence of pairwise
coprime integers x_i≥2 with x_{i+1}=m_i x_i−1, m_i≥2, put

    U = (P/Q) ∏_{i≥0} (1+1/x_i).

The empty chain is allowed. Assume all finite prefixes have value
strictly below one. Write π for the prime count, Ω for the count
of prime factors with multiplicity and define

    B = 3π(2Q)+Ω(Q),    H_0 = 2Q,
    H_{j+1} = H_j (2Q)^(Q(H_j+2)+1),
    g(Q) = 1 / ((2Q+1) Q H_{B+1}).

Then

    1−U ≥ g(Q).                                                      (1)

Pairwise coprimality is the only restriction on the bases. In particular
this bound does not require bounded prime support in the multipliers.

## Bounding a prefix of small integer errors

Let M_i=∏_{j<i}m_j. By telescoping, the prefix through i has value
P(x_0+1) M_i/(Q x_i). Thus

    E_i=Q x_i−P(x_0+1) M_i ≥ 1,      E_{i+1}=m_i E_i−Q.

While E_i≤Q, one has x_0≤(Q+P)/(Q−P)≤2Q since an error above Q
stays above Q. Every transition between such states has m_i≤2Q.

Mark a transition between small states if some prime l dividing m_i
has ν_l(M_i)≤ν_l(Q), or if either endpoint has any prime factor
≤2Q. The first rule marks at most π(2Q)+Ω(Q) transitions, since
each occurrence increases the valuation. Pairwise coprimality
allows at most two incident transitions per small prime in the
second rule. This gives at most B marks.

On an unmarked block the set S of primes l≤2Q with
ν_l(M_i)>ν_l(Q) stays constant, and each m_i is supported on S.
For every vertex of a nonempty such block,

    ν_l(E_i)=ν_l(Q)    (l in S).

Thus E_{i+1} determines m_i uniquely, by taking the S-part of
E_{i+1}+Q and dividing by the S-part of Q. It then determines E_i.
Here the S-part of an integer retains all copies of all primes in S.

If a block starts at x and has L transitions, then L<Q(x+2).
Indeed if L≥Q, two among its last Q+1 states agree. Backwards
uniqueness makes the initial segment up to the later occurrence
periodic in the multipliers with period d≤Q. More explicitly if
states at positions i<j agree, states at h and h+d agree for
0≤h≤i, where d=j−i. Thus the first j multipliers repeat the
first d, allowing an incomplete final period. Also j≥L−Q.
One period acts by an affine permutation modulo x because x has
no prime factor ≤2Q. After at most x periods zero returns to zero,
impossible by coprimality if j≥dx. This proves the claimed bound.

Each block followed by at most one marked transition therefore
takes an initial bound H_j to at most H_{j+1}, since multipliers
are at most 2Q. Empty blocks are harmless. All small states thus
have x_i≤H_{B+1}. The argument applies to every finite prefix
and excludes an infinite all-small path.

## Losing a definite amount

A finite chain ending at a small state already has gap at least
1/(Q H_{B+1}). At any position t the final value of x_i/M_i,
or its limit, lies between (x_t−1)/M_t and x_t/M_t by the geometric
tail. Thus if E_t>Q then

    1−U ≥ (E_t−Q)/(Q x_t).

For t=0, x_0=(E_0−Q+Q+P)/(Q−P)≤(2Q+1)(E_0−Q).
Otherwise choose the first such t, write m=m_{t−1} and observe

    E_t−Q=m E_{t−1}−2Q ≥ m/(2Q+1).

For m≤2Q+1 use integrality, and above that use E_{t−1}≥1.
Since x_t≤m H_{B+1}, this proves (1). The empty chain has gap
at least 1/Q.

## Outside weight and the next exception

For an actual unitary perfect n choose any subset F of the odd full
powers. Reduce half its abundance to P/Q. In the remaining odd powers
choose any chain as above. Then, with the sum over all remaining
odd powers outside the chain,

    2^(−a) + Σ 1/Y ≥ g(Q).                                          (2)

Indeed the omitted factors, including the binary one, multiply to
1/U. Take logs and use −log U≥1−U. In a tight limiting product of
odd powers equal to two, the same statement holds without the binary
term for finite F, since every finite subproduct is strictly below two.

For a prescribed chain in n this gives an explicit iteration for the
k smallest odd powers outside it. Start Q_0=2. At step i let F
consist of the i smallest outsiders already taken. If 2^(−a)<g(Q_i)/2
then the next outsider exists and is at most 2(a+1)/g(Q_i), by the
binary row count. If at most k outsiders exist in total, replace
a+1 here by k. In the latter case one gets a bound depending only
on k by starting with D_0=2 and putting

    D_{i+1}=ceil(2k D_i/g(D_i)),       0≤i<k.

Indeed Q_{i+1}≤Q_i Y and g decreases (all defining quantities are
nondecreasing in Q). Consequently 2^a≤2/g(D_k), since otherwise
there would be a further outsider after all k slots were used.
This gives a direct, if impractical, replacement for search-tree
termination.

In a tight product with k₀ finite open targets, let U₀ be the first
power outside F and the chain. By [FirstMissingPower](FirstMissingPower.md)
the upper bound on the reciprocal tail yields

    U₀/(1+log U₀)^(k₀+1) ≪_{k₀} 1/g(Q).

So every chosen chain must be interrupted in a bounded range, with
no bound assumed on the number of previous exceptions. Multiple
infinite branches can still jointly supply the required abundance.

[Finite tests](check_chain_separation.py) exercise the prefix identity,
first exit, marking, reverse transitions and periodic blocks for
pairwise coprime integers. The [log](chain_separation.log) gives
counts. These tests do not evaluate the towers or prove the general
bound.
