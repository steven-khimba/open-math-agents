// Exhaustive small-square-factor screen for one-square conic intervals.
// Usage: dec16-a-screen LEFT RIGHT START STOP
// Checks every a in [START,STOP] for a powerful number a^2 b^3 in (LEFT,RIGHT).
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
    const unsigned long start = std::strtoul(argv[3], nullptr, 10);
    const unsigned long stop = std::strtoul(argv[4], nullptr, 10);
    if (start < 1 || stop < start) {
        std::fprintf(stderr, "require 1 <= START <= STOP\n");
        return 2;
    }
    const mpz_class upper = right - 1;
    mpz_class root;
    mpz_sqrt(root.get_mpz_t(), left.get_mpz_t());
    const mpz_class middle = (root + 1) * (root + 1);
    mpz_class a(static_cast<unsigned long>(start));
    mpz_class a2 = a * a;
    for (unsigned long i = start; i <= stop; ++i) {
        mpz_class q = upper / a2;
        mpz_class b;
        mpz_root(b.get_mpz_t(), q.get_mpz_t(), 3);
        mpz_class value = a2 * b * b * b;
        if (value > left && value != middle) {
            gmp_printf("hit a=%lu b=%Zd\n", i, b.get_mpz_t());
            std::fflush(stdout);
        }
        a2 += 2 * a + 1;
        a += 1;
    }
    return 0;
}
