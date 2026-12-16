"""Audit the one-variable quadratic reciprocity filter for n=20,d=12."""

from random import Random

P = 23


def error(prefix, last):
    # A=D is reciprocal of degree 12; A^3 B^2=1 mod z^20.
    a = [0] * 13
    a[0] = a[12] = 1
    for j, value in enumerate((*prefix, last), 1):
        a[j] = a[12-j] = value
    b = [1]
    for k in range(1, 13):
        weighted = sum((2*(k-j)+3*j) * a[j] * b[k-j]
                       for j in range(1, min(k, 12)+1))
        b.append(-weighted * pow(2*k, -1, P) % P)
    # B has degree 22 and positive reciprocal sign: B_12=B_10.
    return (b[12] - b[10]) % P


def main():
    random = Random(93820)
    comparisons = 0
    for _ in range(256):
        prefix = tuple(random.randrange(P) for _ in range(5))
        e0, e1, e2 = (error(prefix, x) for x in range(3))
        quadratic = (e2 - 2*e1 + e0) * pow(2, -1, P) % P
        linear = (e1 - e0 - quadratic) % P
        for x in range(P):
            predicted = (quadratic*x*x + linear*x + e0) % P
            assert predicted == error(prefix, x)
            comparisons += 1
    print(f"{comparisons} exact comparisons of direct and quadratic residues")


if __name__ == "__main__":
    main()
