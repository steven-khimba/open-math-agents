// Exact discriminant sieve for high signed valuations of a primitive factor product.
#include <array>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <vector>

using u64 = std::uint64_t;
constexpr unsigned order = 1112;

struct QuadraticSieve {
    unsigned prime;
    std::vector<bool> allowed;

    QuadraticSieve(unsigned modulus, const mpz_class& x2, const mpz_class& q, int sign)
        : prime(modulus), allowed(modulus, false) {
        std::vector<bool> square(prime, false);
        for (unsigned r = 0; r < prime; ++r) square[(r*r)%prime] = true;
        const unsigned leading = mpz_fdiv_ui(x2.get_mpz_t(), prime);
        const unsigned constant = (4*mpz_fdiv_ui(q.get_mpz_t(), prime))%prime;
        for (unsigned r = 0; r < prime; ++r) {
            const unsigned residue = (int(leading*r*r + 5*prime - constant) + sign*int(4*r))%int(prime);
            allowed[r] = square[residue];
        }
    }

    bool accepts(u64 value) const { return allowed[value%prime]; }
};

mpz_class power5(unsigned exponent) {
    mpz_class output;
    mpz_ui_pow_ui(output.get_mpz_t(), 5, exponent);
    return output;
}

bool exclude(unsigned charge, int sign) {
    const mpz_class x = power5(charge);
    const mpz_class square_x = x*x;
    const mpz_class r = power5(556-3*charge);
    const mpz_class q = x*r;
    const mpz_class square_lower = sign < 0 ? x-r : x;
    mpz_class minimum;
    mpz_sqrt(minimum.get_mpz_t(), square_lower.get_mpz_t());
    if (minimum*minimum < square_lower) ++minimum;
    const mpz_class ceiling = (2*q)/(x*minimum+2*sign);
    if (!ceiling.fits_ulong_p()) return false;
    const u64 upper = ceiling.get_ui();
    const mpz_class modulus = order;
    mpz_class inverse;
    if (!mpz_invert(inverse.get_mpz_t(), square_x.get_mpz_t(), modulus.get_mpz_t())) return false;
    const mpz_class residue = ((627-2*sign)*inverse)%modulus;
    const u64 first = residue == 0 ? order : residue.get_ui();
    const u64 end = upper < first ? 0 : (upper-first)/order;

    const std::array<unsigned, 7> wheel_primes{3,5,7,11,13,17,19};
    std::vector<u64> wheel{0};
    u64 period = 1;
    for (unsigned p : wheel_primes) {
        const QuadraticSieve test(p, square_x, q, sign);
        std::vector<u64> next;
        for (u64 prior : wheel) {
            for (unsigned k = 0; k < p; ++k) {
                const u64 z = prior+k*period;
                if (test.accepts(first+order*z)) next.push_back(z);
            }
        }
        wheel.swap(next);
        period *= p;
    }
    const std::array<unsigned, 12> extra_primes{23,29,31,37,41,43,47,53,59,61,67,71};
    std::vector<QuadraticSieve> extra;
    for (unsigned p : extra_primes) extra.emplace_back(p, square_x, q, sign);

    u64 exact = 0;
    for (u64 block = 0; block <= end; block += period) {
        for (u64 offset : wheel) {
            const u64 t = first+order*(block+offset);
            if (t > upper) continue;
            bool possible = true;
            for (const QuadraticSieve& test : extra) {
                if (!test.accepts(t)) { possible = false; break; }
            }
            if (!possible) continue;
            ++exact;
            const mpz_class t_big = static_cast<unsigned long>(t);
            const mpz_class discriminant = t_big*t_big*square_x-4*(q-sign*t_big);
            if (discriminant >= 0 && mpz_perfect_square_p(discriminant.get_mpz_t())) {
                std::cout << "unresolved " << sign << ' ' << charge << ' ' << t << '\n';
                return false;
            }
        }
    }
    std::cout << "sign " << sign << ", valuation " << charge << ", t bound " << upper << ", residue " << first
              << " mod " << order << ", exact square checks " << exact << ", none square\n";
    return true;
}

int main() {
    for (int sign : {-1,1}) {
        for (unsigned j = 153; j <= 158; ++j) if (!exclude(j, sign)) return 1;
    }
}
