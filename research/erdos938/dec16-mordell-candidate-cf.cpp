// clang++ -O3 -std=c++17 erdos938/dec16-mordell-candidate-cf.cpp \
//   -I/opt/homebrew/include -L/opt/homebrew/lib -lgmpxx -lgmp -o /tmp/e938_mordell_cf
#include <cmath>
#include <cstddef>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>
#include <gmpxx.h>

struct Matrix {
    mpz_class a, b, c, d;
};

Matrix continuants(const std::vector<unsigned long>& digits, std::size_t first,
                   std::size_t last) {
    if (last - first <= 128) {
        Matrix result{1, 0, 0, 1};
        for (auto k = first; k < last; ++k) {
            mpz_class numerator = digits[k] * result.a + result.b;
            mpz_class denominator = digits[k] * result.c + result.d;
            result.b = std::exchange(result.a, std::move(numerator));
            result.d = std::exchange(result.c, std::move(denominator));
        }
        return result;
    }

    auto middle = first + (last - first) / 2;
    auto left = continuants(digits, first, middle);
    auto right = continuants(digits, middle, last);
    return {
        left.a * right.a + left.b * right.c, left.a * right.b + left.b * right.d,
        left.c * right.a + left.d * right.c, left.c * right.b + left.d * right.d
    };
}

int main() {
    constexpr unsigned long p = 39028039587479UL;
    auto integer_part = static_cast<unsigned long>(std::sqrt(static_cast<double>(p)));
    if (integer_part * integer_part >= p || (integer_part + 1) * (integer_part + 1) <= p) {
        throw std::runtime_error("invalid integer square root");
    }

    unsigned long offset = 0, denominator = 1, digit = integer_part;
    std::vector<unsigned long> digits;
    do {
        digits.push_back(digit);
        offset = denominator * digit - offset;
        denominator = (p - offset * offset) / denominator;
        digit = (integer_part + offset) / denominator;
        // The norm of the last convergent is the signed new denominator.
    } while (denominator != 2 || digits.size() % 2 != 0);

    auto convergent = continuants(digits, 0, digits.size());
    const mpz_class& x = convergent.a;
    const mpz_class& y = convergent.c;
    mpz_class upper = x * x - 2;
    if (upper != p * y * y || y % p != 0) {
        throw std::runtime_error("invalid norm-two candidate");
    }

    constexpr unsigned long b = 557;
    mpz_class quotient = (upper - 1) / (b * b * b);
    mpz_class coefficient;
    mpz_sqrt(coefficient.get_mpz_t(), quotient.get_mpz_t());
    mpz_class intruder = b * b * b * coefficient * coefficient;
    if (intruder <= (x - 2) * (x - 2) || intruder >= upper || intruder == (x - 1) * (x - 1)) {
        throw std::runtime_error("invalid intruder");
    }

    mpz_class modulus("100000000000000000000");
    std::cout << "convergent_terms=" << digits.size()
              << " x_mod_10^20=" << x % modulus
              << " intruder_square_coefficient_mod_10^20=" << coefficient % modulus << '\n';
}
