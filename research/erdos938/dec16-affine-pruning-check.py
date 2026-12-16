"""Audit the affine reciprocity filter by exhaustive coefficient-pair checks."""
from random import Random

P = 23


def reciprocal_residual(a_degree, b_degree, a_sign, b_sign, prefix, last_two):
    coefficients = [0] * (a_degree + 1)
    coefficients[0] = 1
    coefficients[a_degree] = a_sign % P
    free = [j for j in range(1, a_degree // 2 + 1)
            if 2*j != a_degree or a_sign == 1]
    for j, value in zip(free, (*prefix, *last_two), strict=True):
        coefficients[j] = value
        coefficients[a_degree - j] = a_sign * value % P
    cutoff = min(17, 2 * free[-2] - 1)
    # Here A is the odd-multiplicity part D, so A^3 B^2 = 1.
    b = [1]
    for k in range(1, cutoff + 1):
        weighted = sum((2 * (k - j) + 3 * j) * coefficients[j] * b[k - j]
                       for j in range(1, min(k, a_degree) + 1))
        b.append(-weighted * pow(2*k, -1, P) % P)
    return tuple((b[k] - (b_sign*b[b_degree-k] if k <= b_degree else 0)) % P
                 for k in range((b_degree + 1)//2, cutoff + 1))


def main():
    random = Random(938)
    tested = 0
    for degree, other in [(12, 18), (14, 15)]:
        for sign in (-1, 1):
            free_count = degree // 2
            for _ in range(12):
                prefix = tuple(random.randrange(P) for _ in range(free_count - 2))
                args = (degree, other, 1, sign, prefix)
                base = reciprocal_residual(*args, (0, 0))
                step_x = reciprocal_residual(*args, (1, 0))
                step_y = reciprocal_residual(*args, (0, 1))
                for x in range(P):
                    for y in range(P):
                        predicted = tuple((v+x*(u-v)+y*(w-v)) % P
                                          for v,u,w in zip(base, step_x, step_y))
                        actual = reciprocal_residual(*args, (x, y))
                        assert predicted == actual
                        tested += 1
    print(f'{tested} exact comparisons of direct and affine residues')


if __name__ == '__main__':
    main()
