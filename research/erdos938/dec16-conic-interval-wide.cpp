// clang++ -O3 -std=c++17 -I/opt/homebrew/include \
//   erdos938/dec16-conic-interval-wide.cpp -o /tmp/e938_conic_wide
#include <boost/multiprecision/cpp_int.hpp>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <stdexcept>

using Integer = boost::multiprecision::uint256_t;
using Word = std::uint64_t;

template<unsigned Exponent>
Integer power(const Integer& base) {
    if constexpr (Exponent == 2) return base * base;
    else return base * base * base;
}

template<unsigned Exponent>
Integer floor_root(const Integer& value, double estimate) {
    if (estimate < 0x1p52) {
        Integer candidate = static_cast<Word>(estimate);
        while (power<Exponent>(candidate) > value) --candidate;
        while (power<Exponent>(candidate + 1) <= value) ++candidate;
        return candidate;
    }

    Integer lower = 0, upper = Integer{1} << (boost::multiprecision::msb(value) / Exponent + 1);
    while (upper - lower > 1) {
        Integer candidate = (lower + upper) >> 1;
        if (power<Exponent>(candidate) <= value) lower = candidate;
        else upper = candidate;
    }
    return lower;
}

template<unsigned Exponent>
Integer row_root(const Integer& limit, const Integer& multiplier, double estimate) {
    if (estimate < 0x1p52) {
        Integer candidate = static_cast<Word>(estimate);
        // Estimates only choose the starting point; integer inequalities decide.
        while (power<Exponent>(candidate) * multiplier > limit) --candidate;
        while (power<Exponent>(candidate + 1) * multiplier <= limit) ++candidate;
        return candidate;
    }
    return floor_root<Exponent>(limit / multiplier, estimate);
}

int main(int argc, char** argv) {
    if (argc != 3) throw std::runtime_error("supply two positive endpoints");
    const Integer left(argv[1]), right(argv[2]);
    if (left == 0 || left >= right || boost::multiprecision::msb(right) >= 220) {
        throw std::runtime_error("invalid interval or endpoint exceeds supported size");
    }
    const Integer limit = right - 1;
    Word split = 0, split_upper = Word{1} << (boost::multiprecision::msb(limit) / 5 + 1);
    while (split_upper - split > 1) {
        Word candidate = split + (split_upper - split) / 2;
        if (power<2>(Integer{candidate}) * power<3>(Integer{candidate}) <= limit) split = candidate;
        else split_upper = candidate;
    }
    std::cout << "split=" << split << std::endl;
    const double sqrt_limit = std::sqrt(limit.convert_to<double>());
    const double cbrt_limit = std::cbrt(limit.convert_to<double>());
    Word count = 0;
    auto print_hit = [&](const Integer& a, const Integer& b, const Integer& value) {
        ++count;
        std::cout << "a=" << a << " b=" << b << " value=" << value << std::endl;
    };

    for (Word b = 1; b <= split; ++b) {
        const Integer multiplier = power<3>(Integer{b});
        const double estimate = sqrt_limit / (static_cast<double>(b) * std::sqrt(double(b)));
        Integer a = row_root<2>(limit, multiplier, estimate);
        for (Integer value = power<2>(a) * multiplier; value > left;
             value = power<2>(--a) * multiplier) {
            print_hit(a, Integer{b}, value);
        }
    }

    for (Word a = 1; a <= split; ++a) {
        const Integer multiplier = power<2>(Integer{a});
        const double estimate = cbrt_limit / std::cbrt(double(a) * double(a));
        Integer b = row_root<3>(limit, multiplier, estimate);
        for (Integer value = power<3>(b) * multiplier; b > split && value > left;
             value = power<3>(--b) * multiplier) {
            print_hit(Integer{a}, b, value);
        }
    }
    std::cout << "rows=" << 2 * split << " representations=" << count << '\n';
}
