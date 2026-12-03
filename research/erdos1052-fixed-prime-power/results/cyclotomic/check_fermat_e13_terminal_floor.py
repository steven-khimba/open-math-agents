"""Verify the terminal-prime floor used in the pure 3^13 Fermat replay."""

CUTOFF = 10**17

for height in range(40, 57):
    modulus = 2 ** (height + 2)
    max_multiplier = (CUTOFF - 1) // modulus
    survivors = [
        candidate
        for multiplier in range(1, max_multiplier + 1)
        if pow(2, 2**height, candidate := 1 + modulus * multiplier) == candidate - 1
    ]
    assert not survivors, (height, survivors)
    print(height, "candidates", max_multiplier, "survivors", len(survivors))
