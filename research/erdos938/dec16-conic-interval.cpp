// Exhaust an open 128-bit interval using products a^2 b^3, without
// requiring b to be squarefree. Supply the left and right endpoints.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>

using Word = std::uint64_t;
using Wide = unsigned __int128;

constexpr Wide square(Word value) { return Wide{value} * value; }
constexpr Wide cube(Word value) { return square(value) * value; }

Wide parse(const std::string& value) {
    Wide result = 0;
    if (value.empty()) throw std::runtime_error("missing endpoint");
    for (char digit : value) {
        if (digit < '0' || digit > '9' || result > (~Wide{0} - (digit - '0')) / 10) {
            throw std::runtime_error("invalid endpoint");
        }
        result = result * 10 + (digit - '0');
    }
    return result;
}

std::string decimal(Wide n) {
    std::string result;
    do {
        result.push_back(static_cast<char>('0' + n % 10));
        n /= 10;
    } while (n);
    std::reverse(result.begin(), result.end());
    return result;
}

template<Wide (*Power)(Word)>
Word floor_root(Wide value, Word high) {
    Word low = 0;
    while (high - low > 1) {
        Word candidate = low + (high - low) / 2;
        if (Power(candidate) <= value) low = candidate;
        else high = candidate;
    }
    return low;
}

int main(int argc, char** argv) {
    if (argc != 3) throw std::runtime_error("supply two endpoints");
    const Wide left = parse(argv[1]), right = parse(argv[2]);
    constexpr Word cube_cap = 6500000000000ULL;
    static_assert(square(cube_cap) <= ~Wide{0} / cube_cap);
    if (left == 0 || left >= right || right > cube(cube_cap)) {
        throw std::runtime_error("interval outside supported range");
    }

    Wide upper = right - 1;
    Word split = 0;
    while (cube(split + 1) <= upper / square(split + 1)) ++split;
    std::cout << "split=" << split << '\n';
    std::uint64_t representations = 0;
    auto print_hit = [&](Word a, Word b) {
        ++representations;
        std::cout << "a=" << a << " b=" << b << " value=" << decimal(square(a) * cube(b)) << '\n';
    };

    Word a_cap = std::numeric_limits<Word>::max();
    for (Word b = 1; b <= split; ++b) {
        Word a = floor_root<square>(upper / cube(b), a_cap);
        a_cap = a + 1;
        for (; a && square(a) * cube(b) > left; --a) print_hit(a, b);
    }

    Word b_cap = cube_cap;
    for (Word a = 1; a <= split; ++a) {
        Word b = floor_root<cube>(upper / square(a), b_cap);
        b_cap = b + 1;
        for (; b > split && square(a) * cube(b) > left; --b) print_hit(a, b);
    }
    std::cout << "rows=" << 2 * split << " representations=" << representations << '\n';
}
