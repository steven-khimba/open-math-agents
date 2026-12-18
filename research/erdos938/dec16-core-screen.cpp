// Exhaustive cube-factor screen for one-square conic intervals.
// Usage: dec16-core-screen LEFT RIGHT START STOP
// Checks every b in [START,STOP] for a powerful number a^2 b^3 in (LEFT,RIGHT).
#include <gmpxx.h>

#include <cinttypes>
#include <cstdio>
#include <cstdlib>

int main(int argc, char** argv) {
    if (argc != 5) {
        std::fprintf(stderr, "usage: %s LEFT RIGHT START STOP\n", argv[0]);
        return 2;
    }
    const mpz_class left(argv[1]), right(argv[2]);
    const uint64_t start = std::strtoull(argv[3], nullptr, 10);
    const uint64_t stop = std::strtoull(argv[4], nullptr, 10);
    if (start < 1 || stop < start) {
        std::fprintf(stderr, "require 1 <= START <= STOP\n");
        return 2;
    }
    mpz_class b(static_cast<unsigned long>(start));
    mpz_class b2 = b * b;
    mpz_class b3 = b2 * b;
    const mpz_class upper = right - 1;
    mpz_class root;
    mpz_sqrt(root.get_mpz_t(), left.get_mpz_t());
    const mpz_class middle = (root + 1) * (root + 1);
    for (uint64_t i = start; i <= stop; ++i) {
        mpz_class q = upper / b3;
        mpz_class a;
        mpz_sqrt(a.get_mpz_t(), q.get_mpz_t());
        mpz_class value = a * a * b3;
        if (value > left && value != middle) {
            gmp_printf("hit b=%" PRIu64 " a=%Zd\n", i, a.get_mpz_t());
            std::fflush(stdout);
        }
        b3 += 3 * b2 + 3 * b + 1;
        b2 += 2 * b + 1;
        b += 1;
    }
    return 0;
}
