"""Exact divisor square-shift certificate at e=556, using only small integer intervals."""

from fractions import Fraction
from math import comb, isqrt


EXPONENT = 556


def polynomial_remainder(degree):
    p = [comb(2*(n+1), n+1)//(n+2) for n in range(degree+1)]
    assert sum(Fraction(c, 25**i) for i, c in enumerate(p)) < 2
    residual = [0]*(2*degree+3)
    residual[0] = 1
    for n, coefficient in enumerate(p):
        residual[n] -= coefficient
        residual[n+1] += 2*coefficient
        for k, other in enumerate(p):
            residual[n+k+2] += coefficient*other
    assert not any(residual[:degree+1]) and all(c >= 0 for c in residual[degree+1:])
    return sum(Fraction(c, 25**i) for i, c in enumerate(residual[degree+1:]))


def exclude(valuation):
    a = 2*EXPONENT-3*valuation
    b = 2*valuation-EXPONENT
    assert a >= b >= 2 and 5**b > 10
    x = 5**(a+b)
    t = 5**valuation
    maximum = isqrt(isqrt(50*5**(a-b)))
    constants = {n: polynomial_remainder(n) for n in range(1, a//b+1)}

    def cover(lower, upper):
        for degree, coefficient in constants.items():
            polynomial = coefficient*Fraction(5)**(a-(degree+1)*b)/lower**2
            perturbation = Fraction(upper**(2*degree+2), 5**(a+2*b))
            if 2*(polynomial+perturbation) < 1:
                return 1, 0
        if lower < upper:
            middle = (lower+upper)//2
            left, left_exact = cover(lower, middle)
            right, right_exact = cover(middle+1, upper)
            return left+right, left_exact+right_exact
        assert lower <= 2
        linear = 2*x-t*lower**2
        discriminant = linear**2-4*(x*x+lower**2)
        assert discriminant < 0 or isqrt(discriminant)**2 != discriminant
        return 0, 1

    intervals = exact = 0
    lower = 1
    while lower <= maximum:
        upper = min(2*lower-1, maximum)
        covered, checked = cover(lower, upper)
        intervals += covered
        exact += checked
        lower = upper+1
    return intervals, exact


if __name__ == '__main__':
    overall_intervals = overall_exact = 0
    for j in range(301, 325):
        intervals, exact = exclude(j)
        print(j, 'polynomial intervals', intervals, 'exact singleton discriminants', exact)
        overall_intervals += intervals
        overall_exact += exact
    print('Totals', overall_intervals, overall_exact)
    assert overall_exact == 2
