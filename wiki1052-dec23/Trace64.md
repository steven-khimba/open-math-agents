# Distributed drops on the upper path

Work under entropy equality and use the upper path of
[HighPath63](HighPath63.md). Heights and payment weights in this
note are divided by \(H=A/2\). Fix a good cut \(h>1\), and list the
path vertices in its directed order as

    v_1,\ldots,v_s,

with limiting heights \(x_i\in[1,2]\). Write \(w_i\) for the
selected payment from \(v_i\) to \(v_{i+1}\).

## Exact total budget for arbitrary drops

The equality analysis gives, in aggregate,

    w_i=\min(x_i,x_{i+1})+o(1).                                  (1)

Here the sum of the errors over the path is \(o(1)\), rather than
merely each error being small. Upward edges leave the unused
grouping term at their sources, downward edges leave it at their
targets, and all these terms are among the nonnegative errors whose
total tends to zero in section 1 of
[EntropyGap](EntropyGap.md).

For the physical row at \(v_i\), write its selected successor as
\(D_{i+1}\) and put

    X_i+1=C_iD_{i+1}.

Equation (1) gives

    \sum_{i<s}\log C_i/H
       =\sum_{i<s}(x_i-x_{i+1})_+ +o(1).                         (2)

This remains true with arbitrarily many drops and with growing path
length.

There is a useful global bound. Balance the set of all vertices on
the path. Its external input is the staircase weight \(2+o(1)\).
Its external full successor output consists of the entire final-row
output, the side multipliers \(C_i\), and an \(o(1)\) discarded
part. The binary factors contained in these multipliers have total
weight \(o(1)\), and the abundance excess of the rows is also
\(o(1)\). Therefore

    x_s+\sum_{i<s}(x_i-x_{i+1})_+\le2+o(1),                       (3)

and in particular

    \sum_{i<s}\log C_i\le(1+o(1))H.                              (4)

Thus distributed drops do not destroy coefficient control. They
replace the \(o(H)\) coefficient budget used for a nearly monotone
path by a sharp \(H+o(H)\) budget.

Equivalently, if

    R=\sum_{i<s}(x_{i+1}-x_i)_+,
    D=\sum_{i<s}(x_i-x_{i+1})_+,

then

    x_1+R=x_s+D,\qquad x_s+D\le2+o(1).                            (5)

The first identity is purely telescopic. The second is the cut
balance.

## Exact extraction

[Layers64](Layers64.md) now constructs an actual return through
the band at each dyadic level. It specifies the relative rates
of the two moving cuts, bounds the total nonlargest inputs on
ordinary band rows, and uses the subset bound to rule out loops.
Its budget proof uses aggregate balance directly. Alternatively,
(1) follows by observing that the total entering weight equals
the starting height plus total rises plus the nonnegative sum
of edge shortfalls, up to discarded internal edges of negligible
total. Starting height plus total rises is at least the peak
height two, exhausting the entering budget.
