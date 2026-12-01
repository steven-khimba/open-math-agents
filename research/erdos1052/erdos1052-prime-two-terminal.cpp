// Verify the two unary roots of (2^t+1)/3 for prime t and eight returns.
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>

namespace {

using Bits = unsigned __int128;
constexpr std::array<int, 3> primes = {7, 11, 13};
constexpr int max_power = 127;
constexpr int return_budget = 8;

struct Arm {
    Bits offset = 0;
    int exponent = 0, returns = 0, mod3 = 1, mod5 = 1;
    std::array<int, 3> offsets = {};
    std::array<int, 3> masks = {};
};
struct Pair {
    Arm a, b;
};
struct Root {
    Bits x;
    std::vector<Pair> words;
};

int modpow(int x, int n, int p) {
    int res = 1;
    for (; n; n >>= 1, x = x * x % p) {
        if (n & 1) {
            res = res * x % p;
        }
    }
    return res;
}
Bits inverse(Bits a) {
    Bits x = 1;
    for (int i = 0; i < 7; ++i) {
        x *= 2 - a * x;
    }
    return x;
}
int valuation(Bits x) {
    auto low = static_cast<uint64_t>(x);
    if (low) {
        return std::countr_zero(low);
    }
    return 64 + std::countr_zero(static_cast<uint64_t>(x >> 64));
}

class Sieve {
    int budget;
    std::vector<int> power3;
    std::vector<Bits> inverse3;
    std::array<std::array<std::array<int, 16>, max_power + 1>, 3> multipliers{};
    std::array<std::vector<std::vector<int>>, 3> forward;
    std::array<std::array<unsigned, 16>, 3> target_masks{};
    unsigned target_all = 0;

  public:
    Sieve(int allowed, int phase)
        : budget(allowed), power3(allowed + 1, 1), inverse3(allowed + 1, 1) {
        for (int h = 1; h <= budget; ++h) {
            power3[h] = power3[h - 1] * 3;
            inverse3[h] = inverse(power3[h]);
        }
        unsigned bit = 1;
        for (int t = phase; t < 60; t += 12) {
            if (std::gcd(t, 60) == 1) {
                target_all |= bit;
                for (int i = 0; i < 3; ++i) {
                    int p = primes[i];
                    int residue =
                        (modpow(2, t, p) + 1) * modpow(3, p - 2, p) % p;
                    target_masks[i][residue] |= bit;
                }
                bit <<= 1;
            }
        }
        for (int i = 0; i < 3; ++i) {
            int p = primes[i], size = 1 << p;
            for (int e = 0; e <= max_power; ++e) {
                for (int h = 0; h <= budget; ++h) {
                    multipliers[i][e][h] =
                        modpow(2, e, p) * modpow(3, h, p) % p;
                }
            }
            forward[i].assign(p, std::vector<int>(size));
            // Precompute allowed child masks from an allowed parent mask for
            // each multiplier.
            for (int m = 1; m < p; ++m) {
                for (int old = 0; old < size; ++old) {
                    int child = 0;
                    for (int x = 1; x < p - 1; ++x) {
                        if (old >> ((m * x + p - 1) % p) & 1) {
                            child |= 1 << x;
                        }
                    }
                    forward[i][m][old] = child;
                }
            }
        }
    }

    Arm start(int mod3, int mod5) const {
        Arm result;
        result.mod3 = mod3;
        result.mod5 = mod5;
        for (int i = 0; i < 3; ++i) {
            result.masks[i] = (1 << (primes[i] - 1)) - 2;
        }
        return result;
    }

    int extend(Bits root, int n, const Arm &state,
               std::array<Arm, 32> &out) const {
        // P = 2^exponent * 3^returns * x - offset. The stored offset
        // is modulo 2^128; offsets modulo the odd primes are separate.
        Bits modulus = Bits(1) << (n - state.exponent);
        Bits res = (((root + state.offset) >> state.exponent) *
                    inverse3[state.returns]) &
                   (modulus - 1);
        if (res == modulus - 1) {
            out[0] = state;
            return 1;
        }
        int b = valuation(res + 1);
        if (state.exponent + b != n - 1) {
            std::abort();
        }
        int count = 0;
        int first_h = state.mod3 == 2 ? 1 : 0;
        int last_h = state.mod3 == 2 ? budget - state.returns : 0;
        for (int h = first_h; h <= last_h; ++h) {
            int new5 = (state.mod5 + 1) *
                       modpow(modpow(2, b, 5) * modpow(3, h, 5) % 5, 3, 5) % 5;
            if (new5 == 0 || new5 == 4) {
                continue;
            }
            Arm updated = state;
            updated.mod5 = new5;
            updated.offset += Bits(power3[state.returns]) << state.exponent;
            updated.exponent += b;
            updated.returns += h;
            for (int i = 0; i < 3; ++i) {
                int p = primes[i];
                updated.offsets[i] =
                    (state.offsets[i] +
                     multipliers[i][state.exponent][state.returns]) %
                    p;
                updated.masks[i] =
                    forward[i][multipliers[i][b][h]][state.masks[i]];
            }
            if (!updated.masks[0] || !updated.masks[1] || !updated.masks[2]) {
                continue;
            }
            if (h == 0) {
                updated.mod3 = b % 2 ? 1 : 2;
                out[count++] = updated;
            } else {
                updated.mod3 = 1;
                out[count++] = updated;
                updated.mod3 = 2;
                out[count++] = updated;
            }
        }
        return count;
    }

    bool check(const Arm &a, const Arm &b) const {
        if (a.returns + b.returns + (a.mod3 == 2) + (b.mod3 == 2) > budget) {
            return false;
        }
        unsigned cases = target_all;
        for (int i = 0; i < 3; ++i) {
            int p = primes[i];
            int ma = multipliers[i][a.exponent][a.returns];
            int mb = multipliers[i][b.exponent][b.returns];
            unsigned possible = 0;
            for (int x = 1; x < p - 1; ++x) {
                if (a.masks[i] >> x & 1) {
                    int root_a = (ma * x + p - a.offsets[i]) % p;
                    for (int y = 1; y < p - 1; ++y) {
                        if (b.masks[i] >> y & 1) {
                            int root_b = (mb * y + p - b.offsets[i]) % p;
                            possible |= target_masks[i][root_a * root_b % p];
                        }
                    }
                }
            }
            cases &= possible;
            if (!cases) {
                return false;
            }
        }
        return true;
    }

    int exhaust(int cutoff, int phase) const {
        std::vector<Root> roots;
        Root first;
        first.x = 1;
        for (int a3 = 1; a3 <= 2; ++a3) {
            int b3 = phase % 3 == 1 ? a3 : 3 - a3;
            if (phase % 4 == 3) {
                first.words.push_back({start(a3, 1), start(b3, 3)});
            } else {
                first.words.push_back({start(a3, 1), start(b3, 1)});
                first.words.push_back({start(a3, 2), start(b3, 3)});
            }
        }
        roots.push_back(std::move(first));
        for (int n = 2; n <= cutoff; ++n) {
            Bits lift = Bits(1) << (n - 1), mask = (lift << 1) - 1;
            std::vector<Root> next;
            for (const auto &old : roots) {
                for (Bits bit : {Bits(0), lift}) {
                    Root new_root;
                    new_root.x = old.x + bit;
                    Bits y = inverse(3 * new_root.x) & mask;
                    if (n >= 3 &&
                        ((new_root.x & 7) != 1 && (new_root.x & 7) != 3)) {
                        continue;
                    }
                    if (n >= 3 && ((y & 7) != 1 && (y & 7) != 3)) {
                        continue;
                    }
                    for (const auto &word : old.words) {
                        std::array<Arm, 32> a, b;
                        int len_a = extend(new_root.x, n, word.a, a),
                            len_b = extend(y, n, word.b, b);
                        for (int i = 0; i < len_a; ++i) {
                            for (int j = 0; j < len_b; ++j) {
                                if (check(a[i], b[j])) {
                                    new_root.words.push_back({a[i], b[j]});
                                }
                            }
                        }
                    }
                    if (!new_root.words.empty()) {
                        next.push_back(std::move(new_root));
                    }
                }
            }
            roots = std::move(next);
            if (roots.empty()) {
                return n;
            }
        }
        return 0;
    }
};

} // namespace

int main() {
    constexpr std::array cases{std::pair{1, 126}, std::pair{5, 126},
                               std::pair{7, 119}, std::pair{11, 118}};
    static_assert(max_power < 128);
    for (auto [phase, cutoff] : cases) {
        if (cutoff > max_power) {
            return 2;
        }
        int depth = Sieve(return_budget, phase).exhaust(cutoff, phase);
        if (depth == 0) {
            std::cerr << "Surviving pairs for exponent " << phase
                      << " modulo 12\n";
            return 1;
        }
        std::cout << "Prime exponent " << phase
                  << " modulo 12: eight units exhausted at " << depth
                  << " bits.\n"
                  << std::flush;
    }
}
