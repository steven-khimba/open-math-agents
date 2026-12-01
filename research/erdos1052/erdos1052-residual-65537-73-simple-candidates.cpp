// Enumerate a conservative superset of surviving pairs of optional
// components at the stalled 73,541,27361 prefix.

#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using Integer = std::uint64_t;
using Wide = __uint128_t;

static constexpr Integer low = 181'472'427;
static constexpr Integer high = 362'945'023;
static constexpr Integer numerator = 8'990'325'535'360;
static constexpr Integer denominator = 8'990'325'485'819;
static constexpr Integer difference = numerator - denominator;
static constexpr Integer smooth_limit = 10'000'000'000'000'000;
static constexpr std::array<Integer, 11> known{3, 5, 7, 13, 37, 73, 271, 541, 13681, 27361, 65537};

struct ExtraBases {
    std::array<Integer, 2> values{};
    unsigned count = 0;

    void add(Integer prime) {
        if (std::binary_search(known.begin(), known.end(), prime)) {
            return;
        }
        if (count < values.size()) {
            values[count] = prime;
        }
        ++count;
    }
};

static bool eligible(Integer value) {
    return value % 12 == 1 && value % 7 != 0 && value % 7 != 6;
}

static Integer ceil_div(Wide numerator, Wide denominator) {
    return static_cast<Integer>((numerator + denominator - 1) / denominator);
}

static std::vector<Integer> primes_at_most(Integer cap) {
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

static Integer inverse_mod(Integer value, Integer prime) {
    for (Integer candidate = 1; candidate < prime; ++candidate) {
        if (value * candidate % prime == 1) {
            return candidate;
        }
    }
    std::abort();
}

static Integer first_index(Integer segment_start, Integer inverse, Integer prime) {
    return (2 * prime - inverse - segment_start % prime) % prime;
}

static void smooth(unsigned index, Integer value, std::vector<Integer>& output) {
    if (index == known.size()) {
        output.push_back(value);
        return;
    }
    const Integer prime = known[index];
    if (prime == 3 || prime == 7) {
        smooth(index + 1, value, output);
        return;
    }
    while (true) {
        smooth(index + 1, value, output);
        if (value > smooth_limit / prime) {
            break;
        }
        value *= prime;
    }
}

int main() {
    // All first candidates and their half-successors are below 20000^2.
    const auto primes = primes_at_most(20000);
    std::vector<Integer> smooth_values;
    smooth(0, 1, smooth_values);
    std::sort(smooth_values.begin(), smooth_values.end());
    std::cerr << "smooth " << smooth_values.size() << '\n';

    std::vector<Integer> inverse6, inverse12;
    for (Integer prime : primes) {
        inverse6.push_back(prime > 3 ? inverse_mod(6, prime) : 0);
        inverse12.push_back(prime > 3 ? inverse_mod(12, prime) : 0);
    }

    Integer num_primes = 0, fits_support = 0, forced_huge = 0, unbounded = 0, unresolved = 0;
    const Integer start = (low + 10) / 12;
    const Integer stop = (high - 1) / 12;
    constexpr Integer segment_size = 100000;
    for (Integer t = start; t <= stop; t += segment_size) {
        const Integer size = std::min(segment_size, stop - t + 1);
        std::vector<bool> prime_flags(size, true);
        std::vector<Integer> remainders(size);
        std::vector<ExtraBases> extras(size);
        for (Integer i = 0; i < size; ++i) {
            remainders[i] = 6 * (t + i) + 1;
        }

        // Let the first simple component be 12(t+i)+1, and its
        // half-successor therefore 6(t+i)+1. Neither is divisible by 2 or 3.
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
                if (!prime_flags[i] || extras[i].count > 2) {
                    continue;
                }
                while (remainders[i] % prime == 0) {
                    remainders[i] /= prime;
                }
                extras[i].add(prime);
            }
        }

        for (Integer i = 0; i < size; ++i) {
            const Integer first = 12 * (t + i) + 1;
            if (!prime_flags[i] || !eligible(first)) {
                continue;
            }
            ++num_primes;
            ExtraBases& extra = extras[i];
            if (extra.count > 2) {
                continue;
            }
            if (remainders[i] > 1) {
                extra.add(remainders[i]);
            }
            // The zero-extra case is certified by the Python replay.
            if (extra.count > 2 || extra.count == 0) {
                continue;
            }
            if (extra.count == 2 && extra.values[0] % 64 != 1 && extra.values[1] % 64 != 1) {
                continue;
            }
            ++fits_support;

            // After taking the first abundance factor, the target is
            // 1 + gap/scale. The fixed and huge components contribute
            // less than 1 + 3/precision (checked in the Python replay).
            const Wide scale = Wide(denominator) * (first + 1);
            const Wide gap = Wide(difference) * first - denominator;
            constexpr Integer precision = 1'000'000'000'000'000;
            if (Wide(precision) * gap <= 3 * scale) {
                std::cout << "unbounded " << first << ' ' << extra.count << ' '
                          << extra.values[0] << ' ' << extra.values[1] << '\n';
                ++unbounded;
                continue;
            }
            const Integer low_middle = std::max(first + 2, ceil_div(scale, gap));
            const Wide raw_high = Wide(precision + 3) * scale / (Wide(precision) * gap - 3 * scale);
            if (raw_high > smooth_limit) {
                std::cout << "large-band " << first << ' ' << extra.count << ' '
                          << extra.values[0] << ' ' << extra.values[1] << '\n';
                ++unbounded;
                continue;
            }
            const Integer high_middle = static_cast<Integer>(raw_high);
            if (high_middle < low_middle) {
                continue;
            }

            // Assign a named base to the middle component, and require
            // any second named base to be the huge recipient.
            for (unsigned index = 0; index < extra.count; ++index) {
                if (extra.count == 2 && extra.values[1 - index] % 64 != 1) {
                    continue;
                }
                const Integer base = extra.values[index];
                for (Wide power = base; power <= high_middle; power *= base) {
                    const Integer middle = static_cast<Integer>(power);
                    if (middle >= low_middle && eligible(middle)) {
                        std::cout << "named-middle " << first << ' ' << middle << ' ' << base
                                  << ' ' << extra.count << ' ' << extra.values[1 - index] << '\n';
                        ++unresolved;
                    }
                }
            }

            // Otherwise there is one named base, the huge recipient.
            // The middle successor can use the fixed bases, optionally
            // the first simple prime, and the huge recipient's base.
            if (extra.count != 1 || extra.values[0] % 64 != 1) {
                continue;
            }
            const Integer recipient = extra.values[0];
            ++forced_huge;
            const Integer low_half = (low_middle + 2) / 2;
            const Integer high_half = (high_middle + 1) / 2;
            for (const Integer first_power : std::array<Integer, 2>{1, first}) {
                Integer multiplier = first_power;
                while (multiplier <= high_half) {
                    auto part = std::lower_bound(smooth_values.begin(), smooth_values.end(),
                                                 ceil_div(low_half, multiplier));
                    while (part != smooth_values.end() && *part <= high_half / multiplier) {
                        const Integer middle = 2 * (*part) * multiplier - 1;
                        if (eligible(middle)) {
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
    std::cerr << "nprime " << num_primes << " nsupport " << fits_support << " nfinite "
              << forced_huge << " unbounded " << unbounded << " nopen " << unresolved << '\n';
}
