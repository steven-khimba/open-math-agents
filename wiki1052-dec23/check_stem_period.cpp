// Independent replay of primitive-root counts using a prime bitmap and trial division.
// Compile with c++ -O2 -std=c++17 check_stem_period.cpp -o /tmp/stem-period
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

static int pow2mod(int exponent, int p) {
    std::int64_t a = 2, b = 1;
    while (exponent) {
        if (exponent & 1) b = b * a % p;
        a = a * a % p;
        exponent >>= 1;
    }
    return int(b);
}

int main() {
    constexpr int n = 12600000;
    std::vector<bool> prime(n+1,true), seen(n+1,false);
    std::vector<int> primes;
    for (int p = 2; p <= n; ++p) {
        if (!prime[p]) continue;
        primes.push_back(p);
        if (p <= n/p)
            for (int j = p*p; j <= n; j += p) prime[j] = false;
    }
    int count = 0, distinct = 0;
    for (int p : primes) {
        if (p % 8 != 3 && p % 8 != 5) continue;
        int rem = p-1;
        std::vector<int> factors;
        for (int q : primes) {
            if (q > rem/q) break;
            if (rem % q) continue;
            factors.push_back(q);
            do rem /= q; while (rem % q == 0);
        }
        if (rem > 1) factors.push_back(rem);
        bool primitive = true;
        for (int q : factors)
            if (pow2mod((p-1)/q, p) == 1) primitive = false;
        if (!primitive) continue;
        ++count;
        for (int q : factors) {
            if (q != 2 && !seen[q]) ++distinct;
            seen[q] = true;
        }
    }
    std::cout << count << " primitive root primes and " << distinct << " distinct odd factors\n";
    assert(count == 308514 && distinct == 77926);
}
