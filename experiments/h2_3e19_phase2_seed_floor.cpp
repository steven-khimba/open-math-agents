// Exact progression sieve for prime divisors of (2^(4*index)+1)/17.
#include <array>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <string_view>

namespace {
using Word = std::uint64_t;

bool read_word(std::string_view text, Word& value) {
    const auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), value);
    return error == std::errc{} && end == text.data() + text.size();
}

bool divides_seed(Word modulus, Word exponent, Word leading_bit) {
    Word residue = 1;
    for (Word bit = leading_bit; bit; bit >>= 1) {
        residue = static_cast<unsigned __int128>(residue) * residue % modulus;
        if (exponent & bit) {
            residue *= 2;
            if (residue >= modulus) residue -= modulus;
        }
    }
    return residue == modulus - 1;
}
}

int main(int argc, char **argv) {
    Word index, lo, hi;
    if (argc != 4 || !read_word(argv[1], index) || !read_word(argv[2], lo) ||
        !read_word(argv[3], hi) || index < 353 || index >= (Word{1} << 58) ||
        index % 2 == 0 || lo >= hi || hi > 62) {
        std::cerr << "Usage: " << argv[0] << " ODD_INDEX MIN_POWER MAX_POWER\n";
        return 2;
    }

    constexpr Word wheel = 3 * 5 * 7 * 11 * 13 * 17;
    const Word stride = 16 * index;
    const Word exponent = 4 * index;
    const Word lower = Word{1} << lo;
    const Word upper = Word{1} << hi;
    const Word first = (lower + stride - 2) / stride;
    const Word last = (upper - 2) / stride;
    Word leading_bit = 1;
    while (leading_bit <= exponent / 2) leading_bit <<= 1;

    std::array<bool, wheel> admissible;
    for (Word i = 0; i < wheel; ++i) {
        const Word residue = (stride % wheel) * i + 1;
        admissible[i] = residue % 3 && residue % 5 && residue % 7 &&
                        residue % 11 && residue % 13 && residue % 17;
    }
    Word position = first % wheel;
    for (Word k = first; k <= last; ++k) {
        const bool keep = admissible[position];
        if (++position == wheel) position = 0;
        if (!keep || k == 0) continue;
        const Word q = stride * k + 1;
        if (q % 19 == 0 || q % 23 == 0 || q % 29 == 0 || q % 31 == 0) continue;
        if (divides_seed(q, exponent, leading_bit)) std::cout << q << '\n';
    }
    std::cerr << "Checked index " << index << " through [2^" << lo << ", 2^" << hi << ").\n";
}
