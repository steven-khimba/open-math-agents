"""Replay the high-phase prime examples and exact complement calculations."""
from fractions import Fraction
from math import prod
from pathlib import Path
from random import Random
from subprocess import run

if not __debug__:
    raise RuntimeError("Run without Python optimisation")

gp = Path(__file__).with_name("erdos1052-high-phase-pure-root.gp")
result = run(["gp", "-fq"], input=gp.read_text(), text=True,
             capture_output=True, timeout=60, check=False)
diagnostic = result.stdout + result.stderr
assert result.returncode == 0, diagnostic
assert "***" not in diagnostic and "error" not in diagnostic.lower(), diagnostic
assert result.stdout.strip() == "high-phase pure-root example verified", diagnostic
print(result.stdout.strip())


def tree_value(tree):
    if isinstance(tree, int):
        return (1 << tree) - 1, tree
    children = [tree_value(child) for child in tree]
    return 2 * prod(value for value, _ in children) - 1, 1 + sum(cost for _, cost in children)


def terminals(tree, depth=0):
    if isinstance(tree, int):
        yield tree, depth
    else:
        for child in tree:
            yield from terminals(child, depth + 1)


def verify_complement(forest, stars):
    components = [tree_value(tree) for tree in forest]
    root_product = prod(value for value, _ in components)
    cost = sum(cost for _, cost in components)
    leaves = [leaf for tree in forest for leaf in terminals(tree)]
    tau = min(exponent for exponent, _ in leaves)
    epsilon = Fraction(1, 1 << tau)
    linear_abundance = sum(Fraction(1, 1 << exponent) for exponent, _ in leaves)
    error = Fraction(1 << cost, root_product) - 1 - linear_abundance
    assert epsilon**2 + epsilon**3 <= error < Fraction(7, 4) * epsilon**2

    linear_phase = sum(1 << (exponent + depth) for exponent, depth in leaves)
    assert (root_product - 1 + linear_phase) % (1 << (2 * tau + 2)) == 0

    # These are integer row models. The cubic bound uses distinct odd leaf costs.
    lower_bound = 3 * tau + (3 if stars else -1)
    for complement_cost in range(lower_bound):
        assert (pow(2, cost + complement_cost, root_product) + 1) % root_product != 0


rng = Random(1052)
for _ in range(120):
    a, b, c, d, e, f, g, h = sorted(rng.sample(range(5, 90, 2), 8))
    verify_complement(((a, b), (c, d, e, f, g, h)), stars=True)
    verify_complement((((a, b), (c, d), e, f), (g, h)), stars=False)
print("Phase and complement identities verified on 240 seeded forests.")

proth_factor = 5 * 2**75 + 1
assert 5 < 2**75
assert pow(3, (proth_factor - 1) // 2, proth_factor) == proth_factor - 1
assert pow(2, 1 << 73, proth_factor) == proth_factor - 1
assert proth_factor.bit_length() < 1 << 73
print("The proper Proth divisor at Fermat stage 73 is certified.")
