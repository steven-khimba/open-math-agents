"""Replay the low-cost closed-core exclusion in the odd simple-five phase."""

from collections import Counter
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
MODULE = run_path(str(DIRECTORY / "erdos1052-scc-cost-search.py"))
FACTORS = MODULE["factors"]
WALK = MODULE["walk"]

EXPECTED_ROW_SETS = (0, 1, 2, 3, 6, 1)


for cost, expected in enumerate(EXPECTED_ROW_SETS, start=1):
    power = 2**cost
    count = 0
    forbidden_survivors = []
    stats = Counter()
    for incoming in range((power // 2 + 1) | 1, power, 2):
        intake = FACTORS(incoming)
        for rows in WALK(power, incoming, cost, 0, frozenset(), intake, stats):
            count += 1
            repeated_bases = {base for _, base, exponent in rows if exponent > 1}
            input_is_internal = not (intake.keys() - repeated_bases)
            avoids_three_and_five = all(
                base not in (3, 5) for _, base, _ in rows
            )
            if input_is_internal and avoids_three_and_five:
                forbidden_survivors.append((incoming, rows))
    assert count == expected, (cost, count, expected)
    assert forbidden_survivors == [], (cost, forbidden_survivors)

print(
    "odd simple-five closed high core: costs 1 through 6 excluded; "
    "exact row-set counts",
    EXPECTED_ROW_SETS,
)
