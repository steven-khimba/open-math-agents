"""Verify the weighted residue bounds for upward pure prime paths."""

from math import prod


def verify():
    primes = (7, 11, 13)
    modulus = prod(primes)
    period = 60
    assert pow(2, period, modulus) == 1 and period % 4 == 0
    assert 2 * 81**3 > 100**3
    residues = [r for r in range(modulus) if all(r % p not in (0, p - 1) for p in primes)]
    assert len(residues) == 495
    denominator = 100**period - 81**period
    for phase, block_length in ((1, 74), (3, 1)):
        weights = [(pow(2, b, modulus), 81**b * 100**(period - b))
                   for b in range(phase, period, 4)]
        totals = [int(r in residues) for r in range(modulus)]
        for _ in range(block_length):
            previous = totals
            totals = [0] * modulus
            for r in residues:
                totals[r] = sum(weight * previous[(factor * r - 1) % modulus]
                                for factor, weight in weights)
        assert max(totals) < denominator**block_length
        print(f"Costs {phase} modulo 4: weight bounded strictly below 1 in {block_length} steps")


if __name__ == "__main__":
    verify()
