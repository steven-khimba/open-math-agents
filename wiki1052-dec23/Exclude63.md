# Exclusion of the physical doubling cycle in entropy equality

Suppose A/a→∞ and E/A→2 in [Entropy](Entropy.md). There is **no**
sequence of physical cycles satisfying the four size conditions
at the start of [Fork63](Fork63.md), even with growing length.
This uses section 1 of EntropyGap only. It does not show that
every equality sequence has such a cycle.

## The first matched path

Use [Fork63](Fork63.md) and [Matching63](Matching63.md). Only
the first matched scale t=1/4 is needed. Let r_* and z_* be its
individual incoming and outgoing payments. Take the appended
multiplier into account on the G side. Write

    W=W_1=P Q L I I_1/r_*,    V_*=V_1=(V M/y_d) M_1/z_*,
    E_*=V_*−W.

Here I_1 and M_1 denote the two products along the matched path
in Matching63, unrelated to the partial products in Fork63.
Both W and V_* have log tH+o(H), and E_* is positive of log o(H).

Truncate the two expansions of Fork63 immediately before their
respective jumps of size t. Denote the truncated values **including**
the outer multipliers T′ and K I L by a_0/N and b_0/J, using
the full prefix products for N,J. For the appended jump use all
of G. Put p=lim log N/H, b=lim log J/H after extraction.
The remaining mass apart from the jump on either side is t, so
p,b≤t. Both are positive by the no-first-jump result in Fork63.
At least one equals t by (3) there. Moreover

    0 < |Z| = |a_0 J − b_0 N| ≤ 2^o(H).                     (1)

Indeed the denominators have opposite parity with the G numerator
odd. Multiply the tail estimates and (2) in Fork63 by N J.
The exponents in H units are at most b−t, p−t and p+b−2t,
all nonpositive.

## The divisibility that removes one denominator

Exactly N divides W. The only omitted large input from P Q
is r_*, which occurs in the jump itself, outside N. Similarly
J divides V_* since V M/y_d equals the product of all path
multipliers including the appended one, times ∏_{i<k} C_i,
and z_* is a factor of the jump outside J.

If b=t then V_*=J f with log f=o(H). Multiply (1)'s signed
identity by f and reduce modulo N. Since V_*=W+E_* this gives

    a_0 E_* ≡ f Z   (mod N).

Thus a_0/N is within 2^(−pH+o(H)) of a rational of log height
o(H). Explicitly the rational is ((a_0 E_*−f Z)/N)/E_*,
and the numerator before division by E_* is of log absolute
size o(H) or zero, by the subexponential bounds on the sum.

If p=t then W=N g with log g=o(H). Reducing g Z modulo J gives

    b_0 E_* ≡ g Z   (mod J),

and the same assertion holds for b_0/J with b replacing p.
Either way one prefix of positive limiting log length is within
the reciprocal of its denominator, up to 2^o(H), of a rational
of log height o(H).

## A positive series cannot have this approximation

Write D for this prefix denominator, h=lim log D/H>0, and θ for
the small rational. Inside the prefix there are at least two
jumps with weights bounded below. Otherwise, by the vanishing
tail property, a single jump would carry h and have negligible
preceding mass, impossible by Fork63. Extract two such jumps
in order. Let the first have size w>0 with preceding product d
and log d/H→l. The second ensures l+w<h.

Let R be the partial value immediately before the first jump,
including the same outer multiplier. Its denominator divides d.
The difference between the prefix value and R is positive and
has log divided by H tending to −l−w. Indeed its first term
alone has that size and the whole remaining sum satisfies the
matching upper bound, since all its numerators have log o(H)
and all its denominators contain the product through the jump.
The possible appended jump is outside the truncated G prefix.
The approximation error to θ is exponentially smaller. Thus

    0 < |θ−R| = 2^(−(l+w)H+o(H)).

Rational separation gives |θ−R|≥2^(−lH−o(H)), a contradiction.
