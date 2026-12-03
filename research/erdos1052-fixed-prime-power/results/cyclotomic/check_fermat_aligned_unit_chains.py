"""Finite exact divisor replay for near-aligned unit-chain Fermat roots."""

from check_fermat_terminal_star import possible_prime


def aligned_unit_chains(height, width):
    exponent = 2**height
    seed = 2**exponent + 1
    candidates = 0
    hits = []
    for lattice_power in range(1, height):
        lattice = 2**lattice_power
        # The unit-run bound forces terminal_shift <= 2*lattice - 2.
        terminal_shifts = {
            multiple * lattice + offset
            for multiple in (0, 1, 2)
            for offset in range(-width, width + 1)
        }
        for terminal_shift in sorted(terminal_shifts):
            if not height + 2 <= terminal_shift <= 2*lattice - 2:
                continue
            distance = min(terminal_shift % lattice, (-terminal_shift) % lattice)
            # Use log2(3) < 2 in the determinant bound.
            max_span = min(exponent - 1, 1 + (exponent // lattice) * (distance + 2))
            max_multiplier = (max_span - terminal_shift) // lattice
            for multiplier in range(1, max_multiplier + 1, 2):
                k = lattice * multiplier + 1
                if not possible_prime(k):
                    continue
                span = k - 1 + terminal_shift
                r = 2**span - 2**terminal_shift + 1
                candidates += 1
                if seed % r == 0:
                    hits.append((k, terminal_shift - 1, r))
    return candidates, hits


if __name__ == "__main__":
    for height in range(2, 19):
        candidates, hits = aligned_unit_chains(height, width=4)
        assert not hits, (height, hits)
        print(f"height {height:2d}, candidates {candidates:4d}, proper divisors {len(hits)}")
