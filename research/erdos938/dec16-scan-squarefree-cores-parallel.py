"""Exhaust the two-square candidates within a (x, D) rectangle in parallel.

Mirrors dec16-scan-squarefree-cores.py; hits are printed as chunks finish so
an interrupted run still records its findings.
"""

import argparse
import multiprocessing as mp
from math import isqrt

MAXIMUM_X = 0
CHUNK = 4096


def possible_cores(limit):
    eligible = bytearray(b"\x01") * (limit + 1)
    for divisor in range(2, isqrt(limit) + 1):
        square = divisor**2
        eligible[square::square] = b"\x00" * (limit // square)
    for divisor in range(3, limit + 1, 2):
        if eligible[divisor] and divisor % 8 in (3, 5):
            eligible[divisor::divisor] = b"\x00" * (limit // divisor)
    return (core for core in range(7, limit + 1, 8) if eligible[core])


def candidates(core, maximum_x):
    radicand = core**3
    integer_part = isqrt(radicand)
    offset, denominator, digit = 0, 1, integer_part
    older_numerator, numerator = 0, 1
    older_denominator, convergent_denominator = 1, 0
    while True:
        older_numerator, numerator = numerator, digit * numerator + older_numerator
        older_denominator, convergent_denominator = (
            convergent_denominator,
            digit * convergent_denominator + older_denominator,
        )
        if numerator > maximum_x:
            return
        if numerator**2 - radicand * convergent_denominator**2 == 2:
            yield numerator, core, convergent_denominator
        offset = denominator * digit - offset
        denominator = (radicand - offset**2) // denominator
        digit = (integer_part + offset) // denominator


def first_small_intruder(x, main_core, intruder_cores):
    lower, upper = (x - 2) ** 2, x**2 - 2
    for core in intruder_cores:
        if core == main_core:
            continue
        square_coefficient = isqrt((upper - 1) // core**3)
        if square_coefficient**2 * core**3 > lower:
            return core
    return None


def init(maximum_x):
    global MAXIMUM_X
    MAXIMUM_X = maximum_x


def scan_chunk(cores):
    hits = []
    for core in cores:
        hits.extend(candidates(core, MAXIMUM_X))
    return hits


def chunks(iterable, size):
    chunk = []
    for item in iterable:
        chunk.append(item)
        if len(chunk) == size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("maximum_core", type=int)
    parser.add_argument("maximum_x", type=int)
    parser.add_argument("--workers", type=int, default=mp.cpu_count())
    args = parser.parse_args()
    if args.maximum_core < 7 or args.maximum_x < 3:
        parser.error("require maximum_core >= 7 and maximum_x >= 3")

    intruder_cores = [
        core for core in range(2, 5001)
        if all(core % j**2 != 0 for j in range(2, isqrt(core) + 1))
    ]
    work = list(chunks(possible_cores(args.maximum_core), CHUNK))
    checked = hits = 0
    with mp.Pool(args.workers, initializer=init,
                 initargs=(args.maximum_x,)) as pool:
        for index, found in enumerate(
                pool.imap_unordered(scan_chunk, work), 1):
            checked += len(work[index - 1])
            for x, core, coefficient in sorted(found):
                intruder = first_small_intruder(x, core, intruder_cores)
                outcome = (f"intruder core {intruder}" if intruder
                           else "survives small-core screen")
                print(f"x={x} D={core} a={coefficient} {outcome}", flush=True)
                hits += 1
            if index % 20 == 0 or index == len(work):
                print(f"# progress {index}/{len(work)} chunks, "
                      f"{checked} admissible cores, {hits} candidates",
                      flush=True)
    print(f"Checked {checked} admissible cores, found {hits} candidates.")


if __name__ == "__main__":
    main()
