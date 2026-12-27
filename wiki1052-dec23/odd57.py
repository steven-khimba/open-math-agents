"""Finite search for Odd57.md. Python 3, standard library only."""
from bisect import bisect_right
from functools import lru_cache
from math import isqrt, lcm, prod
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")

BITS = 20
LIMIT = 2**19 - 1
MIN_A = (20_996_011 + 100)**3


def oddpart(x):
    return x // (x & -x)


def h(x):
    return oddpart(x+1)


# Every entry above 1 is its smallest prime factor.
spf = list(range(LIMIT+1))
for i in range(2, isqrt(LIMIT)+1):
    if spf[i] == i:
        for j in range(i*i, LIMIT+1, i):
            if spf[j] == j:
                spf[j] = i


@lru_cache(None)
def factors(n):
    assert 1 <= n <= LIMIT
    out = []
    m = n
    while m > 1:
        p = spf[m]
        e = 0
        while m % p == 0:
            e += 1
            m //= p
        out.append((p, e))
    assert prod(p**e for p, e in out) == n
    return tuple(out)


@lru_cache(None)
def half_order(p):
    assert p > 2 and spf[p] == p
    order = p-1
    for q, _ in factors(p-1):
        while order % q == 0 and pow(2, order//q, p) == 1:
            order //= q
    assert pow(2, order, p) == 1
    assert all(pow(2, order//q, p) != 1 for q, _ in factors(order))
    return order//2 if order % 2 == 0 else 0


blocks = []
for p in range(3, LIMIT+1, 2):
    if spf[p] == p:
        x, e = p, 1
        while x <= LIMIT:
            blocks.append((x, p, e))
            x, e = x*p, e+1
blocks.sort()
values = [x for x, p, e in blocks]
assert len(values) == len(set(values))


@lru_cache(None)
def omega(n):
    if n <= LIMIT:
        return sum(e for _, e in factors(n))
    return sum(factorint(n).values())


def consistent(left, seeds, multiple):
    """Some odd a with Omega(a)=2 realises all chosen statuses."""
    om = omega(multiple)
    if om > 2:
        return False
    if om == 2 and multiple < MIN_A:
        return False
    for p in left:
        if p in seeds:
            continue
        m = half_order(p)
        if not m:
            continue
        if om == 2 and multiple % m == 0:
            return False
        if om < 2 and (m == 1 or (multiple > 1 and m == multiple)):
            return False
    return True


def forced(m, multiple):
    """The level divides every possible odd a with Omega(a)=2."""
    if not m:
        return False
    om = omega(multiple)
    if om == 2:
        return multiple % m == 0
    return m == 1 or (multiple > 1 and m == multiple)


def can_seed(p, left, seeds, multiple):
    m = half_order(p)
    return (m != 0 and omega(m) <= 2
            and consistent(left | {p: 1}, seeds | {p}, lcm(multiple, m)))


def run(case):
    # case = min(2, v_2(a)).
    @lru_cache(None)
    def level(p):
        m = half_order(p)
        if not m:
            return 0
        return m if min(4, m & -m) == 2**case else 0

    visits = maximum = 0

    def visit(left, seeds, pending, num, den, budget, start, multiple):
        nonlocal visits, maximum
        visits += 1
        assert 0 < num < den and budget >= 1
        last = values[start-1] if start else 1

        # N/D is the selected abundance divided by two.
        r = 0
        while 3**(r+1) <= budget:
            r += 1
        k = sum(e for q, e in left.items() if q not in seeds)
        upper = den*(2*k+7*r+12)//(2*(den-num))
        for q, copies in pending.items():
            power = q**copies
            y = power
            while y <= last or num*(y+1) >= den*y:
                y *= q
            m = level(q)
            odd_blocked = any(
                p in left and t > left[p] - int(p in seeds)
                for p, t in factors(h(q))
            )
            if odd_blocked and (h(y) > budget or forced(m, multiple)):
                # Every odd recipient of this even-power seed is 1 mod 4.
                free = prod(p**e for p, e in left.items()
                            if p % 4 == 1 and p not in seeds)
                upper = min(upper, 2*free*isqrt((budget//power)**3))
            if not can_seed(q, left, seeds, multiple) or power > budget:
                if h(y) > budget:
                    return
                while h(y*q) <= budget:
                    y *= q
                upper = min(upper, y)

        if upper < last:
            return
        maximum = max(maximum, upper)
        assert upper <= LIMIT, (case, upper, left, seeds, multiple, pending)
        first = bisect_right(values, num//(den-num), lo=start)
        for i in range(first, bisect_right(values, upper, lo=first)):
            x, p, e = blocks[i]
            used = pending.get(p, 0)
            if p in left or used > e:
                continue
            assert num*(x+1) < den*x and x > last
            rest = pending.copy()
            rest.pop(p, None)
            remaining = left | {p: e-used}
            cost = 1
            for q, t in factors(h(x)):
                if q in left:
                    if q in seeds:
                        cost *= q**t
                    remaining[q] -= t
                    if remaining[q] < int(q in seeds):
                        break
                else:
                    rest[q] = rest.get(q, 0)+t
            else:
                if cost > budget:
                    continue
                required = 1
                for q, t in rest.items():
                    value = y = q**t
                    while y <= x:
                        y *= q
                    required *= (min(h(y), value)
                                 if can_seed(q, remaining, seeds, multiple)
                                 else h(y))
                    if cost*required > budget:
                        break
                if cost*required > budget:
                    continue
                m = level(p)
                nn, dd = num*(x+1), den*x
                if (not forced(m, multiple)
                        and consistent(remaining, seeds, multiple)
                        and cost*h(x)*required <= budget):
                    visit(remaining, seeds, rest, nn, dd, budget//(cost*h(x)),
                          i+1, multiple)
                if (m and omega(m) <= 2 and e > used
                        and cost*p**used*required <= budget
                        and (case < 2 or multiple == 1
                             or (multiple & -multiple) == (m & -m))):
                    new_multiple = lcm(multiple, m)
                    if consistent(remaining, seeds | {p}, new_multiple):
                        visit(remaining, seeds | {p}, rest, nn, dd,
                              budget//(cost*p**used), i+1, new_multiple)

    visit({}, set(), {}, 1, 2, 2**BITS, 0, 2 if case == 1 else 1)
    return visits, maximum


if __name__ == "__main__":
    print("bits", BITS, "cutoff", LIMIT, "blocks", len(blocks))
    for case in range(1):
        result = run(case)
        print("case", case, "states", result[0], "max upper", result[1], flush=True)
