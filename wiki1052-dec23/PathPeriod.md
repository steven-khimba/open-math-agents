# A compulsory loss on one path from 2

Let n be unitary perfect, a=v₂(n), and X_q the full power of q in n.
An arrow v→q has value q^(ν_q(X_v+1))>1. Choose **any** path from
2 through distinct odd vertices q₁,...,q_l, with l≥1. It can stop
anywhere. Write X_i for the odd powers in path order, P_i for the
incoming arrow, t_i=v₂(X_i+1) and P_(l+1)=1. Use binary logs.

    I_i=X_i/P_i,         O_i=(X_i+1)/(2^t_i P_(i+1)),
    C₀=(2^a+1)/P₁,       T=C₀ ∏ O_i,      U=∏ I_i,
    B=a+1−Σ t_i,         J=log U.

Thus B counts the bits paid to 2 outside the path. J counts the
extra incoming bits along it. T is the product of odd factors left over
at 2 and along the path, with multiplicity. There is no assumption
on the other vertices of n. All implicit constants are absolute.

**Result.** With L=log(2T),

    a ≪ √T U + T L log(2U).                                       (1)

If every prime dividing T has even multiplicative order of 2,
the second term can be replaced by √T L log(2U). In particular
this improvement holds if every O_i=1, since C₀ divides 2^a+1.
Consequently

    log a ≤ max(B+J, (B+3J)/2) + O(log(2+B+J)).

For a path with whole incoming powers (U=1), we get

    B ≥ log a − log log a − O(1)                                    (2)

as a grows, improving to 2 log a − 2 log log a − O(1) in the
even-order case. The [single-chain bound](ChainWidth.md) depended
on the number of vertices. Here the path can have arbitrary length.
The result only rules out concentration of almost the entire binary
valuation along a single path with small extra input.

The [application to two large branches](LargeFork.md) removes a
Wieferich exception in the earlier notes. The background is the
[periodic marker calculation](../erdos1052-research/research/erdos1052/erdos1052-internal-periodic-markers-new.md)
and the [one-path reduction](../erdos1052-research/research/erdos1052/erdos1052-incomparable-large-binary-primes.md).
See also the [chain abundance argument](../erdos1052-research/research/erdos1052/erdos1052-effective-chain-abundance-gap.md),
which credits V-sion-V's periodicity argument on Left to Solve.
The witness here comes from the same rational formula extended to
small exponents, so its size is independent of every actual row.

## 1. Accounting and rounding

The product identity gives B≥0 and, by cancellation,

    1 < (1+2^(−a)) ∏ (1+1/X_i) = 2^(1−B) T/U ≤ 2.

Thus U<2T, B<1+log T, T≤2^B U. Set

    A_i=∏_{j≤i} I_j,    C_i=C₀ ∏_{j<i} O_j,   u_i=a−Σ_{j<i} t_j,
    D_i=C_i X_i−A_i 2^u_i.

Every u_i is nonnegative since a+1−Σ t_j≥0 and t_i≥1. Directly

    D₁=I₁,     D_(i+1)=I_(i+1)(D_i+C_i)/2^t_i       (i<l).

Induction gives 0<D_i≤A_i C_i. Also 2^min(t_i,u_i) divides
D_i+C_i since it divides C_i(X_i+1) and A_i 2^u_i. Thus
t_i≤1+log(2UT), including the final step where t_i may equal u_i+1.

Cut the list wherever O_i I_(i+1)>1. There are O(L) runs, each
with A_i=A and C_i=C fixed. On a run, D_(i+1)≤(D_i+C)/2.
After O(L) steps the integer D_i is at most C, and stays so.
Discard these initial steps, the last t_i of each run, and the
possible exponent zero. This costs O(L³) bits in total.

On the remaining interval of positive integer exponents between
the first and last surviving rows of the run put

    f(u)=floor(A 2^u/C)+1.

At actual rows f(u_i)=X_i, including the case D_i=C. At every
skipped position u_i−j with 0<j<t_i between two rows we have

    f(u_i−j)=(X_i+1)/2^j,

an even number. Indeed (D_i+C)/2^j lies in (0,C] and the right
side is integral. Hence **every odd f(u) in the interval must be
an actual row**. No two such values may have a common prime.

## 2. A small witness and an elementary bound

Reduce A/C to coprime odd integers b/c. If an odd prime r divides
an odd f(w) for some w≥1, let d be the order of 2 modulo cr.
For u≥1, f(u+d)−f(u) is a multiple of 2r, by subtracting the two
arguments of the floor. Every interval of 2d consecutive positive
integers contains two u congruent to w modulo d, forcing a repeated
prime. The surviving interval therefore has length less than 2d.

If b≥c start at w=1. Otherwise start at the least w≥1 with
b 2^w≥2c. Advance until f(w) is odd. This takes at most
ceil(log c)+1 increments. Indeed f(u+1) is 2f(u) or 2f(u)−1,
and while doubling exactly, the positive error f(u)−b 2^u/c
doubles from at least 1/c and never exceeds 1. The first odd
value is at least 3. It is O(b) for b≥c. For b<c the starting
value is 3 or 4, so the first odd value is

    2^s−1,      2≤s≤log c+4.

Taking any prime r of this witness gives d≤cr≪T². This alone
gives a≪T² log(2T) by Section 1. In the case b<c we already
have the better d≤cs, including when r divides c. Indeed the order modulo r divides s,
so in the coprime case d≤s times the order modulo c. If r divides c, the order modulo c is at most
s(c/r) by lifting from r to c, and lifting once more costs at
most r. For the first lift one can use the size of the kernel of
reduction from the units modulo c to those modulo r, at most c/r.

## 3. Long runs force a short period

Here is the improvement that also handles large incoming factors.
Set N=3c/gcd(b,3c) and write b/(3c)=b'/N in lowest terms.
Let h be the order of 2 modulo N, with h=1 for N=1.
Since c divides N, the order modulo c divides h.

We show that either the interval has length O(√c) or h=O(√c).
For u≥1, if the fractional part of b' 2^(u−1)/N belongs to
[1/3,1/2), then f(u) is 3 modulo 6. This can occur at most once.
Consider a subinterval avoiding this event. Set S=ceil(512√N).
If h≥S and this subinterval contains 2S consecutive integers
starting at v, average over u=v+i+j, 0≤i,j<S. For 1≤k≤31,

    |average exp(2πi k b' 2^(u−1)/N)| ≤ √(kN)/S.

Indeed apply Cauchy–Schwarz in i, extend the sum of squares to
all residues in place of the distinct 2^i modulo N, then use
orthogonality. For each j at most gcd(k,N) indices j' satisfy
k 2^j=k 2^j' modulo N, since these powers are also distinct.

At x=b' 2^(u−1)/N consider

    |Σ_{j=0}^{31} exp(2πi j(x−5/12))|².

Outside the indicated interval modulo one this is at most
1/sin²(π/12)<16 by the geometric sum. Its average is at least
32−32·31√31/512>16 by the bound just proved, a contradiction.
Removing at most one hit leaves at most two subintervals, proving
the alternative.

When h=O(√c), use the witness of Section 2. If b≥c then
d≤h r≪√c b, by lifting the order from c to cr. If b<c and
r does not divide c then d≤h s≪√c log(2c). When r divides c
we retain d≤cs. This last case can be avoided when all primes
of T have even order. Indeed if s is even use r=3, with d≤3h
even if 3 divides c. For odd s every prime of 2^s−1 has odd
order and hence cannot divide c in this case.

## 4. Summation

For runs with b≥c sum the bounds O(√C A). Across consecutive
runs A or C increases by at least a factor three and neither
decreases, so the sum is O(√T U). For b<c sum O(C log(2C)),
or O(√C log(2C)) in the even-order case. Each C occurs at most
1+log U times, since at fixed C the A values at least triple.
Distinct C values grow at least geometrically. Together with
B=O(L) and the O(L³) discarded bits this proves (1), absorbing
L³ into O(√T). Substitution of T≤2^B U proves the logarithmic
bound. For (2) use either B≥2 log a or log(1+B)≤log log a+O(1).

## Checks

The [exact replay](check_return_width.py) checks accounting and
rounding on paths in the five examples, then the witness and
period on synthetic ratios. The [local Lean file](PathPeriod.lean)
checks scalar steps ([axioms](PathPeriod.log)). The [results](return_width.log) cover 28 actual paths and 10,201 synthetic ratios. The full argument including the Fourier
estimate is a written proof.
