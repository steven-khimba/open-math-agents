// Adapt the power-of-two order test in erdos939/binary_test.py.
// For odd prime A != 3 every prime p dividing (2^A+1)/3 has
// order 2A and (-2/p)=1. Only candidates 1 or 3 mod 8 need checking.
// Test composites too. A zero count rules out every prime in the range.
#include <cstdint>
#include <cstdio>
#include <initializer_list>

using U = std::uint64_t;
static U binary_residue(U p, unsigned a) {
    U r = 1;
    for (int k = 10; k >= 0; --k) {
        r = (static_cast<__uint128_t>(r) * r) % p;
        if ((a >> k) & 1) {
            r *= 2;
            if (r >= p) r -= p;
        }
    }
    return r;
}

int main() {
    for (unsigned a : {1433, 1697, 1777, 1913, 1987, 1993}) {
        if (a <= 31 || a >= 2048 || !(a & 1)) return 1;
        for (unsigned d = 3; d*d <= a; d += 2)
            if (a % d == 0) return 1;
        U tests = 0, hits = 0;
        for (U p = 2*a+1; p <= (1ULL<<40); p += 2*a) {
            if ((p & 7) > 3 || p%3 == 0 || p%5 == 0 || p%7 == 0 ||
                p%11 == 0 || p%13 == 0 || p%17 == 0 || p%19 == 0 ||
                p%23 == 0 || p%29 == 0 || p%31 == 0) continue;
            ++tests;
            if (binary_residue(p, a) == p-1) {
                if (a != 1987 || p != 11923) return 2;
                ++hits;
            }
        }
        std::printf("A=%u tested %llu hits %llu\n", a,
                    (unsigned long long)tests, (unsigned long long)hits);
        if (hits != (a == 1987 ? 1U : 0U)) return 3;
    }
}
