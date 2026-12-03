"""Exact interval certificate for both signed divisor shifts at e=556."""

from fractions import Fraction
from math import isqrt


EXPONENT = 556
COEFFICIENTS = (1, 2, 5, 14, 42)


def ceiling_cube(n):
    lower = 0
    upper = 1 << (n.bit_length()//3+2)
    while lower+1 < upper:
        middle = (lower+upper)//2
        if middle**3 >= n:
            upper = middle
        else:
            lower = middle
    return upper


def polynomial_residuals():
    result = {}
    for degree in range(1, len(COEFFICIENTS)):
        polynomial = COEFFICIENTS[:degree+1]
        residual = [0]*(2*degree+3)
        residual[0] = 1
        for i, coefficient in enumerate(polynomial):
            residual[i] -= coefficient
            residual[i+1] += 2*coefficient
            for k, other in enumerate(polynomial):
                residual[i+k+2] += coefficient*other
        assert not any(residual[:degree+1]) and all(c >= 0 for c in residual[degree+1:])
        top = residual[-1]
        valuation = 0
        while top % 5 == 0:
            valuation += 1
            top //= 5
        result[degree] = sum(residual), valuation
    return result


def dominant_case(power, x, y):
    upper_k = isqrt(5*power)
    lower_k = ceiling_cube((x+1)//2)
    upper_l = (5*power)//lower_k**2
    upper_m = (upper_l**2+upper_k**3)//x
    if 2*upper_l+upper_m < y:
        return 'first divisibility'
    cube_lower = x*(y-2*upper_l)-upper_l**2
    assert cube_lower > 0
    lower_k = max(lower_k, ceiling_cube(cube_lower))
    upper_l = (5*power)//lower_k**2
    upper_m = (upper_l**2+upper_k**3)//x
    upper_n = (2*upper_l+upper_m)//y
    assert upper_n**3+upper_l**7 < power
    return 'second divisibility'


def smaller_cube(a, b, power, y):
    residuals = polynomial_residuals()
    upper_k = isqrt(isqrt((50*power)//y))
    count = [0]*len(COEFFICIENTS)
    lower = 1
    while lower <= upper_k:
        upper = min(2*lower-1, upper_k)
        degrees = []
        for degree, (size, valuation) in residuals.items():
            if a < degree*b or b <= valuation or 2*a == 2*degree*b-valuation:
                continue
            polynomial = size*Fraction(5)**(a-(degree+1)*b)/lower**2
            perturbation = Fraction(upper**(2*degree+3), 5**(a+2*b))
            if 2*(polynomial+perturbation) < 1:
                degrees.append(degree)
        assert degrees, (a, b, lower, upper)
        count[min(degrees)] += 1
        lower = upper+1
    return upper_k, count[1:]


def main():
    for j in range(145, 150):
        r = EXPONENT-3*j
        a = 2*r-j
        b = j-r
        assert a >= b >= 2
        x = 5**r
        y = 5**b
        power = 5**a
        dominant = dominant_case(power, x, y)
        upper_k, count = smaller_cube(a, b, power, y)
        print(j, 'dominant cube:', dominant, '; smaller cube K ≤', upper_k,
              '; intervals by polynomial degree', count)


if __name__ == '__main__':
    main()
