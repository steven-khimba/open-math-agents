"""Replay the two exact congruence bounds on proper Fermat root paths."""

from functools import lru_cache

from sympy import factorint, isprime


ROOTS = {
    5: (641, 6700417),
    6: (274177, 67280421310721),
    7: (59649589127497217,),
}


@lru_cache(maxsize=None)
def odd_children(prime):
    return tuple(
        int(factor)
        for factor, exponent in factorint(prime + 1).items()
        if factor != 2
        for _ in range(exponent)
    )


def check_path(exponent, root, label, multiplier, delay):
    assert root == multiplier * label - delay
    assert 0 <= delay < multiplier
    tested = 0
    for precision in range(1, label.bit_length() + 1):
        scale = 2**precision
        q = label // scale
        for coefficient in (q, q + 1):
            if coefficient % 2 == 0:
                continue
            residue = label - coefficient * scale
            size = abs(residue) + 1
            if size > coefficient * (scale // 2):
                continue
            power, remainder = divmod(exponent, precision)
            a = multiplier * coefficient
            u = delay - multiplier * residue
            floor_term = 2**remainder * u**power + a**power
            ceil_term = u**(power + 1) + 2**(precision - remainder) * a**(power + 1)
            assert floor_term and floor_term % root == 0
            assert ceil_term and ceil_term % root == 0
            assert 4 * multiplier**(power - 1) * max(
                coefficient**power, 2**remainder * size**power
            ) >= coefficient * scale
            assert 4 * multiplier**power * max(
                size**(power + 1), 2**(precision - remainder) * coefficient**(power + 1)
            ) >= coefficient * scale
            tested += 1
    for child in odd_children(label):
        step = (label + 1) // child
        tested += check_path(exponent, root, child, multiplier * step, delay + multiplier)
    return tested


def main():
    tested = 0
    for height, roots in ROOTS.items():
        exponent = 2**height
        seed = 2**exponent + 1
        for root in roots:
            assert root < seed and seed % root == 0 and isprime(root)
            tested += check_path(exponent, root, root, 1, 0)
    print(f"{tested} exact signed congruence pairs on five proper Fermat root trees")


if __name__ == "__main__":
    main()
