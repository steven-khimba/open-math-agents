// Enumerate conservative optional-pair candidates after 109,157.

#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using Integer = std::uint64_t;
using Wide = __uint128_t;

#if defined(ERDOS1052_RESIDUAL_139021)
static constexpr Integer low = 42'572'416;
static constexpr Integer high = 85'144'833;
static constexpr Integer numerator = 304'520'495'744;
static constexpr Integer denominator = 304'520'488'591;
static constexpr Integer precision = 100'000'000'000'000'000;
static constexpr Integer abundance_error = 3;
static constexpr Integer sieve_limit = 10000;
static constexpr bool saturated13 = true;
static constexpr std::array<Integer, 11> known{3, 5, 7, 11, 13, 79, 109, 157, 5347, 65537, 139021};
static constexpr std::array<Integer, 3> returns{109, 157, 139021};
#elif defined(ERDOS1052_RESIDUAL_138841)
static constexpr Integer low = 70'601'988;
static constexpr Integer high = 141'203'977;
static constexpr Integer numerator = 3'953'640'758'912;
static constexpr Integer denominator = 3'953'640'702'913;
static constexpr Integer precision = 100'000'000'000'000'000;
static constexpr Integer abundance_error = 3;
static constexpr Integer sieve_limit = 12000;
static constexpr bool saturated13 = false;
static constexpr std::array<Integer, 11> known{3, 5, 7, 11, 13, 79, 109, 157, 6311, 65537, 138841};
static constexpr std::array<Integer, 4> returns{13, 109, 157, 138841};
#else
static constexpr Integer low = 2'258'799'706;
static constexpr Integer high = 4'517'599'413;
static constexpr Integer numerator = 3'946'123'086'464;
static constexpr Integer denominator = 3'946'123'084'717;
static constexpr Integer precision = 10'000'000'000'000'000'000ULL;
static constexpr Integer abundance_error = 2;
static constexpr Integer sieve_limit = 68000;
static constexpr bool saturated13 = false;
static constexpr std::array<Integer, 11> known{3, 5, 7, 11, 13, 79, 109, 157, 6299, 65537, 138577};
static constexpr std::array<Integer, 4> returns{13, 109, 157, 138577};
#endif
static constexpr Integer difference = numerator - denominator;
static constexpr Integer smooth_limit = 1'000'000'000'000'000'000;
static_assert(high < sieve_limit * sieve_limit);

static unsigned return_bit(Integer prime) {
    const auto index = std::find(returns.begin(), returns.end(), prime);
    return index == returns.end() ? 0 : 1U << (index - returns.begin());
}

struct Successor {
    std::array<Integer, 2> extra{};
    unsigned count = 0;
    unsigned return_mask = 0;

    void add(Integer prime, unsigned exponent) {
        const unsigned bit = return_bit(prime);
        if (bit != 0 && exponent > 1) {
            count = 3;
        }
        return_mask |= bit;
        if (std::binary_search(known.begin(), known.end(), prime)) {
            return;
        }
        if (count < extra.size()) {
            extra[count] = prime;
        }
        ++count;
    }
};

struct SmoothPart {
    Integer value;
    unsigned return_mask;
};

static bool eligible(Integer value) {
    return value % 12 == 1 && value % 5 != 0 && value % 5 != 4
        && value % 7 != 0 && value % 7 != 6
        && (!saturated13 || (value % 13 != 0 && value % 13 != 12));
}

static bool compatible_pair(Integer first, Integer middle) {
    // At 139021 exactly one optional component is 5 mod 8.
    // The huge receiver is 1 mod 8, so the 5 mod 8 component must be first or middle.
    return eligible(middle) && (!saturated13 || first % 8 != middle % 8);
}

static bool can_be_huge_recipient(Integer prime) {
    return prime % 256 == 1;
}

static Wide ceil_div(Wide numerator, Wide denominator) {
    return (numerator + denominator - 1) / denominator;
}

static std::vector<Integer> sieve_primes(Integer cap) {
    std::vector<bool> sieve(cap + 1, true);
    std::vector<Integer> primes;
    for (Integer p = 2; p <= cap; ++p) {
        if (!sieve[p]) {
            continue;
        }
        primes.push_back(p);
        for (Integer multiple = p * p; multiple <= cap; multiple += p) {
            sieve[multiple] = false;
        }
    }
    return primes;
}

static Integer inverse_mod(Integer small, Integer prime) {
    for (Integer multiple = 1; multiple < small; ++multiple) {
        const Integer candidate = multiple * prime + 1;
        if (candidate % small == 0) {
            return candidate / small;
        }
    }
    std::abort();
}

static Integer first_index(Integer segment_start, Integer inverse, Integer prime) {
    return (2 * prime - inverse - segment_start % prime) % prime;
}

static void smooth(unsigned index, Integer value, unsigned return_mask, std::vector<SmoothPart>& output) {
    if (index == known.size()) {
        output.push_back({value, return_mask});
        return;
    }
    const Integer prime = known[index];
    if (prime == 3 || prime == 5 || prime == 7 || (saturated13 && prime == 13)) {
        smooth(index + 1, value, return_mask, output);
        return;
    }
    const unsigned bit = return_bit(prime);
    while (true) {
        smooth(index + 1, value, return_mask, output);
        if (value > smooth_limit / prime || (return_mask & bit)) {
            return;
        }
        value *= prime;
        return_mask |= bit;
    }
}

int main() {
    const auto primes = sieve_primes(sieve_limit);
    std::vector<SmoothPart> smooth_values;
    smooth(0, 1, 0, smooth_values);
    std::sort(smooth_values.begin(), smooth_values.end(), [](const auto& a, const auto& b) {
        return a.value < b.value;
    });
    std::cerr << "smooth " << smooth_values.size() << '\n';

    std::vector<Integer> inverse6, inverse12;
    for (Integer prime : primes) {
        inverse6.push_back(prime > 3 ? inverse_mod(6, prime) : 0);
        inverse12.push_back(prime > 3 ? inverse_mod(12, prime) : 0);
    }

    Integer num_primes = 0, no_extra = 0, fits_support = 0, forced_huge = 0, wide_band = 0, unresolved = 0;
    const Integer start = (low + 10) / 12;
    const Integer stop = (high - 1) / 12;
    constexpr Integer segment_size = 100000;
    for (Integer t = start; t <= stop; t += segment_size) {
        const Integer size = std::min(segment_size, stop - t + 1);
        std::vector<bool> prime_flags(size, true);
        std::vector<Integer> remainders(size);
        std::vector<Successor> successors(size);
        for (Integer i = 0; i < size; ++i) {
            remainders[i] = 6 * (t + i) + 1;
        }

        for (std::size_t k = 2; k < primes.size(); ++k) {
            const Integer prime = primes[k];
            for (Integer i = first_index(t, inverse12[k], prime); i < size; i += prime) {
                prime_flags[i] = false;
            }
        }
        for (std::size_t k = 2; k < primes.size(); ++k) {
            const Integer prime = primes[k];
            if (prime * prime > 6 * (t + size - 1) + 1) {
                break;
            }
            for (Integer i = first_index(t, inverse6[k], prime); i < size; i += prime) {
                if (!prime_flags[i] || successors[i].count > 2) {
                    continue;
                }
                unsigned exponent = 0;
                while (remainders[i] % prime == 0) {
                    remainders[i] /= prime;
                    ++exponent;
                }
                successors[i].add(prime, exponent);
            }
        }

        for (Integer i = 0; i < size; ++i) {
            const Integer first = 12 * (t + i) + 1;
            if (!prime_flags[i] || !eligible(first)) {
                continue;
            }
            ++num_primes;
            Successor& successor = successors[i];
            if (successor.count > 2) {
                continue;
            }
            if (remainders[i] > 1) {
                successor.add(remainders[i], 1);
            }
            if (successor.count == 0) {
                // This small smooth case is independently replayed in Python.
                std::cout << "no-extra " << first << '\n';
                ++no_extra;
                continue;
            }
            const auto& extra = successor.extra;
            if (successor.count > 2
                || (successor.count == 2 && !can_be_huge_recipient(extra[0])
                    && !can_be_huge_recipient(extra[1]))) {
                continue;
            }
            ++fits_support;

            const Wide scale = Wide(denominator) * (first + 1);
            const Wide gap = Wide(difference) * first - denominator;
            const Wide upper_reciprocal = ceil_div(scale, gap);
            // Write X = scale/gap. With a fixed abundance cap 1+E/P,
            // the last admissible middle component is at most
            // X + EX(X+1)/(P-EX). Rounding X up keeps this bound
            // conservative and avoids the overflowing product P*scale.
            const Wide scaled_error = abundance_error * upper_reciprocal;
            if (scaled_error >= precision) {
                std::cout << "wide-band " << first << ' ' << successor.count << ' '
                          << extra[0] << ' ' << extra[1] << '\n';
                ++wide_band;
                continue;
            }
            const Wide raw_high = upper_reciprocal
                + scaled_error * (upper_reciprocal + 1) / (precision - scaled_error);
            if (raw_high > smooth_limit) {
                std::cout << "wide-band " << first << ' ' << successor.count << ' '
                          << extra[0] << ' ' << extra[1] << '\n';
                ++wide_band;
                continue;
            }
            const Integer high_middle = static_cast<Integer>(raw_high);
            const Integer low_middle = std::max(first + 2, static_cast<Integer>(upper_reciprocal));
            if (high_middle < low_middle) {
                continue;
            }

            for (unsigned index = 0; index < successor.count; ++index) {
                const Integer other = extra[1 - index];
                if (successor.count == 2 && !can_be_huge_recipient(other)) {
                    continue;
                }
                const Integer base = extra[index];
                for (Wide power = base; power <= high_middle; power *= base) {
                    const Integer middle = static_cast<Integer>(power);
                    if (middle >= low_middle && compatible_pair(first, middle)) {
                        std::cout << "named-middle " << first << ' ' << middle << ' ' << base
                                  << ' ' << successor.count << ' ' << other << '\n';
                        ++unresolved;
                    }
                }
            }

            if (successor.count != 1 || !can_be_huge_recipient(extra[0])) {
                continue;
            }
            const Integer recipient = extra[0];
            ++forced_huge;
            const Integer low_half = (low_middle + 2) / 2;
            const Integer high_half = (high_middle + 1) / 2;
            for (const Integer first_power : std::array<Integer, 2>{1, first}) {
                Integer multiplier = first_power;
                while (multiplier <= high_half) {
                    auto part = std::lower_bound(smooth_values.begin(), smooth_values.end(),
                        ceil_div(low_half, multiplier), [](const auto& lhs, Wide rhs) {
                            return lhs.value < rhs;
                        });
                    while (part != smooth_values.end() && part->value <= high_half / multiplier) {
                        const Integer middle = 2 * part->value * multiplier - 1;
                        if (!(part->return_mask & successor.return_mask) && compatible_pair(first, middle)) {
                            std::cout << "free-middle " << first << ' ' << middle << ' ' << recipient << '\n';
                            ++unresolved;
                        }
                        ++part;
                    }
                    if (multiplier > high_half / recipient) {
                        break;
                    }
                    multiplier *= recipient;
                }
            }
        }
    }
    std::cerr << "nprime " << num_primes << " nzero " << no_extra << " nsupport " << fits_support
              << " nfinite " << forced_huge << " nwide " << wide_band << " nopen " << unresolved << '\n';
}
