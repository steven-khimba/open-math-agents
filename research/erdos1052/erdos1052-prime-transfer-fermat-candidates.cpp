// Exhaust the enlarged Fermat-root cutoffs for selected prime transfers.

#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using u64 = std::uint64_t;
using u128 = __uint128_t;

static u64 multiply_modulo(u64 left, u64 right, u64 modulus) {
    return static_cast<u64>((static_cast<u128>(left) * right) % modulus);
}

static u64 fermat_residue(unsigned index, u64 modulus) {
    u64 value = 2 % modulus;
    for (unsigned step = 0; step < index; ++step) {
        value = multiply_modulo(value, value, modulus);
    }
    return value;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        std::cerr << "usage: " << argv[0] << " BITS PRIME_TRANSFER...\n";
        return 2;
    }
    const unsigned bits = std::stoul(argv[1]);
    if (bits < 10 || bits >= 61) {
        std::cerr << "BITS must lie between 10 and 60\n";
        return 2;
    }
    std::vector<u64> transfers;
    for (int index = 2; index < argc; ++index) {
        transfers.push_back(std::stoull(argv[index]));
    }

    const u64 cutoff = 3ULL << bits;
    u64 tested = 0;
    u64 modular = 0;
    for (unsigned index = 10; index < bits; ++index) {
        const u64 exponent = 1ULL << index;
        const u64 first = 1 + 4 * exponent * (index % 2 ? 2 : 1);
        const u64 step = 12 * exponent;
        for (u64 candidate = first; candidate <= cutoff; candidate += step) {
            // These are exactly the cheap filters in root_candidates().
            if (candidate % 18 == 17 || candidate % 5 == 0 || candidate % 7 == 0
                    || candidate % 11 == 0 || candidate % 13 == 0) {
                continue;
            }
            bool relevant = candidate % 18 != 11;
            if (!relevant) {
                for (u64 transfer : transfers) {
                    relevant = relevant || (candidate + 1) % transfer == 0;
                }
            }
            if (!relevant) {
                continue;
            }
            ++tested;
            if (fermat_residue(index, candidate) != candidate - 1) {
                continue;
            }
            ++modular;
            for (u64 transfer : transfers) {
                if (candidate % 18 != 11 || (candidate + 1) % transfer == 0) {
                    std::cout << "candidate q=" << transfer << " index=" << index
                              << " p=" << candidate << '\n';
                }
            }
        }
    }
    std::cout << "summary bits=" << bits << " cutoff=" << cutoff << " tested=" << tested
              << " modular=" << modular << '\n';
    return 0;
}
