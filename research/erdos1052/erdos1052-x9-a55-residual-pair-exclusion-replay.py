"""Replay the exact a=55 exclusion of the residual pair {3^2, 5}."""

from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
MODULE = run_path(str(DIRECTORY / "erdos1052-fixed-exponent-abundance.py"))
ENUMERATE = MODULE["enumerate_unitary_perfect_numbers"]


CASES = (
    ("residual pair", {"fixed": (9, 5)}, 353),
    ("residual pair reversed", {"fixed": (5, 9)}, 353),
    ("terminal block only", {"fixed": (9, 5, 121, 61, 31)}, 8),
    (
        "2971 repeated",
        {
            "fixed": (9, 5, 121, 61, 31),
            "minima": {683: 4, 2971: 2, 48_912_491: 2},
        },
        8,
    ),
    (
        "2971 simple",
        {
            "fixed": (9, 5, 121, 61, 31, 2971),
            "minima": {683: 4, 743: 4, 48_912_491: 2},
        },
        7,
    ),
)


for label, arguments, expected_states in CASES:
    solutions, states = ENUMERATE(55, **arguments)
    assert solutions == (), (label, solutions)
    assert states == expected_states, (label, states, expected_states)
    print(f"a=55, {label}: excluded in {states} exact states")
