# The excess over the largest individual input must be spread out

Use binary logs. Let n be unitary perfect. Write X_v for the full
power at each prime, P(v,q) for the q-part of X_v+1, and

    B_q = log(X_q / max_v P(v,q))        (q odd).

This is zero precisely at a prime with one supplier. In particular
one huge payment to an otherwise lightly supplied prime contributes
only the log of the other inputs.

Take any p dividing n under [the hypotheses of RectangleCancellation](RectangleCancellation.md):
with X_p=p^e, e=ku for u odd and k a power of two, T=τ(u), h=log T
tending to infinity,

    G=ku/rad(u)=T^o(1),    log p=T^o(1),    log(3+e log p)≤h^C,

and at least δh primes of exponent one in u are ≤U=T^o(1), with
C and δ>0 fixed. For any fixed number of odd primes S, including
p if odd, with no bound on their sizes,

    ∑_{q odd outside S} B_q ≥ (1−o(1)) T log T.                   (1)

This allows S to include the largest values of B_q. The result also
holds with |S|=o(h/log h) when G, U and log p are bounded by fixed
powers of h. No condition on the number of unselected components
is needed. No abc or logarithmic forms input is used.

For example, if the exponent of 2 is the product of the first w
odd primes, then after deleting the largest o(w/log w) entries,
the remaining excess still totals at least (1−o(1)) w 2^w bits.

## Forest and accounting

Designate 2 and S as origins. For every other prime q select at most
one incoming payment greater than one, of value M_q, with M_q=1 if
absent. In (1) we may replace the maximum by M_q. Write Q=∏ X_q/M_q
over these q. Follow selected arrows from each origin until no more
are available. Selected children are always outside the origins,
and uniqueness of the chosen parent keeps the reached trees
disjoint and acyclic. Some rows may never be reached.

Partition the initial payments at p by their first indices d|u and
pass indices down the trees, as in RectangleCancellation. Include
direct payments to the origins, with the binary part in index 1
at odd p. Within layer d write

* A for the abundance of the reached interior vertices,
* J for their product of X_q/M_q,
* v for all unused payments to nonorigins from those vertices
  and from the initial payment group at p,
* Z for the product paid to origins by the same rows and group.

Each unused payment contributes at most once to the product of v.
It can also contribute to J at its receiving vertex, even in a
different layer. Consequently, separately,

    ∏ v | Q,                    ∏ J | Q.                         (2)

These identities remain true when multiplying over all origins.
In a layer left after the correction exclusions, cancellation of the
selected edges gives, in the notation of RectangleCancellation,

    A f = D v Z / (J p^N).                                        (3)

This includes all extra inputs to roots, even from unreached rows.
If J≤T^K for fixed K, the exponents in Z are O_K(1+e log p),
since Z≤2J(p^e+1) and log T≤log e. Here the case e=1 is
irrelevant to the asymptotic assertion.

## A local estimate with two different costs

For fixed K≥1 and 0<η<1, only o(T) indices can have both

    v≤T^(1−η),                  J≤T^K.                            (4)

Indeed the entire rectangle cancellation argument applies to
(3), with rational coefficient Dv/J of log height at most
log G+(K+1)h. This change only affects a constant in the final
rational lower bound. For completeness, on any rectangle of
eligible indices the first nonzero term is still determined by
the cyclotomic factors f, and the same vector count cancels
all powers in Z and p^N.

The other change is terminal localisation. Following one selected
child per nonterminal produces disjoint paths. An edge to y from x
satisfies X_x ≥ (3/2) X_y/(X_y/M_y) since M_y is odd and at least
three. The reciprocal sum along each path ending at a terminal of
value X is at most 3J/X, by geometric summation backwards.
Every terminal has X+1 equal to a divisor of v times a product
supported on the origins. Thus in the terminal tail estimate of
RectangleCancellation we lose a factor at most T^K. This is
absorbed by W≫h. The count of terminal values involves v alone.
It costs o(T) for (4), proving the claim. For |S|=o(h/log h)
use the moving-destination version with a=1 and W polynomial
in h. The exponent tuples still number T^o(1).

## Removing the charge for extra inputs

For all but o(T) indices, (4) gives

    log v + (log J)/K ≥ (1−η) log T.

By (2) the sum of the left sides is at most (1+1/K) log Q.
First let T grow, then let η decrease to zero and K increase
without bound. This proves (1) with coefficient one, despite
the possible double counting of an unused payment.

For finitely many qualifying origins in the same choice of 2 and S,
the right sides of (1) can be **added** by summing the same local
inequalities before using (2). For instance this applies to any
fixed number of qualifying primes after excluding all their own
inputs. Take the minimum T tending to infinity and uniform fixed
hypothesis constants. For the growing-set variant the bound on
|S| is required at each qualifying origin.

## Scope of verification

[Exact tests](check_rectangle_inputs.py) enumerate choices of
origins and incoming edges on the five known examples, including
omitted edges. They check the two divisibilities, exact balance
before removing the correction, and terminal support
([output](rectangle_inputs.log)). The argument for (1) is written.
The hypotheses do not cover a large prime exponent, a power of
two, or arbitrary exponents supported on very few primes. There
is no established upper bound contradicting (1) in general.
