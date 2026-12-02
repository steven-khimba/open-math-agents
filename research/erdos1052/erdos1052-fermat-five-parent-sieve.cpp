#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
// Exhaust the possible simple parents of 3 at the remaining Fermat stages.
// This complements verify_five_fermat in erdos1052-transfer243-pratt-sieve.gp.
using U = std::uint64_t;
struct Progression { U modulus; U residue; };
U power(U base, U exponent, U modulus) {
    U result = 1;
    while (exponent > 0) {
        if (exponent % 2 == 1) result = result * base % modulus;
        base = base * base % modulus;
        exponent /= 2;
    }
    return result;
}
int main() {
    constexpr U limit = 3 * (U{1} << 49);
    constexpr U segment_size = U{1} << 20;
    constexpr int sieve_limit = 10'000;
    std::array<bool, sieve_limit> composite{};
    std::vector<U> primes;
    for (int p = 2; p < sieve_limit; ++p) {
        if (composite[p]) continue;
        primes.push_back(p);
        for (int multiple = p*p; multiple < sieve_limit; multiple += p) composite[multiple] = true;
    }
    constexpr std::array stages{20, 24, 33, 34, 35, 41, 44, 45, 46, 47};
    constexpr std::array<U, stages.size()> expected{
        7909668, 493887, 926, 429, 212, 3, 0, 0, 0, 0
    };
    for (std::size_t stage_index = 0; stage_index < stages.size(); ++stage_index) {
        const int s = stages[stage_index];
        const U step = U{1} << (s+2);
        // p = 1 + j*step = 2 mod 3 exactly when j = step mod 3.
        const U first = 1 + (step % 3) * step;
        const U stride = 3 * step;
        const U count = first >= limit ? 0 : (limit-1-first)/stride + 1;
        std::vector<Progression> progressions;
        for (U p : primes) {
            if (p <= 3) continue;
            const U inverse = power(stride % p, p-2, p);
            // The candidates all exceed sieve_limit, so this detects composites.
            progressions.push_back({p, ((p-first%p)*inverse)%p});
            // A simple child of this residue would supply a second copy of 3.
            if (p != 5 && p % 3 == 2) {
                progressions.push_back({p, ((p-(first+1)%p)*inverse)%p});
            }
        }
        for (U j = 0; j < 3; ++j) {
            if ((first + 1 + j*stride) % 9 == 0) progressions.push_back({3,j});
        }
        U tested = 0;
        for (U start = 0; start < count; start += segment_size) {
            const U size = std::min(segment_size, count-start);
            std::vector<bool> eliminated(size);
            for (const auto& [modulus, residue] : progressions) {
                for (U offset = (residue+modulus-start%modulus)%modulus;
                     offset < size; offset += modulus) eliminated[offset] = true;
            }
            for (U offset = 0; offset < size; ++offset) {
                if (eliminated[offset]) continue;
                const U p = first + stride*(start+offset);
                ++tested;
                U residue = 2;
                for (int i = 0; i < s; ++i) {
                    residue = static_cast<__uint128_t>(residue)*residue % p;
                }
                if (residue == p-1) {
                    std::cout << "candidate s=" << s << " p=" << p << '\n';
                    return 1;
                }
            }
        }
        if (tested != expected[stage_index]) {
            std::cerr << "Unexpected sieve count at stage " << s << '\n';
            return 1;
        }
        std::cout << "s=" << s << " range=" << count << " tested=" << tested << '\n';
    }
}
