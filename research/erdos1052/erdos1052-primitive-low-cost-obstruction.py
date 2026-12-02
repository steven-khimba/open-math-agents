#!/usr/bin/env python3
"""Replay examples for the primitive low-cost supplier obstruction."""

from ast import literal_eval
from subprocess import run


EXAMPLES = [
    (4, 79, 730253),
    (6, 1087, 551792981),
    (8, 1279, 134139737),
    (10, 5119, 7861251737),
    (12, 20479, 42777736049),
]


def valuation(n, prime):
    value = 0
    while n % prime == 0:
        value += 1
        n //= prime
    return value


def verify():
    values = [number for _, q, p in EXAMPLES for number in (q, p)]
    expression = "v=[" + ",".join(map(str, values)) + "]; print(vector(#v,i,isprime(v[i])))\n"
    result = run(["gp", "-fq"], input=expression, text=True,
                 capture_output=True, check=True)
    assert literal_eval(result.stdout) == [1] * len(values), result.stderr

    for cost, q, p in EXAMPLES:
        assert valuation(q + 1, 2) == cost
        assert q % 3 == 1
        assert valuation(p + 1, 2) == 1
        assert valuation(p**3 + 1, q) == 1
        assert (p + 1) % q != 0
        assert valuation(p**3 + 1, 3) == 2
        assert (q + 1) % 3 != 0
        print(f"cost={cost}: q={q}, p={p}")


if __name__ == "__main__":
    verify()
