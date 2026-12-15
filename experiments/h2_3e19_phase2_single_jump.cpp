// Screen bare phase-two paths with one edge of dyadic cost at least two.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>
#include <gmpxx.h>

namespace {
struct PrimeScreen {
    unsigned modulus;
    std::vector<unsigned> powers;
    std::vector<unsigned> first_composite;
};

std::vector<PrimeScreen> make_wheel(unsigned budget) {
    std::vector<PrimeScreen> wheel;
    for (unsigned p : {3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
                       59, 61, 67, 71, 73, 79, 83, 89, 97}) {
        std::vector<unsigned> powers(budget + 1, 1);
        for (unsigned h = 1; h <= budget; ++h) powers[h] = 2 * powers[h - 1] % p;
        std::vector<unsigned> first(p, budget + 1);
        unsigned residue = p - 1;
        for (unsigned step = 0; first[residue] > budget; ++step) {
            first[residue] = step;
            residue = residue * ((p + 1) / 2) % p;
        }
        wheel.push_back({p, std::move(powers), std::move(first)});
    }
    return wheel;
}
}

int main() {
    unsigned index;
    std::size_t part_count;
    if (!(std::cin >> index >> part_count) || index < 353 || index > 10000 || index % 2 == 0) {
        return 2;
    }
    const unsigned budget = 4 * index - 23;
    const unsigned modulus = 15 * index;
    const unsigned inverse_two = (modulus + 1) / 2;
    const mpz_class seed = ((mpz_class(1) << (4 * index)) + 1) / 17;
    const auto wheel = make_wheel(budget);

    // At least three cost-one edges must follow the exceptional edge.
    // The four successive high primes from that edge onwards force its
    // output to be 1 mod 3 and 5, as well as 1 mod index.
    std::vector<std::vector<unsigned>> jump_costs(modulus);
    unsigned wanted = inverse_two;
    for (unsigned e = 2; e + 3 < budget; ++e) {
        jump_costs[wanted].push_back(e);
        wanted = static_cast<std::uint64_t>(wanted) * inverse_two % modulus;
    }

    std::uint64_t tested = 0;
    std::uint64_t survivors = 0;
    std::vector<unsigned> odd_residues(wheel.size());
    std::vector<unsigned> lower_residues(wheel.size());
    for (std::size_t part = 0; part < part_count; ++part) {
        mpz_class odd_part;
        if (!(std::cin >> odd_part) || odd_part <= 0 ||
            mpz_even_p(odd_part.get_mpz_t())) return 2;
        for (std::size_t i = 0; i < wheel.size(); ++i) {
            odd_residues[i] = mpz_fdiv_ui(odd_part.get_mpz_t(), wheel[i].modulus);
        }
        unsigned bottom_residue = mpz_fdiv_ui(odd_part.get_mpz_t(), modulus);
        for (unsigned h = 1; h + 5 <= budget; ++h) {
            bottom_residue = 2 * bottom_residue % modulus;
            // These are residues of p-1, where p is the bottom row.
            unsigned lower_limit = budget - h - 5;
            bool bottom_composite = false;
            for (std::size_t i = 0; i < wheel.size(); ++i) {
                const auto& item = wheel[i];
                const unsigned p = item.modulus;
                lower_residues[i] = (item.powers[h] * odd_residues[i] + p - 2) % p;
                const unsigned failure = item.first_composite[lower_residues[i]];
                if (failure == 0) {
                    bottom_composite = true;
                    break;
                }
                lower_limit = std::min(lower_limit, failure - 1);
            }
            if (bottom_composite) continue;

            unsigned lower_shift = (bottom_residue + modulus - 2) % modulus;
            for (unsigned a = 0; a <= lower_limit; ++a) {
                const unsigned lower_prime_residue = (lower_shift + 1) % modulus;
                for (unsigned e : jump_costs[lower_prime_residue]) {
                    if (h + a + e + 3 > budget) break;
                    unsigned upper_limit = budget - h - a - e;
                    for (std::size_t i = 0; i < wheel.size(); ++i) {
                        const auto& item = wheel[i];
                        const unsigned p = item.modulus;
                        const unsigned x = (lower_residues[i] + 1) % p;
                        const unsigned upper_shift = (item.powers[e] * x + p - 2) % p;
                        const unsigned failure = item.first_composite[upper_shift];
                        if (failure <= 3) {
                            upper_limit = 0;
                            break;
                        }
                        upper_limit = std::min(upper_limit, failure - 1);
                    }
                    if (upper_limit < 3) continue;

                    const mpz_class bottom = (odd_part << h) - 1;
                    if (bottom <= 4095) continue;
                    const mpz_class x = ((bottom - 1) << a) + 1;
                    const mpz_class upper_shift = (x << e) - 2;
                    for (unsigned b = 3; b <= upper_limit; ++b) {
                        const mpz_class root = (upper_shift << b) + 1;
                        ++tested;
                        if (mpz_divisible_p(seed.get_mpz_t(), root.get_mpz_t())) {
                            ++survivors;
                            std::cout << root << ' ' << bottom << ' ' << a << ' ' << e << ' ' << b << '\n';
                        }
                    }
                }
                lower_shift = 2 * lower_shift % modulus;
                for (std::size_t i = 0; i < wheel.size(); ++i) {
                    lower_residues[i] = 2 * lower_residues[i] % wheel[i].modulus;
                }
            }
        }
    }
    std::cerr << "Index " << index << ": " << tested << " seed tests, "
              << survivors << " surviving trees.\n";
}
