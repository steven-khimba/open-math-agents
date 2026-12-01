"""Exclude the entire direct transfer-65537 continuation after 109/157."""

from fractions import Fraction
from math import ceil, gcd, prod
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    earlier = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-11.py'))
    exact = run_path(str(directory / 'erdos1052-residual-65537-109-157-exact-exponent.py'))
    exact['verify']()
    prefix, q, exponent, count = (exact[key] for key in ('PREFIX', 'BASE', 'EXPONENT', 'TAIL_COUNT'))
    assert (q, exponent, count) == (65537, 128, 8)
    factor, abundance = binary['factor_counts'], earlier['abundance']
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    low = ceil(1 / (target - 1))
    assert (target, low) == (Fraction(56_952_064, 56_951_653), 138569)

    # For m components remaining and residual abundance A, the next
    # value is at most m*A/(A-1). The positive numerator of A-1 in
    # the unreduced ratio is an integer. Retaining its exact value at
    # the first step yields a sharper bound on the seventh value.
    numerator, denominator = target.numerator, target.denominator
    ordered_caps = [count * numerator // (numerator - denominator)]
    for remaining in range(count - 1, 1, -1):
        ordered_caps.append(remaining * numerator * prod(ordered_caps))
    assert len(ordered_caps) == 7 and ordered_caps[0] == 1_108_555
    penultimate_cap = ordered_caps[-1]
    assert penultimate_cap.bit_length() == 1549 and penultimate_cap < q**exponent

    recipient = 14_379_237_889
    known = {*prefix, q, 11, 79}
    assert recipient not in known and factor(recipient) == {recipient: 1}
    successor = q**exponent + 1
    assert successor % 4 == 2
    quotient, remainder = divmod(successor, 2 * recipient)
    assert not remainder and quotient > 1
    # This also certifies that recipient has valuation one. The entire
    # remaining odd quotient goes to bases other than the fixed ones.
    assert gcd(quotient, 2 * recipient * prod(known)) == 1
    assert gcd(successor, prod(known)) == 1

    # There are five optional slots. One is occupied by the named root.
    # If at most one of the other four values exceeded the heavy bound,
    # their total capacity for the quotient would be too small.
    heavy = q**9
    assert penultimate_cap > heavy and quotient > penultimate_cap * heavy**3

    # The named root has even exponent because 5 has already received
    # its unit. Check its square and bound the whole higher tail by r^4.
    assert factor(109 + 1) == {2: 1, 5: 1, 11: 1}
    assert 5 in prefix and recipient % 5 == 4
    ranges = earlier['power_boxes'](recipient, 4, low, 3 * 5 * 7)
    assert ranges == [(abundance(recipient**2), abundance(recipient**2)),
                      (Fraction(1), abundance(recipient**4))]
    fixed_upper = prod(map(abundance, (q**128, 11**26, 79**42, heavy, heavy)))
    for recipient_lower, recipient_upper in ranges:
        lower = target / (fixed_upper * recipient_upper)
        upper = target / recipient_lower
        assert upper > lower > 1
        assert not earlier['first_values'](lower, upper, low, 3 * 5 * 7)
    print(f'{prefix}: the whole 109/157 branch is excluded by two exact abundance bands.')


if __name__ == '__main__':
    verify()
