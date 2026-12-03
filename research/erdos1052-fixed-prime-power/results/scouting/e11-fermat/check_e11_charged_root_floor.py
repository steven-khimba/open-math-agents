"""Exclude small charged divisors of Fermat seeds at all heights t>=94."""

import argparse


def small_charged_roots(bits, minimum_height=94):
    tested = 0
    found = []
    for height in range(minimum_height, bits - 2):
        step = 1 << (height + 2)
        top = ((1 << bits) - 1) // step
        first = 1 if height % 2 == 0 else 2
        count = 0
        for multiplier in range(first, top+1, 3):
            label = multiplier*step + 1
            if pow(2, 1 << height, label) == label-1:
                found.append((height, multiplier, label))
            count += 1
        tested += count
        print(height, count, flush=True)
    return tested, found


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bits', type=int)
    args = parser.parse_args()
    tested, found = small_charged_roots(args.bits)
    print(f'tested={tested} hits={len(found)} bits={args.bits}')
    for item in found:
        print(*item)
    raise SystemExit(bool(found))
