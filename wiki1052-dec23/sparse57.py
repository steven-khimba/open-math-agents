"""Finite search for Reserve57.md. Python 3, standard library only."""
from bisect import bisect_right
from functools import lru_cache
from math import isqrt, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

from sys import argv
BOUND = int(argv[1]) if len(argv)>1 else 2**24
LIMIT = 2**23 - 1


def oddpart(x):
    return x // (x & -x)


def h(x):
    return oddpart(x+1)


# Every entry above 1 is its smallest prime factor.
from array import array
spf = array("I",range(LIMIT+1))
for i in range(2, isqrt(LIMIT)+1):
    if spf[i] == i:
        for j in range(i*i, LIMIT+1, i):
            if spf[j] == j:
                spf[j] = i


@lru_cache(None)
def factors(n):
    if n>LIMIT:
        assert n<=LIMIT**2
        for p in range(2,isqrt(n)+1):
            if n%p==0:
                e=0
                while n%p==0:n//=p;e+=1
                return ((p,e),)+factors(n)
        return ((n,1),)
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
    assert p > 2 and (p>LIMIT or spf[p] == p)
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


def forced(m, multiple):
    return m != 0 and multiple % m == 0 and (multiple//m) % 2 == 1


def run(case):
    # case = min(2, v_2(a)).
    @lru_cache(None)
    def level(p):
        m = half_order(p)
        if not m:
            return 0
        return m if min(4, m & -m) == 2**case else 0

    visits = maximum = 0

    def visit(left, seeds, pending, num, den, budget, last, multiple):
        nonlocal visits, maximum
        visits += 1
        assert 0 < num < den and budget >= 1


        # N/D is the selected abundance divided by two.
        r = 0
        while 3**(r+1) <= budget:
            r += 1
        k = sum(e for q, e in left.items() if q not in seeds)
        upper = den*(2*k+7*r+12)//(2*(den-num))
        # Selected seeds must retain all incoming copies forced by L.
        for q in seeds:
            modulus = q**(left[q]+1)
            if pow(2,multiple,modulus)==modulus-1:
                return
        due = pending.copy()
        for q in (3,5,11,13,17,19,29,37,41,43,97,113,241,257):
            if q not in left and forced(level(q), multiple):
                due.setdefault(q,0)
        minimum = reserved = 1
        for q, copies in due.items():
            power = q**copies
            y = max(q,power)
            while y <= last or num*(y+1) >= den*y:
                y *= q
            m = level(q)
            seedcost = power
            if m and (multiple==1 or (multiple & -multiple)==(m & -m)):
                # Use only the compulsory q-adic part, stopping before a conflict.
                z=lcm(multiple,m)
                while seedcost<=budget and y>seedcost:
                    if any(forced(level(u),z) for u in left if u not in seeds) or any(
                        pow(2,z,u**(left[u]+1))==u**(left[u]+1)-1 for u in seeds):
                        seedcost=budget+1
                        break
                    if pow(2,z,y//seedcost)==y//seedcost-1:break
                    new=z*q
                    if any(forced(level(u),new) for u in left if u not in seeds) or any(
                        pow(2,new,u**(left[u]+1))==u**(left[u]+1)-1 for u in seeds):
                        while pow(2,z,y//seedcost)!=y//seedcost-1:seedcost*=q
                        break
                    z=new
            else:seedcost=budget+1
            if forced(m,multiple) or h(y)>budget:reserved*=power
            minimum*=seedcost if forced(m,multiple) else min(seedcost,h(y))
            if minimum>budget:return
            odd_blocked = any(
                p in left and t > left[p] - int(p in seeds)
                for p, t in factors(h(q))
            )
            if odd_blocked and (h(y) > budget or forced(m, multiple)):
                # Every odd recipient of this even-power seed is 1 mod 4.
                free = prod(p**e for p, e in left.items()
                            if p % 4 == 1 and p not in seeds)
                cap = 2*free*isqrt((budget//power)**3)
                if y > cap: return
                upper = min(upper, cap)
            if seedcost > budget:
                if h(y) > budget:
                    return
                while h(y*q) <= budget:
                    y *= q
                upper = min(upper, y)

        if upper < last:
            return
        maximum = max(maximum, upper)
        lower=max(last,num//(den-num))
        if lower>=upper:return
        def candidates():
            if upper<=LIMIT:
                for i in range(bisect_right(values,lower),bisect_right(values,upper)):
                    yield blocks[i]
                return
            room=budget//minimum
            # At x the next block, h(x) can only use selected nonseeds,
            # seed payments, or repeated nonseeds with full power > x.
            cap=room if room**2<=lower else room**2
            assert cap<2000000,(case,upper,lower,left,pending,budget,reserved,minimum)
            divs=[1]
            for q,c in left.items():
                if q not in seeds:
                    divs=[d*q**i for d in divs for i in range(c+1) if d*q**i<=upper]
            possible=set()
            # Pending bases may use their reserved charges, so generate
            # their powers and allow their factors in seed successors.
            for q in due:
                powers=[1]
                while powers[-1]*q<=upper:
                    powers.append(powers[-1]*q)
                    if powers[-1]>lower:possible.add(powers[-1])
                divs=[d*r for d in divs for r in powers if d*r<=upper]
            for d in divs:
                for w in ([2,4] if case==0 else [2]):
                    for t in range((lower+1)//(d*w)+1,min(cap,(upper+1)//(d*w))+1):
                        if t%2:possible.add(t*d*w-1)
            for j in range(1,(upper+1).bit_length()):
                w=1<<j
                for t in range((lower+1)//w+1,min(room,(upper+1)//w)+1):
                    if t%2:possible.add(t*w-1)
            for x in sorted(possible):
                f=factors(x)
                if len(f)==1:yield x,*f[0]
        for x,p,e in candidates():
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
                    required *= min(h(y), value) if level(q) else h(y)
                    if cost*required > budget:
                        break
                if cost*required > budget:
                    continue
                m = level(p)
                nn, dd = num*(x+1), den*x
                if not forced(m, multiple) and cost*h(x)*required <= budget:
                    visit(remaining, seeds, rest, nn, dd, budget//(cost*h(x)),
                          x, multiple)
                if (m and e > used and cost*p**used*required <= budget
                        and (case < 2 or multiple == 1
                             or (multiple & -multiple) == (m & -m))):
                    new_multiple = lcm(multiple, m)
                    if not any(forced(level(q), new_multiple)
                               for q in left if q not in seeds):
                        visit(remaining, seeds | {p}, rest, nn, dd,
                              budget//(cost*p**used), x, new_multiple)

    visit({}, set(), {}, 1, 2, BOUND, 0, 2 if case == 1 else 1)
    return visits, maximum


if __name__ == "__main__":
    for p in (3, 5, 7, 11, 13, 17, 19, 31, 41, 97, 257, 65537):
        for a in range(1, 601):
            assert forced(half_order(p), a) == (pow(2, a, p) == p-1)
    print("order comparisons", 12*600)
    print("budget", BOUND, "cutoff", LIMIT, "blocks", len(blocks))

    for case in map(int,argv[2:] or "012"):
        result = run(case)

        print("case", case, "states", result[0], "max upper", result[1], flush=True)
