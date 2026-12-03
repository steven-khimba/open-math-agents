#include <cstdint>
#include <cstdlib>
#include <iostream>

int main(int argc, char **argv) {
    const unsigned min_t = argc > 1 ? std::strtoul(argv[1], nullptr, 10) : 33;
    const unsigned max_t = argc > 2 ? std::strtoul(argv[2], nullptr, 10) : 55;
    constexpr std::uint64_t cutoff = std::uint64_t{1} << 57;
    if (min_t < 7 || max_t > 55 || min_t > max_t) return 2;
    for (unsigned t = min_t; t <= max_t; ++t) {
        const std::uint64_t stride = std::uint64_t{1} << (t + 2);
        // Among Fermat divisors, only r = 2 mod 3 can supply the needed charge.
        const std::uint64_t first = t % 2 == 0 ? 1 : 2;
        for (auto k = first; k <= (cutoff - 1) / stride; k += 3) {
            const std::uint64_t r = 1 + k * stride;
            if (r % 5 == 0 || r % 7 == 0 || r % 11 == 0 || r % 13 == 0 ||
                r % 17 == 0 || r % 19 == 0 || r % 23 == 0 || r % 29 == 0) continue;
            std::uint64_t power = 2;
            for (unsigned step = 0; step < t; ++step) {
                power = static_cast<std::uint64_t>(
                    (static_cast<__uint128_t>(power) * power) % r);
            }
            if (power == r - 1) std::cout << t << ' ' << r << '\n';
        }
    }
}
