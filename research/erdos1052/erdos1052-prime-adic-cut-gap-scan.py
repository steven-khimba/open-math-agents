import argparse
from math import isqrt
from time import perf_counter

def primes_through(cap):
    return [q for q in range(3, cap + 1, 2)
            if all(q % d for d in range(3, isqrt(q) + 1, 2))]

def audit(min_b, max_b, max_gap, prime_cap):
    primes = primes_through(prime_cap)
    precision = 64
    weights = [(q, (q ** precision).bit_length()) for q in primes]
    assert max_gap < (1 << (min_b - 1))
    start = perf_counter()
    candidates = []
    survivors = []
    gaps_count = (max_gap + 1) // 2
    for b in range(min_b, max_b + 1):
        smooth_log_upper = [0] * gaps_count
        for q, weight in weights:
            modulus = q
            while modulus < (1 << b):
                residue = pow(2, b, modulus)
                first = residue if residue % 2 else residue + modulus
                if first > max_gap:
                    break
                for index in range(first // 2, gaps_count, modulus):
                    smooth_log_upper[index] += weight
                modulus *= q
        lower = precision * (b - 1)
        for index, upper in enumerate(smooth_log_upper):
            if upper < lower:
                continue
            gap = 2 * index + 1
            candidate = (1 << b) - gap
            candidates.append((b, gap))
            for q in primes:
                while candidate % q == 0:
                    candidate //= q
            if candidate == 1:
                survivors.append((b, gap))
    print(f"b={min_b}..{max_b}; odd G <= {max_gap}; P <= {prime_cap}")
    print(f"tested {(max_b-min_b+1)*gaps_count:,} candidates in {perf_counter()-start:.1f} s")
    print(f"upper-log finalists: {candidates}")
    print(f"exact smooth survivors: {survivors}")
    return survivors

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Exact bounded scan for smooth dyadic frontiers.")
    parser.add_argument("--extended", action="store_true", help="scan the larger box through b=32768")
    options = parser.parse_args()
    bounds = (64, 32768, 8191, 1021) if options.extended else (64, 8192, 4095, 127)
    assert audit(*bounds) == []
