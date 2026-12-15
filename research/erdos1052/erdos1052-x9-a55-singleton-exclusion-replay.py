"""Replay the exact a=55 exclusion of the threshold-nine singleton."""

from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
MODULE = run_path(str(DIRECTORY / "erdos1052-fixed-exponent-abundance.py"))
ENUMERATE = MODULE["enumerate_unitary_perfect_numbers"]

pair_solutions, pair_states = ENUMERATE(55, fixed=(9, 5))
assert pair_solutions == (), pair_solutions
assert pair_states == 353, pair_states

repeated_solutions, repeated_states = ENUMERATE(55, fixed=(9,), minima={5: 2})
assert repeated_solutions == (), repeated_solutions
assert repeated_states == 42, repeated_states

print(
    "a=55, e_3=2 excluded: simple base 5 in 353 states; "
    "repeated base 5 in 42 states"
)
