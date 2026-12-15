"""Replay the a=55 search and check which candidate-generation paths run.

This verifies the recorded search shape, not the mathematical validity of
the enumerator's abundance or supplier bounds. The source hash pins the
implementation inspected in the accompanying written audit.
"""

import hashlib
import importlib.util
from pathlib import Path

source = Path(__file__).with_name("erdos1052-fixed-exponent-abundance.py")
expected_sha256 = "c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3"
assert hashlib.sha256(source.read_bytes()).hexdigest() == expected_sha256
spec = importlib.util.spec_from_file_location("fixed_exponent_abundance", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

original_candidates = module.candidate_rows
original_tail = module.one_or_two_rows
calls = []
tail_calls = []


def audited_candidates(required, budget, minimum, maximum, residual, bases,
                       saturated, row_limit, repeated_only=False):
    spare = budget - len(required)
    optional_limit = row_limit - len(required)
    contiguous = not repeated_only and optional_limit > 1 and (
        spare > 2 or maximum - minimum < 1000
    )
    calls.append((minimum, maximum, contiguous))
    return original_candidates(required, budget, minimum, maximum, residual,
                               bases, saturated, row_limit, repeated_only)


def audited_tail(*args, **kwargs):
    tail_calls.append(1)
    return original_tail(*args, **kwargs)


module.candidate_rows = audited_candidates
module.one_or_two_rows = audited_tail
solutions, visited = module.enumerate_unitary_perfect_numbers(55, fixed=(9, 5))
assert solutions == () and visited == 353
assert len(calls) == 196 and all(contiguous for _, _, contiguous in calls)
assert not tail_calls
assert max(upper for _, upper, _ in calls) == 457
assert max(upper - lower for lower, upper, _ in calls) == 118
print("a=55: 353 states; 196 contiguous scans; maximum ceiling 457; no two-row shortcut")

calls.clear()
tail_calls.clear()
solutions, visited = module.enumerate_unitary_perfect_numbers(
    55, fixed=(9,), minima={5: 2}
)
assert solutions == () and visited == 42
assert len(calls) == 20 and all(contiguous for _, _, contiguous in calls)
assert not tail_calls
print("a=55: 42 repeated-5 states; 20 contiguous scans; no two-row shortcut")
