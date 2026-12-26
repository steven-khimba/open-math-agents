// c++ -O3 -std=c++17 -I/opt/homebrew/include check_prime_divisors.cpp -L/opt/homebrew/lib -lgmp -o /tmp/check-prime-divisors
// Independent of the quadratic, order and auxiliary prime sieves.
// Use only the necessary condition 2*3^h = 1 mod p, then exact division.
#include <cstdint>
#include <iostream>
#include <gmp.h>

static bool prime(unsigned long n) {
    if (n < 2) return false;
    for (unsigned long i=2; i<=n/i; ++i) if (n%i==0) return false;
    return true;
}

int main() {
    mpz_t y,q;
    mpz_inits(y,q,nullptr);
    int primes=0, tests=0, hits=0, composites=0;
    for (unsigned p=5; p<=100000; p+=2) {
        if (!prime(p)) continue;
        ++primes;
        mpz_set_ui(y,1);
        mpz_setbit(y,p);
        unsigned residue=6%p;
        // h < 2p/3 because 3^2 > 2^3, and q <= 2^p+1.
        for (unsigned h=1; 3*h < 2*p; h+=2, residue=(9*residue)%p) {
            if (residue!=1) continue;
            ++tests;
            mpz_ui_pow_ui(q,3,h);
            mpz_mul_2exp(q,q,2);
            mpz_sub_ui(q,q,1);
            if (!mpz_divisible_p(y,q)) continue;
            if (!mpz_fits_ulong_p(q)) {
                std::cerr << "unresolved primality for p=" << p << " h=" << h << '\n';
                return 1;
            }
            if (!prime(mpz_get_ui(q))) { ++composites; continue; }
            std::cout << p << ' ' << h << ' ' << mpz_get_ui(q) << '\n';
            ++hits;
        }
    }
    mpz_clears(y,q,nullptr);
    std::cout << "p in [5,100000], primes " << primes << ", exact divisions " << tests
              << ", prime hits " << hits << ", composite divisors " << composites << '\n';
}
