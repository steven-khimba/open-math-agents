// Hybrid exact discriminant and complementary small-square search, e=556,j=152.
#include <array>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <vector>

using u64 = std::uint64_t;
// A charged primitive p is positive modulo 3 and 5 is a square modulo p.
constexpr unsigned order = 6672;

struct Sieve {
    unsigned prime;
    std::vector<bool> allowed;
    bool accepts(u64 value) const { return allowed[value % prime]; }
};

mpz_class pow5(unsigned exponent) {
    mpz_class output;
    mpz_ui_pow_ui(output.get_mpz_t(), 5, exponent);
    return output;
}

unsigned positive_residue(const mpz_class& value, unsigned modulus) {
    return mpz_fdiv_ui(value.get_mpz_t(), modulus);
}

Sieve quadratic(unsigned modulus, const mpz_class& X, const mpz_class& R) {
    const unsigned x = positive_residue(X, modulus);
    const unsigned r = positive_residue(R, modulus);
    const unsigned constant = (4*x*r) % modulus;
    std::vector<bool> squares(modulus, false), allowed(modulus, false);
    for (unsigned a = 0; a < modulus; ++a) squares[a*a % modulus] = true;
    for (unsigned t = 0; t < modulus; ++t) {
        const unsigned discriminant = (x*x*t*t + 5*modulus - 4*t - constant) % modulus;
        allowed[t] = squares[discriminant];
    }
    return {modulus, allowed};
}

Sieve cubic(unsigned modulus, const mpz_class& X, const mpz_class& R) {
    const unsigned x = positive_residue(X, modulus);
    const unsigned r = positive_residue(R, modulus);
    std::vector<bool> allowed(modulus, false);
    for (unsigned a = 0; a < modulus; ++a) {
        if (modulus == 5 && a == 0) continue;  // A and B have exact 5-coprime multipliers.
        for (unsigned k = 0; k < modulus; ++k) {
            const unsigned residue = (a*a*a + k + r + modulus*modulus*modulus - k*x*a) % modulus;
            if (residue == 0) allowed[k] = true;
        }
    }
    return {modulus, allowed};
}

template <class Verify>
bool run_progression(const char* label, u64 first, u64 upper,
                     const std::vector<Sieve>& filters, Verify verify) {
    if (upper < first) return true;
    const u64 end = (upper-first)/order;
    std::vector<u64> wheel{0};
    u64 period = 1;
    for (unsigned i = 0; i < 7; ++i) {
        const Sieve& filter = filters[i];
        std::vector<u64> next;
        for (u64 prior : wheel) {
            for (unsigned d = 0; d < filter.prime; ++d) {
                const u64 position = prior + d*period;
                if (filter.accepts(first+order*position)) next.push_back(position);
            }
        }
        wheel.swap(next);
        period *= filter.prime;
    }
    u64 checked = 0;
    for (u64 block = 0; block <= end; block += period) {
        for (u64 offset : wheel) {
            const u64 value = first+order*(block+offset);
            if (value > upper) continue;
            bool possible = true;
            for (unsigned i = 7; i < filters.size(); ++i) {
                if (!filters[i].accepts(value)) { possible = false; break; }
            }
            if (!possible) continue;
            ++checked;
            if (verify(value)) {
                std::cout << label << " unresolved " << value << '\n';
                return false;
            }
        }
    }
    std::cout << label << ": residue " << first << " modulo " << order
              << ", ceiling " << upper << ", exact checks " << checked << ", exhausted\n";
    return true;
}

int main() {
    const mpz_class X=pow5(152), R=pow5(100), threshold=pow5(16);
    const mpz_class upper_at_boundary=2*R*X+2*threshold;
    if (upper_at_boundary*upper_at_boundary+R*threshold*threshold*X*X >=
        5*threshold*threshold*threshold*X*X*X) throw std::runtime_error("small k/t bound failed");
    const mpz_class a_upper=R/threshold+5;
    if (a_upper*a_upper+R >= X*(threshold+1)) throw std::runtime_error("hybrid bound failed");
    // At every candidate, t <= 2XR/(X*ceil(sqrt(X-R))-2) < 2a+1.
    const mpz_class a_lower_square=X-R;
    mpz_class L;
    mpz_sqrt(L.get_mpz_t(),a_lower_square.get_mpz_t());
    if (L*L < X-R) ++L;
    const mpz_class t_upper=2*X*R/(X*L-2);
    if (t_upper>=2*L+1) throw std::runtime_error("nearest-square bound failed");
    const mpz_class mod=order;
    if (positive_residue(pow5(556)+1,order) != 626) return 1;
    mpz_class inv;
    if (!mpz_invert(inv.get_mpz_t(), X.get_mpz_t(), mod.get_mpz_t())) return 1;
    const unsigned t_residue=positive_residue(629*inv*inv,order);
    const std::array<unsigned,2> k_residues{
        positive_residue(2*inv*t_residue-R,order), positive_residue(627*inv*t_residue-R,order)};
    const std::array<unsigned,23> primes{3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89};
    std::vector<Sieve> quadratics,cubics;
    for (unsigned p : primes) {
        quadratics.push_back(quadratic(p,X,R));
        cubics.push_back(cubic(p,X,R));
    }
    const u64 ceiling=threshold.get_ui();
    const auto exact_t = [&](u64 value) {
        const mpz_class t = static_cast<unsigned long>(value);
        const mpz_class difference=t*t*X*X-4*(X*R+t);
        return difference>=0 && mpz_perfect_square_p(difference.get_mpz_t());
    };
    if (!run_progression("small t",t_residue?t_residue:order,ceiling,quadratics,exact_t)) return 1;
    const auto exact_k = [&](u64 value) {
        const mpz_class k = static_cast<unsigned long>(value);
        const mpz_class square=k*X;
        mpz_class a;
        mpz_sqrt(a.get_mpz_t(),square.get_mpz_t());
        const mpz_class t=square-a*a;
        return t>threshold && t<=t_upper && a*t==R+k;
    };
    for (unsigned residue : k_residues) {
        if (!run_progression("large t, small k",residue?residue:order,ceiling,cubics,exact_k)) return 1;
    }
}
