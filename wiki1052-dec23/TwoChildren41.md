# Two simple children at almost all of the binary payment

Let n tend through unitary perfect numbers with a=ν₂(n) tending
to infinity. Use binary logs and write

    Y=2^a+1,          E=max(0,log n−3a).

For each odd prime p dividing n let X_p be its full prime power
in n, and put j_p=ν₂(X_p+1). For a seed q dividing Y write
M_q=gcd(X_q,Y). Thus ∏ M_q=Y. Fix any integer T≥3. Call p a
selected child of q if

    p | X_q+1,       X_p=p,       j_p≥T.

**Unconditional claim.** If E=o(√(a log log a)), then

    Σ_{q | Y prime, with at least two selected children} log M_q
        = a − o(a).                                                 (1)

The children are distinct even across different rows. Every
qualifying X_q is an active head in the [maximal chains](Core39.md).
Indeed (X_q+1)/2 has two distinct odd prime factors and so cannot
be its predecessor block or a prime. No restriction is imposed
on the number of active heads. A child p has the form d·2^t−1
with d odd and t≥T. The argument allows d>1 and repeated seed
bases. In particular (1) counts only the part M_q of each block
supplied by Y, including when other rows also supply q.

The proof combines the marking argument of apocsupply's
[desk notes 3191853 and 3191863](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052)
as used in [Branch40](Branch40.md#accounting), the one-factor
case of [VariableBranching](VariableBranching.md) and an order
progression as in [Mass39](Mass39.md). It needs no abc or prime
density input.

## The combined cost of the coefficients

Put U=n/(2^a Y), let P be its set of prime divisors and write
R=U/rad U. Unitary perfection gives

    ∏_{p odd} oddpart(X_p+1)=U,       Σ_{p odd} j_p=a+1,

with p ranging over the odd prime divisors of n. For p in P set
d_p=(p+1)/2^j_p and D=Σ_P log d_p. These d_p are integers since
j_p=1 at even exponent and j_p=ν₂(p+1) at odd exponent.

We record the [Branch40](Branch40.md#accounting) estimate with
the actual error E,

    |P| + D + log R ≪ E + √a.                                       (2)

Indeed every seed q has j_q≤2, since otherwise q≡7 modulo eight
and two would have odd order at q. In particular this applies
to all odd bases outside P. Mark one occurrence of each prime
of P in the product for U. Among blocks outside P those carrying
marks cost at most 2|P| in j. Unmarked blocks with odd successor
part at least 256 cost at most one quarter of its log in j and
the other unmarked blocks have bounded size. Hence

    Σ_{p outside P} j_p ≤ 2|P| + (log R)/4 + O(1).

Expand log U=log R+Σ_P log p≤a+E, using
log p=j_p+log d_p−log(1+1/p). The harmonic sum over |P|
distinct primes gives

    D + (3/4)log R ≤ 2|P| + E + O(log(2+|P|)).

At most O(√a) entries have d_p=1 since their distinct j_p
sum to at most a+1. Each d_p=3 except possibly p=5 has odd
exponent and supplies a factor three to U. All but at most one
such copy occur in R. Thus these entries cost at least
(7/4)log 3 apiece on the left up to O(1) overall. Apart from
p=3,7 the other d_p exceed four. Both (7/4)log 3 and log 5
exceed two, proving (2).

For every seed write w_q=X_q/M_q. Factor

    X_q+1 = C_q ∏_{p selected child of q} (d_p 2^j_p−1).

A selected child does not divide Y since j_p≥3. It occurs
exactly once in U, which proves the asserted disjointness.
Every C_q is even. We have

    Σ_{q seed} (log C_q + log w_q)
        + Σ_{p selected} (1+log d_p) ≪_T E+√a.                    (3)

For the binary parts of C_q, the seeds in P cost at most 2|P|
and the others satisfy the marking bound above. For the odd
parts, all copies beyond the first per prime cost at most log R.
First copies with j_p<T cost at most T|P|+D. A first copy with
j_p≥T left over in C_q has X_p≠p and p does not divide Y,
so its cost is at most that of its extra copies in R. Finally
the w_q divide U jointly, and their first copies are at seeds
with j_q≤2, costing at most 2|P|+D. This proves (3).

## Rows with exactly one selected child

Rows with none contribute O_T(E+√a) to log Y by (3). On each
row with exactly one write C=C_q, w=w_q, d=d_p and t=j_p. Put

    M_q w = C(d 2^t−1)−1,       H_q=2+log(Cwd).

Then Σ H_q ≪_T E+√a by (3), and log M_q≤t+H_q. Whenever
M_q divides 2^b+1, [VariableBranching (1)](VariableBranching.md)
with k=1 gives

    t ≤ 2H_q + 32√(b H_q).                                         (4)

Take L=(log log a)/2. By assumption Σ H_q=o(√(aL)).
For H_q>L use b=a in (4). These rows cost

    ≪ (1+√(a/L)) Σ H_q = o(a).

For the remaining rows H_q≤L. Those with q dividing a are
at most log a in number and cost O((log a)√(aL))=o(a) by
(4) with b=a. This deletion avoids any need to bound the
exponent of q in Y.

For q not dividing a let 2b be the order of two modulo q.
Then b divides a with a/b odd and q divides 2^b+1.
Lifting gives ν_q(Y)=ν_q(2^b+1), so M_q divides 2^b+1
even if M_q is a proper power. For b≤a/L, (4) and √H_q≤H_q
bound the combined cost by

    ≪ (1+√(a/L)) Σ H_q = o(a).

## A sparse progression for large orders

It remains that b>a/L and H_q≤L. There are at most L choices
of b since a/b is a positive integer. Rows with t≤2L+4
cost O(L Σ H_q)=o(a). For larger t,

    2b | q−1 | X_q−1 = Cd 2^t−(C+2).

Since C≤2^L we have ν₂(X_q−1)=ν₂(C+2)≤L+1.
Consequently the odd part m of b exceeds a/(L 2^(L+1)).
Fix b,C,d and let g=gcd(m,Cd). Any solution requires g | C+2.
After dividing by g, the congruence

    Cd 2^t ≡ C+2  (mod m)

puts t in at most one residue class modulo ord_{m/g}(2).
This order is at least log(m/g+1) ≫ log a because g≤2^L+2.

By (4), t≪√(aL). Each t determines X_q and hence q uniquely,
even though w may vary. Thus each triple b,C,d contributes

    ≪ (1+√(aL)/log a)√(aL) ≪ aL/log a

to log Y. Since Cd≤2^L there are O(L 2^L) pairs C,d by the
harmonic sum. Summing over the triples gives

    ≪ a L³ 2^L / log a = o(a).

This exhausts the rows with at most one selected child and
proves (1).

## Consequence for bounded matching

Suppose in addition the matching number of active heads against
odd prime divisors of their successors is at most a fixed B≥1.
Choose one selected child from each qualifying row. Disjointness
makes this a matching, so at most B such rows carry a−o(a) in
log. One has log M_q ≫_B a. In fact for any fixed 0<γ<1/2
its successor has ≫_{B,γ} log a / log log a distinct simple
children with j_p>a^γ.

To see this, fold the children with j_p≤a^γ into C_q.
The log cost is at most a^γ |P|+D by (2). For the remaining
k children take A=k+1+log(C_q w_q ∏ d_p), using the enlarged
coefficient. By (2) and (3),

    A ≪_T (1+a^γ)(E+√a) ≤ a^(1−η)

eventually for any fixed 0<η<1/2−γ. Their sum of j_p is at
least log M_q−A ≫_B a. The [growing branching bound](VariableBranching.md#a-consequence-for-growing-branching)
now gives the stated lower bound. This argument allows the
children themselves to be active heads. It does not show that
the large children are Mersenne primes or that the rows in (1)
concentrate without a matching hypothesis.
