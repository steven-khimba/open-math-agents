# An elementary upper bound using the geometric mean of the exponents

Let n>1 have m distinct prime bases with full powers X_i=q_i^e_i,
in increasing order. Write B for the reduced denominator of σ*(n)/n,
G=(∏e_i)^(1/m), and use binary logarithms. We obtain

    log n ≤ 18 (log B + 2 log(m+2)+2) (2−1/(4G))^m.              (1)

This is a proposed elementary estimate for review, with no abc input.
For unitary perfect numbers B=1. Compare [Goto's bound](https://doi.org/10.1216/RMJM/1194275935)
n<2^(2^m). Here a bounded G gives a fixed exponential base below
two for log n, but for very large G the prefactor can make (1) weaker.
The argument uses the suffix identities of [PrimeLedger](PrimeLedger.md).
The new step pays for the **product** of successive relative changes
at each receiving prime, including the final change to its full power.

## Exact transitions

Write L_i/I_i=∏_{j≥i}(X_j+1)/X_j in lowest terms, D_i=L_i−I_i.
The empty suffix has L=I=1 and D=0. Suppress i and use primes
for the next step. Put

    T=X+1,  J=gcd(I,X),  A=gcd(L,T),  K=JA,  U=T/A.

Cross-cancellation in LX/(IT) gives

    K I'=I T,     K L'=L X,    D X=I+K D',    D T=I+D+K D'.    (2)

The support of I lies in the remaining bases and its exponents are
bounded by theirs. Thus I'=(I/J)U removes the entire current prime
part J, and U has only later bases. At any later base the exponent
in I can only increase before that base's turn, at which point its
accumulated power is J.

Set C=2 log(m+2)+2 and

    b=log I+C,   f=2b−b',    p=f/b,   w=(log J)/b,
    d=log D,     t=d/b,      H=log X.

Take d=t=0 on the empty suffix only. We have L/I≤m+1 by
telescoping over all integers from 2 through m+1, and
D/L≤m/T by the product inequality and ordering. Thus DT≤m(m+1)I.
Consequently

    d+log K+2 ≤ f=b−log T+log K,    H≤b,    0≤t≤min(p−w,1),
    log U=b−f+log J,               H≥b−f+log J−1.                (3)

Also g=log gcd(I,U) satisfies

    g ≤ log(D+K D') ≤ f + d'                                    (4)

by (2), even on the last row where D'=0.

## A fraction at each row

If U=1 assign cost c=1. Otherwise for each q|U write r=ν_q(I),
s=ν_q(U), and take the least fraction r/(r+s) as the preliminary
cost c. When U>1 this gives

    c log U ≤ Σ min(r,s) log q = g,

since s r/(r+s)≤min(r,s). At a zero cost choose one minimising
prime q and replace zero by the terminal fraction at its row j,

    z_j=log J_j/H_j.

Such a prime is introduced for the first time and cannot be chosen
again at zero. Put z_j=0 if J_j=1. Let y_i be the resulting costs.

At one prime q_j consider all its positive increments s in order.
The fractions with r>0 telescope, giving initial positive count
divided by final accumulated count. If the starting count is zero
use the first increment as the initial positive count. Omitting
fractions can only increase the product. If the zero was selected,
the extra terminal factor changes the denominator to e_j. Otherwise
the denominator is already at most e_j. With no increments there
is no cost. Hence

    ∏ y_i ≥ 1/∏ e_j,        Σ y_i ≥ m/G,        Σ y_i ≤ Σ(c_i+z_i). (5)

## Paying from the loss of growth

We claim

    c + z + 2t ≤ 4 min(p,1) + 2t'.                               (6)

For p≥1 use c,z,t≤1. For p<1 put u=1/b. By (3),

    t≤p−w−2u,      z(1−p)≤ w+u,

the latter since zH=log J, z≤1 and H≥b−f−1. Whenever z>0
we also have w≥u. For p<1 we have log U>0 and (4)
gives c(1−p+w)≤p+2t', using b'≤2b. As c≤1 and p≥w,
we have c≤2p−w+2t'. If p≤1/2 then z≤2(w+u), proving (6).
If 1/2<p<1 use c≤1 and

    z−2w ≤ (2p−1)z+2u ≤ 2p−1+2u,

which again proves (6). Summing telescopes since t at the empty
suffix is zero. By (5) we have Σ min(p_i,1)≥m/(4G).

## Summing the heights

Set x=1/(4G), R=2−x≥7/4. The m numbers a_i=2−min(p_i,1)
have mean at most R and are at least one. Also b'≤a_i b.
For the first m−r factors, the tangent bound for the natural
logarithm gives

    ∏_{i≤m−r} a_i ≤ R^(m−r) exp(r(R−1)/R)
                    ≤ R^m (4 exp(1/2)/7)^r.

Indeed Σ_{i≤m−r}(a_i−R)≤r(R−1). Summing over r=1,...,m and
using H_i≤b_i gives (1) since the geometric series is less than
18 and b₁=log B+C.

## Only shared targets matter

One can replace G throughout (1) by

    G* = (∏_{j:J_j>1} e_j)^(1/m).

Indeed only these primes can have an increment in (5). For unitary
perfect n, if J_j>1 and q_j is odd, at least one earlier block has
paid q_j. This follows by starting with I₁=1 and observing that each
increment divides the corresponding successor. That earlier successor
is ≤X_j by ordering, so it cannot supply X_j in full unless it equals
X_j. Equality at an odd X_j requires the earlier block to be 2^a.
Even in this exceptional case the whole binary output equals X_j,
so at most one such base occurs.

Suppose r counts the odd primes with at least two distinct suppliers.
The contributing bases thus number at most r+2, including two and
the possible exceptional odd base. In fact the exception has exponent
one or is 9. Indeed 2^a=q^e−1, and any odd divisor d>1 of e would
give an odd geometric factor greater than one. For even e the two
powers of two q^(e/2)±1 differ by two, forcing q^(e/2)=3.
Consequently

    (G*)^m ≤ 2 a ∏_{q odd split} e_q.

By the elementary estimate H_i≤b_i≤C 2^(m−1) when B=1,
every exponent is ≤C 2^(m−1). For fixed r this gives

    limsup G* ≤ 2^(r+1),
    limsup (log n)^(1/m) ≤ 2−2^(−r−3).

More generally the base stays strictly below two when the log
of the product of the split odd exponents is O(m). This allows
arbitrarily large powers with a unique supplier. The missing case
is a superlinear sum of log exponents at split targets.

[Checks](check_geometric60.py) exercise the exact integer and
fraction transitions, including the strengthened product bound.
Logarithmic inequalities are tested in floating point. The
[output](check_geometric60.log) is regression evidence only.

## Connection to the finite budget

For unitary perfect n let Y=2^a+1 and use V,H as in
[Reserve57](Reserve57.md), now writing H for the nonseed product.
One has the elementary comparison

    (G*)^m < 4 a² VH.                                            (7)

Indeed a split odd seed q has e_q=ν_q(Y)+k with k≥1. Put
d=ord_q(2)/2. Then d≤(q−1)/2 and d|a with a/d odd. Lifting gives
ν_q(Y)=ν_q(2^d+1)+ν_q(a)≤q−1+ν_q(a). Thus

    e_q ≤ q−1+ν_q(a)+k ≤ q^(k+ν_q(a)).

Multiplication over split seeds costs at most Va. At split
nonseeds e_q≤q^(e_q−1), and these latter powers multiply to
less than 2H by [Repeat58](Repeat58.md). The previous inequality
for G* now gives (7). In particular when log(VH)≤Cm for fixed C,
limsup G*≤2^(2+C) by the elementary height bound on a. The sharper
[AdaptiveForest](AdaptiveForest.md) can be used when the size is
close to 8^a. The split-exponent form of (1) also applies far
outside that regime.
