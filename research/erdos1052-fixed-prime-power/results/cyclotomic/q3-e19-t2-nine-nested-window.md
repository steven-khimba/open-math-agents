# A wider nine-leaf window for the non-Fermat \(3^{19}\) packet

Let \(R=9034497/8388608\) and assume the ordinary gain lies in
\([R-2^{-128},R)\). For nine leaves, this gives the same candidate menu
as the original seed bound. The high primary-group replay can be used
throughout this window. A tenth-leaf conclusion also requires completing
the remaining exact-nine replays.

Let \(P=143556623544770914273611162510277214207\),
\(M=2^{127}-1\), and \(H=2187\cdot2^{118}-1\). Write \(C(p)\) for
`path_cap(p, 6)`, and let \(E=29\cdot2^{-131}\). The new
retained-eight envelope uses initial deficit \(E\). In addition to the
42,100 tuples already excluded in the bit-126 window, it permits the
same 5,609 tuples as before, ending in \(P\) or \(M\).

## The eighth-leaf cutoff in the wider window

Every forest in the relevant gain intervals has at least two of
47, 53 and 71 as leaves. These spend at least three units of charge,
so a large leaf spends at most nine. In \([2^{129},2^{131})\) the only
label \(2^k3^j-1\) with \(0\le j\le9\) surviving the compositeness tests is
\(H\), of charge seven. The neutral boundary label \(2^{131}-1\)
is composite, with divisor 263.

If the eighth leaf is at least \(2^{131}\), removing its path leaves
a seven-leaf forest in the excluded bit-126 window, since
\[
 E+\frac{2R}{2^{131}-1}<2^{-126}.
\]
If it is \(H\), the retained forest has leaf charge at most five and
gain above \(R-2^{-14}\). The exact path-cap knapsack satisfies
\[
 \operatorname{gain\_cap}(\varnothing,6,5)<1.068863<R-2^{-14},
\]
so the remaining forest cannot exist. The band \([2^{127},2^{129})\)
has no eligible leaf label. Thus \(p_8<2^{127}\) in the wider envelope.
The exact projection gives the same extra 5,609 tuples.

## The ninth-leaf cutoff in the bit-128 window

If \(p_9\ge2^{129}\), removing the ninth path gives deficit at most
\[
 2^{-128}+\frac{2R}{2^{129}-1}<E.
\]
The retained eight-leaf tuple must therefore end in \(P\) or \(M\).
When \(p_9\ge2^{131}\), deleting both largest paths gives deficit below
\(2^{-126}\) in either case. The checker verifies this bound with
\(C(p_8)(1+2/(2^{131}-1))\) as the deleted gain cap.

In the intervening band, \(p_9=H\). The choice \(p_8=P\) spends ten
charge units on those two leaves, and the two compulsory small leaves
spend at least three more. The choice \(p_8=M\) yields deficit below
\(2^{-126}\) after deleting both paths, by the exact bound
\[
 2^{-128}+R\left(1-\frac{1}{C(M)C(H)}\right)<2^{-126}.
\]
The seven-leaf replay excludes the resulting retained window.
This gives \(p_9<2^{129}\), and the band below it again gives
\(p_9<2^{128}\). The original earlier-rank omission bounds also hold
with initial deficit \(2^{-128}\). The widened envelope yields the
same 618 exceptional top pairs and the same four remaining classes.
The relaxed bounds can only add projected tuples. The unchanged
counts therefore verify equality of the menus, including the classes
outside the primary input.

## Conditional tenth-leaf bound

Suppose the exact-nine replay is completed throughout
\([R-2^{-128},R)\). If a packet has \(p_{10}\ge2^{127}\), deleting the
tenth and later paths initially leaves nine leaves with gain above
\(R-2^{-14}\), by the generic tail coefficient \(18+77/30\).
The retained forest therefore spends at least six leaf-charge units
by the same knapsack bound. The tenth leaf consequently has charge
at most six, and the remaining tail coefficient is at most \(9+77/30\).
A tenth leaf at or above the rational cutoff
\[
 1+\frac{R(9+77/30)}{2^{-128}-R16^{-37}}
\]
would then leave nine leaves in the excluded interval. The cutoff is
between \(2^{131}\) and \(2^{132}\). The only labels \(2^b3^j-1\) of
charge \(j\le6\) from \(2^{131}\) through the cutoff have
\((j,b)=(1,130),(2,128),(4,125),(6,122)\). All four fail
the compositeness tests. The only possible label in
\([2^{129},2^{131})\) is \(H\), whose charge is seven. The band
\([2^{127},2^{129})\) has no eligible label. Together these exclusions
give the conditional bound \(p_{10}<2^{127}\).

## Reproduction

```sh
python3 check_q3_e19_t2_prime_leaves.py --nine-nested128 47,53,71,127 > 127.nested.in
python3 check_q3_e19_t2_prime_leaves.py --nine-input 47,53,71,127 > 127.in
cmp 127.nested.in 127.in
```

The primary input has 22,258 groups and 106,128 tuples. Both input
forms have SHA-256
`b72c4d8ee2b625cc494e5e1b6debe5499439763e2ff7b307f8c75ef2a45252e4`.
The four remaining classes total 155,608 tuples.
