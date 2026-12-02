// Exhaust an exact binary-forest completion. Build and replay as described in
// erdos1052-transfer243-exact.md. GMP stores the normalised root product.

#include <gmpxx.h>

#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string_view>
#include <unordered_map>
#include <utility>
#include <vector>

namespace {

using Wide = __uint128_t;
using Word = std::uint64_t;
using Integer = mpz_class;

constexpr std::array<unsigned, 6> powers_of_three{1, 3, 9, 27, 81, 243};
constexpr std::array<unsigned, 7> prime_bases{2, 3, 5, 7, 11, 13, 17};
constexpr int precision = 32;
constexpr int max_power = 94;
constexpr unsigned long long max_states = 200'000'000;
constexpr int first_fermat_stage = 20;
constexpr int last_fermat_stage = 71;
constexpr Wide charged_root_ceiling = Wide(1) << 74;
constexpr std::array<int, 26> excluded_later_stages{
    21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32, 36, 37, 38, 39, 40,
    42, 43, 48, 52, 55, 58, 61, 62, 63, 64};
static_assert(sizeof(unsigned long) >= sizeof(Word));

int bit_length(Wide value) {
    const auto high = static_cast<Word>(value >> 64);
    if (high != 0) return 128 - std::countl_zero(high);
    return 64 - std::countl_zero(static_cast<Word>(value));
}

Integer to_integer(Wide value) {
    const Word words[]{static_cast<Word>(value), static_cast<Word>(value >> 64)};
    Integer result;
    mpz_import(result.get_mpz_t(), 2, -1, sizeof(Word), 0, 0, words);
    return result;
}

Wide to_wide(const Integer& value) {
    if (value < 0 || mpz_sizeinbase(value.get_mpz_t(), 2) > 128) {
        throw std::runtime_error("integer outside the row range");
    }
    Word words[2]{};
    std::size_t written = 0;
    mpz_export(words, &written, -1, sizeof(Word), 0, 0, value.get_mpz_t());
    return (Wide(words[1]) << 64) | words[0];
}

Word modular_power(Word base, Word exponent, Word modulus) {
    Word result = 1;
    while (exponent != 0) {
        if (exponent & 1) result = (Wide(result) * base) % modulus;
        exponent >>= 1;
        if (exponent != 0) base = (Wide(base) * base) % modulus;
    }
    return result;
}

bool passes_prime_filter(Wide value) {
    if (value < 2) return false;
    for (unsigned base : prime_bases) {
        if (value % base == 0) return value == base;
    }
    Wide odd = value - 1;
    int squarings = 0;
    while (!(odd & 1)) {
        odd >>= 1;
        ++squarings;
    }

    if (value <= std::numeric_limits<Word>::max()) {
        for (unsigned base : prime_bases) {
            Word residue = modular_power(base, static_cast<Word>(odd), static_cast<Word>(value));
            if (residue == 1 || residue == value - 1) continue;
            for (int step = 1; step < squarings && residue != value - 1; ++step) {
                residue = (Wide(residue) * residue) % value;
            }
            if (residue != value - 1) return false;
        }
        return true;
    }

    const Integer modulus = to_integer(value);
    const Integer exponent = to_integer(odd);
    for (unsigned base : prime_bases) {
        Integer residue, start = base;
        mpz_powm(residue.get_mpz_t(), start.get_mpz_t(), exponent.get_mpz_t(), modulus.get_mpz_t());
        if (residue == 1 || residue == modulus - 1) continue;
        for (int step = 1; step < squarings && residue != modulus - 1; ++step) {
            residue = (residue * residue) % modulus;
        }
        if (residue != modulus - 1) return false;
    }
    return true;
}

struct WideHash {
    std::size_t operator()(Wide value) const {
        const auto high = static_cast<Word>(value >> 64);
        return std::hash<Word>{}(static_cast<Word>(value)) ^
               std::hash<Word>{}(high + 0x9e3779b97f4a7c15ULL);
    }
};

struct Prefix {
    std::vector<Wide> roots;
    Integer product_with_unspent_transfer;
    int exponent;
    int unspent;
};

// Smallest positive dyadic cost for which (odd * 2^cost) exceeds threshold.
int first_cost(Wide threshold, Wide odd) {
    return std::max(1, bit_length(threshold / odd));
}

class Search {
public:
    Search(bool omit_residual, bool fermat_only)
        : omit_residual_(omit_residual), fermat_only_(fermat_only) {}

    bool run(int budget) {
        stack_.push_back({{}, Integer(243), 7, budget});
        while (!stack_.empty()) {
            Prefix prefix = std::move(stack_.back());
            stack_.pop_back();
            if (++visited_ > max_states) throw std::runtime_error("state limit reached");
            if (visited_ % 5'000'000 == 0) std::cerr << "Visited " << visited_ << " states\n";
            if (fermat_only_ && prefix.unspent == 0 && !has_charged_fermat_root(prefix)) continue;
            max_exponent_ = std::max(max_exponent_, prefix.exponent);

            const Integer dyadic = Integer(1) << prefix.exponent;
            const Integer& product = prefix.product_with_unspent_transfer;
            const Integer gap = product - dyadic;
            if (gap <= 0) throw std::logic_error("prefix exceeds its abundance ceiling");
            const auto exponent = static_cast<unsigned>(prefix.exponent);
            const bool possible_exponent = !fermat_only_ ||
                (exponent >= (1U << first_fermat_stage) && std::has_single_bit(exponent) &&
                 prefix.unspent == 0);
            if (gap == 1 && exponent >= 81 && possible_exponent) {
                std::cout << "Exact relaxed completion at exponent " << prefix.exponent
                          << " after " << visited_ << " states\n";
                return false;
            }

            const Integer ceiling_cutoff = dyadic / gap;
            if (mpz_sizeinbase(ceiling_cutoff.get_mpz_t(), 2) >= max_power) {
                throw std::runtime_error("row cutoff exceeds the supported range");
            }
            const Wide last = prefix.roots.empty() ? 3 : prefix.roots.back();
            const Wide cutoff = std::max(last, to_wide(ceiling_cutoff));
            const int power = find_horizon(prefix, gap, cutoff);
            if (power == 0) continue;

            max_horizon_power_ = std::max(max_horizon_power_, power);
            max_roots_ = std::max(max_roots_, prefix.roots.size());
            std::vector<Wide> other_roots;
            other_roots.reserve(prefix.roots.size() + 1);
            visit_child_sets(prefix, gap, cutoff, power, 0, 1, other_roots);
        }
        std::cout << "Exhausted " << visited_ << " states, horizon 2^" << max_horizon_power_
                  << " - 2, maximum expanded roots " << max_roots_
                  << ", maximum prefix exponent " << max_exponent_;
        if (!fermat_only_) std::cout << ", abundance gap at least 2^-" << gap_bits_;
        std::cout << '\n';
        return true;
    }

private:
    bool allowed(Wide value) const {
        return value != 3 && (!omit_residual_ || (value != 23 && value != 137 && value != 547));
    }

    bool could_be_prime(Wide value) {
        const auto found = prime_cache_.find(value);
        if (found != prime_cache_.end()) return found->second;
        const bool passes = passes_prime_filter(value);
        if (prime_cache_.size() < 2'000'000) prime_cache_.emplace(value, passes);
        return passes;
    }

    // Every Fermat seed in scope has a prime divisor 2 modulo 3. After
    // all five returns are spent, no future simple row can be such a
    // charged divisor. One of the current roots must still qualify.
    bool charged_fermat_root(Wide value, int exponent) const {
        if (value >= charged_root_ceiling || value % 3 != 2 ||
            (value - 1) % (Wide(1) << (first_fermat_stage + 2)) != 0) return false;
        const Integer modulus = to_integer(value);
        Integer residue = 2;
        for (int stage = 0; stage <= last_fermat_stage; ++stage) {
            if (residue == modulus - 1) {
                return stage >= first_fermat_stage && exponent <= (Integer(1) << stage) &&
                       !std::binary_search(excluded_later_stages.begin(), excluded_later_stages.end(), stage);
            }
            if (residue == 1) return false;
            residue = (residue * residue) % modulus;
        }
        return false;
    }

    bool has_charged_fermat_root(const Prefix& prefix) const {
        return std::any_of(prefix.roots.begin(), prefix.roots.end(), [&](Wide root) {
            return charged_fermat_root(root, prefix.exponent);
        });
    }

    // Upper-bound the terminal contribution above 2^power - 2, in units
    // of 2^(-power-precision). All divisions round upwards.
    Word terminal_bound(int power, int budget) {
        Word& result = terminal_cache_[power][budget];
        if (result != 0) return result;

        const int end = std::max(power + 14, 31);
        const Wide first = Wide(1) << power;
        const Wide stop = Wide(1) << end;
        const Wide numerator = Wide(1) << (power + precision + 1);
        result = Word(4 + 2 * budget) << (precision - (end - power));
        for (int charge = 0; charge <= budget; ++charge) {
            const Wide odd = powers_of_three[charge];
            for (Wide successor = odd << first_cost(first - 1, odd); successor < stop;
                 successor <<= 1) {
                const Wide value = successor - 1;
                if (allowed(value) && could_be_prime(value)) {
                    result += static_cast<Word>((numerator + successor - 1) / successor);
                }
            }
        }
        return result;
    }

    int find_horizon(const Prefix& prefix, const Integer& gap, Wide cutoff) {
        // A proper completion spends at least one more unit of dyadic cost.
        // Its relative abundance gain must be at least (2*gap - 1)/(2*product).
        const Integer numerator = (gap << 1) - 1;
        const Integer denominator = prefix.product_with_unspent_transfer << 1;
        const auto twice_roots = static_cast<unsigned long>(2 * prefix.roots.size());
        int power = bit_length(cutoff + 1);
        if (power > max_power) throw std::runtime_error("initial horizon exceeds the supported range");

        const auto tail = static_cast<unsigned long>(terminal_bound(power - 1, prefix.unspent));
        const Integer scale = Integer(1) << (power - 1 + precision);
        const Integer boundary = to_integer(cutoff + 1);
        const Integer cutoff_denominator = scale * boundary;
        const Integer cutoff_numerator = twice_roots * scale + tail * boundary;
        if (cutoff_numerator * denominator < numerator * cutoff_denominator) {
            if (!fermat_only_) record_margin(prefix, gap, cutoff_numerator, cutoff_denominator);
            return 0;
        }
        for (; power <= max_power; ++power) {
            const auto upper = (twice_roots << precision) + terminal_bound(power, prefix.unspent);
            if (static_cast<unsigned long>(upper) * denominator < (numerator << (power + precision))) {
                if (!fermat_only_) {
                    record_margin(prefix, gap, Integer(static_cast<unsigned long>(upper)),
                                  Integer(1) << (power + precision));
                }
                return power;
            }
        }
        throw std::runtime_error("no certified horizon within the supported range");
    }

    void record_margin(const Prefix& prefix, const Integer& gap,
                       const Integer& tail_numerator, const Integer& tail_denominator) {
        const Integer& product = prefix.product_with_unspent_transfer;
        // If a continuation has relative gain at most t, its absolute
        // deficit below 243/128 is at least gap/product - t.
        const Integer denominator = product * tail_denominator;
        const Integer numerator = gap * tail_denominator - product * tail_numerator;
        if (numerator <= 0) throw std::logic_error("pruning did not preserve an abundance margin");
        if ((numerator << gap_bits_) >= denominator) return;
        const auto difference = mpz_sizeinbase(denominator.get_mpz_t(), 2) -
                                mpz_sizeinbase(numerator.get_mpz_t(), 2);
        gap_bits_ = difference + ((numerator << difference) < denominator);
    }

    void visit_child_sets(const Prefix& prefix, const Integer& gap, Wide cutoff, int power,
                          std::size_t index, Wide child_product, std::vector<Wide>& other_roots) {
        if (index == prefix.roots.size()) {
            extend(prefix, gap, cutoff, power, child_product, other_roots);
            return;
        }
        const Wide root = prefix.roots[index];
        other_roots.push_back(root);
        visit_child_sets(prefix, gap, cutoff, power, index + 1, child_product, other_roots);
        other_roots.pop_back();
        const Wide cap = ((Wide(1) << power) - 1) / 2;
        if (child_product <= cap / root) {
            visit_child_sets(prefix, gap, cutoff, power, index + 1, child_product * root, other_roots);
        }
    }

    void extend(const Prefix& prefix, const Integer& gap, Wide cutoff, int power,
                Wide child_product, const std::vector<Wide>& other_roots) {
        const Wide max_successor = (Wide(1) << power) - 1;
        for (int charge = 0; charge <= prefix.unspent; ++charge) {
            const Wide odd = child_product * powers_of_three[charge];
            if (odd > max_successor / 2) break;
            int cost = first_cost(cutoff + 1, odd);
            Wide successor = odd << cost;
            if (successor > max_successor) continue;

            const bool needs_new_charged_root = fermat_only_ && charge == prefix.unspent &&
                std::none_of(other_roots.begin(), other_roots.end(), [&](Wide root) {
                    return charged_fermat_root(root, prefix.exponent);
                });
            // A Fermat seed root is 1 modulo 4a, so its row cost is one.
            if (needs_new_charged_root && (charge == 0 || cost != 1 ||
                !charged_fermat_root(successor - 1, prefix.exponent))) continue;
            const Wide last_successor = needs_new_charged_root ? successor : max_successor;

            const Integer factor = prefix.product_with_unspent_transfer / to_integer(odd);
            for (; successor <= last_successor; successor <<= 1, ++cost) {
                const Wide value = successor - 1;
                if (!allowed(value) || !could_be_prime(value)) continue;
                if ((gap << cost) <= factor) throw std::logic_error("row violates the exact cutoff");
                if (prefix.exponent > std::numeric_limits<int>::max() - cost) {
                    throw std::runtime_error("exponent exceeds the supported range");
                }
                Prefix next{other_roots, (prefix.product_with_unspent_transfer << cost) - factor,
                            prefix.exponent + cost, prefix.unspent - charge};
                next.roots.push_back(value);
                stack_.push_back(std::move(next));
            }
        }
    }

    bool omit_residual_;
    bool fermat_only_;
    std::array<std::array<Word, 6>, max_power + 1> terminal_cache_{};
    std::unordered_map<Wide, bool, WideHash> prime_cache_;
    std::vector<Prefix> stack_;
    unsigned long long visited_ = 0;
    int max_horizon_power_ = 0;
    int max_exponent_ = 0;
    unsigned long gap_bits_ = 0;
    std::size_t max_roots_ = 0;
};

} // namespace

int main(int argc, char** argv) {
    if (argc != 3 || (std::string_view(argv[1]) != "core" && std::string_view(argv[1]) != "general") ||
        (std::string_view(argv[2]) != "4" && std::string_view(argv[2]) != "5" &&
         std::string_view(argv[2]) != "fermat")) {
        std::cerr << "Usage: transfer243-exact (core|general) (4|5|fermat)\n";
        return 2;
    }
    const bool omit_residual = std::string_view(argv[1]) == "core";
    const bool fermat_only = std::string_view(argv[2]) == "fermat";
    const int budget = fermat_only ? 5 : argv[2][0] - '0';
    try {
        Search search(omit_residual, fermat_only);
        return search.run(budget) ? 0 : 1;
    } catch (const std::exception& failure) {
        std::cerr << "Incomplete: " << failure.what() << '\n';
        return 2;
    }
}
