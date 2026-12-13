# A restriction on the residual case of #228887

Let n be unitary perfect, a = v₂(n) positive, s = 2^a+1 and u = n/(2^a s).
Write Q for the prime support of u, k = |Q|, and r for the number of odd
prime bases of n outside Q. Put X_p = p^v_p(n), t_p = v₂(X_p+1) and
d_p = (X_p+1)/2^t_p for each odd base p.

For fixed k ≥ 1 and a tending to infinity, necessarily

    r = O_k(a^((k−1)/k)),
    max_{q in Q} t_q ≥ (a+1−2r)/k.

In particular k = 3 forces r = O(a^(2/3)). The large valuation comes
from a base absent from the seed. This is a necessary condition only.

## Proof

Multiplicativity of the unitary divisor sum gives

    ∏ (X_p+1) = 2^(a+1) u,    ∏ d_p = u,    ∑ t_p = a+1.

A prime p dividing s cannot be 7 modulo 8. Indeed 2 would be a
quadratic residue of odd order modulo p, contrary to 2^a = −1.
Thus t_p ≤ 2 on the seed (even powers give t_p = 1, odd powers
preserve the valuation of p+1). For p outside Q, X_p divides s
with the full p-adic multiplicity. Consequently

    ∏_{p outside Q} d_p ≤ ∏_{p outside Q} X_p ≤ s,

since (X_p+1)/2 ≤ X_p. Each d_p is a monomial in Q. At most two
outside bases can give the same monomial, since t_p has two choices
and X_p determines p. Also (r+1)! ≤ s, by distinctness of the X_p.
Thus r = o(a), and the sum of the t_q over Q is at least a+1−2r.

Choose q in Q maximising t_q. For a sufficiently large at fixed k,
t_q ≥ 3 and q ≥ 2^t_q−1, since the exponent must be odd and
v₂(q+1) = t_q. In particular q is 7 modulo 8 and absent from s.
At most (a+1)/(t_q−1) outside monomials contain q, by the product
bound above. This is O_k(1). For the rest, the monomials of total
degree below an integer L ≥ 1 number at most L^(k−1), by bounding
each exponent separately. At most (a+1)/L have degree at least L
since each is then at least 2^L. Hence whenever t_q ≥ 3,

    r ≤ floor(a/(t_q−1)) + 2 L^(k−1) + floor(a/L).

The floors use s < 2^(a+1). Take L = ceil(a^(1/k)).

## A sharper alternative

If h distinct bases have t_q ≥ T ≥ 3 then the same proof removes
all h coordinates at once. The total number of outside monomials
using any of them is at most floor(a/(T−1)), with no factor h,
by multiplying those monomials. Thus

    r ≤ floor(a/(T−1)) + 2 L^(k−h) + floor(a/L).

If h = k, at most two further monomials occur (both equal to 1).
For fixed k and T proportional to a this would bound the total
number of prime factors, so the known bounded-support finiteness
theorem rules out an infinite family in that case. The unresolved
case allows some t_q to stay small while others grow, or k to grow.
No uniform bound on a follows.

Upstream context: https://github.com/lefttosolve2/open-math-agents/pull/228887
