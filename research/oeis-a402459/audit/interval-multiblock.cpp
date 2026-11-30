#include <charconv>
#include <cstdint>
#include <iostream>
#include <limits>
#include <string_view>

using Wide = __uint128_t;
using Word = std::uint64_t;
constexpr unsigned shard_digits = 3;

static bool parse(std::string_view input, Word& value) {
    const auto result = std::from_chars(input.data(), input.data() + input.size(), value);
    return result.ec == std::errc{} && result.ptr == input.data() + input.size();
}

template<class Number>
bool allowed(Number digits) {
    while (digits != 0) {
        if (digits % 3 == 2) return false;
        digits /= 3;
    }
    return true;
}

template<class Number>
struct Interval {
    Number lower;
    Number upper;
    Number cutoff;
    Number block;
    unsigned shard;

    void emit(Number residue, Number quotient) const {
        Number q = block;
        Number root = q * cutoff + residue;
        if (root < lower) {
            root += cutoff;
            ++q;
        }
        if (root > upper) return;
        for (;;) {
            if (allowed(quotient + 2 * q * residue + q * q * cutoff)) {
                std::cout << static_cast<Word>(root) << '\n';
            }
            if (upper - root < cutoff) return;
            root += cutoff;
            ++q;
        }
    }

    bool selected(unsigned remaining, Number digit) const {
        return remaining == 0 || digit == ((shard >> (remaining - 1)) & 1);
    }

    // The stored root is 1 mod 3. Its other sign is modulus - root.
    void paired(Number root, Number modulus, Number quotient, unsigned remaining) const {
        if (modulus == cutoff) {
            emit(root, quotient);
            emit(modulus - root, modulus + quotient - 2 * root);
            return;
        }

        const Number remainder = quotient % 3;
        const Number next_modulus = 3 * modulus;
        const unsigned next_remaining = remaining - (remaining != 0);
        for (Number digit = 0; digit < 2; ++digit) {
            if (!selected(remaining, digit)) continue;
            const Number lift = (remainder + 3 - digit) % 3;
            paired(root + lift * modulus, next_modulus,
                (quotient + 2 * lift * root + lift * lift * modulus) / 3, next_remaining);
        }
    }

    // The reference scan tries all three root lifts and rejects square digit 2.
    void unpaired(Number root, Number modulus, Number quotient, unsigned remaining) const {
        if (modulus == cutoff) {
            emit(root, quotient);
            return;
        }

        const Number next_modulus = 3 * modulus;
        const unsigned next_remaining = remaining - (remaining != 0);
        for (Number lift = 0; lift < 3; ++lift) {
            const Number lifted_quotient = quotient + 2 * lift * root + lift * lift * modulus;
            const Number digit = lifted_quotient % 3;
            if (digit != 2 && selected(remaining, digit)) {
                unpaired(root + lift * modulus, next_modulus, lifted_quotient / 3, next_remaining);
            }
        }
    }

    void run(bool use_pairing) const {
        if (use_pairing) {
            paired(1, 3, 0, shard_digits);
        } else {
            unpaired(1, 3, 0, shard_digits);
            unpaired(2, 3, 1, shard_digits);
        }
    }
};

int main(int argc, char** argv) {
    Word lower = 0;
    Word upper = 0;
    Word shard = 0;
    if (argc != 5 || !parse(argv[1], lower) || !parse(argv[2], upper) ||
        !parse(argv[4], shard) || lower == 0 || lower > upper || shard >= (1U << shard_digits)) {
        std::cerr << "Expected LOWER UPPER paired|unpaired SHARD, with 1 <= LOWER <= UPPER and SHARD in 0..7.\n";
        return 2;
    }
    const std::string_view mode(argv[3]);
    if (mode != "paired" && mode != "unpaired") {
        std::cerr << "Expected paired or unpaired.\n";
        return 2;
    }

    // At cutoff each residue has at most two representatives in the interval.
    // It is at least 81 so that all three bits of the shard are assigned.
    Wide cutoff = 81;
    while (2 * cutoff <= upper - lower) cutoff *= 3;
    const bool paired = mode == "paired";
    const auto number = static_cast<unsigned>(shard);
    constexpr auto word_max = std::numeric_limits<Word>::max();
    // Lifts are below three cutoffs. The initial output candidate is below
    // lower + cutoff, and later candidates are added only when in range.
    // The emitted quotient's nonnegative summands total floor(root^2 / cutoff).
    if (3 * cutoff <= word_max && Wide{lower} + cutoff - 1 <= word_max &&
        Wide{upper} * upper / cutoff <= word_max) {
        const auto modulus = static_cast<Word>(cutoff);
        Interval<Word>{lower, upper, modulus, lower / modulus, number}.run(paired);
    } else {
        Interval<Wide>{lower, upper, cutoff, lower / cutoff, number}.run(paired);
    }
    std::cout.flush();
    return std::cout ? 0 : 1;
}
