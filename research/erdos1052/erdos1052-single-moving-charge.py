"""Exact pure-forest screens used in the single-moving-charged-root theorem."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent


def verify_normalized_profiles():
    profile_module = run_path(str(DIRECTORY / "erdos1052-pure-prime-square.py"))
    is_prime = profile_module["is_prime"]
    viable_profiles = profile_module["viable_profiles"]
    period = profile_module["MODULUS"]
    moduli = tuple(
        p for p in range(3, 8000, 2)
        if is_prime(p) and pow(2, period, p) == 1
    )
    assert period == 1260 and len(moduli) == 29 and max(moduli) < 2**13

    twice_odd = [
        b for b in range(2, period, 4)
        if viable_profiles(b, vertex_moduli=moduli)
    ]
    assert twice_odd == [430, 1150, 1258]
    assert all((2 * b + 1) % 3 == 0 for b in twice_odd)

    print("At B=2 mod 4, every surviving 2B+1 is divisible by 3.")


def verify_abundance_gaps():
    by_support = run_path(str(DIRECTORY / "erdos1052-uncapped-terminal-tail.py"))["verifier"]()
    for center, precision, expected in (
        (Fraction(41, 32), 24, 73),
        (Fraction(8321, 8192), 12, 2),
    ):
        radius = Fraction(1, 2**precision)
        count = by_support((), (5,))(center - radius, center + radius, omit_three=True)
        assert count == expected, (center, count)
        print(f"Pure forest omitting 3 and 5: gap at {center}, radius 2^-{precision}, {count} states.")


def verify_twice_prime_small_factor():
    verify_gap = run_path(str(DIRECTORY / "erdos1052-pure-prime-layer-gap.py"))["verify_gap"]
    lower, upper = Fraction(1245, 1000), Fraction(1252, 1000)
    count, horizon = verify_gap(lower, upper, omit_three=True)

    # For x >= 1024, both T values lie in [1 - 1/x, 1 + 3/(2*x)].
    error = Fraction(1, 1024)
    assert lower < Fraction(5, 4) / (1 + 3 * error / 2)
    assert Fraction(5, 4) / (1 - error) < upper < Fraction(4, 3)
    print(f"Both small signed factors fall in the no-3 gap: {count} states, horizon {horizon}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimisation.")
    verify_normalized_profiles()
    verify_abundance_gaps()
    verify_twice_prime_small_factor()
