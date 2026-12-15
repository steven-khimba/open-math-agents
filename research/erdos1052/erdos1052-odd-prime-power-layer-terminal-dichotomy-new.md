# Odd prime-power layers: the terminal Mersenne alternative

This note extends the physical primitive-layer count in
[`erdos1052-prime-power-layer-nonreturn-dichotomy-new.md`](erdos1052-prime-power-layer-nonreturn-dichotomy-new.md)
to an odd exponent. The extension needs a genuine extra case: a simple
primitive root may now be a Mersenne terminal. Its full dyadic cost gives a
quantitative replacement for the missing child. The result is a local
tradeoff, not a uniform bound for the binary exponent.

Let `p^e` be a repeated odd row in a unitary perfect number, suppose that `e`
is odd, and put

\[
 k=v_p(e)\ge1.                                             \tag{1}
\]

Let `G` be the complete compressed group of this source. As in the even
case, write

\[
 H=e-V_{p,p}>0                                             \tag{2}
\]

for the valuation entering the source column from outside `G`, and let `O_G`
be the odd product, with valuation multiplicity, which `G` sends to repeated
bases different from `p`. The established group-size estimate is

\[
 e<3H\frac{p^H}{O_G}.                                     \tag{3}
\]

## The odd primitive layers

For `1<=j<=k` put `d_j=p^j`. Since `e/d_j` is odd,
`p^{d_j}+1` divides `p^e+1`. Bang--Zsigmondy applied to
`p^{2d_j}-1` supplies a prime `r_j` such that

\[
 \operatorname{ord}_{r_j}(p)=2p^j,
 \qquad r_j\mid p^{p^j}+1\mid p^e+1.                     \tag{4}
\]

There is no exceptional case. Here `2p^j>=6`; the index-two exception is
irrelevant, while the index-six exception is the base-two pair, not the odd
base `p`. Different `j` give different orders and hence different primes.
Moreover

\[
 r_j\equiv1\pmod {2p^j},
 \qquad r_j>2p^j.                                        \tag{5}
\]

In particular `r_j=1 mod p`, so for every positive integer `f`,

\[
 r_j^f+1\equiv2\pmod p.                                  \tag{6}
\]

Thus none of these physical rows can return any valuation to `p`, regardless
of its final exponent.

Unlike the even-exponent case, (5) does not force `r_j=1 mod 4`. A simple
row can therefore be terminal. This really occurs in the local arithmetic:
for `p=e=3`, the primitive root is `r_1=7` and `7+1=2^3`. This example is
not asserted to extend to a unitary perfect number; it shows why the terminal
case cannot be discarded from the local argument.

## The five-way physical count

Among the `k` primitive roots, let

* `R` be the number whose physical rows are repeated;
* `T` be the number whose physical rows are simple terminals;
* `Y` be the number of the remaining simple roots which have at least one
  immediate repeated odd successor.

For each of the other `k-R-T-Y` roots choose one immediate simple child. The
chosen children are distinct. Indeed, a simple physical column has total
incoming valuation one, whereas two chosen parents would give it two incoming
occurrences. A chosen child is also distinct from every `r_i`: the source
already supplies `r_i`, so the additional child occurrence would make its
physical row repeated, contrary to the child's being simple.

Put `c_0=v_2(p+1)`. Since `e` is odd, this is the exact dyadic cost of the
source row. If a terminal root has index `j`, write

\[
 r_j+1=2^{c_j}.                                          \tag{7}
\]

Every nonterminal root costs at least one, every selected child costs at
least one, and a terminal root costs exactly `c_j`. The global odd-row
dyadic budget therefore gives

\[
\boxed{
 a\ge c_0-1+2k-R-T-Y+
       \sum_{j\in\mathcal T}(c_j-1),
}                                                        \tag{8}
\]

where `a=v_2(N)` and `\mathcal T` is the set of terminal indices. The
`-T` records the missing selected child, while `c_j-1` restores the terminal
root's cost above the unit already counted for every primitive root.

The output count is unchanged except that terminals contribute no odd child.
Every repeated `r_j` contributes its direct occurrence to `O_G`. For each of
the `Y` roots choose one immediate repeated-child occurrence. Such a child
is not `p`, by (5), and hence is an output counted by `O_G`. The occurrences
remain distinct with valuation multiplicity even if several hit the same
repeated base, or if a child base is itself a repeated primitive root.
Consequently

\[
 O_G\ge3^Y\prod_{j:\ r_j\ {\rm repeated}}r_j
 >3^Y2^R p^{R(R+1)/2}.                                  \tag{9}
\]

The final inequality minimises the sum of the `R` selected indices. Since
`e>=p^k`, combining (3) and (9) yields

\[
\boxed{
 k+\frac{R(R+1)}2+Y\log_p3
 <H+\log_p(3H)-R\log_p2.
}                                                        \tag{10}
\]

Thus an odd exponent has the same non-return and repeated-export burden as
the even exponent, with a terminal Mersenne alternative in its dyadic count.

## Terminal roots have large, lifted costs

Equation (5) and the terminal identity (7) imply

\[
 2^{c_j}-1>2p^j,
 \qquad c_j-1>j\log_2p.                                 \tag{11}
\]

Therefore, for `T` terminal indices,

\[
 \sum_{j\in\mathcal T}(c_j-1)
 >\frac{T(T+1)}2\log_2p.                                \tag{12}
\]

There is also a prime-power order strengthening. From (5) and (7),

\[
 p^j\mid2^{c_j-1}-1,
 \qquad \operatorname{ord}_{p^j}(2)\mid c_j-1.           \tag{13}
\]

Let

\[
 d=\operatorname{ord}_p(2),
 \qquad w=v_p(2^d-1).
\]

Odd-prime lifting gives

\[
 \operatorname{ord}_{p^j}(2)
   =d p^{\max(0,j-w)}.                                   \tag{14}
\]

Since the right side is nondecreasing in `j`, (13) gives the aggregate bound

\[
 \sum_{j\in\mathcal T}(c_j-1)
 \ge d\sum_{j=1}^{T}p^{\max(0,j-w)}.                    \tag{15}
\]

For `T>w`, the right side is

\[
 d\left(w+\frac{p(p^{T-w}-1)}{p-1}\right),              \tag{16}
\]

while for `T<=w` it is `dT`. Equations (12) and (15) are alternative lower
bounds for the same cost and should not be added together. Inserting the
stronger one in (8) quantifies the terminal escape: many terminals cost at
least quadratically in `T`, and after the lifting threshold `w` they cost
exponentially in `T` for fixed `p` and `w`.

Because `r_j` is a Mersenne prime, `c_j` is itself prime; the distinct `r_j`
also give distinct `c_j`. These facts are compatible with, but not needed
for, (12)--(16).

## Scope of the result

The conclusion remains conditional on `p|e`. It still permits `k`, `H`,
`a`, and the lifting threshold `w` to grow together. For example, roots can
be simple nonterminal rows with distinct simple children, leaving
`R=T=Y=0`, in which case (8) gives only

\[
 a\ge c_0-1+2k.
\]

Alternatively terminal roots can absorb their obstruction in the binary
budget. The order-lifting bound makes that alternative expensive for a
fixed source base, but supplies no uniform control when the base and its
Wieferich threshold vary. No uniform bound for `a` follows from this note.
