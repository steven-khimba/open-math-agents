#include <array>
#include <cstdint>
#include <iostream>

int main() {
    constexpr std::array small{5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43};
    constexpr std::uint64_t cap = (1ULL << 47) + 256;
    for (unsigned t = 19; t <= 44; ++t) {
        const auto step = 1ULL << (t + 2);
        for (auto r = step + 1; r <= cap; r += step) {
            if (r % 3 != 2) continue;
            bool composite = false;
            for (auto p : small) {
                if (r % p == 0) { composite = true; break; }
            }
            if (composite) continue;
            std::uint64_t power = 2;
            for (unsigned i = 0; i < t; ++i) {
                power = (static_cast<__uint128_t>(power) * power) % r;
            }
            if (power == r - 1) std::cout << t << ' ' << r << '\n';
        }
    }
}
