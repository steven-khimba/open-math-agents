#include <array>
#include <cstdint>
#include <cstdlib>
#include <gmpxx.h>
#include <iostream>
#include <vector>

struct Leaf {
    unsigned span;
    unsigned charge;
    unsigned residue;
    mpz_class label;
};

int main(int argc, char **argv) {
    const unsigned span_limit = argc > 1 ? std::strtoul(argv[1], nullptr, 10) : 78;
    constexpr unsigned exponent = 556;
    constexpr unsigned mod = 139;
    std::array<mpz_class, exponent + 1> fifth;
    std::array<unsigned, exponent + 1> residues;
    std::array<std::vector<unsigned>, mod> root_charges;
    fifth[0] = 1;
    residues[0] = 1;
    for (unsigned j = 1; j <= exponent; ++j) {
        fifth[j] = 5 * fifth[j - 1];
        residues[j] = (5 * residues[j - 1]) % mod;
    }
    for (unsigned r = 1; r < mod; ++r) {
        for (unsigned k = 0; k <= exponent; k += 2) {
            if ((r * residues[k]) % mod == 1) root_charges[r].push_back(k);
        }
    }
    const mpz_class target = (fifth[exponent] + 1) / 626;
    std::vector<Leaf> leaves;
    mpz_class label;
    for (unsigned b = 1; b + 1 < span_limit; ++b) {
        for (unsigned j = 1 - (b & 1); j <= exponent; j += 2) {
            label = (fifth[j] << b) - 1;
            if (label > target) break;
            if (label < 7 || mpz_probab_prime_p(label.get_mpz_t(), 10) == 0) continue;
            leaves.push_back({b, j, unsigned(mpz_fdiv_ui(label.get_mpz_t(), mod)), label});
        }
    }
    std::cerr << "leaves " << leaves.size() << '\n';
    std::uint64_t chains = 0, forks = 0;
    mpz_class parent, common;
    auto check = [&](const mpz_class &child_product, unsigned charge, unsigned residue,
                     std::uint64_t &count) {
        for (unsigned k : root_charges[residue]) {
            if (charge + k > exponent) break;
            label = 2 * fifth[k] * child_product - 1;
            if (label > target) break;
            ++count;
            mpz_gcd(common.get_mpz_t(), label.get_mpz_t(), target.get_mpz_t());
            if (common != 1) {
                std::cout << "nontrivial gcd " << common << " from " << label << '\n';
                std::exit(1);
            }
        }
    };
    for (const Leaf &leaf : leaves) {
        for (unsigned b = 1; leaf.span + b + 1 <= span_limit; ++b) {
            for (unsigned j = 1 - (b & 1); leaf.charge + j <= exponent; j += 2) {
                unsigned value = ((residues[j] * leaf.residue) % mod);
                for (unsigned times = 0; times < b; ++times) value = (2 * value) % mod;
                const unsigned r = (value + mod - 1) % mod;
                if (root_charges[r].empty() || leaf.charge + j + root_charges[r].front() > exponent)
                    continue;
                parent = ((fifth[j] * leaf.label) << b) - 1;
                if (parent >= target) break;
                if (mpz_probab_prime_p(parent.get_mpz_t(), 10) == 0) continue;
                check(parent, leaf.charge + j, r, chains);
            }
        }
    }
    for (std::size_t i = 0; i < leaves.size(); ++i) {
        for (std::size_t j = i + 1; j < leaves.size(); ++j) {
            const Leaf &a = leaves[i], &b = leaves[j];
            if (a.span + b.span + 1 > span_limit || a.charge + b.charge > exponent) continue;
            unsigned r = (a.residue * b.residue) % mod;
            if (root_charges[r].empty() || a.charge+b.charge+root_charges[r].front() > exponent)
                continue;
            parent = a.label * b.label;
            check(parent, a.charge + b.charge, r, forks);
        }
    }
    std::cout << "span " << span_limit << ", leaves " << leaves.size() << ", chain roots "
              << chains << ", fork roots " << forks << ", no common factor\n";
}
