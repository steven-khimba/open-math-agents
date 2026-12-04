# A height bound using only upward odd suppliers

Let $N$ be unitary perfect with $a=v_2(N)$ and binary
seed $S=2^a+1$. The vertices below are full odd prime
powers. Call a row an upward supplier if its successor
pays at least one odd prime whose full row is strictly
larger than the supplier. Let $h$ count these physical
supplier rows. Then
$$
 \max_{x\text{ odd row}}x
 < \bigl((a+1)(2^a+2)\bigr)^{2^h}.
$$
An upward receiver is necessarily genuinely split: a
whole odd primary dividing $x+1$ is at most $(x+1)/2$.
Thus $h$ is at most the number of split-payment
incidences, even when an upward supplier pays several
such receivers. This is a refinement by the order of
the full row sizes of the
[sorted-payment bound in V-sion-V's note #1233573](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1233572).

## Exact threshold inequality

For a real $t$ with at least one row at or above $t$, let
$J_t$ consist of all those rows. Let $I_t$ be the odd
product supplied to $J_t$ by the binary row and by rows
strictly below $t$. With $C_t$ the dyadic cost of $J_t$
and $O_t$ its odd output to the other rows, its abundance
is exactly $2^{C_t}O_t/I_t$ by the
[physical-cut identity](erdos1052-cut-integer-gap.md).
Because $2^{C_t}O_t-I_t$ is a positive integer,
$$
 \frac1{I_t+1}\le\log(1+1/I_t)
 \le\sum_{x\in J_t}\log(1+1/x)
 <\frac{|J_t|}{t}.
$$
In particular
$$
 t<|J_t|(I_t+1).
 \tag{1}
$$
This version bounds the height by the input to the
cut, which is the direction needed below.

Write $P(x)$ for the product of odd factors paid by a
row $x$ to strictly larger full rows, with multiplicity.
Then $P(x)<x$ since the entire odd part of $x+1$ is
at most $(x+1)/2$. Every odd payment into $J_t$ from
below the cut is an upward payment, so
$$
 I_t\le S\prod_{x<t,\ P(x)>1}P(x).
$$
If the upward suppliers in increasing order are
$x_1,\ldots,x_h$, put $B=(a+1)(S+1)$. Applying (1) at
$x_i$ gives $x_i<B\prod_{j<i} x_j$, using the dyadic
budget $|J_t|\le a+1$. Inductively
$x_i<B^{2^{i-1}}$. Applying the same inequality at a
largest row gives the claimed bound, regardless of
whether that row is itself an upward supplier.
In particular $\log N=O(2^h a^2)$ with an absolute
implied constant.

## Starting from a known lower prefix

Fix a cutoff $Y$. Let $S_{>Y}$ be the part of the binary
seed supported on rows above $Y$, and let $P_Y$ be the
product of odd valuations sent from rows at most $Y$
to rows above $Y$. Because it counts only payments
crossing this specific cut, $P_Y$ can be much smaller
than the total upward output of the prefix. For $t>Y$,
$$
 I_t\le S_{>Y}P_Y\prod_{Y<x<t,\ P(x)>1}P(x).
$$
In the height bound above, one can therefore replace
$B$ by $(a+1)(S_{>Y}P_Y+1)$ and $h$ by the number of
upward suppliers strictly above $Y$, to bound every
row above $Y$. In particular, if
$$
 Y\ge (a+1)(S_{>Y}P_Y+1),
$$
there can be no row above $Y$. Otherwise the least
such row would contradict (1), with all its external
input already accounted for at the cutoff $Y$.
One can also replace $a+1$ by the remaining dyadic
budget $a+1-\sum_{x\le Y}v_2(x+1)$, since that bounds
$|J_t|$ for every $t>Y$.

In the five known examples, the upward supplier
counts in increasing order of $N$ are $0,0,1,0,3$.
For 90 the sole upward supplier is 5, which pays into
the row 9. In Wall's number they are $19,79,109$,
all supplying the row 625. The argument still leaves
both the binary exponent and the number of upward
suppliers unrestricted.
