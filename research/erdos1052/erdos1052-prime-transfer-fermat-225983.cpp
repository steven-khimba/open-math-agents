// Enumerate the unresolved Fermat-root windows for transfer 225983.

#include <cstdint>
#include <iostream>

using u64 = std::uint64_t;
using u128 = __uint128_t;

int main() {
    constexpr u64 transfer = 225983;
    constexpr u64 cutoff = 450000000000000ULL;
    u64 tested = 0;
    u64 modular = 0;

    // The corresponding Python certificate checks the omitted indices
    // and excludes every root below the cutoff at indices >= 47.
    for (unsigned index = 14; index < 47; ++index) {
        if (index == 15 || index == 18 || index == 19 || index == 21) {
            continue;
        }
        const u64 exponent = 1ULL << index;
        const u64 first = 1 + 4 * exponent * (index % 2 ? 2 : 1);
        const u64 step = 12 * exponent;
        for (u64 p = first; p <= cutoff; p += step) {
            if (p % 18 == 17 || (p % 18 == 11 && (p + 1) % transfer != 0)
                    || p % 5 == 0 || p % 7 == 0 || p % 11 == 0 || p % 13 == 0) {
                continue;
            }
            ++tested;
            u64 residue = 2;
            for (unsigned bit = 0; bit < index; ++bit) {
                residue = static_cast<u64>(static_cast<u128>(residue) * residue % p);
            }
            if (residue == p - 1) {
                ++modular;
                std::cout << "candidate q=" << transfer << " index=" << index << " p=" << p << '\n';
            }
        }
    }
    std::cout << "summary bits=47 cutoff=" << cutoff << " tested=" << tested
              << " modular=" << modular << '\n';
}
