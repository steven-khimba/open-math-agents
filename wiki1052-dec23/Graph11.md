# A first-moment bound for square rows with arbitrary splitting

Let n be unitary perfect. Write X_p=p^e_p for the full power at an
odd prime and Y=2^a+1. Put

    S = Σ_{e_q=2} q²,
    B = Σ_{e_q=2, q|Y} q²,
    O = Σ_{e_p odd} ((X_p+1)/2)²,
    E = Σ_{e_p even, e_p≥4} X_p.

Then, unconditionally,

    S ≤ 20(B+O) + 19E.                                            (1)

Thus if the odd part is cubefree and most of its square-row mass
is off the binary output, simple primes must pay a comparable
second moment. For example B≤S/40 forces Σ_{simple p} p² ≥ 9S/160
in this case. No upper bound on the number of split primes is used.
The bound concerns size, not count. A single very large simple
prime can satisfy the condition.

## Distribution of the cost of q²

Charge binary targets to B. Of the rest, charge each target with
an odd-exponent supplier to one such supplier p. Their product
divides (X_p+1)/2, so the sum of their squares is at most
((X_p+1)/2)², using u²+v²≤(uv)² for integers u,v≥2.

Every remaining q receives precisely two copies from odd squares.
If x² supplies both, charge it q². Otherwise let x²,y² be the two
suppliers. Then x,y are distinct odd positive integers and

    x+y ≥ 2q.

Indeed modulo q they are equal or opposite, by subtracting the
two congruences of squares. Either the nonzero difference or the
sum is an even multiple of q. Charge the row x² the amount

    q² x²/(x²+y²)

and y² the rest by symmetry. Each charge is at most q² and at
most x²/2 for the row x², by convexity. For a single supplier the
charge is at most (x²+1)/2 instead.

## Capacity at a supplier

The total charge at x² is at most 19x²/20. It suffices to check
x≥11 first. The product of the distinct charged primes divides
(x²+1)/2 ≤ 0.505x². Every such prime is at least 5, since −1 is
a square modulo it.

For one target the result follows immediately. For h≥3 targets,
the second largest v satisfies v²≤0.505x²/5^(h−2), by the
product bound. Thus the total charge is at most

    0.505x² (1 + (h−1)/5^(h−2)) ≤ 0.707x².

For two targets, if the smaller is at most 0.65x their combined
charge is at most (0.505+0.65²)x². Otherwise both targets q satisfy

    0.65x < q ≤ (0.505/0.65)x < 0.78x.

Neither is supplied in full, since the product with one extra
copy would exceed 0.505x². For each of them y≥2q−x>0, so its
charge divided by x² is at most

    q²/(x²+(2q−x)²) = 1/(2+2(x/q−1)²) < 0.47.

Finally for x=3,5,7,9 the odd parts (x²+1)/2 are 5,13,25,41,
respectively. Only one distinct target is possible at each, and
the single-target bound suffices.

Summing gives S≤B+O+0.95(S+E), proving (1). For simple rows
((p+1)/2)²≤4p²/9, giving the stated consequence.

## A tail version

For any real T≥3 keep only q≥T in S and B. In O retain rows
with (X_p+1)/2≥T. In E retain x² with x≥T, **and add** the
sum of all odd even-exponent X_p=x² with x<T that pay one of
the retained square targets. The same proof gives (1) with
these changes. In fact each added row pays at most one such q,
so its coefficient 19 may be replaced by 10 by the split charge
bound. A full q² is impossible there.

The odd-exponent term includes cubes and higher powers. The binary
term may also be large. Removing both obstructions or obtaining a
count bound in the unrestricted case remains open.

## Finite controls

Exact rational arithmetic checked the local charge bound for the
9,999 odd x from 3 through 19,999, allowing even composite x.
For each prime factor q of (x²+1)/2 use the smallest positive
odd y distinct from x congruent to ±x modulo q. This is the
smaller positive residue of ±x modulo 2q, replaced by 2q−x if
that minimum equals x. Use the larger of the split charge and
q² whenever q² divides (x²+1)/2. Sum independently over all q.
The largest resulting ratio to x² was
89330399822381/104657128241905 at x=4179. Inequality (1) was
also checked on the five standard examples. Only 90 has a nonzero
S among them, with S=B=9.
