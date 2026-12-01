#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

namespace {
using Number = std::uint64_t;
constexpr Number scale = 100'000'000;
constexpr Number denominator = 1000;
constexpr Number modulus = 7 * 11 * 13 * 17 * 19 * 23;
constexpr std::array primes = {7, 11, 13, 17, 19, 23};
constexpr int short_costs = 10;

Number ceil_divide(Number n, Number d) {
    return n / d + (n % d != 0);
}

template<Number numerator>
bool verify(int phase, int blocks, const std::vector<int>& residues,
            const std::vector<int>& index) {
    std::array<Number, short_costs * 4 + 4> weights{};
    weights[0] = scale;
    for (int i = 1; i < static_cast<int>(weights.size()); ++i) {
        weights[i] = ceil_divide(numerator * weights[i - 1], denominator);
    }
    constexpr Number d4 = denominator * denominator * denominator * denominator;
    constexpr Number n4 = numerator * numerator * numerator * numerator;
    const Number first_omitted = weights[phase + 4 * short_costs];
    if (first_omitted > UINT64_MAX / d4) {
        return false;
    }
    const Number tail = ceil_divide(d4 * first_omitted, d4 - n4);
    std::array<Number, short_costs> factors{};
    factors[0] = (1 << phase) % modulus;
    for (int i = 1; i < short_costs; ++i) {
        factors[i] = (16 * factors[i - 1]) % modulus;
    }
    std::vector<std::array<int, short_costs>> edges(residues.size());
    for (std::size_t i = 0; i < residues.size(); ++i) {
        for (int j = 0; j < short_costs; ++j) {
            edges[i][j] = index[(factors[j] * residues[i] + modulus - 1) % modulus];
        }
    }

    std::vector<Number> previous(residues.size() + 1, scale);
    std::vector<Number> next(previous.size());
    previous[0] = 0;
    Number peak = scale;
    Number row_weight = tail;
    for (int i = 0; i < short_costs; ++i) {
        row_weight += weights[phase + 4 * i];
    }
    for (int step = 0; step < blocks; ++step) {
        if (peak > UINT64_MAX / row_weight) {
            return false;
        }
        const Number omitted = peak * tail;
        peak = 0;
        for (std::size_t i = 0; i < residues.size(); ++i) {
            Number value = omitted;
            for (int j = 0; j < short_costs; ++j) {
                value += weights[phase + 4 * j] * previous[edges[i][j]];
            }
            next[i + 1] = ceil_divide(value, scale);
            peak = std::max(peak, next[i + 1]);
        }
        previous.swap(next);
    }
    std::cout << "Costs " << phase << " modulo 4: weight at most " << peak << '/' << scale
              << " after " << blocks << " steps.\n";
    return peak < scale;
}
} // namespace

int main() {
    constexpr Number n2 = 841 * 841;
    constexpr Number d2 = denominator * denominator;
    static_assert(2 * n2 * n2 > d2 * d2);
    static_assert(2ULL * 841 * 880 * 880 * 880 * 880 > d2 * d2 * denominator);
    std::vector<int> index(modulus);
    std::vector<int> residues;
    for (int r = 0; r < static_cast<int>(modulus); ++r) {
        if (std::all_of(primes.begin(), primes.end(), [r](int p) {
                return r % p != 0 && r % p != p - 1;
            })) {
            residues.push_back(r);
            index[r] = static_cast<int>(residues.size());
        }
    }
    return verify<841>(1, 86, residues, index) && verify<841>(3, 3, residues, index)
        && verify<880>(3, 24, residues, index) ? 0 : 1;
}
