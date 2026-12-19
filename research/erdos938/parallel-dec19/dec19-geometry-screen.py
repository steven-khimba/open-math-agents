#!/usr/bin/env python3
"""Experimental rigorous-envelope screen for a^2 b^3 in a short interval.

The fast filter extrapolates sqrt((R-1)/b^3) by a degree-seven Newton
polynomial.  A Taylor remainder bound encloses the true value.  Values whose
enclosure cannot cross an integer are skipped.  Every remaining value is
checked with exact integer arithmetic.  This is a research prototype.
"""
from decimal import Decimal, localcontext, ROUND_FLOOR
from math import isqrt
from time import perf_counter

ROWS = {
    "control42": (
        115759715892994742675046684719802042372860935996148808,
        115759715892994742675046685951936211792651757870187200,
    ),
    "row9": (
        1862432836458178953651410877227847123760905682926106369368098888,
        1862432836458178953651410877227857678448944968575496197467917312,
    ),
    "row10": (
        136333120111810097152785832796526315279107561701951410732999655739716800,
        136333120111810097152785832796526315456497438009137835856888934890210248,
    ),
}

DEGREE = 7
# (3/2)_8 / 8! = 34459425 / (256 * 40320), rounded upward below.
DERIVATIVE_FACTOR = Decimal(4)


def exact_hit(left: int, right: int, b: int) -> tuple[bool, int]:
    b3 = b * b * b
    a = isqrt((right - 1) // b3)
    value = a * a * b3
    middle = (isqrt(left) + 1) ** 2
    return left < value < right and value != middle, a


def forward_differences(values: list[Decimal]) -> list[Decimal]:
    result = []
    work = values[:]
    while work:
        result.append(work[0])
        work = [work[i + 1] - work[i] for i in range(len(work) - 1)]
    return result


def screened(left: int, right: int, start: int, stop: int, block: int = 100_000):
    candidates = 0
    exact_checks = 0
    hits = []
    upper = right - 1
    width = right - left
    b0 = start
    with localcontext() as ctx:
        # 130 digits also covers the binomial amplification of the starting
        # differences (at most about H^7) with a large absolute margin.
        ctx.prec = 130
        du = Decimal(upper)
        dl = Decimal(left)
        while b0 <= stop:
            # Keep H/B small enough for a useful eighth-derivative envelope.
            h = min(block, max(8, b0 // 10), stop - b0 + 1)
            values = [(du / Decimal((b0 + k) ** 3)).sqrt() for k in range(DEGREE + 1)]
            state = forward_differences(values)
            ratio = Decimal(h) / Decimal(b0)
            remainder = DERIVATIVE_FACTOR * values[0] * ratio ** (DEGREE + 1)
            # Upper bound for sqrt(U/b^3)-sqrt(L/b^3), largest at b0.
            gap = Decimal(width) / ((du.sqrt() + dl.sqrt()) * Decimal(b0) ** Decimal('1.5'))
            # The final term covers accumulated Decimal rounding generously.
            tolerance = remainder + gap + Decimal('1e-60')
            for off in range(h):
                approx = state[0]
                floor_approx = approx.to_integral_value(rounding=ROUND_FLOOR)
                frac = approx - floor_approx
                if frac <= tolerance or Decimal(1) - frac <= tolerance:
                    candidates += 1
                    b = b0 + off
                    exact_checks += 1
                    hit, a = exact_hit(left, right, b)
                    if hit:
                        hits.append((b, a))
                # All right-hand entries must still be at time t here.
                for j in range(0, DEGREE):
                    state[j] += state[j + 1]
            b0 += h
    return hits, candidates, exact_checks


def tangent_lattice_screened(left: int, right: int, start: int, stop: int):
    """Enclose the curve between tangent and secant lines block by block.

    Convexity of C*b^(-3/2) makes the tangent a lower bound and the secant an
    upper bound.  We check whether each vertical lattice line meets that exact
    affine enclosure.  Only those lattice points receive an integer check.
    """
    hits, blocks, lattice_points, exact_checks = [], 0, 0, 0
    upper, width = right - 1, right - left
    b0 = start
    with localcontext() as ctx:
        ctx.prec = 100
        du, dl = Decimal(upper), Decimal(left)
        root_u, root_l = du.sqrt(), dl.sqrt()
        while b0 <= stop:
            u0 = root_u / (Decimal(b0) ** Decimal('1.5'))
            # Keep maximum secant-minus-tangent bow below roughly 1/20.
            f2 = Decimal(15) * u0 / (Decimal(4) * Decimal(b0) ** 2)
            h = max(1, int((Decimal('0.4') / f2).sqrt()))
            h = min(h, 100_000, stop - b0 + 1)
            uh = root_u / (Decimal(b0 + h) ** Decimal('1.5'))
            tangent, secant = u0, u0
            tangent_step = -Decimal(3) * u0 / (Decimal(2) * Decimal(b0))
            secant_step = (uh - u0) / Decimal(h)
            gap = Decimal(width) / ((root_u + root_l) * Decimal(b0) ** Decimal('1.5'))
            rounding = Decimal('1e-60')
            for off in range(h):
                low = tangent - gap - rounding
                high = secant + rounding
                least = low.to_integral_value(rounding=ROUND_FLOOR)
                if least <= low:
                    least += 1
                greatest = high.to_integral_value(rounding=ROUND_FLOOR)
                if least <= greatest:
                    lattice_points += greatest - least + 1
                    exact_checks += 1
                    b = b0 + off
                    hit, a = exact_hit(left, right, b)
                    if hit:
                        hits.append((b, a))
                tangent += tangent_step
                secant += secant_step
            blocks += 1
            b0 += h
    return hits, blocks, lattice_points, exact_checks


def brute(left: int, right: int, start: int, stop: int):
    return [(b, a) for b in range(start, stop + 1) if (r := exact_hit(left, right, b))[0] for a in [r[1]]]


def run_case(name: str, start: int, stop: int, check_brute: bool):
    left, right = ROWS[name]
    t0 = perf_counter()
    hits, candidates, checks = screened(left, right, start, stop)
    elapsed = perf_counter() - t0
    print(f"{name} [{start},{stop}] screened={stop-start+1} exact_checks={checks} candidates={candidates} hits={hits} seconds={elapsed:.3f}")
    if check_brute:
        t1 = perf_counter()
        expected = brute(left, right, start, stop)
        brute_elapsed = perf_counter() - t1
        assert hits == expected, (hits, expected)
        print(f"{name} brute_hits={expected} seconds={brute_elapsed:.3f} MATCH")


def run_tangent_case(name: str, start: int, stop: int):
    left, right = ROWS[name]
    t0 = perf_counter()
    hits, blocks, points, checks = tangent_lattice_screened(left, right, start, stop)
    elapsed = perf_counter() - t0
    expected = brute(left, right, start, stop)
    assert hits == expected, (hits, expected)
    print(f"{name} tangent_lattice [{start},{stop}] blocks={blocks} lattice_points={points} exact_checks={checks} hits={hits} seconds={elapsed:.3f} MATCH")


if __name__ == "__main__":
    run_case("control42", 4, 10_000, True)
    run_case("row9", 200_000_000_001, 200_000_200_000, True)
    run_case("row10", 100_000_000_001, 100_000_200_000, True)
    run_tangent_case("row9", 200_000_000_001, 200_000_200_000)
    run_tangent_case("row10", 100_000_000_001, 100_000_200_000)
