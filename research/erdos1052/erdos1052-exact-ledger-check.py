"""Verify the complete successor ledger of the five known examples."""

from collections import Counter
from math import prod


EXAMPLES = (
    ("6", 1, ((3, 1),)),
    ("60", 2, ((3, 1), (5, 1))),
    ("90", 1, ((3, 2), (5, 1))),
    ("87360", 6, ((3, 1), (5, 1), (7, 1), (13, 1))),
    (
        "Wall",
        18,
        (
            (3, 1),
            (5, 4),
            (7, 1),
            (11, 1),
            (13, 1),
            (19, 1),
            (37, 1),
            (79, 1),
            (109, 1),
            (157, 1),
            (313, 1),
        ),
    ),
)

EXPECTED_NUMBERS = (
    6,
    60,
    90,
    87360,
    146361946186458562560000,
)

EXPECTED_OVERLAPS = {
    "6": (),
    "60": (),
    "90": (),
    "87360": ((2, 6),),
    "Wall": ((2, 18), (109, 1)),
}


def factor(value):
    factors = Counter()
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[divisor] += 1
            value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        factors[value] += 1
    return factors


def verify_example(name, binary_exponent, odd_rows, expected_number):
    rows = ((2, binary_exponent),) + odd_rows
    assert len({prime for prime, _ in rows}) == len(rows)
    for prime, exponent in rows:
        assert exponent > 0 and factor(prime) == {prime: 1}, (name, prime)
    number = prod(prime**exponent for prime, exponent in rows)
    assert number == expected_number

    supplied = Counter()
    suppliers = {prime: [] for prime, _ in rows}
    successor_product = 1
    overlaps = []

    for source in rows:
        prime, exponent = source
        successor = prime**exponent + 1
        successor_product *= successor
        successor_factors = factor(successor)
        supplied.update(successor_factors)

        odd_recipients = []
        for recipient, multiplicity in successor_factors.items():
            assert recipient in suppliers, (name, source, recipient)
            suppliers[recipient].append((source, multiplicity))
            if recipient != 2:
                odd_recipients.append(recipient)
        if len(odd_recipients) > 1:
            overlaps.append(source)

    required = Counter(dict(rows))
    required[2] += 1
    assert supplied == required, (name, supplied, required)
    assert successor_product == 2 * number
    assert supplied[2] == binary_exponent + 1
    assert tuple(overlaps) == EXPECTED_OVERLAPS[name]

    for recipient, exponent in rows:
        incoming = sum(multiplicity for _, multiplicity in suppliers[recipient])
        target = exponent + (recipient == 2)
        assert incoming == target, (name, recipient, incoming, target)

    overlap_text = ", ".join(f"{p}^{e}" for p, e in overlaps) or "none"
    print(
        f"{name}: N={number}, rows={len(rows)}, cost={supplied[2]}="
        f"a+1, shared odd-recipient suppliers={overlap_text}"
    )


def verify():
    for example, expected_number in zip(EXAMPLES, EXPECTED_NUMBERS):
        verify_example(*example, expected_number)
    print("Verified every successor product and valuation column in five examples.")


if __name__ == "__main__":
    verify()
