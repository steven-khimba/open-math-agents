// Exact rational tangent-strip screen, contiguous b range.
// Usage: dec19-strip LEFT RIGHT START STOP H
// Port of parallel-dec19/dec19-strip.py (the parallel agent's prototype).
#include <gmpxx.h>

#include <cinttypes>
#include <cstdio>
#include <cstdlib>
#include <vector>

namespace {

const mpz_class S = mpz_class(1) << 112;

// floor division for a positive divisor
mpz_class floor_div(const mpz_class& a, const mpz_class& b) {
    mpz_class q;
    mpz_fdiv_q(q.get_mpz_t(), a.get_mpz_t(), b.get_mpz_t());
    return q;
}

// Python's Fraction(a, b).limit_denominator(limit) for b > 0.
void limit_denominator(const mpz_class& a, const mpz_class& b, uint64_t limit,
                      mpz_class& p_out, mpz_class& q_out) {
    mpz_class p0 = 0, q0 = 1, p1 = 1, q1 = 0;
    mpz_class n = a, d = b;
    while (true) {
        mpz_class digit = floor_div(n, d);
        mpz_class q2 = q0 + digit * q1;
        if (q2 > (unsigned long)limit) break;
        mpz_class p2 = p0 + digit * p1;
        p0 = p1; q0 = q1; p1 = p2; q1 = q2;
        n -= digit * d;
        std::swap(n, d);
        if (d == 0) break;
    }
    mpz_class k = (mpz_class((unsigned long)limit) - q0) / q1;
    mpz_class bp = p0 + k * p1, bq = q0 + k * q1;
    // compare |p1/q1 - a/b| with |bp/bq - a/b|
    mpz_class lhs = abs(p1 * b - a * q1) * bq;
    mpz_class rhs = abs(bp * b - a * bq) * q1;
    if (lhs <= rhs) { p_out = p1; q_out = q1; }
    else { p_out = bp; q_out = bq; }
}

__int128 to_int128(const mpz_class& value) {
    __int128 result = 0;
    bool negative = value < 0;
    mpz_class magnitude = negative ? -value : value;
    // value is small in this application
    result = mpz_get_ui(magnitude.get_mpz_t());
    return negative ? -result : result;
}

mpz_class from_int128(__int128 value) {
    bool negative = value < 0;
    unsigned __int128 magnitude =
        negative ? (unsigned __int128)(-(value + 1)) + 1 : (unsigned __int128)value;
    uint64_t limbs[2] = {(uint64_t)magnitude, (uint64_t)(magnitude >> 64)};
    mpz_class out;
    mpz_import(out.get_mpz_t(), 2, -1, sizeof(uint64_t), 0, 0, limbs);
    return negative ? -out : out;
}

uint64_t mod_positive(__int128 value, uint64_t modulus) {
    __int128 reduced = value % (__int128)modulus;
    if (reduced < 0) reduced += modulus;
    return (uint64_t)reduced;
}

uint64_t inverse_mod(uint64_t value, uint64_t modulus) {
    long long t = 0, new_t = 1;
    long long r = modulus, new_r = (long long)(value % modulus);
    while (new_r != 0) {
        long long quotient = r / new_r;
        long long next_t = t - quotient * new_t; t = new_t; new_t = next_t;
        long long next_r = r - quotient * new_r; r = new_r; new_r = next_r;
    }
    if (r != 1) return 0;
    if (t < 0) t += modulus;
    return (uint64_t)t;
}

}  // namespace

int main(int argc, char** argv) {
    if (argc != 6) {
        std::fprintf(stderr, "usage: %s LEFT RIGHT START STOP H\n", argv[0]);
        return 2;
    }
    const mpz_class left(argv[1]), right(argv[2]);
    const uint64_t start = std::strtoull(argv[3], nullptr, 10);
    const uint64_t stop = std::strtoull(argv[4], nullptr, 10);
    const uint64_t H = std::strtoull(argv[5], nullptr, 10);
    if (start < 2 || stop < start || H < 2) {
        std::fprintf(stderr, "require 2 <= START <= STOP and H >= 2\n");
        return 2;
    }
    const mpz_class average = (left + right) / 2;
    mpz_class X;
    mpz_sqrt(X.get_mpz_t(), average.get_mpz_t());
    const mpz_class middle = X * X;
    uint64_t blocks = 0, lanes = 0, checks = 0, hits = 0;
    for (uint64_t B = start; B <= stop; B += H) {
        ++blocks;
        const uint64_t h = std::min(H - 1, stop - B);
        if (3 * (mpz_class((unsigned long)h)) > 2 * (mpz_class((unsigned long)B))) {
            std::fprintf(stderr, "block too wide\n");
            return 1;
        }
        const mpz_class big_b((unsigned long)B), big_h((unsigned long)h);
        mpz_class B3 = big_b * big_b * big_b;
        mpz_class root_b3;
        mpz_sqrt(root_b3.get_mpz_t(), B3.get_mpz_t());
        mpz_class scaled = X * S;
        mpz_class F;
        mpz_sqrt(F.get_mpz_t(), floor_div(scaled * scaled, B3).get_mpz_t());
        const mpz_class T = 2 * big_b * S;
        mpz_class p, q;
        limit_denominator(-3 * F, T, H, p, q);
        const mpz_class margin = (2 * S + root_b3 - 1) / root_b3;
        const mpz_class rem =
            (15 * (F + 1) * big_h * big_h + 8 * big_b * big_b - 1) / (8 * big_b * big_b);
        const mpz_class base = 2 * big_b * q * F;
        const mpz_class delta = (-3 * F * q - p * T) * big_h;
        const mpz_class lo = base + std::min(mpz_class(0), delta) -
                             2 * big_b * q * margin;
        const mpz_class hi = base + std::max(mpz_class(0), delta) +
                             2 * big_b * q * (margin + rem + 1);
        mpz_class z_min, z_max;
        mpz_cdiv_q(z_min.get_mpz_t(), lo.get_mpz_t(), T.get_mpz_t());
        mpz_fdiv_q(z_max.get_mpz_t(), hi.get_mpz_t(), T.get_mpz_t());
        const uint64_t q_small = q.get_ui();
        uint64_t inv = 0;
        if (q_small > 1) {
            const uint64_t positive_p = mod_positive(to_int128(-p), q_small);
            inv = inverse_mod(positive_p, q_small);
            if (inv == 0) {
                std::fprintf(stderr, "no inverse\n");
                return 1;
            }
        }
        const __int128 p_small = to_int128(p);
        for (mpz_class z = z_min; z <= z_max; ++z) {
            ++lanes;
            const __int128 z_small = to_int128(z);
            const uint64_t first = q_small == 1 ? 0 :
                (uint64_t)(((__int128)mod_positive(z_small, q_small) * inv) % q_small);
            for (uint64_t i = first; i <= h; i += q_small) {
                ++checks;
                const __int128 numerator = z_small + p_small * (__int128)i;
                if (numerator % (__int128)q_small != 0) {
                    std::fprintf(stderr, "nonintegral a\n");
                    return 1;
                }
                const __int128 a = numerator / (__int128)q_small;
                const mpz_class bi = big_b + (unsigned long)i;
                const mpz_class value =
                    from_int128(a) * from_int128(a) * bi * bi * bi;
                if (value > left && value < right && value != middle) {
                    gmp_printf("hit b=%lu a=%Zd\n", B + i, from_int128(a).get_mpz_t());
                    ++hits;
                }
            }
        }
    }
    std::printf("blocks=%" PRIu64 " lanes=%" PRIu64 " checks=%" PRIu64
                " hits=%" PRIu64 "\n", blocks, lanes, checks, hits);
    return 0;
}
