# An even primitive layer can realise the three-unit forest charge

The deep simple-forest lemma proves that a nonterminal primitive root which
does not export to a repeated base other than its source costs at least three
dyadic units together with its simple descendants. This note gives an exact
physical local fragment attaining three even when the root comes from an
even-exponent primitive layer. Thus the coefficient three cannot be improved
from primitive order and local column capacity alone.

This is not a unitary perfect number or a global completion. The source
successor has undisplayed factors, and most of the source column remains to
be supplied from outside the fragment.

## The exact fragment

Put

\[
 p=13,\qquad \alpha=2,\qquad \beta=8,
\]

and define

\[
 x=2p^\alpha-1=337,
 \qquad
 y=2p^\beta-1=1,631,461,441,
\]

\[
 r=2xy-1=1,099,605,011,233.                           \tag{1}
\]

All three of `x,y,r` are prime. Their exact successor factorizations are

\[
 r+1=2xy,
 \qquad x+1=2p^2,
 \qquad y+1=2p^8.                                    \tag{2}
\]

Consequently, if the physical rows at `r,x,y` are simple, they form the
fork

\[
 r\longrightarrow\{x,y\},
 \qquad x\longrightarrow p^2,
 \qquad y\longrightarrow p^8.                       \tag{3}
\]

Every row in (3) has exact dyadic cost one. The complete displayed forest
therefore has cost three, has no repeated endpoint other than `p`, and
returns ten copies to the source column.

## The root is an even-layer primitive recipient

The exact multiplicative order is

\[
 \operatorname{ord}_r(13)
 =45,816,875,468
 =2^2\cdot7\cdot13^2\cdot229\cdot42,281.             \tag{4}
\]

Set

\[
 t=1,
 \qquad
 d=7\cdot13^2\cdot229\cdot42,281=11,454,218,867,
\]

\[
 e=2^t d=22,908,437,734.                              \tag{5}
\]

Then (4) says

\[
 \operatorname{ord}_r(13)=2^{t+1}d=2e,
 \qquad r\mid13^e+1.                                 \tag{6}
\]

Writing

\[
 e=2^t p^k n,qquad
 k=2,qquad n=7\cdot229\cdot42,281=67,776,443,
\]

shows that `d=p^2 n` belongs to the all-divisor index set
`{p^j u:1<=j<=k, u|n}`. Thus `r` is precisely a primitive recipient from an
even exponent layer covered by the all-divisor non-return theorem, not just
an arbitrary prime congruent to one modulo `p`. In particular its order is
divisible by `4p`.

The incoming valuation at the proposed simple root is exactly one:

\[
 v_r(13^e+1)=1.                                      \tag{7}
\]

There is also no hidden direct source collision with either proposed simple
child:

\[
 13^e\not\equiv-1\pmod x,
 \qquad
 13^e\not\equiv-1\pmod y.                            \tag{8}
\]

Indeed `ord_x(13)=21`, while
`ord_y(13)=38,844,320`; direct modular evaluation verifies (8). Therefore
the displayed source occurrence fills the `r` column once, the `r` row fills
the `x` and `y` columns once each, and the two child rows contribute exactly
`2+8=10` copies to the repeated `p` column. Since `10<e`, the displayed
return does not overfill that column.

## Scope

Equations (1)--(8) give a capacity-compatible physical local forest with
the exact primitive order, source valuation, successor factorizations,
simple-column uniqueness and dyadic costs required by the even-layer
setting. They show that the lower bound three in the deep-forest lemma is
locally sharp after imposing those conditions.

The fragment does not assign rows to the other prime factors of `13^e+1`,
does not supply the remaining `e-10` copies of the 13-column, and does not
satisfy a global abundance equation. It therefore neither constructs a
unitary perfect number nor proves that the three-unit shape survives a full
completion. Any stronger universal forest charge would have to use one of
those omitted global constraints rather than primitive order or the local
columns alone.

[`erdos1052-even-primitive-cost-three-witness-replay.py`](erdos1052-even-primitive-cost-three-witness-replay.py)
checks every primality, factorisation, order, valuation, collision and
capacity assertion above using exact integer arithmetic and modular powers.
