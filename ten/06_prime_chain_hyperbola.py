#!/usr/bin/env python3
"""Exact-rational interval experiment for the two-pure-arm 1052 branch.

Every jump larger than --jump-cap is retained as one rigorous dyadic slab;
it is never silently discarded.  Therefore an EMPTY result is a genuine
interval exclusion at the requested depth, while TAIL or DEPTH is explicitly
unresolved.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

from sympy import factorint, isprime, prevprime


DISCARDED_COMPOSITES: set[int] = set()


def retained_as_prime(value: int) -> bool:
    answer = bool(isprime(value))
    if not answer:
        DISCARDED_COMPOSITES.add(value)
    return answer


@dataclass(frozen=True)
class Cell:
    lo: Fraction
    hi: Fraction
    prime: int | None
    cost: int | None
    depth: int
    path: tuple[int, ...]
    kind: str = "node"

    @staticmethod
    def node(prime: int, cost: int, depth: int, path: tuple[int, ...]) -> "Cell":
        scale = 1 << cost
        return Cell(
            Fraction(prime - 1, scale),
            Fraction(prime, scale),
            prime,
            cost,
            depth,
            path,
        )


def split(cell: Cell, jump_cap: int) -> list[Cell]:
    assert cell.kind == "node" and cell.prime is not None and cell.cost is not None
    result: list[Cell] = []
    for jump in range(1, jump_cap + 1):
        successor = (1 << jump) * cell.prime - 1
        if retained_as_prime(successor):
            result.append(
                Cell.node(
                    successor,
                    cell.cost + jump,
                    cell.depth + 1,
                    cell.path + (jump,),
                )
            )

    # For every u > jump_cap, the first subtraction and every possible later
    # subtraction lie in this exact covering slab.  The adjacent child
    # intervals telescope to its lower endpoint.
    top = Fraction(cell.prime, 1 << cell.cost)
    bottom = top - Fraction(1, 1 << (cell.cost + jump_cap))
    result.append(
        Cell(bottom, top, None, None, cell.depth + 1, cell.path + (jump_cap + 1,), "tail")
    )
    return result


def meets_hyperbola(left: Cell, right: Cell, target: Fraction) -> bool:
    return left.lo * right.lo <= target <= left.hi * right.hi


def meets_product_interval(left: Cell, right: Cell, lo: Fraction, hi: Fraction) -> bool:
    return left.lo * right.lo <= hi and lo <= left.hi * right.hi


def meets_interval(cell: Cell, lo: Fraction, hi: Fraction) -> bool:
    return cell.lo <= hi and lo <= cell.hi


def search_one_arm(
    terminal: tuple[int, int],
    target_lo: Fraction,
    target_hi: Fraction,
    jump_cap: int,
    max_depth: int,
) -> dict[str, object]:
    stack = [Cell.node(terminal[1], 0, 0, ())]
    popped = pruned = 0
    tails: list[Cell] = []
    depths: list[Cell] = []
    while stack:
        cell = stack.pop()
        popped += 1
        if not meets_interval(cell, target_lo, target_hi):
            pruned += 1
            continue
        if cell.kind == "tail":
            if len(tails) < 20:
                tails.append(cell)
            continue
        if cell.depth >= max_depth:
            if len(depths) < 20:
                depths.append(cell)
            continue
        stack.extend(split(cell, jump_cap))
    return {"popped": popped, "pruned": pruned, "tail": tails, "depth": depths}


def mersenne_terminals(max_exponent: int) -> list[tuple[int, int]]:
    result = []
    for exponent in range(3, max_exponent + 1):
        terminal = (1 << exponent) - 1
        if retained_as_prime(terminal):
            result.append((exponent, terminal))
    return result


def edge_targets(parity: str, count: int, binary_exponent: int) -> list[int]:
    if parity == "odd":
        upper = Fraction(65536, 37179)
    else:
        upper = Fraction(65536, 32805)
    cursor = (upper.numerator * (1 << binary_exponent)) // upper.denominator
    targets = []
    for _ in range(count):
        cursor = int(prevprime(cursor + 1))
        targets.append(cursor)
        cursor -= 1
    return targets


def search_pair(
    terminal_left: tuple[int, int],
    terminal_right: tuple[int, int],
    target: Fraction,
    jump_cap: int,
    max_depth: int,
) -> dict[str, object]:
    exponent_left, prime_left = terminal_left
    exponent_right, prime_right = terminal_right
    constant = Fraction(1 << (exponent_left + exponent_right), 1) / target
    stack = [(Cell.node(prime_left, 0, 0, ()), Cell.node(prime_right, 0, 0, ()))]
    popped = pruned = 0
    tail_survivors: list[tuple[Cell, Cell]] = []
    depth_survivors: list[tuple[Cell, Cell]] = []

    while stack:
        left, right = stack.pop()
        popped += 1
        if not meets_hyperbola(left, right, constant):
            pruned += 1
            continue

        nodes = [cell for cell in (left, right) if cell.kind == "node" and cell.depth < max_depth]
        if not nodes:
            destination = tail_survivors if left.kind == "tail" or right.kind == "tail" else depth_survivors
            if len(destination) < 20:
                destination.append((left, right))
            continue

        # Split the widest refinable cell.  A tail on the other arm remains a
        # rigorous fixed slab while the node arm is refined.
        chosen = max(nodes, key=lambda cell: cell.hi - cell.lo)
        if chosen is left:
            stack.extend((child, right) for child in split(left, jump_cap))
        else:
            stack.extend((left, child) for child in split(right, jump_cap))

    return {
        "popped": popped,
        "pruned": pruned,
        "tail": tail_survivors,
        "depth": depth_survivors,
    }


def search_pair_band(
    terminal_left: tuple[int, int],
    terminal_right: tuple[int, int],
    abundance_lo: Fraction,
    abundance_hi: Fraction,
    jump_cap: int,
    max_depth: int,
) -> dict[str, object]:
    exponent_sum = terminal_left[0] + terminal_right[0]
    constant_lo = Fraction(1 << exponent_sum, 1) / abundance_hi
    constant_hi = Fraction(1 << exponent_sum, 1) / abundance_lo
    stack = [(Cell.node(terminal_left[1], 0, 0, ()), Cell.node(terminal_right[1], 0, 0, ()))]
    popped = 0
    tails: list[tuple[Cell, Cell]] = []
    depths: list[tuple[Cell, Cell]] = []
    while stack:
        left, right = stack.pop()
        popped += 1
        if not meets_product_interval(left, right, constant_lo, constant_hi):
            continue
        nodes = [cell for cell in (left, right) if cell.kind == "node" and cell.depth < max_depth]
        if not nodes:
            destination = tails if left.kind == "tail" or right.kind == "tail" else depths
            if len(destination) < 20:
                destination.append((left, right))
            continue
        chosen = max(nodes, key=lambda cell: cell.hi - cell.lo)
        if chosen is left:
            stack.extend((child, right) for child in split(left, jump_cap))
        else:
            stack.extend((left, child) for child in split(right, jump_cap))
    return {"popped": popped, "tail": tails, "depth": depths}


def short_cell(cell: Cell) -> str:
    marker = ">" if cell.kind == "tail" else "="
    return f"{marker}{','.join(map(str, cell.path)) or '-'} [{cell.lo},{cell.hi}]"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jump-cap", type=int, default=14)
    parser.add_argument("--max-depth", type=int, default=8)
    parser.add_argument("--terminal-exponent", type=int, default=19)
    parser.add_argument("--targets", type=int, default=3)
    parser.add_argument("--binary-exponent", type=int, default=19)
    parser.add_argument("--odd-band-denominator", type=int, default=75)
    parser.add_argument("--even-band-denominator", type=int, default=500)
    parser.add_argument("--certificate", type=Path)
    args = parser.parse_args()

    terminals = mersenne_terminals(args.terminal_exponent)
    omitted_terminal_floor = (1 << (args.terminal_exponent + 1)) - 1
    print("terminal candidates", terminals)
    print(
        f"cover: exact jumps 1..{args.jump_cap}; every larger immediate jump retained as a slab; "
        f"finite nodes refined to depth {args.max_depth}"
    )

    for parity in ("odd", "even"):
        abundance_fixed = Fraction(4, 3) if parity == "odd" else Fraction(8, 5)
        print(f"\n{parity.upper()} branch")
        for transfer in edge_targets(parity, args.targets, args.binary_exponent):
            mantissa = Fraction(transfer, 1 << args.binary_exponent)
            target = mantissa / abundance_fixed
            small_terminal_cap = Fraction(1, 1) + Fraction(8, 1) / (target - 1)
            print(
                f"q={transfer} Tq={float(mantissa):.12f} B={float(target):.12f} "
                f"smaller-terminal-cap={float(small_terminal_cap):.3f}"
            )
            initial = empty = tail = depth = boxes = 0
            examples: list[str] = []
            for i, left in enumerate(terminals):
                for right in terminals[i + 1 :]:
                    if left[1] > small_terminal_cap:
                        continue
                    constant = Fraction(1 << (left[0] + right[0]), 1) / target
                    left0 = Cell.node(left[1], 0, 0, ())
                    right0 = Cell.node(right[1], 0, 0, ())
                    if not meets_hyperbola(left0, right0, constant):
                        continue
                    initial += 1
                    result = search_pair(left, right, target, args.jump_cap, args.max_depth)
                    boxes += int(result["popped"])
                    tails = result["tail"]
                    depths = result["depth"]
                    if not tails and not depths:
                        empty += 1
                    if tails:
                        tail += 1
                    if depths:
                        depth += 1
                    if (tails or depths) and len(examples) < 4:
                        pair = f"({left[1]},{right[1]})"
                        kind = "TAIL" if tails else "DEPTH"
                        sample_left, sample_right = (tails or depths)[0]
                        examples.append(
                            f"  {kind} {pair} L:{short_cell(sample_left)} R:{short_cell(sample_right)}"
                        )
            print(
                f"  initial-pairs={initial} empty={empty} tail-unresolved={tail} "
                f"depth-unresolved={depth} boxes={boxes}"
            )
            for example in examples:
                print(example)

            # Cover every terminal omitted by --terminal-exponent at once.
            # If t >= M, its arm abundance is in [1,1+2/(M-2)] (a slightly
            # looser version of the usual (t+1)/(t-1) bound).  Therefore the
            # other arm's normalised endpoint lies in the exact interval below.
            other_abundance_max = Fraction(1, 1) + Fraction(2, omitted_terminal_floor - 2)
            uniform = []
            for small in terminals:
                if small[1] > small_terminal_cap:
                    continue
                endpoint_lo = Fraction(1 << small[0], 1) / target
                endpoint_hi = endpoint_lo * other_abundance_max
                result = search_one_arm(
                    small,
                    endpoint_lo,
                    endpoint_hi,
                    args.jump_cap,
                    args.max_depth,
                )
                status = "EMPTY" if not result["tail"] and not result["depth"] else "UNRESOLVED"
                uniform.append(
                    f"t={small[1]}:{status}(boxes={result['popped']},tail={len(result['tail'])},depth={len(result['depth'])})"
                )
            print(
                f"  all omitted terminals t>={omitted_terminal_floor}: "
                + (", ".join(uniform) if uniform else "vacuous")
            )

        # A range certificate is stronger than point samples.  It covers every
        # real B in the top band, hence every prime transfer in that mantissa
        # band, with the same exact boxes and the same all-large-terminal slab.
        mantissa_upper = Fraction(65536, 37179) if parity == "odd" else Fraction(65536, 32805)
        abundance_hi = mantissa_upper / abundance_fixed
        band_denominator = (
            args.odd_band_denominator if parity == "odd" else args.even_band_denominator
        )
        abundance_lo = abundance_hi - Fraction(1, band_denominator)
        small_cap = Fraction(1, 1) + Fraction(8, 1) / (abundance_lo - 1)
        band_pairs = band_empty = band_boxes = 0
        for i, left in enumerate(terminals):
            for right in terminals[i + 1 :]:
                if left[1] > small_cap:
                    continue
                constant_lo = Fraction(1 << (left[0] + right[0]), 1) / abundance_hi
                constant_hi = Fraction(1 << (left[0] + right[0]), 1) / abundance_lo
                left0 = Cell.node(left[1], 0, 0, ())
                right0 = Cell.node(right[1], 0, 0, ())
                if not meets_product_interval(left0, right0, constant_lo, constant_hi):
                    continue
                band_pairs += 1
                result = search_pair_band(
                    left, right, abundance_lo, abundance_hi, args.jump_cap, args.max_depth
                )
                band_boxes += int(result["popped"])
                if not result["tail"] and not result["depth"]:
                    band_empty += 1

        other_abundance_max = Fraction(1, 1) + Fraction(2, omitted_terminal_floor - 2)
        uniform_band = []
        for small in terminals:
            if small[1] > small_cap:
                continue
            endpoint_lo = Fraction(1 << small[0], 1) / abundance_hi
            endpoint_hi = Fraction(1 << small[0], 1) * other_abundance_max / abundance_lo
            result = search_one_arm(small, endpoint_lo, endpoint_hi, args.jump_cap, args.max_depth)
            uniform_band.append(not result["tail"] and not result["depth"])
        status = "EMPTY" if band_pairs == band_empty and all(uniform_band) else "UNRESOLVED"
        mantissa_lo = abundance_lo * abundance_fixed
        print(
            f"  BAND {status}: B in [{abundance_lo},{abundance_hi}], "
            f"Tq in [{mantissa_lo},{mantissa_upper}], pairs={band_empty}/{band_pairs}, boxes={band_boxes}, "
            f"large-terminal-arms={sum(uniform_band)}/{len(uniform_band)}"
        )

    if args.certificate is not None:
        witnesses = []
        for value in sorted(DISCARDED_COMPOSITES):
            factors = factorint(value, limit=1_000_000)
            proper = next((int(factor) for factor in factors if 1 < factor < value and value % factor == 0), None)
            if proper is None:
                raise RuntimeError(f"no explicit proper factor found for discarded value {value}")
            witnesses.append({"n": str(value), "factor": str(proper)})
        payload = {
            "schema": "erdos1052-hyperbola-composite-witnesses-v1",
            "discarded_count": len(witnesses),
            "witnesses": witnesses,
        }
        args.certificate.write_text(json.dumps(payload, indent=2) + "\n")
        print(f"composite certificate: {args.certificate} ({len(witnesses)} proper-factor witnesses)")


if __name__ == "__main__":
    main()
