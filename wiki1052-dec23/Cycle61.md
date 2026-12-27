# An elementary spacing loss on high supplier cycles

Use binary logarithms. Let

    X_i=p_i^{e_i},       0\le i<k,

be distinct odd full prime powers in a unitary perfect number, with
indices read cyclically. Select a positive payment

    p_{i+1}^{h_i}\mid X_i+1,       1\le h_i\le e_{i+1}.

Put

    r_{i+1}=e_{i+1}-h_i,\qquad
    P=\prod_i p_i^{r_i},\qquad
    S_i=(X_i+1)/(2p_{i+1}^{h_i}).

The \(S_i\) are positive integers. The selected cycle need not be
induced, and all other internal and external payments are allowed.

## Product and spacing identities

Multiplication gives the exact identity

    P\prod_i(1+1/X_i)=2^k\prod_i S_i.                            (1)

In particular,

    \log P\ge k\log(3/2)+\sum_i\log S_i,                         (2)

since every \(X_i\ge3\). The left side has the direct supplier
interpretation

    \log P=\sum_i (e_i-h_{i-1})\log p_i.                         (3)

Thus a cycle of selected payments cannot account for all incoming
copies at its vertices.

There is a second bound which is useful when all blocks are high.
If \(X_i\ge Z\), then

    1/P\le\prod_i(1+1/X_i)-1\le \exp(k/Z)-1.                     (4)

Indeed the right side of (1) is a rational number strictly larger
than one, so its numerator minus its displayed denominator \(P\)
is a positive integer. Consequently, when \(Z\ge2k\),

    P\ge Z/(2k),\qquad
    \sum_i(e_i-h_{i-1})\log p_i\ge\log Z-\log(2k).               (5)

This is a rational-spacing loss. It does not depend on primality
distribution, abc, or the other suppliers.

## The extra loss at odd ascents

Suppose \(e_i\) is odd and \(p_{i+1}>p_i\). Then

    X_i+1=(p_i+1)(p_i^{e_i-1}-p_i^{e_i-2}+\cdots-p_i+1),

and the second factor is odd. Since \(p_{i+1}\nmid p_i+1\), the
selected payment cannot remove any factor of \(p_i+1\). Hence

    (p_i+1)/2\mid S_i.                                           (6)

Every directed cycle on distinct bases has at least one ascent.
If all its exponents are odd, (2) therefore strengthens to

    \log P\ge k\log(3/2)
       +\sum_{i:\,p_{i+1}>p_i}\log((p_i+1)/2).                   (7)

For a high odd cycle this forces a large residual incoming product
even when the full powers have similar sizes.

There is also a seed contribution. If \(p_i\mid2^a+1\), the binary
row supplies \(\nu_{p_i}(2^a+1)\) copies which are not part of the
selected odd cycle edge. Therefore

    \prod_{p_i\mid2^a+1}p_i^{\nu_{p_i}(2^a+1)}\mid P.            (8)

Equations (5), (7), and (8) hold simultaneously.

## Scope

The estimate concerns the missing copies relative to one selected
cycle. Other edges between the same vertices may supply those
copies, so \(P\) is not automatically external input unless the
cycle contains all internal payments. This is the remaining
obstruction. Applied to a functional or unary component, however,
\(P\) must enter from outside the cycle and gives a genuine cut
cost. More generally, repeated use of (3) can charge the residual
mass to chords and branching edges.
